#!/usr/bin/env python3
"""Fail-closed technical and evidence-presence gate; does not judge aesthetics."""
import argparse
from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path
import subprocess

def number(v,name,positive=False):
    if isinstance(v,bool) or not isinstance(v,(int,float)) or not math.isfinite(v) or v<0 or (positive and v==0):
        raise ValueError(name+' must be a finite '+('positive' if positive else 'nonnegative')+' number')
    return float(v)
def integer(v,name):
    if isinstance(v,bool) or not isinstance(v,int) or v<=0: raise ValueError(name+' must be positive integer')
    return v
def path_under(root,value):
    if not isinstance(value,str) or not value or Path(value).is_absolute(): raise ValueError('Media path must be project-relative')
    p=(root/value).resolve()
    if not p.is_relative_to(root) or not p.is_file(): raise ValueError('Media path missing or outside project')
    return p
def probe(p):
    r=subprocess.run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(p)],capture_output=True,text=True,timeout=30)
    if r.returncode: raise ValueError('ffprobe could not inspect '+p.name)
    return json.loads(r.stdout)
def video(info):
    streams=[s for s in info.get('streams',[]) if s.get('codec_type')=='video']
    if not streams: raise ValueError('No video stream')
    return streams[0]
def duration(info):
    stream=video(info)
    if stream.get('duration') not in (None,'N/A'):
        d=float(stream['duration'])
    elif stream.get('duration_ts') is not None and stream.get('time_base'):
        d=float(stream['duration_ts'])*float(Fraction(stream['time_base']))
    else:
        raise ValueError('Video-stream duration unavailable; manual inspection required')
    if not math.isfinite(d) or d<=0: raise ValueError('Invalid probed duration')
    return d
def validate(contract,delivery,root):
    root=Path(root).resolve();errors=[]
    target=number(contract['duration_seconds'],'duration',True)
    width=integer(contract['width'],'width');height=integer(contract['height'],'height')
    fps=number(contract['fps'],'fps',True)
    floor=number(contract['min_motion_ratio'],'min_motion_ratio')
    if floor>1: raise ValueError('Motion ratio exceeds 1')
    tol=number(contract.get('duration_tolerance_seconds',.15),'duration tolerance')
    if tol>1: raise ValueError('Duration tolerance must not exceed one second')
    audio=contract['audio']
    if audio not in ('silent','required'): raise ValueError('Audio must be silent or required')
    out=path_under(root,delivery['output']);info=probe(out);v=video(info)
    if (v.get('width'),v.get('height'))!=(width,height): errors.append('Output geometry mismatch')
    rate=float(Fraction(v.get('avg_frame_rate','0/1')))
    if abs(rate-fps)>.02: errors.append('Output fps mismatch')
    if abs(duration(info)-target)>tol: errors.append('Output duration mismatch')
    has_audio=any(s.get('codec_type')=='audio' for s in info.get('streams',[]))
    if has_audio!=(audio=='required'): errors.append('Audio intent mismatch')
    timeline=delivery['timeline']
    if not isinstance(timeline,list) or not timeline: raise ValueError('Nonempty timeline required')
    cursor=0.;motion=0.;epsilon=1e-6
    for i,shot in enumerate(timeline):
        start=number(shot['start'],'start');end=number(shot['end'],'end',True)
        if end<=start: raise ValueError('Invalid shot duration')
        if abs(start-cursor)>epsilon: errors.append(f'Shot {i}: gap or overlap')
        if end>target+epsilon: errors.append(f'Shot {i}: exceeds timeline')
        cursor=end;occupied=end-start
        kind=shot['motion_kind']
        if kind not in ('scene_motion','still','graphic'): raise ValueError('Invalid motion_kind')
        for field in ('evidence','reviewer'):
            if not isinstance(shot.get(field),str) or not shot[field].strip(): errors.append(f'Shot {i}: missing {field}')
        if shot.get('inspection')!='passed': errors.append(f'Shot {i}: visual inspection has not passed')
        p=path_under(root,shot['asset'])
        h=hashlib.sha256()
        with p.open('rb') as f:
            for chunk in iter(lambda:f.read(1024*1024),b''): h.update(chunk)
        if shot.get('sha256')!=h.hexdigest(): errors.append(f'Shot {i}: asset hash mismatch')
        if kind=='scene_motion':
            pi=probe(p);video(pi)
            if duration(pi)+tol<occupied: errors.append(f'Shot {i}: motion asset too short')
            motion+=occupied
    if abs(cursor-target)>epsilon: errors.append('Timeline does not exactly cover target')
    ratio=motion/target
    if ratio+epsilon<floor: errors.append('Duration-weighted real motion below contract floor')
    return {'valid':not errors,'errors':errors,'motion_seconds':motion,'motion_ratio':ratio,
            'scope':'technical metadata, timeline and supplied visual-review evidence; no autonomous aesthetic or semantic motion detection'}
def main():
    p=argparse.ArgumentParser();p.add_argument('contract');p.add_argument('delivery');p.add_argument('--root',required=True);a=p.parse_args()
    try:
        c=json.loads(Path(a.contract).read_text());d=json.loads(Path(a.delivery).read_text())
        result=validate(c,d,a.root)
    except (OSError,ValueError,KeyError,TypeError,subprocess.SubprocessError,ZeroDivisionError) as e:
        result={'valid':False,'errors':[str(e)]}
    print(json.dumps(result,indent=2));return 0 if result['valid'] else 2
if __name__=='__main__': raise SystemExit(main())
