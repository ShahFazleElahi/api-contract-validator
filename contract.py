import argparse,json,re,math
from pathlib import Path
TYPES={'object':dict,'array':list,'string':str,'boolean':bool,'null':type(None),'integer':int,'number':(int,float)}
KEYS={'type','properties','required','additionalProperties','items','enum','minLength','maxLength','minimum','maximum'}
def check_schema(s,path='$'):
    if not isinstance(s,dict) or set(s)-KEYS: raise ValueError(f'{path}: unsupported schema keyword or non-object schema')
    t=s.get('type')
    if t not in TYPES: raise ValueError(f'{path}: explicit supported type required')
    applicable={'object':{'properties','required','additionalProperties'},'array':{'items'},'string':{'minLength','maxLength'},'number':{'minimum','maximum'},'integer':{'minimum','maximum'}}
    if set(s)-{'type','enum'}-applicable.get(t,set()): raise ValueError(f'{path}: keyword incompatible with type')
    if 'enum' in s and (not isinstance(s['enum'],list) or not s['enum']): raise ValueError(f'{path}: enum must be nonempty list')
    if t=='object':
        props=s.get('properties',{}); req=s.get('required',[])
        if not isinstance(props,dict) or not isinstance(req,list) or not all(isinstance(x,str) for x in req) or not isinstance(s.get('additionalProperties',True),bool): raise ValueError(f'{path}: invalid object schema')
        for k,v in props.items(): check_schema(v,path+'.'+k)
    if t=='array' and 'items' in s: check_schema(s['items'],path+'[]')
    for k in ('minLength','maxLength'):
        if k in s and (type(s[k]) is not int or s[k]<0): raise ValueError(f'{path}: invalid {k}')
    for k in ('minimum','maximum'):
        if k in s and (type(s[k]) not in (int,float) or (isinstance(s[k],float) and not math.isfinite(s[k]))): raise ValueError(f'{path}: invalid {k}')
    for low,high in [('minimum','maximum'),('minLength','maxLength')]:
        if low in s and high in s and s[low]>s[high]: raise ValueError(f'{path}: inverted bounds')
def validate(s,value):
    check_schema(s); errors=[]
    def visit(s,v,path):
        t=s['type']; typ=TYPES[t]
        if not isinstance(v,typ) or t in ('integer','number') and isinstance(v,bool): errors.append(f'{path}: expected {t}'); return
        if 'enum' in s and not any(type(v)==type(x) and v==x for x in s['enum']): errors.append(f'{path}: not an allowed value')
        if t=='object':
            for k in s.get('required',[]):
                if k not in v: errors.append(f'{path}.{k}: missing required property')
            for k,x in v.items():
                if k in s.get('properties',{}): visit(s['properties'][k],x,path+'.'+k)
                elif s.get('additionalProperties') is False: errors.append(f'{path}.{k}: unexpected property')
        if t=='array' and 'items' in s:
            for i,x in enumerate(v): visit(s['items'],x,f'{path}[{i}]')
        if t=='string':
            if len(v)<s.get('minLength',0): errors.append(f'{path}: below minLength')
            if len(v)>s.get('maxLength',float('inf')): errors.append(f'{path}: above maxLength')
        if t in ('integer','number'):
            if isinstance(v,float) and not math.isfinite(v): errors.append(f'{path}: non-finite number')
            if v<s.get('minimum',-float('inf')): errors.append(f'{path}: below minimum')
            if v>s.get('maximum',float('inf')): errors.append(f'{path}: above maximum')
    visit(s,value,'$'); return errors
def main():
    p=argparse.ArgumentParser(); p.add_argument('schema'); p.add_argument('payload'); a=p.parse_args()
    try: errors=validate(json.loads(Path(a.schema).read_text()),json.loads(Path(a.payload).read_text()))
    except (OSError,ValueError,RecursionError) as e: p.error(str(e))
    print(json.dumps({'valid':not errors,'errors':errors},indent=2)); return int(bool(errors))
if __name__=='__main__': raise SystemExit(main())
