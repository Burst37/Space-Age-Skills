#!/usr/bin/env python3
"""Deterministic cinematic planning helpers. No provider/network calls and no claims of physical simulation."""
import hashlib, json, math
from pathlib import Path

MOVE_CLASS={
 'static':'locked','pan':'rotation','tilt':'rotation','zoom':'optical','rack_focus':'focus',
 'dolly_in':'translation','dolly_out':'translation','truck':'translation','crane':'translation',
 'orbit':'translation_rotation','handheld':'free','follow':'translation','fpv':'free'
}
RISK_WEIGHTS={'identity':3,'product_geometry':3,'logo':2,'hands':2,'large_rotation':2,'occlusion':2,'multi_action':2,'macro':2,'loop':1}

def _text(v, default=''):
    return v.strip() if isinstance(v,str) and v.strip() else default

def _list(v):
    return [x.strip() for x in v if isinstance(x,str) and x.strip()] if isinstance(v,list) else []

def optical_plan(shot):
    optics=_text(shot.get('optics'))
    c=shot.get('optical_physics') or {}
    focal=c.get('focal_length_mm')
    aperture=c.get('aperture_t') or c.get('aperture_f')
    focus=c.get('focus_distance_m')
    family=_text(c.get('lens_family'),'unspecified')
    behavior=[]
    if isinstance(focal,(int,float)) and math.isfinite(focal) and focal>0:
        if focal < 28: behavior.append('wide field of view; protect edge distortion and foreground scale')
        elif focal < 50: behavior.append('moderate-wide perspective; preserve spatial relationships')
        elif focal < 85: behavior.append('normal-to-short-tele framing; controlled perspective with subject emphasis')
        else: behavior.append('telephoto field of view; camera distance drives perspective and background compression')
    if isinstance(aperture,(int,float)) and math.isfinite(aperture) and aperture>0:
        behavior.append('shallow-focus risk rises as aperture opens; verify both critical subjects remain readable' if aperture<=2 else 'moderate/deep focus intent; verify background separation remains sufficient')
    if isinstance(focus,(int,float)) and math.isfinite(focus) and focus>0: behavior.append(f'critical focus plane planned near {focus:g} m; treat as visual intent, not a guaranteed model control')
    breathing=_text(c.get('breathing'),'controlled')
    flare=_text(c.get('flare'),'motivated only by a visible bright source')
    return {'lens_family':family,'focal_length_mm':focal,'aperture':aperture,'focus_distance_m':focus,
            'breathing_intent':breathing,'flare_intent':flare,'observable_consequences':behavior,
            'scope':'visual/physical planning guidance; not an optical simulator or guaranteed generation control','source_optics_text':optics}

def movement_plan(shot):
    cam=shot.get('camera') or {}; move=cam.get('movement','static'); duration=float(shot.get('duration_seconds',0) or 0)
    choreography=shot.get('movement_choreography') or {}
    subject_actions=_list(choreography.get('subject_actions')) or ([_text(shot.get('action'))] if _text(shot.get('action')) else [])
    focus_events=_list(choreography.get('focus_events'))
    environmental=_list(choreography.get('environmental_motion'))
    complexity=1 + int(move!='static') + int(bool(environmental)) + int(bool(focus_events)) + max(0,len(subject_actions)-1)
    if move in {'orbit','fpv','handheld','crane'}: complexity+=1
    if duration and duration<=8 and complexity>3: warning='High simultaneous motion load for a short shot; simplify before generation.'
    else: warning=''
    return {'movement':move,'movement_class':MOVE_CLASS.get(move,'unknown'),'support':_text(cam.get('support')),
            'start_station':_text(cam.get('start')),'path':_text(cam.get('path')),'visual_consequence':_text(cam.get('consequence')),
            'subject_actions':subject_actions,'focus_events':focus_events,'environmental_motion':environmental,
            'acceleration':_text(choreography.get('acceleration'),'gentle ease-in/ease-out unless the dramatic beat requires otherwise'),
            'complexity_level':min(5,max(1,complexity)),'complexity_warning':warning,
            'loop_reset':_text(shot.get('loop_reset')) if shot.get('loop') else '',
            'principle':'camera translation, rotation, optics, focus and subject action remain distinct controls in the plan'}

def lighting_color_plan(shot):
    l=shot.get('lighting_design') or {}; f=shot.get('finishing') or {}
    return {
      'motivation':_text(l.get('motivation'),_text(shot.get('lighting'))),
      'key_direction':_text(l.get('key_direction')),'key_quality':_text(l.get('key_quality')),
      'fill_strategy':_text(l.get('fill_strategy'),'preserve readable subject separation without flattening'),
      'practicals':_list(l.get('practicals')),'exposure_priority':_text(l.get('exposure_priority'),'protect faces/product and important highlights'),
      'white_balance_relationship':_text(l.get('white_balance_relationship'),'maintain intentional warm/cool separation'),
      'scene_referred_intent':_text(f.get('scene_referred_intent'),'preserve highlight latitude and natural material response'),
      'contrast_curve':_text(f.get('contrast_curve'),'restrained cinematic contrast'),
      'skin_tone_protection':_text(f.get('skin_tone_protection'),'protect natural skin hue and texture'),
      'highlight_rolloff':_text(f.get('highlight_rolloff'),'soft, non-clipped highlight transition'),
      'grain_halation_bloom':_text(f.get('grain_halation_bloom'),'subtle and motivated; avoid stacking artifacts'),
      'output_transform':_text(f.get('output_transform'),'resolve for actual delivery color space at finishing'),
      'scope':'creative finishing intent; actual transforms require a color-managed post pipeline'
    }

def continuity_record(shot):
    manifest=shot.get('continuity') or {}
    refs=_list(manifest.get('reference_files'))
    hashes={}
    for ref in refs:
        p=Path(ref)
        if p.is_file(): hashes[ref]=hashlib.sha256(p.read_bytes()).hexdigest()
    return {
      'identity':_list(manifest.get('identity')) or [x for x in _list(shot.get('invariants')) if any(k in x.lower() for k in ('face','body','identity'))],
      'wardrobe_branding':_list(manifest.get('wardrobe_branding')) or [x for x in _list(shot.get('invariants')) if any(k in x.lower() for k in ('wardrobe','logo','brand'))],
      'props_geometry':_list(manifest.get('props_geometry')),
      'architecture':_list(manifest.get('architecture')),
      'light_time_weather':_list(manifest.get('light_time_weather')) or [x for x in _list(shot.get('invariants')) if any(k in x.lower() for k in ('light','room','weather','time'))],
      'screen_direction':_text(manifest.get('screen_direction')),'final_object_state':_text(manifest.get('final_object_state')),
      'reference_files':refs,'reference_hashes':hashes,
      'comparison_required':['first frame','middle frame','last frame','continuous playback']
    }

def edit_record(shot):
    e=shot.get('editing') or {}
    return {'editorial_job':_text(e.get('editorial_job'),_text(shot.get('purpose'))),'incoming_transition':_text(e.get('incoming_transition'),'clean cut unless sequence design specifies otherwise'),
            'outgoing_transition':_text(e.get('outgoing_transition'),'clean cut or motivated bridge'),
            'match_action':_text(e.get('match_action')),'eyeline':_text(e.get('eyeline')),'screen_direction':_text(e.get('screen_direction')),
            'text_safe_zone':_text(e.get('text_safe_zone')),'mobile_crop_priority':_text(e.get('mobile_crop_priority'),'protect primary face/product and CTA-safe negative space')}

def frame_contract(shot):
    ff=shot.get('first_last_frame') or {}
    return {'frame_a':_text(shot.get('frame_a')),'frame_b':_text(shot.get('frame_b')),
            'withheld_information':_text(ff.get('withheld_information')),'revealed_information':_text(ff.get('revealed_information')),
            'editorial_payoff':_text(ff.get('editorial_payoff'),_text(shot.get('end_state'))),
            'loop_strategy':_text(ff.get('loop_strategy'),_text(shot.get('loop_reset')) if shot.get('loop') else 'non-looping endpoint unless delivery requires a loop')}

def risk_and_qa(shot, movement, continuity):
    textblob=' '.join([json.dumps(shot).lower(), json.dumps(continuity).lower()])
    flags=[]
    for key in ('identity','logo','hands'):
        if key in textblob: flags.append(key)
    if any(k in textblob for k in ('product','geometry')): flags.append('product_geometry')
    if movement['movement'] in {'orbit','fpv'}: flags.append('large_rotation')
    if any(k in textblob for k in ('occlusion','foreground crossing','pass behind')): flags.append('occlusion')
    if len(movement['subject_actions'])>1: flags.append('multi_action')
    if 'macro' in textblob: flags.append('macro')
    if shot.get('loop'): flags.append('loop')
    score=sum(RISK_WEIGHTS.get(x,1) for x in set(flags))
    tier='critical' if score>=7 else 'high' if score>=4 else 'standard'
    checks=['identity/anatomy','framing/composition','camera-path readability','motion physics','lighting continuity','material/texture stability','object permanence','start/end-state fidelity']
    if 'logo' in flags: checks.append('logo placement and lettering fidelity')
    if 'product_geometry' in flags: checks.append('rigid product geometry and controls')
    if shot.get('loop'): checks.append('loop seam and full-state reset')
    return {'risk_score':score,'risk_tier':tier,'risk_flags':sorted(set(flags)),'required_visual_checks':checks,
            'vetoes':['face/identity break','critical product geometry break']}

def model_route(shot, movement, qa):
    preferred=_text(shot.get('preferred_model_family'),_text(shot.get('compiler_family'),'universal'))
    needs={'reference_conditioning':True,'end_frame_control':bool(shot.get('first_last_frame',{}).get('require_end_frame_control',False)),
           'multi_shot':False,'audio':False,'complex_motion':movement['complexity_level']>=4,'identity_critical':qa['risk_tier'] in ('high','critical')}
    return {'preferred_family':preferred,'image_priority':['chatgpt-image-2.5','nano-banana-pro','grok-imagine'],
            'video_priority':['minimax-h3','seedance-2.5','seedance-2.0','grok-imagine','google-omni'],
            'pending_candidates':['kling-4.0'],
            'default_image':'chatgpt-image-2.5','default_video':'minimax-h3',
            'routing_policy':'Prefer MiniMax H3 for all ordinary video jobs; escalate to Seedance 2.5 then 2.0, Grok Imagine, Google Omni only for verified capability need, failed trial or explicit user choice. Never automatically activate Kling 4.0 before official release and qualification.',
            'capability_requirements':needs,
            'selection_rule':'query actual installed provider registry; compare supported references, duration, resolution, model ID, cost and current availability before generation',
            'fallback_rule':'do not silently substitute provider/model; preserve the semantic shot and request/obtain authorization when the concrete provider choice changes',
            'verified_provider':False,'reason':'This offline intelligence layer does not query provider APIs or assert current model availability.'}

def compile_intelligence(shot):
    movement=movement_plan(shot); continuity=continuity_record(shot); qa=risk_and_qa(shot,movement,continuity)
    return {'frame_contract':frame_contract(shot),'optical_physics':optical_plan(shot),'movement_choreography':movement,
            'lighting_and_finishing':lighting_color_plan(shot),'continuity_manifest':continuity,'editing_plan':edit_record(shot),
            'model_routing':model_route(shot,movement,qa),'visual_quality_gate':qa,
            'learning_record':{'capture_fields':['shot_id','source_hashes','exact prompts','provider/model/version','generation parameters','cost','elapsed time','review timecodes','failure class','repair action','accepted/rejected'],
                               'rule':'learn from accepted/rejected production evidence; do not infer model quality from prompt structure alone'}}
