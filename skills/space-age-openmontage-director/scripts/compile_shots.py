#!/usr/bin/env python3
"""Compile semantic shot packages; never emits unsupported provider parameters."""
import argparse,json,math
from pathlib import Path
from cinematic_intelligence import compile_intelligence
MOVES={'static','dolly_in','dolly_out','truck','orbit','pan','tilt','crane','handheld','follow','zoom','rack_focus','fpv'}
def resolve_profiles(shot):
    catalog=json.loads((Path(__file__).resolve().parents[1]/'assets/cinema-profiles.json').read_text())
    selected={}
    for field,section in [('capture_profile','cameras'),('director_profile','directors'),('cinematographer_profile','cinematographers')]:
        if field in shot:
            key=shot[field]
            if not isinstance(key,str) or key not in catalog[section]:
                raise ValueError('Unknown '+field+'; select an ID from assets/cinema-profiles.json')
            selected[field]={'id':key,**catalog[section][key]}
    return selected
def text(v,key):
    if not isinstance(v,str) or not v.strip(): raise ValueError('Missing '+key)
    return v.strip()
def strings(v,key):
    if not isinstance(v,list) or not v: raise ValueError('Nonempty '+key+' required')
    return [text(x,key) for x in v]
def compile_plan(plan):
    shots=plan['shots']
    if not isinstance(shots,list) or not shots: raise ValueError('Nonempty shots required')
    out=[];ids=set()
    for s in shots:
        id=text(s['id'],'id')
        if id in ids: raise ValueError('Duplicate shot ID')
        ids.add(id);d=s['duration_seconds']
        if isinstance(d,bool) or not isinstance(d,(int,float)) or not math.isfinite(d) or d<=0: raise ValueError('Invalid duration')
        locks=strings(s['invariants'],'invariants');constraints=strings(s['constraints'],'constraints')
        c=s['camera'];move=c['movement']
        if move not in MOVES: raise ValueError('Unsupported semantic movement')
        camera='; '.join(text(c[k],k) for k in ('support','start','path','consequence'))
        if move=='static' and any(x in c['path'].lower() for x in ('dolly','translate','orbit','truck')):
            raise ValueError('Static camera contradicts translation path')
        if not isinstance(s.get('loop',False),bool): raise ValueError('loop must be boolean')
        if s.get('loop') and not s.get('loop_reset'): raise ValueError('Loop requires explicit camera/subject/prop reset or editorial bridge')
        action=text(s['action'],'action');a=text(s['frame_a'],'frame_a');b=text(s['frame_b'],'frame_b')
        purpose=text(s['purpose'],'purpose');optics=text(s['optics'],'optics');light=text(s['lighting'],'lighting')
        texture=text(s['texture'],'texture');look=text(s['look'],'look');end=text(s['end_state'],'end_state')
        profiles=resolve_profiles(s)
        direction='; '.join(p['traits'] for k,p in profiles.items() if k!='capture_profile')
        resolved='resolved_style_traits' in s
        if resolved:
            if not any(k in profiles for k in ('director_profile','cinematographer_profile')):
                raise ValueError('Resolved style traits require a selected director or cinematographer')
            direction='; '.join(strings(s['resolved_style_traits'],'resolved_style_traits'))
        capture=profiles.get('capture_profile')
        capture_text=(f" Capture aesthetic: {capture['name']}; {capture['use_case']}." if capture else '')
        style_text=(' Visual direction: '+direction+'.' if direction else '')
        family=s.get('compiler_family','universal')
        if family not in {'minimax','runway','seedance','kling','veo','universal'}: raise ValueError('Unknown compiler family; use universal')
        secondary=s.get('secondary_motion','')
        base=f'Preserve: {"; ".join(locks)}. Over {d:g} seconds: {action}. Camera: {camera}. Start: {a}. End: {b}; {end}.'
        if secondary: base+=' Secondary motion: '+text(secondary,'secondary_motion')+'.'
        if family not in ('minimax','runway'): base+=f' Focus: {optics}. Light continuity: {light}.'
        if s.get('loop'): base+=' Loop bridge/reset: '+text(s['loop_reset'],'loop_reset')+'.'
        out.append({'id':id,'duration_seconds':d,'purpose':purpose,'semantic_motion_prompt':base,
                    'preserve_constraints':locks,'motion_constraints':constraints,
                    'optional_look_anchors':look,'still_prompt':f'{a}. {optics}. {light}. {texture}. Aesthetic reference: {look}.'+capture_text+style_text,
                    'selected_profiles':profiles,'style_direction':direction,
                    'style_traits_resolved':resolved,'profile_review_required':bool(profiles),
                    'compiler_family':family,'requires_adapter_verification':True,
                     'cinematic_intelligence':compile_intelligence(s)})
    return {'shots':out,'scope':'semantic plan only; provider controls and physical feasibility need actual verification'}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('plan');a=p.parse_args()
    try: print(json.dumps(compile_plan(json.loads(Path(a.plan).read_text())),indent=2))
    except (ValueError,KeyError,TypeError,OSError) as e:
        print(json.dumps({'error':str(e)}));raise SystemExit(2)
