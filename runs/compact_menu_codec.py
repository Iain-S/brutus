"""Lossless complete-menu wire encoding for the isolated native experiment."""
from copy import deepcopy

MACRO_FIELDS={'t':'ticks','p':'planned_ticks','cash':'net_treasury_outlay',
              'actions':'action_counts','target':'target','ok':'engine_preview_passed',
              'outcome':'preview_outcome','benefit':'benefit','savings':'personal_savings_cost'}
TOP={'decision_id','native_victory_goals','field_names','base','calendar',
     'charged_horizon_ticks','native_ticks_per_month','wait_outcomes','legal_roots','unavailable'}

def require(condition,message):
    if not condition: raise ValueError(message)

def structure(table,compact=False):
    allowed=TOP|({'terminal_outcomes'} if type(table) is dict and 'terminal_outcomes' in table else set())
    require(type(table) is dict and set(table)==allowed|({'macro_fields','root_count'} if compact else set()),'Unexpected top-level fields')
    if 'terminal_outcomes' in table:
        outcomes=table['terminal_outcomes']
        require(type(outcomes) is list,'Invalid terminal outcome table')
        require(all(type(row) is dict and set(row)=={'id','ticks','status'} and type(row['id']) is str
                    and type(row['ticks']) is int and row['ticks']>0 and row['status'] in ('won','lost','bankrupt')
                    for row in outcomes),'Malformed terminal outcome')
    require(table['charged_horizon_ticks']==[800,1600,4800] and table['native_ticks_per_month']==800,'Wrong horizons')
    fields=table['field_names']; require(type(fields) is dict and len(fields)==23,'Wrong field legend')
    waits=table['wait_outcomes']; require(type(waits) is list and len(waits)==3,'Wrong wait series')
    for row in [table['base'],*waits]:
        require(type(row) is dict and set(row)==set(fields),'Incomplete baseline')
        require(all(type(v) in (int,float) for v in row.values()),'Non-numeric native baseline')
    roots=table['legal_roots']; require(type(roots) is list and 1<=len(roots)<=64,'Wrong root count')
    ids=[]
    for row in roots:
        require(type(row) is dict and set(row)=={'id','macro','series' if compact else 'overrides'},'Unexpected root fields')
        require(type(row['id']) is str and row['id'],'Invalid root identity')
        require(type(row['macro']) is dict,'Invalid macro metadata')
        ids.append(row['id'])
    require(len(set(ids))==len(ids) and 'wait' in ids,'Duplicate roots or missing wait')
    if compact:
        require(table['macro_fields']==MACRO_FIELDS,'Wrong macro legend')
        require(type(table['root_count']) is int and table['root_count']==len(roots),'Incomplete root table')
    return fields,waits

def encode(table):
    fields,waits=structure(table)
    reverse={full:short for short,full in MACRO_FIELDS.items()}
    result=deepcopy(table); result['macro_fields']=dict(MACRO_FIELDS); result['root_count']=len(table['legal_roots'])
    for source,row in zip(table['legal_roots'],result['legal_roots']):
        require(set(source['macro'])<=set(reverse),'Unknown macro key')
        row['macro']={reverse[k]:v for k,v in source['macro'].items()}
        overrides=row.pop('overrides')
        require(type(overrides) is list and len(overrides)==3,'Wrong override horizons')
        for index,override in enumerate(overrides):
            require(type(override) is dict and set(override)<=set(fields),'Unknown native override')
            for k,v in override.items():
                require(type(v) in (int,float) and v!=waits[index][k],'Null/non-numeric/redundant override')
        row['series']={field:[override.get(field) for override in overrides]
                       for field in fields if any(field in override for override in overrides)}
    return result

def decode(table):
    fields,waits=structure(table,compact=True)
    result=deepcopy(table); result.pop('macro_fields'); result.pop('root_count')
    for row in result['legal_roots']:
        require(set(row['macro'])<=set(MACRO_FIELDS),'Unknown macro alias')
        row['macro']={MACRO_FIELDS[k]:v for k,v in row['macro'].items()}
        series=row.pop('series'); require(type(series) is dict and set(series)<=set(fields),'Unknown native series')
        row['overrides']=[{}, {}, {}]
        for key,values in series.items():
            require(type(values) is list and len(values)==3 and any(v is not None for v in values),'Invalid override series')
            for index,value in enumerate(values):
                if value is not None:
                    require(type(value) in (int,float) and value!=waits[index][key],'Non-numeric/redundant override')
                    row['overrides'][index][key]=value
    return result
