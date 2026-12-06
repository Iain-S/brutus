"""Independent strict replay of every native-order forecast, with cap 200000.

Run in a separate process from the controller: the DLL owns process-global state.
No candidates are generated, and no model API is called.
"""
import argparse
import json
import math
from pathlib import Path
import shutil
import sys
import time

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'python'))
sys.path.insert(0,str(ROOT/'python/examples'))
from julius_gym import JuliusEnv
from julius_gym.run_artifacts import RunArtifacts
import probe_root_horizons as native
import compound_planner as protocol
import native_terminal_forecasts as terminal

ADMIN_CAP=200000
STEP_KEYS={'tick','action','reward','message','terminated','truncated'}


def read_rows(path):
    return [json.loads(line,object_pairs_hook=protocol.adapter.unique_response_object)
            for line in Path(path).read_text().splitlines()]


def validate_step(row,tick):
    if (type(row) is not dict or set(row)!=STEP_KEYS or type(row['tick']) is not int or row['tick']!=tick
            or type(row['action']) is not list or len(row['action'])!=3
            or any(type(v) is not int for v in row['action'])
            or type(row['reward']) not in (int,float) or not math.isfinite(row['reward'])
            or type(row['message']) is not str
            or type(row['terminated']) is not bool or type(row['truncated']) is not bool):
        raise ValueError(f'Invalid exact primitive result at tick {tick}: {row}')


def assert_exact_step(expected,actual,tick):
    validate_step(expected,tick);validate_step(actual,tick)
    if protocol.canonical(expected)!=protocol.canonical(actual):
        raise ValueError(f'Exact native replay diverged at tick {tick}: expected {expected}, got {actual}')


def step_record(env,expected,tick,log):
    # Validate action/tick before native dispatch; record every returned actual
    # result before checking reward/message/terminal identity, including NaN.
    action=expected.get('action')
    if type(action) is not list or len(action)!=3 or any(type(v) is not int for v in action):
        raise ValueError(f'Invalid source action at tick {tick}')
    obs,reward,term,trunc,info=env.step_at(*action)
    actual={'tick':tick,'action':action,'reward':reward,**info,
            'terminated':bool(term),'truncated':bool(trunc)}
    log.write(json.dumps(actual)+'\n');log.flush()
    assert_exact_step(expected,actual,tick)
    return obs


def archive_sources(folder,library,extra=()):
    paths={Path(__file__).resolve(),*(Path(p).resolve() for p in extra)}
    for module in tuple(sys.modules.values()):
        raw=getattr(module,'__file__',None)
        if raw:
            path=Path(raw).resolve()
            if path.is_relative_to(ROOT) and path.suffix=='.py':paths.add(path)
    paths.update((ROOT/'python/julius_gym').glob('*.py'))
    paths.update(path for path in (ROOT/'src').rglob('*') if path.suffix in ('.c','.h'))
    pins={}
    for path in sorted(paths):
        relative=path.relative_to(ROOT)
        target=folder/'source'/relative;target.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(path,target);pins[relative.as_posix()]=native.sha(path)
    target=folder/'native'/library.name;target.parent.mkdir();shutil.copyfile(library,target)
    if native.sha(target)!=native.LIB_SHA:raise ValueError('Archived DLL differs')
    return pins


def verify_sources(folder,pins,library):
    for relative,pin in pins.items():
        if native.sha(ROOT/relative)!=pin or native.sha(folder/'source'/relative)!=pin:
            raise ValueError('Live or archived replay source changed: '+relative)
    if native.sha(library)!=native.LIB_SHA:raise ValueError('Native DLL changed')


def export_actual(env,folder,obs,label='final-state',ticks=0,status='final'):
    import numpy as np
    state=native.state(env,obs,ticks,status)
    protocol.write_json(folder/(label+'.json'),state)
    terrain,buildings,width,height=env.get_map_data()
    map_name='final.maps.npz' if label=='final-state' else label+'.maps.npz'
    np.savez_compressed(folder/map_name,terrain=terrain,buildings=buildings,width=width,height=height)
    return state


def finish_replay(artifacts,env,report,primary,receipt):
    """Attempt independent exports even if a supplemental map/state export fails."""
    export_error=None
    try:
        if artifacts.ready and env is not None:export_actual(env,artifacts.directory,env.get_observation())
    except BaseException as error:
        export_error=error;report['verified']=False
        report['errors'].append('state_export: '+type(error).__name__+': '+str(error))
    try:
        artifacts.finish(env,report,primary or export_error)
    except BaseException as error:
        report['verified']=False
        report['errors'].append('artifact_export: '+type(error).__name__+': '+str(error))
        if primary is None:raise
    finally:
        try:
            if env is not None:env.close()
        except BaseException as error:
            report['verified']=False
            report['errors'].append('native_close: '+type(error).__name__+': '+str(error))
            if primary is None:raise
        finally:
            protocol.write_json(receipt,report)
            protocol.write_json(artifacts.directory/receipt.name,report)
            print(json.dumps({'verified':report['verified'],'errors':report['errors'],
                              'replay_folder':str(artifacts.directory)}),flush=True)
    if export_error is not None and primary is None:raise export_error


def run(case,data,library):
    case=Path(case).resolve();data=Path(data).resolve();library=Path(library).resolve()
    artifacts=RunArtifacts('native-order-forecast-replay',configuration={
        'case':str(case),'max_ticks':ADMIN_CAP,'model_calls':0,'candidate_generation':False})
    folder=artifacts.directory
    report={'verified':False,'branches':[],'errors':[],'api_calls':0,'api_responses':0,
            'admin_cap':ADMIN_CAP,'max_ticks':ADMIN_CAP,'replay_folder':str(folder),
            'speculative_candidate_generation':False}
    started=time.monotonic();env=None;primary=None;phase='validation';current=None;tick=0;obs=None
    protocol.write_json(case/'forecast-replay.json',report)
    try:
        meta=native.read(case/'case.json');base=native.read(case/'base.json');roots=native.read(case/'roots.json')
        branches=meta['branches']
        if (meta.get('complete') is not True or meta.get('all_rollbacks_verified') is not True
                or not 1<=len(roots)<=64 or list(roots)!=[b['candidate_id'] for b in branches]):
            raise ValueError('Require complete ordered native forecast domain and verified rollbacks')
        prefix=read_rows(case/'prefix.actions.jsonl')
        if len(prefix)!=meta['base_total_ticks'] or not 0<=len(prefix)<ADMIN_CAP-4800:
            raise ValueError('Source prefix length/cap differs')
        if native.sha(library)!=native.LIB_SHA:raise ValueError('Require pinned original DLL')
        paths=['case.json','base.json','roots.json','context.json','prefix.actions.jsonl']
        for branch in branches:
            directory=branch['directory']
            if Path(directory).name!=directory or not directory.startswith('branch-'):
                raise ValueError('Invalid branch directory')
            paths.append(directory+'/actions.jsonl')
            paths.extend(directory+f'/checkpoint-{t:05d}.json' for t in terminal.checkpoint_ticks(branch['ticks']))
            if branch.get('status') in terminal.TERMINAL_STATUSES:paths.append(directory+'/terminal.json')
        pins={name:native.sha(case/name) for name in paths}
        for name in pins:
            target=folder/'reference'/name;target.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(case/name,target)
        source_pins=archive_sources(folder,library,extra=(ROOT/'runs/check_order_replays.py',))
        artifacts.metadata.update(source_sha256=source_pins,input_sha256=pins,library_sha256=native.LIB_SHA,
                                  interpreter=sys.executable)
        artifacts._write()
        for index,branch in enumerate(branches):
            current={'candidate_id':branch['candidate_id'],'verified':False,'ticks':0,'prefix_ticks':0,'checkpoints':0,
                     'directory':f'branch-{index:02d}','prefix_journal':f'branch-{index:02d}/prefix.actual.jsonl',
                     'forecast_journal':f'branch-{index:02d}/forecast.actual.jsonl','checkpoint_files':[]}
            report['branches'].append(current)
            child=folder/f'branch-{index:02d}';child.mkdir()
            env=JuliusEnv(data_directory=str(data),lib_path=str(library),campaign_rank=3,max_ticks=ADMIN_CAP)
            obs,info=env.reset();artifacts.ready=True
            artifacts.metadata['mission']=info['mission'];phase='prefix'
            with (child/'prefix.actual.jsonl').open('w',encoding='utf-8') as log:
                for tick,expected in enumerate(prefix,1):
                    current['prefix_ticks']=tick
                    obs=step_record(env,expected,tick,log)
            actual_base=export_actual(env,child,obs,'base',0,'base')
            if actual_base!=base:raise ValueError('Full prefix base/six diagnostics/maps differ')
            directory=branch['directory'];forecast=read_rows(case/directory/'actions.jsonl')
            planned=roots[branch['candidate_id']]
            forecast_actions=[r['action'] for r in forecast]
            shared_length=min(len(forecast_actions),len(planned))
            planned_prefix_matches=(forecast_actions[:shared_length]==planned[:shared_length])
            ended_inside_root=(len(forecast_actions)<len(planned)
                               and branch.get('status') in terminal.TERMINAL_STATUSES)
            idle_suffix=forecast_actions[len(planned):]
            if (len(forecast)!=branch['ticks'] or not 1<=len(planned)<=800 or not forecast_actions
                    or not planned_prefix_matches
                    or (len(forecast_actions)<len(planned) and not ended_inside_root)
                    or any(action!=[0,0,0] for action in idle_suffix)):
                raise ValueError('Forecast trace does not equal declared root then idle')
            phase='forecast'
            with (child/'forecast.actual.jsonl').open('w',encoding='utf-8') as log:
                for tick,expected in enumerate(forecast,1):
                    current['ticks']=tick
                    obs=step_record(env,expected,tick,log)
                    if expected['terminated'] or expected['truncated']:
                        terminal.classify_forecast_end(tick,4800,branch['status'],expected['terminated'],expected['truncated'],expected['message'])
                        if tick%800==0:
                            actual=native.state(env,obs,tick,branch['status'])
                            protocol.write_json(child/f'checkpoint-{tick:05d}.json',actual)
                            if actual!=native.read((case/directory)/f'checkpoint-{tick:05d}.json'):
                                raise ValueError(f'Terminal checkpoint differs at {tick}')
                            current['checkpoints']+=1
                            current['checkpoint_files'].append(f'branch-{index:02d}/checkpoint-{tick:05d}.json')
                        break
                    if tick%800==0:
                        actual=native.state(env,obs,tick,'completed')
                        protocol.write_json(child/f'checkpoint-{tick:05d}.json',actual)
                        if actual!=native.read(case/directory/f'checkpoint-{tick:05d}.json'):
                            raise ValueError(f'Full forecast checkpoint differs at {tick}')
                        current['checkpoints']+=1
                        current['checkpoint_files'].append(f'branch-{index:02d}/checkpoint-{tick:05d}.json')
            terminal.classify_forecast_end(len(forecast),4800,branch['status'],
                bool(forecast[-1]['terminated']),bool(forecast[-1]['truncated']),forecast[-1]['message'])
            if branch['status'] in terminal.TERMINAL_STATUSES:
                victory=env.get_victory_state()
                if branch['status'] in ('won','lost'):
                    observed_status='won' if victory==1 else 'lost' if victory==-1 else None
                    if observed_status!=branch['status']:
                        raise ValueError('Replay native victory state differs from terminal status')
                elif branch['status']=='bankrupt':
                    endpoint_state=native.state(env,obs,len(forecast),'bankrupt')
                    if (victory!=0 or forecast[-1]['message']!=terminal.BANKRUPTCY_MESSAGE
                            or not forecast[-1]['terminated'] or forecast[-1]['truncated']
                            or endpoint_state['forecast']['treasury']>=-5000):
                        raise ValueError('Replay Gym bankruptcy evidence differs from terminal status')
                endpoint=native.state(env,obs,len(forecast),branch['status'])
                if endpoint!=native.read(case/directory/'terminal.json'):
                    raise ValueError('Native terminal endpoint differs')
            current['verified']=True
            # Preserve this branch's end save before closing its isolated context.
            env.export_save(child/'final.sav')
            export_actual(env,child,obs)
            if index<len(branches)-1:
                env.close();env=None;artifacts.ready=False
            protocol.write_json(case/'forecast-replay.json',report)
        phase='integrity'
        verify_sources(folder,source_pins,library)
        if any(native.sha(case/name)!=pin for name,pin in pins.items()):raise ValueError('Forecast input changed')
        report.update(verified=True,input_sha256=pins,input_digest=protocol.digest(pins),
                      library_sha256=native.LIB_SHA,source_sha256=source_pins)
    except BaseException as error:
        primary=error;report['errors'].append(f'{type(error).__name__}: {error}')
        report['failure']={'phase':phase,'tick':tick,'candidate_id':current['candidate_id'] if current else None,
                           'type':type(error).__name__,'message':str(error)}
        raise
    finally:
        report['seconds']=time.monotonic()-started
        finish_replay(artifacts,env,report,primary,case/'forecast-replay.json')
    return report


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('case',type=Path);parser.add_argument('--data-dir',type=Path,required=True)
    parser.add_argument('--lib-path',type=Path,required=True)
    args=parser.parse_args();run(args.case,args.data_dir,args.lib_path)
