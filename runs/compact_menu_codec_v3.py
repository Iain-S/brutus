"""Lossless root-index menu encoding with positional root macros."""
import json
from copy import deepcopy

import compact_menu_codec as base
import compact_menu_codec_v2 as v2

TOP={'decision_id','native_victory_goals','calendar','charged_horizon_ticks',
     'native_ticks_per_month','unavailable','macro_fields','root_count','fields',
     'base','wait_outcomes','legal_roots','terminal_outcomes'}


def serialize(value):
    return json.dumps(value,separators=(',',':'),allow_nan=False,ensure_ascii=False)


def encode(table):
    packed=v2.encode(table)
    aliases=list(base.MACRO_FIELDS)
    roots=[]
    for row in packed['legal_roots']:
        mask=0;values=[]
        for bit,key in enumerate(aliases):
            if key in row['macro']:
                mask|=1<<bit
                values.append(deepcopy(row['macro'][key]))
        roots.append([row['id'],[mask,values],deepcopy(row['series'])])
    packed['macro_fields']=[[key,base.MACRO_FIELDS[key]] for key in aliases]
    packed['legal_roots']=roots
    return packed


def decode(packed):
    if type(packed) is not dict or set(packed) not in (TOP,TOP-{'terminal_outcomes'}):
        raise ValueError('Unexpected indexed-menu top-level fields')
    macro_fields=packed['macro_fields']
    if type(macro_fields) is not list or len(macro_fields)!=len(base.MACRO_FIELDS):
        raise ValueError('Malformed indexed macro legend')
    if any(type(item) is not list or len(item)!=2 or any(type(value) is not str or not value for value in item)
            for item in macro_fields):raise ValueError('Malformed indexed macro legend entry')
    aliases=[item[0] for item in macro_fields];names=[item[1] for item in macro_fields]
    if len(set(aliases))!=len(aliases) or len(set(names))!=len(names):
        raise ValueError('Duplicate indexed macro legend entry')
    if dict(zip(aliases,names))!=base.MACRO_FIELDS:
        raise ValueError('Indexed macro legend differs from native aliases')
    roots=packed['legal_roots']
    if type(roots) is not list or not 1<=len(roots)<=64:
        raise ValueError('Invalid indexed root table')
    rows=[]
    for row in roots:
        if type(row) is not list or len(row)!=3 or type(row[0]) is not str or not row[0]:
            raise ValueError('Malformed indexed root row')
        macro=row[1]
        if type(macro) is not list or len(macro)!=2:
            raise ValueError('Malformed indexed macro row')
        mask,values=macro
        if type(mask) is not int or not 0<=mask<(1<<len(aliases)) or type(values) is not list:
            raise ValueError('Invalid indexed macro presence mask')
        present=[bit for bit in range(len(aliases)) if mask&(1<<bit)]
        if len(values)!=len(present):raise ValueError('Indexed macro value count differs from presence mask')
        named={aliases[bit]:deepcopy(value) for bit,value in zip(present,values)}
        rows.append({'id':row[0],'macro':named,'series':deepcopy(row[2])})
    intermediate={key:deepcopy(value) for key,value in packed.items() if key not in ('macro_fields','legal_roots')}
    intermediate['macro_fields']=dict(zip(aliases,names))
    intermediate['legal_roots']=rows
    return v2.decode(intermediate)


def root_id(packed,index):
    if type(index) is not int or not 0<=index<len(packed.get('legal_roots',[])):
        raise ValueError('Candidate index outside legal root domain')
    decode(packed)
    return packed['legal_roots'][index][0]
