"""Independent arm protocol, complete native input and exact delivery audit."""
import argparse
import copy
import hashlib
import json
from pathlib import Path
import shutil
import native_order_rollout as pilot
import native_pair_profiles as profiles
import audit_full_native as common
p=pilot.p

def read(path):return json.loads(path.read_bytes(),object_pairs_hook=p.protocol.adapter.unique_response_object)

def rows(path):return [json.loads(line,object_pairs_hook=p.protocol.adapter.unique_response_object) for line in path.read_text().splitlines()]

def native_values(point,fields):
    return {field:(point['observation']['ratings_peace'] if field=='peace' else point['forecast'][field] if field in point['forecast'] else point['observation'][field]) for field in fields}

def decode(case,data,body,ids,arm):
    fields=sorted(p.ALIASES.values());base=read(case/'base.json');context=read(case/'context.json');meta=read(case/'case.json')
    roots=read(case/'roots.json');canonical=list(roots);expected_ids=canonical if arm=='A' else canonical[::-1]
    assert ids==expected_ids and 1<=len(roots)<=64 and len(set(ids))==len(ids)
    assert [r['id'] for r in context['candidates']]==canonical==[r['candidate_id'] for r in meta['branches']]
    assert body['messages']==[{'role':'system','content':pilot.SYSTEM},{'role':'user','content':data['base_request']['prompt']}]
    assert data['base_request']['system']==pilot.SYSTEM
    table=json.loads(body['messages'][1]['content']);assert set(table)=={'decision_id','native_victory_goals','field_names','base','calendar','charged_horizon_ticks','native_ticks_per_month','wait_outcomes','legal_roots','unavailable','macro_fields','root_count','terminal_outcomes'}
    assert table['field_names']==dict(p.ALIASES) and table['root_count']==len(roots) and table['decision_id']==meta['decision_id']
    assert table['macro_fields']=={'t':'ticks','p':'planned_ticks','cash':'net_treasury_outlay','actions':'action_counts','target':'target','ok':'engine_preview_passed','outcome':'preview_outcome','benefit':'benefit','savings':'personal_savings_cost'}
    assert table['unavailable']==context['unavailable'] and [r['id'] for r in table['legal_roots']]==ids
    assert {table['field_names'][key]:value for key,value in table['base'].items()}==native_values(base,fields)
    obs=base['observation'];assert table['native_victory_goals']=={key:obs['victory_'+key+'_goal'] for key in ('population','culture','prosperity','peace','favor')}
    assert table['calendar']=={key:obs[key] for key in ('time_year','time_month','time_total_months')} and table['charged_horizon_ticks']==[800,1600,4800] and table['native_ticks_per_month']==800
    branches={b['candidate_id']:b['directory'] for b in meta['branches']};previews={r['id']:r for r in context['candidates']}
    def forecast_point(name,h):
        branch=next(row for row in meta['branches'] if row['candidate_id']==name);directory=case/branch['directory']
        checkpoints={tick:read(directory/f'checkpoint-{tick:05d}.json') for tick in p.terminal.checkpoint_ticks(branch['ticks'])}
        endpoint=read(directory/'terminal.json') if branch.get('status') in p.terminal.TERMINAL_STATUSES else None
        return p.terminal.resolve_horizon_point(checkpoints,endpoint,h)
    assert table['terminal_outcomes']==p.terminal.terminal_outcomes(meta['branches'])
    for wait,h in zip(table['wait_outcomes'],(800,1600,4800)):
        assert {table['field_names'][key]:value for key,value in wait.items()}==native_values(forecast_point('wait',h),fields)
    assert len(table['wait_outcomes'])==3
    for row in table['legal_roots']:
        name=row['id'];assert set(row)=={'id','macro','series'}
        assert {table['macro_fields'][key]:value for key,value in row['macro'].items()}=={key:value for key,value in previews[name].items() if key!='id'}
        assert set(row['series'])<=set(table['field_names'])
        for key,series in row['series'].items():
            assert type(series) is list and len(series)==3 and any(value is not None for value in series)
            assert all(value is None or (type(value) is int and value!=table['wait_outcomes'][i][key]) for i,value in enumerate(series))
        for i,h in enumerate((800,1600,4800)):
            values={table['field_names'][key]:value for key,value in table['wait_outcomes'][i].items()}
            for key,series in row['series'].items():
                if series[i] is not None:values[table['field_names'][key]]=series[i]
            assert values==native_values(forecast_point(name,h),fields)
    return len(roots)*23*3

def rejected(child,cfg):
    if (child/'deadline.json').exists():return 'inconclusive_deadline'
    if not (child/'http.json').exists():return 'inconclusive_transport'
    http=read(child/'http.json')
    if http!={'http_status':200,'body_complete':True} or not (child/'response.body').exists():return 'inconclusive_transport'
    try:
        raw=read(child/'response.body');choice=raw['choices'][0];message=choice['message'];usage=raw['usage']
        if raw.get('model')!=cfg['alias']:return 'inconclusive_wrong_model'
        if len(raw['choices'])!=1 or choice.get('finish_reason')!='stop':return 'incomplete_response'
        if type(usage.get('prompt_tokens')) is not int or not 0<usage['prompt_tokens']<=7808 or type(usage.get('completion_tokens')) is not int or not 0<usage['completion_tokens']<=256:return 'unsafe_usage'
        if message.get('tool_calls') or type(message.get('content')) is not str or not message['content'].strip():return 'invalid_native_content'
        answer=json.loads(message['content'],object_pairs_hook=p.protocol.adapter.unique_response_object)
        if type(answer) is not dict or set(answer)!={'candidate_id'} or type(answer['candidate_id']) is not str or answer['candidate_id'] not in cfg['order']:return 'invalid_choice'
    except (ValueError,KeyError,TypeError,IndexError):return 'malformed_response'
    return 'inconclusive_harness_failure'

def verify_pins(folder,pins,expected_names):
    assert type(pins) is dict and set(pins)==set(expected_names)
    for name,pin in pins.items():
        relative=Path(name)
        assert type(name) is str and not relative.is_absolute() and '..' not in relative.parts and relative.as_posix()==name
        assert type(pin) is str and len(pin)==64 and p.native.sha(folder/relative)==pin

def verify_maps(path,expected_hash):
    with pilot.np.load(path,allow_pickle=False) as saved:
        assert set(saved.files)=={'terrain','buildings','width','height'}
        width=int(saved['width']);height=int(saved['height']);assert width>0 and height>0
        assert saved['terrain'].shape==saved['buildings'].shape==(162,162)
        assert saved['terrain'].dtype==saved['buildings'].dtype==pilot.np.dtype('uint16')
        assert width<=162 and height<=162
        digest=hashlib.sha256(f'{width},{height}'.encode())
        digest.update(saved['terrain'].tobytes());digest.update(saved['buildings'].tobytes())
        assert digest.hexdigest()==expected_hash

def replay_evidence(receipt,mode,source):
    assert receipt['verified'] is True and receipt['errors']==[] and receipt['api_calls']==receipt['api_responses']==0
    assert receipt['admin_cap']==receipt['max_ticks']==200000
    replay=Path(receipt['replay_folder']).resolve();assert replay.is_relative_to(p.ROOT/'runs/tarraco')
    manifest=read(replay/'run.json');assert manifest['mode']==mode and manifest['status']=='finished' and manifest['artifact_errors']==[]
    assert manifest['configuration']['max_ticks']==200000 and manifest['library_sha256']==p.native.LIB_SHA
    key='case' if mode=='native-order-forecast-replay' else 'source_arm'
    assert Path(manifest['configuration'][key]).resolve()==source.resolve()
    assert manifest['summary']==receipt
    code=manifest['source_sha256']
    expected_code={path.relative_to(p.ROOT).as_posix() for path in (p.ROOT/'python/julius_gym').glob('*.py')}
    expected_code.update(path.relative_to(p.ROOT).as_posix() for path in (p.ROOT/'src').rglob('*') if path.suffix in ('.c','.h'))
    expected_code.update({'python/examples/compound_planner.py','python/examples/ollama_planner.py','python/examples/replay_run.py',
        'runs/check_order_replays.py','runs/probe_root_horizons.py','runs/replay_order_forecasts.py','runs/native_terminal_forecasts.py'})
    if mode=='native-order-replay':expected_code.add('runs/replay_native_order.py')
    assert set(code)==expected_code=={path.relative_to(replay/'source').as_posix() for path in (replay/'source').rglob('*') if path.is_file()}
    verify_pins(replay/'source',code,set(code));verify_pins(p.ROOT,code,set(code))
    dlls=list((replay/'native').iterdir());assert len(dlls)==1 and p.native.sha(dlls[0])==p.native.LIB_SHA
    return replay,manifest

def verify_forecast_receipt(case,receipt):
    replay,manifest=replay_evidence(receipt,'native-order-forecast-replay',case)
    meta=read(case/'case.json');names={'case.json','base.json','roots.json','context.json','prefix.actions.jsonl'}
    for branch in meta['branches']:
        names.add(branch['directory']+'/actions.jsonl')
        names.update(branch['directory']+f'/checkpoint-{tick:05d}.json' for tick in p.terminal.checkpoint_ticks(branch['ticks']))
        if branch.get('status') in p.terminal.TERMINAL_STATUSES:names.add(branch['directory']+'/terminal.json')
    pins=receipt['input_sha256'];assert pins==manifest['input_sha256'] and receipt['input_digest']==p.protocol.digest(pins)
    verify_pins(case,pins,names);verify_pins(replay/'reference',pins,names)
    assert receipt['source_sha256']==manifest['source_sha256'] and receipt['library_sha256']==p.native.LIB_SHA
    assert receipt['speculative_candidate_generation'] is False and len(receipt['branches'])==len(meta['branches'])
    prefix=rows(case/'prefix.actions.jsonl');base=read(case/'base.json')
    for index,(branch,record) in enumerate(zip(meta['branches'],receipt['branches'])):
        own=f'branch-{index:02d}'
        assert record['candidate_id']==branch['candidate_id'] and record['verified'] is True
        assert record['directory']==own and record['prefix_journal']==own+'/prefix.actual.jsonl' and record['forecast_journal']==own+'/forecast.actual.jsonl'
        assert record['prefix_ticks']==len(prefix) and record['ticks']==branch['ticks'] and record['checkpoints']==len(p.terminal.checkpoint_ticks(branch['ticks']))
        assert rows(replay/record['prefix_journal'])==prefix
        assert rows(replay/record['forecast_journal'])==rows(case/branch['directory']/'actions.jsonl')
        if branch.get('status')=='bankrupt':
            trace=rows(case/branch['directory']/'actions.jsonl');endpoint=read(case/branch['directory']/'terminal.json')
            assert trace[-1]['terminated'] is True and trace[-1]['truncated'] is False
            assert trace[-1]['message']==p.terminal.BANKRUPTCY_MESSAGE
            assert endpoint['ticks']==branch['ticks'] and endpoint['status']=='bankrupt'
            assert endpoint['forecast']['treasury'] < -5000
        assert read(replay/own/'base.json')==base
        verify_maps(replay/own/'base.maps.npz',base['map_sha256'])
        expected_files=[own+f'/checkpoint-{tick:05d}.json' for tick in p.terminal.checkpoint_ticks(branch['ticks'])]
        assert record['checkpoint_files']==expected_files
        for tick,name in zip(range(800,4801,800),expected_files):assert read(replay/name)==read(case/branch['directory']/f'checkpoint-{tick:05d}.json')
        endpoint=read(case/branch['directory']/'terminal.json') if branch.get('status') in p.terminal.TERMINAL_STATUSES else read(case/branch['directory']/'checkpoint-04800.json')
        normalized=copy.deepcopy(endpoint);normalized.update(ticks=0,status='final');normalized['forecast'].update(ticks=0,status='final')
        assert read(replay/own/'final-state.json')==normalized
        verify_maps(replay/own/'final.maps.npz',endpoint['map_sha256'])
    assert read(replay/'final-state.json')==normalized
    verify_maps(replay/'final.maps.npz',normalized['map_sha256'])
    for name,value in normalized['diagnostics'].items():assert read(replay/f'final.{name}.json')==value
    return replay

def verify_final_receipt(folder,receipt):
    replay,manifest=replay_evidence(receipt,'native-order-replay',folder)
    state=read(folder/'final-state.json')
    diagnostics={'buildings','food_supply','imperial','water_supply','housing','finance'}
    assert set(state['diagnostics'])==diagnostics
    names={'run.json','actions.jsonl','final-state.json','final.maps.npz'}|{'final.'+name+'.json' for name in diagnostics}
    completed=[]
    for case in sorted(folder.glob('case-*')):
        if not (case/'actual.json').exists():continue
        names.update({case.name+'/case.json',case.name+'/actual.json'})
        meta=read(case/'case.json');completed.append({'case':case.name,'global_tick':meta['base_total_ticks']+800,'verified':True})
        assert read(replay/(case.name+'.actual.json'))==read(case/'actual.json')
    pins=receipt['source_sha256'];assert pins==manifest['input_sha256']
    verify_pins(folder,pins,names);verify_pins(replay/'reference',pins,names)
    assert receipt['source_final_sha256']==pins['final-state.json'] and receipt['source_trace_sha256']==pins['actions.jsonl']
    assert receipt['delivered_checkpoints']==completed
    assert receipt['ticks']==len(rows(folder/'actions.jsonl')) and rows(replay/'actions.jsonl')==rows(folder/'actions.jsonl')
    assert receipt['replay_trace_sha256']==p.native.sha(replay/'actions.jsonl')
    assert read(replay/'final-state.json')==state
    for name in diagnostics:assert read(replay/f'final.{name}.json')==read(folder/f'final.{name}.json')==state['diagnostics'][name]
    verify_maps(folder/'final.maps.npz',state['map_sha256']);verify_maps(replay/'final.maps.npz',state['map_sha256'])
    with pilot.np.load(folder/'final.maps.npz',allow_pickle=False) as original,pilot.np.load(replay/'final.maps.npz',allow_pickle=False) as actual:
        for name in ('terrain','buildings','width','height'):assert original[name].dtype==actual[name].dtype and pilot.np.array_equal(original[name],actual[name])
    assert receipt['final_state_verified'] is receipt['six_diagnostics_verified'] is receipt['saved_maps_verified'] is True
    assert receipt['population']==state['observation']['population_total']
    assert receipt['victory_state']==read(folder/'run.json')['victory_state']
    return replay



def inspect(folder):
    m=read(folder/'run.json');config=m['configuration'];arm=m['arm'];assert arm in ('A','B') and config['arm']==arm
    mock=m['mock'];assert type(mock) is bool and m['model_policy'] is (not mock) and config['model_policy'] is (not mock)
    maximum=1 if mock else 3
    assert config['max_ticks']==200000 and config['source_ticks']==16800 and config['max_new_decisions']==config['max_model_calls']==maximum
    assert config['decision_interval']==800 and config['forecast_horizon']==4800 and config['stability_required'] is False and config['numerical_assertions'] is False
    assert m['status'] in ('finished','error') and m['identity_errors']==[] and m['artifact_errors']==[] and 'state_export_error' not in m
    assert m['library_sha256']==p.native.LIB_SHA
    paths=pilot.sources();assert set(m['source_sha256'])=={path.relative_to(p.ROOT).as_posix() for path in paths}
    for path in paths:
        relative=path.relative_to(p.ROOT).as_posix();assert p.native.sha(path)==p.native.sha(folder/'source'/relative)==m['source_sha256'][relative]
    assert m['source_pins']==pilot.reference.PINS
    for name,pin in pilot.reference.PINS.items():assert p.native.sha(pilot.SOURCE/name)==p.native.sha(folder/'reference'/name)==pin
    assert m['initial_forecast_inventory']==p.forecast_inventory(pilot.CASE) and p.protocol.digest(m['initial_forecast_inventory'])==p.PREPARED_INVENTORY_SHA
    prefix=rows(folder/'reference/prefix.actions.jsonl');actual=rows(folder/'actions.jsonl');assert len(prefix)==16800 and actual[:16800]==prefix
    assert p.native.sha(folder/'reference/prefix.actions.jsonl')==p.native.sha(pilot.CASE/'prefix.actions.jsonl')
    assert read(folder/'base-state.json')==read(folder/'reference/base.json')==read(pilot.CASE/'base.json')
    assert m['mission']==read(folder/'reference/run.json')['mission']
    if not mock:
        assert m['packages']=={'pydantic-ai-slim':'2.71.0','pydantic':'2.14.4','openai':'3.57.0','httpx2':'2.16.2'}
        for key in ('models_before','models_after'):p.capability.validate_metadata(m[key])
        assert p.capability.metadata_signature(m['models_before'])==p.capability.metadata_signature(m['models_after'])==p.capability.metadata_signature(read(folder/'reference/run.json')['models_before'])
        assert profiles.signature('qwen',m['candidate_before'])==profiles.signature('qwen',m['candidate_after'])
        for key in ('alias_before','alias_after'):profiles.alias_matches('qwen',m['candidate_before']['show'],m[key])
        assert [t['digest'] for t in m['models_after']['tags'] if t['name']==m['alias']]==[m['runtime_alias_digest']]
        assert m['alias_removed'] and not any(t['name']==m['alias'] for t in m['cleanup_tags']['models'])
    cases=m['cases'];assert 1<=len(cases)<=maximum;calls=responses=delivered=completed=0;dispatches=[];outcomes=[];failures=[];usage=[];decoded_values=0
    previous=read(folder/'base-state.json')
    for index,record in enumerate(cases):
        case=folder/f'case-{index:02d}';assert record['directory']==case.name and record['decision_id']==6+index and record['base_total_ticks']==16800+delivered
        meta=read(case/'case.json');base=read(case/'base.json');assert meta['complete'] and meta['all_rollbacks_verified'] and meta['base_total_ticks']==record['base_total_ticks']
        normalized=copy.deepcopy(previous);normalized.update(ticks=0,status='base');normalized['forecast'].update(ticks=0,status='base');assert base==normalized
        assert rows(case/'prefix.actions.jsonl')==actual[:record['base_total_ticks']]
        receipt=read(case/'forecast-replay.json');assert receipt['verified'] is True and receipt['api_calls']==0
        proof_case=Path(record.get('prepared_source_case',str(case))).resolve()
        verify_forecast_receipt(proof_case,receipt)
        if proof_case!=case.resolve():
            assert index==0 and record['prepared_forecast_inventory']==p.forecast_inventory(proof_case)==p.forecast_inventory(case)
            verify_pins(case,receipt['input_sha256'],set(receipt['input_sha256']))
        assert record['forecast_inventory']==p.forecast_inventory(case)
        child=case/'call';state=read(child/'worker.json');call=record['call'];cfg=read(child/'config.json');data=read(child/'frozen.json')
        roots=read(case/'roots.json');ids=list(roots);ids=ids if arm=='A' else ids[::-1]
        assert cfg=={'profile':'qwen','alias':m['alias'],'tokens':256,'effort':'none','decision_id':6+index,'order':ids,'temperature':.7,'schema_mode':'native_json_choice'}
        wire=(child/'request.body').read_bytes();body=read(child/'request.json');assert json.loads(wire)==body
        settings={'model':m['alias'],'max_tokens':256,'reasoning_effort':'none','seed':20261122,'temperature':.7,'top_p':.8}
        assert all(body[key]==value for key,value in settings.items()) and type(body['temperature']) is float
        assert set(body) in (set(settings)|{'messages','response_format'},set(settings)|{'messages','response_format','stream'}) and body.get('stream',False) is False
        expected_format={'type':'json_schema','json_schema':{'name':'select_root','schema':{'additionalProperties':False,'type':'object','title':'Selection','required':['candidate_id'],'properties':{'candidate_id':{'enum':ids,'type':'string'}}}}}
        assert body['response_format']==expected_format or body['response_format']=={**expected_format,'json_schema':{**expected_format['json_schema'],'strict':True}}
        decoded_values+=decode(case,data,body,ids,arm)
        host=record['host_context'];assert host==read(case/'host-context.json')==read(child/'host-context.json')==call['host_context']
        assert set(host)=={'decision_id','arm','native_fingerprint','base_sha256','prefix_sha256','forecast_inventory_sha256','dispatch_id'} and host['decision_id']==6+index and host['arm']==arm
        assert host['base_sha256']==p.protocol.digest(base) and host['prefix_sha256']==p.native.sha(case/'prefix.actions.jsonl') and host['forecast_inventory_sha256']==p.protocol.digest(record['forecast_inventory'])
        dispatches.append(host['dispatch_id']);sha=hashlib.sha256(wire).hexdigest();assert sha==state['request_sha256']
        assert read(child/'request-binding.json')=={'host_context':host,'request_sha256':sha,'prompt_sha256':hashlib.sha256(data['base_request']['prompt'].encode()).hexdigest(),'domain_sha256':p.protocol.digest(ids)}
        assert state['api_calls']==call['api_calls']==1;calls+=1
        if (child/'http.json').exists():assert state['api_responses']==call['api_responses']==1;responses+=1
        else:assert state['api_responses']==call['api_responses']==0
        if not mock:
            for key in ('identity_before','identity_after'):
                snapshot=record[key];assert profiles.signature('qwen',snapshot['candidate'])==profiles.signature('qwen',m['candidate_before'])
                profiles.alias_matches('qwen',m['candidate_before']['show'],snapshot['alias'])
                assert p.capability.metadata_signature(snapshot['protected'])==p.capability.metadata_signature(m['models_before'])
        accepted=state['accepted'] and not (child/'deadline.json').exists();assert accepted==call['accepted']
        if not accepted:
            assert index==len(cases)-1 and record['delivered_ticks']==0 and not record['forecast_delivery_verified'] and 'selected_candidate' not in record
            failures.append({'directory':case.name,'classification':rejected(child,cfg)});continue
        assert call['wall_seconds']<170 and read(child/'http.json')=={'http_status':200,'body_complete':True}
        raw=read(child/'response.body');assert raw['model']==m['alias'] and len(raw['choices'])==1 and raw['choices'][0]['finish_reason']=='stop'
        u=raw['usage'];assert type(u['prompt_tokens']) is int and 0<u['prompt_tokens']<=7808 and type(u['completion_tokens']) is int and 0<u['completion_tokens']<=256;usage.append(u)
        message=raw['choices'][0]['message'];assert not message.get('tool_calls') and type(message.get('content')) is str
        answer=json.loads(message['content'],object_pairs_hook=p.protocol.adapter.unique_response_object)
        assert type(answer) is dict and set(answer)=={'candidate_id'} and type(answer['candidate_id']) is str and answer['candidate_id'] in ids
        assert answer==state['answer']==call['answer']==read(child/'pydantic-output.json')
        chosen=answer['candidate_id'];assert record['selected_candidate']==chosen and record['execution_fingerprint']==host['native_fingerprint']
        count=record['delivered_ticks'];assert type(count) is int and 0<=count<=800
        branch=case/next(row['directory'] for row in meta['branches'] if row['candidate_id']==chosen)
        expected=rows(branch/'actions.jsonl')[:count];start=record['base_total_ticks']
        assert [{**row,'tick':i+1} for i,row in enumerate(actual[start:start+count])]==expected
        delivered+=count
        if record['forecast_delivery_verified']:
            assert count==800;point=read(case/'actual.json');assert point==read(branch/'checkpoint-00800.json');previous=point;completed+=1
            outcomes.append({'decision_id':6+index,'selected_candidate':chosen,'total_ticks':start+800,'forecast':point['forecast']})
        else:assert index==len(cases)-1 and m['status']=='error'
    assert len(set(dispatches))==len(dispatches) and calls==m['summary']['api_calls'] and responses==m['summary']['api_responses']
    assert len(actual)==m['summary']['ticks']==16800+delivered and delivered==m['summary']['new_policy_ticks'] and completed==m['summary']['completed_decisions']
    if m['status']=='finished':assert completed==maximum and calls==maximum and not failures
    native_receipt=read(folder/'native-replay.json');verify_final_receipt(folder,native_receipt)
    final=read(folder/'final-state.json');assert final['observation']['population_total']==m['summary']['population']
    view={**m,'observations':[record['call'] for record in cases]};resources=common.resource_status(view)
    conclusive=not any(row['classification'].startswith('inconclusive') for row in failures)
    verified=conclusive and resources['verified'] is not False
    return {'evidence_independently_verified':verified,'model_evidence_verified':conclusive,'native_replay_verified':True,
        'resource_status':resources,'arm':arm,'mock':mock,'model_policy':not mock,'experiment_status':m['status'],
        'pilot_completed':m['status']=='finished' and completed==maximum,'api_calls':calls,'api_responses':responses,
        'delivered_ticks':delivered,'completed_decisions':completed,'decoded_native_values':decoded_values,'outcomes':outcomes,
        'failed_calls':failures,'usage':usage,'final_native_forecast':final['forecast'],'won':m['summary']['won'],
        'selection_stability':'not_established','numerical_understanding':'not_established','whole_policy_improvement':'not_established'}

def run(folder):
    try:report=inspect(folder)
    except Exception as error:
        try:m=read(folder/'run.json')
        except Exception:m={}
        report={'evidence_independently_verified':False,'error':type(error).__name__+': '+str(error),'probe_error':m.get('error'),'identity_errors':m.get('identity_errors'),'summary':m.get('summary')}
    p.protocol.write_json(folder/'independent-order-audit.json',report);shutil.copyfile(__file__,folder/'independent-order-audit-code.py');print(json.dumps(report,indent=2));return report

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('folder',type=Path);report=run(parser.parse_args().folder.resolve());raise SystemExit(0 if report['evidence_independently_verified'] else 1)
