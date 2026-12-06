"""Candidate-only host-bound receding pilot; a separate empirical protocol."""
import argparse
from collections import OrderedDict
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import time
from uuid import uuid4
import compact_menu_codec as codec
import native_terminal_forecasts as terminal
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"python")); sys.path.insert(0,str(ROOT/"python/examples"))
from julius_gym import JuliusEnv
from julius_gym.planner import Candidate,decision_context,execute,fingerprint
from julius_gym.env import ActionType as A
from julius_gym.run_artifacts import RunArtifacts
import compound_planner as protocol
import probe_compound_capability as capability
import probe_root_horizons as native
import candidate_only_transport as transport
from replay_run import assert_step_matches

SOURCE=ROOT/"runs/tarraco/2026-11-27/20261127T095922.321453Z_candidate-only-pilot_74f24163"
PINS={"run.json":"b1017ec99ea8e9c2f2320164cf5182e4374a6ee812a98e8f8aa9defb8c9dd977",
      "actions.jsonl":"34f5b8ea1dc115ff11cf8bdaa3c687fb1b7c2f27a718b2f6c59b474195d44ff4",
      "case-00/actual.json":"09fd7564f47637d72ac5dcd17dda097929ecfcc909f62d3c93481c9821715b3c",
      "independent-pilot-audit.json":"5fc0f17823f13a1c2a50e4bf94deebe4e60505ea5f15a40482a03aa83e3a26df",
      "final.buildings.json":"d871a45c22b8cfe73889a8c719af6f0f08ee8f9a796f47664b55d81915e0ee02",
      "final.food_supply.json":"af7742287744bbc9dc2dc403682d6b5a1d6be02618a8f6ab1d912419f50b7b13",
      "final.imperial.json":"0e6eb545956eada40abc2e0dc86ed1b89eb94e1a8524bba545575779c91d5c2c",
      "final.water_supply.json":"42c34b63e49dbff48def1c68f5cda3354b400311b46bb1af74edcf3d687d2db2",
      "final.housing.json":"81fef44e71b5d8c1ac978cf8671317da025c1dd7d94a319aaf449ae6f6443573",
      "final.finance.json":"78869c82774ea9aa0904deed6cae0dbf6427451445402182c70323303654c282"}
PREPARED_INVENTORY_SHA="d6f738703dce5e43fc1f72ff130645db7d8d3ccde407fb574a6d4df40fd44f06"
ALIASES=OrderedDict((
    ("pop","population"),("cul","culture"),("pro","prosperity"),("fav","favor"),("sav","personal_savings"),
    ("cash","treasury"),("food","food_stocks"),("gran","granary_food_units"),("mkt","market_food_units"),
    ("fed","residents_with_food"),("fount","residents_with_fountain"),("blocked","desirability_blocked_houses"),
    ("cap","native_cached_prosperity_cap"),("level","max_house_level"),("taxcov","covered_population"),
    ("tax","yearly_collected_denarii"),("health","health"),("farmjob","farm_workers"),("peace","peace"),
    ("freejob","labor_workers_available"),("needjob","labor_workers_needed"),("filled","labor_workers_employed"),
    ("room","buildings_housing_capacity")))
SYSTEM=("Choose one listed legal root to pursue native Tarraco victory in minimum total simulation ticks. "
        "Use select_candidate only. All native victory targets and service/finance tradeoffs matter. "
        "Forecasts execute one root then only idle; the controller will execute just 800 ticks before replanning. "
        "field_names maps forecast keys to full native metric names; macro_fields maps macro keys to their full names. "
        "Each root series maps a field to three absolute values aligned with charged_horizon_ticks. "
        "Start from wait_outcomes at each horizon and overwrite only non-null series entries. "
        "Null entries and omitted fields inherit that horizon's wait value, not zero. Never add an override. "
        "terminal_outcomes lists roots that reached native victory, native defeat, or the Gym bankruptcy stop before 4800 ticks; each outcome is labeled distinctly and its observed state is held at later horizons. "
        "Every legal root and original macro attribute is retained; this is lossless encoding, not a score. "
        "Net treasury outlay includes simulation changes and is not a pure construction-price quote.")


def values(point):
    fields={**point["forecast"],**{key:point["observation"][key] for key in ("labor_workers_available","labor_workers_needed","labor_workers_employed","buildings_housing_capacity")},
            "peace":point["observation"]["ratings_peace"]}
    return {alias:fields[name] for alias,name in ALIASES.items()}


def legacy_payload(case,order):
    meta=native.read(case/"case.json"); base=native.read(case/"base.json"); context=native.read(case/"context.json")
    ids=list(native.read(case/"roots.json")); ids=ids if order=="A" else ids[::-1]
    branches={b["candidate_id"]:b for b in meta["branches"]}; previews={r["id"]:r for r in context["candidates"]}
    horizons=[800,1600,4800]
    def point(branch,horizon):
        directory=case/branch["directory"]
        checkpoints={tick:native.read(directory/f"checkpoint-{tick:05d}.json")
                     for tick in terminal.checkpoint_ticks(branch["ticks"])}
        endpoint=(native.read(directory/"terminal.json") if branch.get("status") in terminal.TERMINAL_STATUSES else None)
        return values(terminal.resolve_horizon_point(checkpoints,endpoint,horizon))
    waits=[point(branches["wait"],h) for h in horizons]
    rows=[]
    for name in ids:
        overrides=[]
        for h,wait in zip(horizons,waits):
            forecast_point=point(branches[name],h)
            diff={k:v for k,v in forecast_point.items() if v!=wait[k]}
            assert {**wait,**diff}==forecast_point
            overrides.append(diff)
        rows.append({"id":name,"macro":{k:v for k,v in previews[name].items() if k!="id"},"overrides":overrides})
    obs=base["observation"]
    table={"decision_id":meta["decision_id"],"native_victory_goals":{k:obs["victory_"+k+"_goal"] for k in ("population","culture","prosperity","peace","favor")},
           "field_names":dict(ALIASES),"base":values(base),"calendar":{k:obs[k] for k in ("time_year","time_month","time_total_months")},
           "charged_horizon_ticks":horizons,"native_ticks_per_month":800,"wait_outcomes":waits,"legal_roots":rows,"unavailable":context["unavailable"],
           "terminal_outcomes":terminal.terminal_outcomes(meta["branches"])}
    return {"base_request":{"system":SYSTEM,"prompt":json.dumps(table,separators=(",",":"),allow_nan=False)}},ids


def payload(case,order):
    original,ids=legacy_payload(case,order)
    table=json.loads(original['base_request']['prompt'])
    compact=codec.encode(table)
    if codec.decode(compact)!=table: raise ValueError('Lossless menu roundtrip failed')
    prompt=json.dumps(compact,separators=(',',':'),allow_nan=False)
    return {'base_request':{'system':SYSTEM,'prompt':prompt}},ids


def forecast_inventory(case):
    names=["base.json","context.json","roots.json","case.json","prefix.actions.jsonl","forecast-replay.json"]
    for branch in native.read(case/"case.json")["branches"]:
        names.append(branch["directory"]+"/actions.jsonl")
        names.extend(branch["directory"]+f"/checkpoint-{tick:05d}.json" for tick in terminal.checkpoint_ticks(branch["ticks"]))
        if branch.get("status") in terminal.TERMINAL_STATUSES:names.append(branch["directory"]+"/terminal.json")
    return {name:native.sha(case/name) for name in names}


def strict_raw(raw,config,data):
    choice=raw["choices"]
    if raw.get("model")!=config["alias"] or len(choice)!=1 or choice[0]["finish_reason"]!="tool_calls": raise ValueError("Incomplete/wrong model tool response")
    usage=raw["usage"]
    if type(usage["prompt_tokens"]) is not int or not 0<usage["prompt_tokens"]<=8192-256-128 or type(usage["completion_tokens"]) is not int or not 1<=usage["completion_tokens"]<=256:
        raise ValueError("Unsafe/incomplete usage telemetry")
    calls=choice[0]["message"].get("tool_calls",[])
    if len(calls)!=1 or calls[0]["type"]!="function" or calls[0]["function"]["name"]!="select_candidate": raise ValueError("Need one named output tool")
    answer=json.loads(calls[0]["function"]["arguments"],object_pairs_hook=protocol.adapter.unique_response_object)
    if (type(answer) is not dict or set(answer)!={"candidate_id"}
        or type(answer["candidate_id"]) is not str or answer["candidate_id"] not in config["order"]):
        raise ValueError("Invalid exact root selection")
    return answer


def replay_source(env,ref):
    obs,info=env.reset(); rows=[json.loads(line) for line in (ref/"actions.jsonl").read_text().splitlines()]
    assert len(rows)==16800
    for tick,row in enumerate(rows,1):
        obs,reward,term,trunc,result=env.step_at(*row["action"])
        assert_step_matches(row,{"reward":reward,**result},tick)
        assert bool(term)==row["terminated"] and bool(trunc)==row["truncated"]
    expected=native.read(ref/"case-00/actual.json")
    expected.update(ticks=0,status="base"); expected["forecast"].update(ticks=0,status="base")
    assert native.state(env,obs,0,"base")==expected
    return obs,info


def prepare_case(env,obs,mission,case,decision_id,total_ticks,log):
    case.mkdir()
    shutil.copyfile(log,case/"prefix.actions.jsonl")
    base=native.state(env,obs,0,"base"); before=fingerprint(env,obs)
    protocol.write_json(case/"base.json",base)
    context,candidates=decision_context(env,obs,mission,decision_id,4800,forecast_ticks=0)
    if not 1<=len(candidates)<=64 or "wait" not in candidates: raise ValueError("Root-domain bound failed")
    assert native.state(env,env.get_observation(),0,"base")==base and fingerprint(env,env.get_observation())==before
    protocol.write_json(case/"context.json",context); protocol.write_json(case/"roots.json",{k:v.actions for k,v in candidates.items()})
    meta={"decision_id":decision_id,"base_total_ticks":total_ticks,"complete":False,"all_rollbacks_verified":False,"branches":[]}
    protocol.write_json(case/"case.json",meta)
    for index,(name,candidate) in enumerate(candidates.items()):
        folder=case/f"branch-{index:02d}-{name}"; folder.mkdir()
        record={"candidate_id":name,"directory":folder.name,"ticks":0,"status":None,"rollback_verified":False}
        meta["branches"].append(record)
        with env.snapshot() as snapshot:
            try:
                after=obs
                with (folder/"actions.jsonl").open("w",encoding="utf-8") as out:
                    def on_step(step):
                        record["ticks"]+=1; out.write(json.dumps({"tick":record["ticks"],**step})+"\n"); out.flush()
                    after,result,term,trunc=execute(env,candidate,after,4800,on_step=on_step)
                    record["status"]=result["status"]
                    if term or trunc or result["status"]!="completed":
                        message=result["steps"][-1]["message"] if result["steps"] else None
                        terminal.classify_forecast_end(record["ticks"],4800,result["status"],bool(term),bool(trunc),message)
                    if not term and not trunc and result["status"]=="completed":
                        if record["ticks"]>800: raise ValueError("Root exceeds first checkpoint")
                        for target in range(800,4801,800):
                            remaining=target-record["ticks"]
                            if remaining<0: raise ValueError("Root exceeds next checkpoint")
                            if remaining:
                                wait=Candidate("preview_idle",[(A.NONE,0,0)]*remaining,fingerprint(env,after),{})
                                after,result,term,trunc=execute(env,wait,after,remaining,on_step=on_step)
                                record["status"]=result["status"]
                            message=result["steps"][-1]["message"] if result["steps"] else None
                            terminal.classify_forecast_end(record["ticks"],target,result["status"],bool(term),bool(trunc),message)
                            if term:
                                endpoint=native.state(env,after,record["ticks"],result["status"])
                                if result["status"]=="bankrupt" and endpoint["forecast"]["treasury"]>=-5000:
                                    raise ValueError("Bankruptcy endpoint did not cross the Gym treasury threshold")
                                if record["ticks"]%800==0:protocol.write_json(folder/f"checkpoint-{record['ticks']:05d}.json",endpoint)
                                protocol.write_json(folder/"terminal.json",endpoint)
                                break
                            protocol.write_json(folder/f"checkpoint-{target:05d}.json",native.state(env,after,target,"completed"))
                    else:
                        endpoint=native.state(env,after,record["ticks"],result["status"])
                        if record["ticks"]%800==0:protocol.write_json(folder/f"checkpoint-{record['ticks']:05d}.json",endpoint)
                        protocol.write_json(folder/"terminal.json",endpoint)
            finally: snapshot.restore()
        assert native.state(env,env.get_observation(),0,"base")==base and fingerprint(env,env.get_observation())==before
        record["rollback_verified"]=True; protocol.write_json(case/"case.json",meta)
    meta.update(complete=True,all_rollbacks_verified=True); protocol.write_json(case/"case.json",meta)
    print(json.dumps({"case":str(case),"legal_roots":len(candidates),"forecast_ticks":4800,"all_rollbacks":True}),flush=True)
    return candidates


def verify_host_binding(child,expected_host,config,data,current_fingerprint):
    if current_fingerprint!=expected_host["native_fingerprint"]:
        raise ValueError("Native state fingerprint changed")
    if native.read(child/"host-context.json")!=expected_host:
        raise ValueError("Worker host context differs from expected decision")
    binding=native.read(child/"request-binding.json")
    wire=(child/"request.body").read_bytes(); body=native.read(child/"request.json")
    expected={"host_context":expected_host,"request_sha256":hashlib.sha256(wire).hexdigest(),
              "prompt_sha256":hashlib.sha256(data["base_request"]["prompt"].encode()).hexdigest(),
              "enum_sha256":protocol.digest(config["order"])}
    if binding!=expected or json.loads(wire)!=body:
        raise ValueError("Request binding is missing or contradictory")
    transport.verify_wire(body,config,data)
    state=native.read(child/"worker.json")
    if state["request_sha256"]!=binding["request_sha256"]:
        raise ValueError("Response audit belongs to another request")
    return binding


def call_model(case,index,order,alias,python,host_context):
    data,ids=payload(case,order); child=case/f"call-{index:02d}-{order}"; child.mkdir()
    config={"profile":"instruct","alias":alias,"tokens":256,"effort":"none","decision_id":native.read(case/"case.json")["decision_id"],"order":ids}
    protocol.write_json(child/"config.json",config); protocol.write_json(child/"frozen.json",data)
    protocol.write_json(child/"host-context.json",host_context)
    started=time.monotonic()
    try:
        result=subprocess.run([str(python),str(Path(__file__).resolve()),"worker",str(child)],capture_output=True,timeout=170)
        (child/"stdout.log").write_bytes(result.stdout); (child/"stderr.log").write_bytes(result.stderr)
    except subprocess.TimeoutExpired as error:
        (child/"stdout.log").write_bytes(error.stdout or b""); (child/"stderr.log").write_bytes(error.stderr or b"")
        protocol.write_json(child/"deadline.json",{"timeout":True,"seconds":time.monotonic()-started})
    state=native.read(child/"worker.json"); state["wall_seconds"]=time.monotonic()-started
    if (child/"deadline.json").exists(): state.update(status="timeout",accepted=False)
    protocol.write_json(child/"result.json",state)
    if state["accepted"]:
        assert state["wall_seconds"]<170 and native.read(child/"http.json")=={"http_status":200,"body_complete":True}
        transport.verify_wire(native.read(child/"request.json"),config,data)
        verify_host_binding(child,host_context,config,data,host_context["native_fingerprint"])
        assert strict_raw(native.read(child/"response.body"),config,data)==state["answer"]==native.read(child/"pydantic-output.json")
    print(json.dumps({"decision_id":config["decision_id"],"order":order,**{k:state.get(k) for k in ("status","answer","error","wall_seconds")}}),flush=True)
    return state


def run(data,library,model_python,prepare_only=False,prepared_case=None):
    if native.sha(library)!=native.LIB_SHA: raise ValueError("Native DLL changed")
    for name,expected in PINS.items():
        if native.sha(SOURCE/name)!=expected: raise ValueError("Pinned source changed: "+name)
    artifacts=RunArtifacts("compact-menu-prepare" if prepare_only else "compact-menu-pilot",configuration={"protocol":"complete-menu-alias-series-v1","max_ticks":40000,"source_ticks":16800,
        "max_new_decisions":3,"decision_interval":800,"forecast_horizon":4800,"max_model_calls":9,"separate_experiment":True,"orders":["A","B","A"],"source_run":str(SOURCE)})
    folder=artifacts.directory; ref=folder/"reference"; ref.mkdir()
    for name in PINS:
        (ref/name).parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(SOURCE/name,ref/name)
    shutil.copyfile(ref/"actions.jsonl",artifacts.log)
    sources=folder/"source"; sources.mkdir(); artifacts.metadata["source_sha256"]={}
    for path in (Path(__file__),ROOT/"runs/replay_receding_case.py",Path(native.__file__),Path(transport.__file__),Path(capability.__file__),Path(codec.__file__),ROOT/"runs/candidate_only_continuation.py"):
        shutil.copyfile(path,sources/path.name); artifacts.metadata["source_sha256"][path.name]=native.sha(path)
    artifacts.metadata.update(library_sha256=native.LIB_SHA,source_pins=PINS,cases=[],model_errors=[],alias_removed=False)
    env=None; primary=None; alias=None; ticks=0; completed=0; stop="decision_budget"
    try:
        env=JuliusEnv(data_directory=str(data),lib_path=str(library),campaign_rank=3,max_ticks=40000)
        source_audit=native.read(ref/"independent-pilot-audit.json")
        assert source_audit["record_independently_verified"] and source_audit["new_policy_ticks"]==800 and source_audit["cases"][0]["all_three_agree"]
        obs,info=replay_source(env,ref); ticks=16800; artifacts.ready=True; artifacts.metadata["mission"]=info["mission"]
        if not prepare_only:
            version_probe=subprocess.run([str(model_python),"-c","import json,importlib.metadata as m; print(json.dumps({n:m.version(n) for n in ('pydantic-ai-slim','pydantic','openai','httpx2')}))"],capture_output=True,text=True,check=True)
            artifacts.metadata["packages"]=json.loads(version_probe.stdout)
            if artifacts.metadata["packages"]!={"pydantic-ai-slim":"2.71.0","pydantic":"2.14.4","openai":"3.57.0","httpx2":"2.16.2"}: raise ValueError("Dependency profile changed")
            artifacts.metadata["models_before"]=capability.model_metadata(); capability.validate_metadata(artifacts.metadata["models_before"])
            alias="qwen3-brutus-compact-menu:"+folder.name.split("_")[-1]
            if any(row["name"]==alias for row in transport.api("tags")["models"]): alias=None; raise ValueError("Alias collision")
            artifacts.metadata["alias"]=alias
            artifacts.metadata["alias_before"]=transport.prepare_alias("instruct",alias,folder)
            transport.alias_matches(artifacts.metadata["models_before"]["instruct"]["show"],artifacts.metadata["alias_before"],capability.INSTRUCT_MODEL)
        for index in range(1 if prepare_only else 3):
            case=folder/f"case-{index:02d}"; decision_id=6+index
            if index==0 and prepared_case:
                if protocol.digest(forecast_inventory(prepared_case))!=PREPARED_INVENTORY_SHA:
                    raise ValueError("Prepared forecast inventory changed")
                shutil.copytree(prepared_case,case)
                assert native.read(case/"base.json")==native.state(env,obs,0,"base")
                assert (case/"prefix.actions.jsonl").read_bytes()==artifacts.log.read_bytes()
                _,candidates=decision_context(env,obs,info["mission"],decision_id,4800,forecast_ticks=0)
                assert protocol.canonical({k:v.actions for k,v in candidates.items()})==protocol.canonical(native.read(case/"roots.json"))
                assert native.read(case/"forecast-replay.json")["verified"]
            else:
                candidates=prepare_case(env,obs,info["mission"],case,decision_id,ticks,artifacts.log)
                replay=subprocess.run([sys.executable,str(ROOT/"runs/replay_receding_case.py"),str(case),"--data-dir",str(data),"--lib-path",str(library)],capture_output=True)
                (case/"forecast-replay.log").write_bytes(replay.stdout+replay.stderr)
                if replay.returncode or not native.read(case/"forecast-replay.json")["verified"]: raise ValueError("Independent forecast replay failed")
            for order in ("A","B"): payload(case,order)
            case_record={"directory":case.name,"decision_id":decision_id,"root_count":len(candidates),"forecast_replay_verified":True,"forecast_inventory":forecast_inventory(case),"calls":[],"delivered_ticks":0}
            artifacts.metadata["cases"].append(case_record); artifacts._write()
            if prepare_only: stop="prepare_only"; break
            host_context={"decision_id":decision_id,"native_fingerprint":fingerprint(env,env.get_observation()),
                          "base_sha256":protocol.digest(native.read(case/"base.json")),
                          "prefix_sha256":native.sha(case/"prefix.actions.jsonl"),
                          "forecast_inventory_sha256":protocol.digest(case_record["forecast_inventory"])}
            protocol.write_json(case/"host-context.json",host_context)
            case_record["host_context"]=host_context; artifacts._write()
            answers=[]
            for call_index,order in enumerate(("A","B","A")):
                call_host={**host_context,"dispatch_id":uuid4().hex}
                case_record["calls"].append({"directory":f"call-{call_index:02d}-{order}","order":order,"host_context":call_host,"status":"started","api_calls":None,"api_responses":None,"accepted":False})
                artifacts._write()
                state=call_model(case,call_index,order,alias,model_python,call_host)
                case_record["calls"][-1].update(state); artifacts._write()
                if not state["accepted"]: raise ValueError("Model output/deadline gate failed")
                answers.append(state["answer"]["candidate_id"])
            assert (case/"call-00-A/request.body").read_bytes()==(case/"call-02-A/request.body").read_bytes()
            assert forecast_inventory(case)==case_record["forecast_inventory"]
            if len(set(answers))!=1: stop="selection_disagreement"; case_record["selection_agreement"]=False; break
            if native.state(env,env.get_observation(),0,"base")!=native.read(case/"base.json"):
                raise ValueError("Native base changed during model selection")
            for call_index,order in enumerate(("A","B","A")):
                child=case/f"call-{call_index:02d}-{order}"; config=native.read(child/"config.json"); request_data=native.read(child/"frozen.json")
                call_host=case_record["calls"][call_index]["host_context"]
                if {k:v for k,v in call_host.items() if k!="dispatch_id"}!=host_context:
                    raise ValueError("Call belongs to another host decision context")
                verify_host_binding(child,call_host,config,request_data,fingerprint(env,env.get_observation()))
            if len({call["host_context"]["dispatch_id"] for call in case_record["calls"]})!=3:
                raise ValueError("Dispatch identity reused")
            case_record["execution_fingerprint"]=fingerprint(env,env.get_observation())
            chosen=answers[0]; case_record.update(selection_agreement=True,selected=chosen)
            expected_folder=case/next(b["directory"] for b in native.read(case/"case.json")["branches"] if b["candidate_id"]==chosen)
            expected_steps=[json.loads(line) for line in (expected_folder/"actions.jsonl").read_text().splitlines()][:800]
            local=0
            with artifacts.log.open("a",encoding="utf-8") as log:
                def on_step(row):
                    nonlocal ticks,local
                    ticks+=1; local+=1; case_record["delivered_ticks"]=local
                    log.write(json.dumps({"tick":ticks,**row})+"\n"); log.flush()
                    expected=expected_steps[local-1]
                    assert list(row["action"])==expected["action"]
                    assert_step_matches(expected,row,ticks)
                    assert row["terminated"]==expected["terminated"] and row["truncated"]==expected["truncated"]
                obs,result,term,trunc=execute(env,candidates[chosen],obs,800,on_step=on_step)
                if result["status"]!="completed" or term or trunc: raise ValueError("Selected root failed")
                if local<800:
                    wait=Candidate("replan_interval_idle",[(A.NONE,0,0)]*(800-local),fingerprint(env,obs),{})
                    obs,result,term,trunc=execute(env,wait,obs,800-local,on_step=on_step)
                if local!=800 or result["status"]!="completed" or term or trunc: raise ValueError("Interval did not complete")
            actual=native.state(env,obs,800,"completed"); protocol.write_json(case/"actual.json",actual)
            assert actual==native.read(expected_folder/"checkpoint-00800.json")
            case_record.update(delivered_ticks=800,forecast_delivery_verified=True,final=actual["forecast"])
            completed+=1; artifacts._write()
            print(json.dumps({"delivered_decision":decision_id,"selected":chosen,"total_ticks":ticks,"outcome":actual["forecast"]}),flush=True)
    except BaseException as error: primary=error; stop="error"; raise
    finally:
        if not prepare_only and "models_before" in artifacts.metadata:
            try:
                artifacts.metadata["models_after"]=capability.model_metadata(); capability.validate_metadata(artifacts.metadata["models_after"])
                assert capability.metadata_signature(artifacts.metadata["models_before"])==capability.metadata_signature(artifacts.metadata["models_after"])
                if alias:
                    artifacts.metadata["alias_after"]=transport.api("show",{"model":alias})
                    transport.alias_matches(artifacts.metadata["models_before"]["instruct"]["show"],artifacts.metadata["alias_after"],capability.INSTRUCT_MODEL)
            except Exception as error: artifacts.metadata["model_errors"].append(str(error))
            if alias:
                try:
                    transport.api("delete",{"model":alias},method="DELETE")
                    artifacts.metadata["cleanup_tags"]=transport.api("tags")
                    assert not any(row["name"]==alias for row in artifacts.metadata["cleanup_tags"]["models"])
                    artifacts.metadata["alias_removed"]=True
                except Exception as error: artifacts.metadata["model_errors"].append("cleanup: "+str(error))
        try:
            current=env.get_observation() if artifacts.ready else None
            calls=[call for case in artifacts.metadata["cases"] for call in case["calls"]]
            summary={"ticks":ticks,"new_policy_ticks":max(0,ticks-16800),"completed_decisions":completed,
                     "api_calls":None if any(call["api_calls"] is None for call in calls) else sum(call["api_calls"] for call in calls),
                     "api_responses":None if any(call["api_responses"] is None for call in calls) else sum(call["api_responses"] for call in calls),
                     "population":int(current["population_total"].item()) if current else None,"stop_reason":stop,
                     "won":env.get_victory_state()==1 if artifacts.ready else False,"whole_policy_improvement":"not_established"}
            error=primary or (RuntimeError("Model metadata/cleanup gate failed") if artifacts.metadata["model_errors"] else None)
            artifacts.finish(env,summary,error)
        finally:
            if env is not None: env.close()
    return folder


if __name__=="__main__":
    if len(sys.argv)>1 and sys.argv[1]=="worker":
        transport.strict_raw=strict_raw; transport.worker(Path(sys.argv[2]),sys.argv[3] if len(sys.argv)>3 else None)
    else:
        p=argparse.ArgumentParser(description=__doc__); p.add_argument("--data-dir",type=Path,required=True); p.add_argument("--lib-path",type=Path,required=True)
        p.add_argument("--model-python",type=Path,required=True); p.add_argument("--prepare-only",action="store_true"); p.add_argument("--prepared-case",type=Path)
        a=p.parse_args(); run(a.data_dir.resolve(),a.lib_path.resolve(),a.model_python.resolve(),a.prepare_only,a.prepared_case.resolve() if a.prepared_case else None)
