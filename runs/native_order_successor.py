"""One separately audited continuation decision from real native arm A."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import time
from uuid import uuid4

import compact_menu_pilot as p
import native_order_rollout as original
import native_pair_profiles as profiles
import native_choice_transport as transport
import native_choice_order as choice_order
import audit_full_native as common
import audit_native_order as audit
import compact_menu_codec_v2 as positional_codec
import compact_menu_codec_v4 as index_codec
from julius_gym import JuliusEnv
from julius_gym.planner import Candidate, decision_context, execute, fingerprint
from julius_gym.env import ActionType as A
from julius_gym.run_artifacts import RunArtifacts

ROOT=p.ROOT
SOURCE_RUN=ROOT/'runs/tarraco/2026-11-30/20261130T094606.438703Z_native-order-rollout-A_a197d0a7'
SOURCE_TICKS=19200
DECISION_ID=9
MAX_TICKS=200000
POSITIONAL_SYSTEM=(
    'Choose one listed legal root to pursue native Tarraco victory in minimum total simulation ticks. '
    'All native victory targets and service/finance tradeoffs matter. Forecasts execute one root then only idle; '
    'the controller will execute just 800 ticks before replanning. The fields array is an ordered legend: '
    'each entry is [short_key, full_native_metric_name], and its zero-based position is the field index. '
    'The base array and every wait_outcomes array contain values in exactly that fields order. '
    'Each legal root series entry is [field_index, horizon_1, horizon_2, horizon_3]; the three values are '
    'absolute forecasts aligned with charged_horizon_ticks. A null forecast slot inherits that field\'s wait '
    'value at the same horizon; an absent series entry means no override for that field. The field index '
    'refers only to fields, never to a root. Macro attributes remain named under macro_fields. '
    'Every legal root and original macro attribute is retained; this is lossless encoding, not a score. '
    'Net treasury outlay includes simulation changes and is not a pure construction-price quote. '
    'Reply with ONLY JSON matching the supplied schema: candidate_id. Choose one listed legal root. '
    'The host owns and verifies all native quantities. Emit no numerical claims, rationale or comparison '
    'coordinates. This experimental policy may depend on presentation order; actual native outcomes will be measured.'
)
INDEX_SYSTEM=(
    'Choose one listed legal root for native Tarraco victory in minimum total ticks, weighing every goal and '
    'service/finance tradeoff. Forecasts apply one root then idle; only 800 ticks execute before replanning. '
    'fields and macro_fields are ordered [alias, full name] legends. base and wait_outcomes are vectors in '
    'fields order. Each legal_roots row is [root_id,[presence_mask,present_macro_values],series]; mask bit i '
    'marks macro_fields[i], and values follow set-bit order. Each series row is [field_index,dh1,dh2,dh3], '
    'deltas from the wait value at charged_horizon_ticks; add each delta to its matching wait vector value. '
    'Null inherits the wait value. Root array order defines '
    'terminal_outcomes records any root that reached native victory, native defeat, or the Gym bankruptcy stop before 4800 ticks; each is labeled distinctly and its observed metrics carry forward at later horizons. '
    'candidate_index and the host maps it to that exact fresh legal root. All native facts are retained. Net '
    'treasury outlay includes simulation changes, not just construction cost. Reply only with schema JSON '
    'candidate_index; no rationale or numerical claims.'
)


def read(path):
    return json.loads(path.read_bytes(),object_pairs_hook=p.protocol.adapter.unique_response_object)


def actual_row(tick,action,reward,term,trunc,info):
    return {'tick':tick,'action':list(action),'reward':reward,'terminated':bool(term),'truncated':bool(trunc),**info}


def certify_case(case,auditor):
    receipt_bytes=(case/'forecast-replay.json').read_bytes()
    receipt=json.loads(receipt_bytes,object_pairs_hook=p.protocol.adapter.unique_response_object)
    auditor.verify_forecast_receipt(case,receipt)
    inventory=p.forecast_inventory(case)
    receipt_sha=hashlib.sha256(receipt_bytes).hexdigest()
    if inventory.get('forecast-replay.json')!=receipt_sha:raise ValueError('Forecast receipt bytes changed')
    auditor.verify_pins(case,receipt['input_sha256'],set(inventory)-{'forecast-replay.json'})
    return receipt,receipt_sha,inventory


def source_paths():
    return sorted(set(original.sources())|{Path(__file__).resolve(),ROOT/'runs/prepare_a_continuation.py',
        ROOT/'runs/replay_native_successor.py',ROOT/'runs/audit_native_successor.py',ROOT/'runs/compact_menu_codec_v2.py',
        ROOT/'runs/compact_menu_codec_v3.py',ROOT/'runs/compact_menu_codec_v4.py',ROOT/'runs/native_choice_order.py'})


def positional_request(request,ids):
    """Replace only the user table encoding; keep the exact root choice domain."""
    if type(request) is not dict or set(request)!={'base_request'} or type(request['base_request']) is not dict:
        raise ValueError('Malformed native request envelope')
    base=request['base_request']
    if set(base)!={'system','prompt'} or type(base['system']) is not str or type(base['prompt']) is not str:
        raise ValueError('Malformed native base request')
    table=json.loads(base['prompt'],object_pairs_hook=p.protocol.adapter.unique_response_object)
    if type(table) is not dict:raise ValueError('Native menu prompt must be an object')
    actual_ids=[row['id'] for row in table.get('legal_roots',[]) if type(row) is dict and type(row.get('id')) is str]
    if actual_ids!=ids:raise ValueError('Positional menu roots differ from output schema order')
    packed=positional_codec.encode(table)
    if positional_codec.decode(packed)!=table:raise ValueError('Lossless positional menu roundtrip failed')
    return {'base_request':{'system':POSITIONAL_SYSTEM,'prompt':positional_codec.serialize(packed)}},list(ids)


def positional_index_request(request,ids,presentation_order='native',decision_id=None):
    if type(request) is not dict or set(request)!={'base_request'} or type(request['base_request']) is not dict:
        raise ValueError('Malformed native request envelope')
    base_request=request['base_request']
    if set(base_request)!={'system','prompt'} or type(base_request['system']) is not str or type(base_request['prompt']) is not str:
        raise ValueError('Malformed native base request')
    table=json.loads(base_request['prompt'],object_pairs_hook=p.protocol.adapter.unique_response_object)
    if type(table) is not dict:raise ValueError('Native menu prompt must be an object')
    table,ids=choice_order.reorder_table(table,ids,presentation_order,decision_id)
    packed=index_codec.encode(table)
    if index_codec.decode(packed)!=table:raise ValueError('Lossless indexed menu roundtrip failed')
    return {'base_request':{'system':INDEX_SYSTEM,'prompt':index_codec.serialize(packed)}},list(ids)


def resolve_candidate(answer,ids,output_mode='candidate_id',packed=None):
    if output_mode=='candidate_id':
        if type(answer) is not dict or set(answer)!={'candidate_id'} or type(answer['candidate_id']) is not str or answer['candidate_id'] not in ids:
            raise ValueError('Invalid candidate_id answer')
        return answer['candidate_id']
    if output_mode!='index' or type(answer) is not dict or set(answer)!={'candidate_index'}:
        raise ValueError('Invalid indexed candidate answer')
    index=answer['candidate_index']
    if packed is None or type(index) is not int or not 0<=index<len(ids):
        raise ValueError('Candidate index outside exact schema/domain')
    candidate=index_codec.root_id(packed,index)
    if candidate!=ids[index]:raise ValueError('Indexed prompt root differs from schema domain order')
    return candidate


def recent_audited_history(source_run,limit=1):
    """Return the last independently audited, delivered model roots."""
    events=[];current=Path(source_run).resolve();seen=set()
    while current not in seen:
        seen.add(current);manifest=read(current/'run.json')
        if manifest.get('mode') not in ('native-order-successor','native-order-successor-harness'):break
        audit_name=('independent-successor-audit.json' if (current/'independent-successor-audit.json').is_file()
                    else 'independent-order-audit.json')
        if read(current/audit_name).get('evidence_independently_verified') is not True:
            raise ValueError('Action history source lacks an independent audit')
        summary=manifest.get('summary',{})
        if (manifest.get('mock') is False and summary.get('completed_decisions')==1
                and manifest.get('selected_candidate') and summary.get('new_policy_ticks')==800):
            events.append([manifest['decision_id'],manifest['selected_candidate']])
        parent=manifest.get('source_run')
        if not parent:break
        current=Path(parent).resolve()
    events.reverse()
    return events[-limit:]


def bind_recent_history(request,source_run,include_recent_history=True):
    if not include_recent_history:return request
    history=recent_audited_history(source_run)
    if history:
        instruction=' Last accepted root: '
        request['base_request']['system']+=instruction+json.dumps(history[-1][1],separators=(',',':'),allow_nan=False)
    return request


def audit_evidence_labels(mock,replay_verified):
    """Keep mock protocol evidence distinct from actual model evidence."""
    return {'model_evidence_verified':not mock,'native_replay_verified':bool(replay_verified),
        'model_policy':not mock}


def verify_decision_id(run_id,case_id,prompt_id,host_id,config_id):
    values=(run_id,case_id,prompt_id,host_id,config_id)
    if any(type(value) is not int or value<1 for value in values) or len(set(values))!=1:
        raise ValueError('Run, case, prompt, host, and schema decision IDs differ')


def verify_sources(m,paths,library,case=None,inventory=None):
    if p.native.sha(library)!=p.native.LIB_SHA:raise ValueError('Changed native DLL')
    for path in paths:
        relative=path.relative_to(ROOT).as_posix()
        if p.native.sha(path)!=m['source_sha256'][relative]:raise ValueError('Changed source: '+relative)
    for name,pin in original.reference.PINS.items():
        if p.native.sha(original.SOURCE/name)!=pin:raise ValueError('Changed frozen evidence: '+name)
    if p.forecast_inventory(original.CASE)!=m['initial_forecast_inventory']:raise ValueError('Changed frozen source forecasts')
    if case is not None and p.forecast_inventory(case)!=inventory:raise ValueError('Changed successor forecast inventory')


def resource_gate(m):
    if m['mock']:return
    view={**m,'observations':[record['call'] for record in m['cases'] if 'call' in record],
          'models_after':{'tags':[{'name':m['alias'],'digest':m['runtime_alias_digest']}]}}
    report=common.resource_status(view)
    if report['verified'] is not True:raise RuntimeError('Incomplete resource evidence: '+str(report['errors']))


def run(data_directory,library,model_python,source_run=SOURCE_RUN,prepared_case=None,mock=False,decision_id=DECISION_ID,output_mode='candidate_id',presentation_order='native',include_recent_history=True):
    source_run=Path(source_run).resolve()
    if prepared_case is not None:prepared_case=Path(prepared_case).resolve()
    if type(decision_id) is not int or decision_id<1:raise ValueError('Invalid successor decision ID')
    if output_mode not in ('candidate_id','index'):raise ValueError('Invalid successor output mode')
    if presentation_order not in ('native','rotate_half','rotate_one','rotate_decision') or (presentation_order!='native' and output_mode!='index'):
        raise ValueError('Presentation rotation requires indexed output')
    if p.native.sha(library)!=p.native.LIB_SHA:raise ValueError('Changed native DLL')
    source_manifest=read(source_run/'run.json');source_ticks=source_manifest['summary']['ticks']
    source_audit_name=('independent-successor-audit.json' if (source_run/'independent-successor-audit.json').is_file()
                       else 'independent-order-audit.json')
    if type(source_ticks) is not int or source_ticks<1 or not (source_run/source_audit_name).is_file():raise ValueError('Wrong or unaudited source lineage')
    if read(source_run/source_audit_name)['evidence_independently_verified'] is not True:raise ValueError('Source lineage lacks independent audit')
    mode='native-order-successor-harness' if mock else 'native-order-successor'
    artifacts=RunArtifacts(mode,configuration={'source_run':str(source_run),'source_ticks':source_ticks,
        'decision_id':decision_id,'max_ticks':MAX_TICKS,'max_model_calls':1,'max_delivered_ticks':800,
        'order':'B','presentation_order':presentation_order,'mock':mock,'model_policy':not mock,'output_mode':output_mode,
        'include_recent_history':include_recent_history})
    out=artifacts.directory;m=artifacts.metadata;alias='qwen3-brutus-native-successor:'+out.name.split('_')[-1]
    m.update(status='initializing',ready=False,source_run=str(source_run),source_ticks=source_ticks,source_audit_name=source_audit_name,
        decision_id=decision_id,arm='B',mock=mock,model_policy=not mock,model_kind='qwen',alias=alias,output_mode=output_mode,
        cases=[],identity_errors=[],source_sha256={},alias_removed=False,library_sha256=p.native.sha(library),
        source_pins=original.reference.PINS,initial_forecast_inventory=p.forecast_inventory(original.CASE))
    env=None;primary=None;ticks=0;completed=0
    print('Successor archive: '+str(out),flush=True)
    try:
        if p.protocol.digest(m['initial_forecast_inventory'])!=p.PREPARED_INVENTORY_SHA:raise ValueError('Changed original certified inventory')
        ref=out/'reference';ref.mkdir()
        for name in original.reference.PINS:shutil.copyfile(original.SOURCE/name,ref/name)
        source_ref=ref/'arm-A';source_ref.mkdir()
        for name in ('run.json','actions.jsonl','final-state.json','final.maps.npz','final.buildings.json','final.food_supply.json',
                     'final.imperial.json','final.water_supply.json','final.housing.json','final.finance.json',source_audit_name):
            shutil.copyfile(source_run/name,source_ref/name)
        paths=source_paths()
        for path in paths:
            relative=path.relative_to(ROOT).as_posix();target=out/'source'/relative;target.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(path,target);m['source_sha256'][relative]=p.native.sha(path)
        verify_sources(m,paths,library);artifacts._write()
        env=JuliusEnv(data_directory=str(data_directory),lib_path=str(library),campaign_rank=3,max_ticks=MAX_TICKS)
        obs,info=env.reset();artifacts.ready=True;m['ready']=True
        source_context=read(source_run/'case-00'/'context.json')
        if info['mission']!=source_context.get('mission'):raise ValueError('Source mission changed')
        source_rows=[json.loads(line,object_pairs_hook=p.protocol.adapter.unique_response_object)
            for line in (source_ref/'actions.jsonl').read_text().splitlines()]
        if len(source_rows)!=source_ticks:raise ValueError('Source action trace length changed')
        with artifacts.log.open('w',encoding='utf-8') as log:
            for tick,expected in enumerate(source_rows,1):
                obs,reward,term,trunc,info_row=env.step_at(*expected['action'])
                actual=actual_row(tick,expected['action'],reward,term,trunc,info_row);log.write(json.dumps(actual)+'\n')
                original.match_row(expected,actual)
        ticks=source_ticks
        base=p.native.state(env,obs,0,'final')
        if base!=read(source_ref/'final-state.json'):raise ValueError('Reconstructed source endpoint differs')
        original.export_state(env,out,'base','base');env.export_save(out/'base.sav')
        if not mock:
            packages=subprocess.run([str(model_python),'-c',"import json,importlib.metadata as m;print(json.dumps({n:m.version(n) for n in ('pydantic-ai-slim','pydantic','openai','httpx2')}))"],capture_output=True,text=True,check=True)
            m['packages']=json.loads(packages.stdout)
            if m['packages']!={'pydantic-ai-slim':'2.71.0','pydantic':'2.14.4','openai':'3.57.0','httpx2':'2.16.2'}:raise ValueError('Changed SDK dependencies')
            m['models_before']=p.capability.model_metadata();p.capability.validate_metadata(m['models_before'])
            if p.capability.metadata_signature(m['models_before'])!=p.capability.metadata_signature(read(source_ref/'run.json')['models_before']):raise ValueError('Changed model profile')
            if any(tag['name']==alias for tag in transport.api('tags')['models']):raise ValueError('Alias collision')
            m['candidate_before']=profiles.metadata('qwen')
            placement=profiles.resource_observation();m['resources_before']=placement
            if placement.get('ollama_ps',{}).get('models')!=[]:raise ValueError('Prior model placement has not unloaded')
            tags_before=transport.api('tags')['models']
            if any(tag['name'].startswith(('qwen3-brutus-native-order:','qwen3-brutus-native-successor:')) for tag in tags_before):
                raise ValueError('Prior native order alias tag remains')
            m['alias_creation_attempted']=True
            m['alias_before']=profiles.prepare_alias('qwen',alias,out);profiles.alias_matches('qwen',m['candidate_before']['show'],m['alias_before'])
            tags=[tag for tag in transport.api('tags')['models'] if tag['name']==alias]
            if len(tags)!=1:raise ValueError('Successor alias missing')
            m['runtime_alias_digest']=tags[0]['digest'];resource_gate(m)
        case=out/'case-00';record={'directory':case.name,'decision_id':decision_id,'base_total_ticks':source_ticks,
            'delivered_ticks':0,'forecast_delivery_verified':False};m['cases'].append(record);artifacts._write()
        auditor=receipt_audit()
        if prepared_case is None:
            p.prepare_case(env,obs,info['mission'],case,decision_id,ticks,artifacts.log)
            replay=subprocess.run([sys.executable,str(ROOT/'runs/replay_order_forecasts.py'),str(case),
                '--data-dir',str(data_directory),'--lib-path',str(library)],capture_output=True)
            (case/'forecast-replay.log').write_bytes(replay.stdout+replay.stderr)
            if replay.returncode:raise ValueError('Independent successor forecast replay failed')
        else:
            certified,receipt_sha,inventory=certify_case(prepared_case,auditor)
            if p.native.state(env,obs,0,'base')!=read(prepared_case/'base.json'):raise ValueError('Prepared successor base differs')
            if [json.loads(line) for line in (prepared_case/'prefix.actions.jsonl').read_text().splitlines()]!=[json.loads(line) for line in artifacts.log.read_text().splitlines()]:raise ValueError('Prepared successor prefix differs')
            _,fresh=decision_context(env,obs,info['mission'],decision_id,4800,forecast_ticks=0)
            if list(read(prepared_case/'roots.json').items())!=[(key,[list(a) for a in value.actions]) for key,value in fresh.items()]:raise ValueError('Prepared complete action domain differs')
            case.mkdir()
            for name,pin in inventory.items():
                target=case/name;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(prepared_case/name,target)
                if p.native.sha(target)!=pin:raise ValueError('Prepared case copy differs')
            if p.forecast_inventory(case)!=inventory:raise ValueError('Copied successor inventory differs')
            auditor.verify_pins(case,certified['input_sha256'],set(inventory)-{'forecast-replay.json'})
            if hashlib.sha256((case/'forecast-replay.json').read_bytes()).hexdigest()!=receipt_sha:raise ValueError('Copied receipt bytes differ')
            record.update(prepared_source_case=str(prepared_case),certified_receipt_sha256=receipt_sha)
        if prepared_case is None:certified,receipt_sha,inventory=certify_case(case,auditor)
        record['forecast_inventory']=inventory;record['certified_receipt_sha256']=receipt_sha
        request,ids=original.payload(case,'B')
        if output_mode=='index':
            request,ids=positional_index_request(request,ids,presentation_order,decision_id)
            request=bind_recent_history(request,source_run,include_recent_history)
        else:request,ids=positional_request(request,ids)
        host={'decision_id':decision_id,'arm':'B','presentation_order':presentation_order,
            'native_fingerprint':fingerprint(env,env.get_observation()),'base_sha256':p.protocol.digest(read(case/'base.json')),
            'prefix_sha256':p.native.sha(case/'prefix.actions.jsonl'),'forecast_inventory_sha256':p.protocol.digest(inventory),
            'dispatch_id':uuid4().hex}
        record['host_context']=host;p.protocol.write_json(case/'host-context.json',host)
        child=case/'call';child.mkdir();cfg={'profile':'qwen','alias':alias,'tokens':256,'effort':'none',
            'decision_id':decision_id,'order':ids,'temperature':.7,
            'schema_mode':'native_json_index_choice' if output_mode=='index' else 'native_json_choice'}
        for name,value in [('config.json',cfg),('frozen.json',request),('host-context.json',host)]:p.protocol.write_json(child/name,value)
        record['identity_before']=original.identity_check(m);verify_sources(m,paths,library,case,inventory)
        auditor.verify_pins(case,certified['input_sha256'],set(inventory)-{'forecast-replay.json'})
        if hashlib.sha256((case/'forecast-replay.json').read_bytes()).hexdigest()!=receipt_sha:raise ValueError('Certified receipt changed before dispatch')
        record['call']={'directory':'call','host_context':host,'status':'started','api_calls':None,'api_responses':None,'accepted':False}
        artifacts._write();started=time.monotonic()
        command=[str(model_python),str(Path(__file__)),'worker',str(child)]
        if mock:command.append('success')
        try:
            response=subprocess.run(command,capture_output=True,timeout=170)
            (child/'stdout.log').write_bytes(response.stdout);(child/'stderr.log').write_bytes(response.stderr)
        except subprocess.TimeoutExpired as error:
            (child/'stdout.log').write_bytes(error.stdout or b'');(child/'stderr.log').write_bytes(error.stderr or b'')
            p.protocol.write_json(child/'deadline.json',{'seconds':time.monotonic()-started,'timeout':True})
        state=read(child/'worker.json');state['wall_seconds']=time.monotonic()-started
        if (child/'deadline.json').exists():state.update(status='timeout',accepted=False)
        p.protocol.write_json(child/'result.json',state);record['call'].update(state)
        if not mock:record['call']['resources_after']=profiles.resource_observation()
        artifacts._write();record['identity_after']=original.identity_check(m);resource_gate(m);verify_sources(m,paths,library,case,inventory)
        if not state['accepted'] or state['wall_seconds']>=170:raise ValueError('Model schema/usage/deadline gate failed')
        original.verify_binding(child,host,cfg,request,fingerprint(env,env.get_observation()))
        answer=transport.strict_raw(read(child/'response.body'),cfg,request)
        if answer!=state['answer'] or answer!=read(child/'pydantic-output.json'):raise ValueError('Raw and SDK output differ')
        if p.native.state(env,obs,0,'base')!=read(case/'base.json'):raise ValueError('Successor native base changed')
        _,fresh=decision_context(env,obs,info['mission'],decision_id,4800,forecast_ticks=0)
        if list(read(case/'roots.json').items())!=[(key,[list(a) for a in value.actions]) for key,value in fresh.items()]:raise ValueError('Fresh action identity changed')
        packed_table=json.loads(request['base_request']['prompt']) if output_mode=='index' else None
        chosen=resolve_candidate(answer,ids,output_mode,packed_table)
        record['selected_candidate']=chosen;record['execution_fingerprint']=fingerprint(env,env.get_observation());artifacts._write()
        branch=case/next(row['directory'] for row in read(case/'case.json')['branches'] if row['candidate_id']==chosen)
        expected=[json.loads(line) for line in (branch/'actions.jsonl').read_text().splitlines()][:800];local=0
        def on_step(row):
            nonlocal ticks,local
            ticks+=1;local+=1;actual={'tick':ticks,**row};actual['action']=list(actual['action'])
            with artifacts.log.open('a',encoding='utf-8') as log:log.write(json.dumps(actual)+'\n');log.flush()
            record['delivered_ticks']=local;original.match_row(expected[local-1],{**actual,'tick':local})
        obs,result,term,trunc=execute(env,fresh[chosen],obs,800,on_step=on_step)
        if result['status']!='completed' or term or trunc:raise ValueError('Successor action failed native delivery')
        if local<800:
            idle=Candidate('successor_idle',[(A.NONE,0,0)]*(800-local),fingerprint(env,obs),{})
            obs,result,term,trunc=execute(env,idle,obs,800-local,on_step=on_step)
        if result['status']!='completed' or term or trunc or local!=800:raise ValueError('Successor interval failed native delivery')
        actual=p.native.state(env,obs,800,'completed');p.protocol.write_json(case/'actual.json',actual)
        if actual!=read(branch/'checkpoint-00800.json'):raise ValueError('Successor full checkpoint differs')
        record.update(forecast_delivery_verified=True,final=actual['forecast']);completed=1
        m['selected_candidate']=chosen;artifacts._write()
        print(json.dumps({'decision_id':decision_id,'selected_candidate':chosen,'ticks':source_ticks+800,
            'forecast':actual['forecast'],'mock':mock}),flush=True)
    except BaseException as error:
        primary=error;raise
    finally:
        if not mock and 'models_before' in m:
            try:
                m['models_after']=p.capability.model_metadata();m['candidate_after']=profiles.metadata('qwen')
                original.identity_check(m);m['alias_after']=transport.api('show',{'model':alias})
            except Exception as error:m['identity_errors'].append(str(error))
            if m.get('alias_creation_attempted'):
                try:
                    transport.api('delete',{'model':alias},method='DELETE');m['cleanup_tags']=transport.api('tags')
                    if any(tag['name']==alias for tag in m['cleanup_tags']['models']):raise ValueError('Alias cleanup failed')
                    m['alias_removed']=True
                except Exception as error:m['identity_errors'].append('cleanup: '+str(error))
        try:
            if artifacts.ready:original.export_state(env,out,'final','final')
        except Exception as error:m['state_export_error']=str(error);primary=primary or error
        try:
            final=p.native.state(env,env.get_observation(),0,'final') if artifacts.ready else None
            summary={'ticks':ticks,'new_policy_ticks':max(0,ticks-source_ticks),'completed_decisions':completed,
                'api_calls':sum(c['api_calls'] or 0 for c in [r['call'] for r in m['cases'] if 'call' in r]),
                'api_responses':sum(c['api_responses'] or 0 for c in [r['call'] for r in m['cases'] if 'call' in r]),
                'population':int(env.get_observation()['population_total'].item()) if artifacts.ready else None,
                'won':env.get_victory_state()==1 if artifacts.ready else False,'mock':mock,'model_policy':not mock,
                'selection_stability':'not_established','whole_policy_improvement':'not_established'}
            m['summary']=summary;artifacts.finish(env,summary,primary or (RuntimeError('Identity failure') if m['identity_errors'] else None))
            p.protocol.write_json(out/'final-state.json',final)
        finally:env.close() if env is not None else None
    return out


def receipt_audit():
    return audit


if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='worker':transport.worker(Path(sys.argv[2]),sys.argv[3] if len(sys.argv)>3 else None)
    else:
        parser=argparse.ArgumentParser();parser.add_argument('--data-dir',type=Path,required=True);parser.add_argument('--lib-path',type=Path,required=True)
        parser.add_argument('--model-python',type=Path,required=True);parser.add_argument('--source-run',type=Path,default=SOURCE_RUN)
        parser.add_argument('--prepared-case',type=Path);parser.add_argument('--mock',action='store_true')
        parser.add_argument('--decision-id',type=int,default=DECISION_ID)
        parser.add_argument('--output-mode',choices=('candidate_id','index'),default='candidate_id')
        parser.add_argument('--presentation-order',choices=('native','rotate_half','rotate_one','rotate_decision'),default='native')
        parser.add_argument('--omit-recent-history',action='store_true',help='Ablate the last-root prompt hint while preserving all native facts')
        args=parser.parse_args()
        run(args.data_dir.resolve(),args.lib_path.resolve(),args.model_python.resolve(),args.source_run,args.prepared_case,
            args.mock,args.decision_id,args.output_mode,args.presentation_order,not args.omit_recent_history)
