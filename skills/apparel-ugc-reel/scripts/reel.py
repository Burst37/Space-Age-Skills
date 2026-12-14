#!/usr/bin/env python3
"""Burn scrolling kinetic pitch type over a single MAGI-2 reel (default) or cut fallback clips, and burn in scrolling kinetic pitch type.

usage: python3 reel.py shots.json OUT_DIR
shots.json:
{
  "name": "authoritees_hero_15s", "fps": 25, "total": 15,
  "font": "../assets/Montserrat-Black.ttf",          # relative to shots.json
  "accent": "#7B2FA6", "highlight": "#FFE600",
  "ticker": "TEES  •  HOODIES  •  SNAPBACKS  •  ",   # or false
  "cta": "SHOP  AUTHORITEES.COM",                    # or null
  "shots": [ {"clip": "clips/s1.mp4", "in": 0.3, "len": 1.9,
              "kicker": "BLACK-OWNED", "head": "WEAR YOUR TRUTH.", "color": "white"} ],
  "logo": {"clip": "clips/logo.mp4", "len": 2.0}     # reversed particle dissolve; or null
}
Single-generation mode (default): add "source": "clips/full.mp4" and "end_len": 2.0;
shots then only need kicker/head/len (timings must match the prompt's timestamps).
"""
import json, os, subprocess, sys

def esc(s):  # drawtext text escaping
    return s.replace("\\", "\\\\").replace(":", "\\:").replace("'", "’")

def kinetic(font, accent, t0, dur, kicker, head, color):
    en = f"between(t,{t0:.3f},{t0+dur:.3f})"
    ease = f"(1-pow(1-min(1,(t-{t0:.3f})/0.3),3))"            # scroll in, ease-out
    out = f"pow(max(0,(t-{t0+dur-0.3:.3f})/0.3),2)"            # scroll out, ease-in
    drift = f"(t-{t0:.3f})*45"
    c = f"fontfile={font}:enable='{en}':shadowcolor=black@0.55:shadowx=0:shadowy=6"
    f = [f"drawtext={c}:text='{esc(head)}':fontsize=118:fontcolor={color}:"
         f"x='(w-(w-100)*{ease})-{drift}-(text_w+300)*{out}':y=h*0.70+48"]
    if kicker:
        f.insert(0, f"drawtext={c}:text='{esc(kicker)}':fontsize=34:fontcolor=white:box=1:"
                    f"boxcolor={accent}@0.9:boxborderw=14:"
                    f"x='(-text_w+(text_w+110)*{ease})+{drift}*0.6+w*{out}':y=h*0.70")
    return ",".join(f)

def main(spec_path, out_dir):
    base = os.path.dirname(os.path.abspath(spec_path))
    S = json.load(open(spec_path))
    p = lambda r: os.path.join(base, r)
    fps, font = S.get("fps", 25), p(S["font"])
    accent, hi = S.get("accent", "#7B2FA6"), S.get("highlight", "#FFE600")
    ins, parts, txt, t = [], [], [], 0.0
    single = S.get("source")  # one multi-shot generation: overlay type only, no cutting
    if single:
        ins += ["-i", p(single)]
        parts.append(f"[0:v]fps={fps},scale=1920:1080,setsar=1[v0]")
    for i, s in enumerate(S["shots"]):
        if not single:
            ins += ["-i", p(s["clip"])]
            parts.append(f"[{i}:v]trim=start={s['in']}:duration={s['len']},setpts=PTS-STARTPTS,"
                         f"fps={fps},scale=1920:1080,setsar=1[v{i}]")
        txt.append(kinetic(font, accent, t, s["len"], s.get("kicker"), s["head"], s.get("color", "white")))
        t += s["len"]
    body_end, n = t, (1 if single else len(S["shots"]))
    logo = S.get("logo")
    if single:
        t += S.get("end_len", 0)  # seconds after the last titled shot (e.g. logo forming in-model)
    elif logo:
        L = logo["len"]
        ins += ["-i", p(logo["clip"])]
        parts.append(f"[{n}:v]trim=duration=4.2,reverse,setpts=PTS*{(L-0.4)/4.2:.4f},fps={fps},"
                     f"tpad=stop_mode=clone:stop_duration=0.4,trim=duration={L},scale=1920:1080,setsar=1[v{n}]")
        n += 1; t += L
    assert abs(t - S["total"]) < 1e-6, f"shots sum to {t}s, spec says {S['total']}s"
    parts.append("".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[cat]")
    if S.get("ticker"):
        e, a = body_end, f"if(lt(t,0.3),t/0.3,if(gt(t,{body_end-0.4:.2f}),max(0,({body_end:.2f}-t)/0.4),1))"
        txt.append(f"drawbox=x=0:y=ih-64:w=iw:h=64:color=black@0.45:t=fill:enable='lt(t,{e:.2f})',"
                   f"drawtext=fontfile={font}:text='{esc(S['ticker'] * 4)}':fontsize=26:fontcolor={hi}:"
                   f"x='40-t*160':y=h-46:alpha='{a}':enable='lt(t,{e:.2f})'")
    if S.get("cta"):
        c0 = body_end + 0.6
        cp = f"(1-pow(1-min(1,max(0,(t-{c0:.2f})/0.35)),3))"
        txt.append(f"drawtext=fontfile={font}:text='{esc(S['cta'])}':fontsize=44:fontcolor={hi}:"
                   f"x='(w-text_w)/2+w*(1-{cp})':y=h*0.80:enable='gte(t,{c0:.2f})':shadowcolor=black@0.6:shadowy=4")
    parts.append(f"[cat]{','.join(txt)},eq=contrast=1.04:saturation=1.06,format=yuv420p[out]")
    os.makedirs(out_dir, exist_ok=True)
    o = os.path.join(out_dir, S["name"])
    run = lambda *a: subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)
    run(*ins, "-filter_complex", ";".join(parts), "-map", "[out]", "-an", "-r", str(fps), "-t", str(S["total"]),
        "-c:v", "libx264", "-crf", "17", "-preset", "slow", "-movflags", "+faststart", o + ".mp4")
    run("-i", o + ".mp4", "-c:v", "libvpx-vp9", "-b:v", "0", "-crf", "32", "-row-mt", "1", "-an", o + ".webm")
    run("-i", o + ".mp4", "-frames:v", "1", "-q:v", "80", o + "_poster.webp")
    print(o + ".mp4", o + ".webm", o + "_poster.webp")

if __name__ == "__main__":
    main(*sys.argv[1:3])
