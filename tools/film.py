#!/usr/bin/env python3
"""Assemble a full film (or a Short) from films/<slug>/story.json + clips + per-line voice with word timings.

usage: film.py <slug> [--work /home/claude/films/<slug>] [--draft]
work dir holds clips/<id>.mp4 (01.mp4 ...), audio/ (from branch film-audio-<slug>), out/.
Optional films/<slug>/cut.json:
  {"scenes": {"15": {"clip": "15b", "t0": 1.0, "t1": 7.0, "zoom": 1.2, "zx": .5, "zy": .5, "grade": "eq=...", "amb": 0.2,
                     "tail": 0.4, "mv": 60, "shots": [{"t0":0,"t1":3,"zoom":1.3}, {"t0":3.5}]}},
   "hook": {"clip": "15", "t0": 3.0, "zoom": 1.0}, "order": [1,2,...]}
"shots" splits one scene's time equally (or by "w" weights) over several cuts of the same or another clip.
Sound is mixed in numpy in its own pass (never in the picture encode): voice + ducked clip ambience + soft drone.
"""
import json, subprocess, sys, wave
from pathlib import Path
import numpy as np

slug = sys.argv[1]
REPO = Path(__file__).resolve().parent.parent
SRC = REPO / "films" / slug
W = Path(sys.argv[sys.argv.index("--work") + 1]) if "--work" in sys.argv else Path("/home/claude/films") / slug
DRAFT = "--draft" in sys.argv
st = json.load(open(SRC / "story.json", encoding="utf-8"))
cut = json.load(open(SRC / "cut.json", encoding="utf-8")) if (SRC / "cut.json").exists() else {}
KEEP = set(cut.get("keep", []))
LAND = st.get("format", "landscape") == "landscape"
VW, VH = (1920, 1080) if LAND else (1080, 1920)
FPS, SR = 24, 44100
LEAD, GAP, TAIL = 0.30, 0.28, 0.42
FONTS = "/usr/share/fonts/truetype/google-fonts"
tmp = W / "tmp"; tmp.mkdir(parents=True, exist_ok=True); (W / "out").mkdir(exist_ok=True)
q = lambda x: round(x * FPS) / FPS


def ff(*a): subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, a)], check=True)
def probe(p): return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)]))
def ts(t): return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"


def pcm(p, a=0.0, d=None):
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{a:.3f}", "-i", str(p)] + (["-t", f"{d:.3f}"] if d else []) + ["-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, stdout=subprocess.PIPE).stdout, dtype=np.float32).copy()


def fade(x, i=0.02, o=0.05):
    n, m = min(len(x), int(i * SR)), min(len(x), int(o * SR))
    if n: x[:n] *= np.linspace(0, 1, n)
    if m: x[-m:] *= np.linspace(1, 0, m)
    return x


TAIL_WORDS = set("में भी से को का की के पर तक ने ही नहीं था थी थे है हैं गया गई गए".split())   # never open a caption line


def chunks(say, words, maxc):
    """Caption pieces with exact times: break at punctuation or at maxc characters."""
    toks = [t for t in say.split() if any(c.isalnum() or '\u0900' <= c <= '\u097f' and c != '।' for c in t)]
    if len(toks) != len(words):                       # engine split a token: spread evenly by characters
        a, b = words[0][0], words[-1][1]; tot = sum(len(t) for t in toks); acc = 0; words2 = []
        for t in toks: words2.append([a + (b - a) * acc / tot, a + (b - a) * (acc + len(t)) / tot, t]); acc += len(t)
        words = words2
    pairs = list(zip(toks, words)); width = lambda c: len(" ".join(x for x, _ in c))
    phrases, cur = [], []
    for t, w in pairs:                                # 1) break at sentence ends and pauses, and at commas once the phrase is long enough
        cur.append((t, w))
        if t[-1] in "।!?" or (t[-1] == ":" and width(cur) > 8) or t.endswith("...") or " ".join(x for x, _ in cur) in BREAKS or (t[-1] in ",;" and width(cur) > maxc * 0.3): phrases.append(cur); cur = []
    if cur: phrases.append(cur)
    out = []
    for c in phrases:                                 # 2) a phrase that is still too long is cut into even pieces, never leaving an orphan word
        while c:
            k = -(-width(c) // maxc)
            if k <= 1: out.append(c); break
            goal = width(c) / k; i = min(range(1, len(c)), key=lambda i: abs(width(c[:i]) - goal) + 9 * (c[i][0].strip('।,!?') in TAIL_WORDS | KEEP)); out.append(c[:i]); c = c[i:]
    merged = []
    for c in out:                                     # 3) a lone short word joins the piece before it when it fits
        if merged and len(c) == 1 and width(merged[-1] + c) <= maxc and merged[-1][-1][0][-1] not in "।!?": merged[-1] += c
        else: merged.append(c)
    return [(" ".join(t for t, _ in c), c[0][1][0], c[-1][1][1]) for c in merged]


def drone(total):
    """Very soft tanpura-like drone (Karplus-Strong plucks, own synthesis, no samples)."""
    n = int(total * SR) + SR; y = np.zeros(n); rng = np.random.default_rng(7)
    notes = [110.0, 146.83, 146.83, 73.42]; step = 1.35; cache = {}
    for f in set(notes):
        N = int(SR / f); L = int(5.5 * SR); buf = rng.uniform(-1, 1, N); buf = np.convolve(buf, np.ones(9) / 9, "same"); o = np.zeros(L)
        for i in range(0, L, N):
            m = min(N, L - i); o[i:i + m] = buf[:m]; buf = 0.4985 * (buf + np.roll(buf, 1))
        cache[f] = o * np.linspace(1, 0, L) ** 1.5
    t, k = 0.0, 0
    while t < total:
        i = int(t * SR); o = cache[notes[k % 4]]; m = min(len(o), n - i); y[i:i + m] += o[:m]; t += step; k += 1
    return (y / (np.abs(y).max() + 1e-9))[:int(total * SR)]


BREAKS = set(cut.get("breaks", []))          # phrases after which a caption line must end
MAXC = 38 if LAND else cut.get('maxc', 17)
order = cut.get("order") or [s["id"] for s in st["scenes"]]
scenes = {s["id"]: s for s in st["scenes"]}
voice, amb, events, segs, chapters = [], [], [], [], []
t = 0.0


def clip_path(c):
    c = str(c); p = W / "clips" / f"{c.zfill(2) if c.isdigit() else c}.mp4"
    return p


def picture(cp, t0, t1, d, o, name):
    src = (t1 or probe(cp)) - t0; fac = max(1.0, d / src)
    z = o.get("zoom", 1.0); vf = f"setpts={fac:.4f}*PTS,scale={VW}:{VH}:force_original_aspect_ratio=increase:flags=lanczos,crop={VW}:{VH}"
    if o.get("flip"): vf += ",hflip"
    if z != 1.0: vf += f",scale=iw*{z}:-2:flags=lanczos,crop={VW}:{VH}:(iw-{VW})*{o.get('zx', .5)}:(ih-{VH})*{o.get('zy', .5)}"
    if o.get("push"): vf += f",fps={FPS},scale={VW*2}:-2,zoompan=z='1+{o['push']}*on/{int(d*FPS)}':x='iw/2-iw/zoom/2':y='ih*{o.get('zy',.5)}-ih/zoom*{o.get('zy',.5)}':d=1:s={VW}x{VH}:fps={FPS}"
    vf += f",unsharp=5:5:{cut.get('sharp', 0.6)}:5:5:0.0" + ("," + o["grade"] if o.get("grade") else "") + (f",noise=alls={cut['grain']}:allf=t" if cut.get("grain") else "") + (("," + o["vf"]) if o.get("vf") else "")
    seg = tmp / f"{name}.mp4"
    ff("-ss", t0, "-i", cp, "-an", "-vf", vf + f",fps={FPS},tpad=stop_mode=clone:stop=4,format=yuv420p", "-frames:v", round(d * FPS), "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-video_track_timescale", "12288", seg)
    segs.append(seg); return fac


def say(name, line, at, style="Cap", mv=0, cd=0.0):
    words = json.load(open(W / "audio" / f"{name}.json", encoding="utf-8")); mp3 = W / "audio" / f"{name}.mp3"
    out, start, cutoff = [list(words[0])], max(0, words[0][0] - 0.05), 0.0; base = at - words[0][0]     # pauses over 1 s inside a line become 0.8 s
    for p, w in zip(words, words[1:]):
        if w[0] - p[1] > 1.0:
            voice.append((mp3, start, p[1] + 0.2 - start, base + start + 0.05 - cutoff)); start = w[0] - 0.08; cutoff += w[0] - p[1] - 0.8
        out.append([w[0] - cutoff, w[1] - cutoff, w[2]])
    voice.append((mp3, start, words[-1][1] + 0.17 - start, base + start + 0.05 - cutoff)); words = out; a, b = words[0][0], words[-1][1]
    for c, x, y in chunks(line["say"], words, MAXC): events.append([at + x - a + cd, at + y - a, c, style if style != "Cap" else ("Cap" if line["who"] == "narrator" else "Dlg"), mv])
    return b - a


# hook: cold open on the strongest shot with a spoken question
if st.get("hook"):
    h, hc = st["hook"], cut.get("hook", {}); wd = json.load(open(W / "audio/hook.json", encoding="utf-8")); L = wd[-1][1] - wd[0][0]
    d = q(L + 0.9); say("hook", h, 0.25, "Hook"); hs = hc.get("shots") or [hc]; used = 0; tw = sum(k.get("w", 1) for k in hs)
    for j, k in enumerate(hs):
        cp = clip_path(k.get("clip", h["scene"])); dd = q(d * k.get("w", 1) / tw) if j < len(hs) - 1 else q(d - used)
        picture(cp, k.get("t0", 2.5), k.get("t1"), dd, k, f"hook{j}"); amb.append((cp, k.get("t0", 2.5), dd, used, k.get("amb", 0.5), order[0])); used += dd
    t = d
title_at = t; scene_at = {"hook": 0.0}
for n, sid in enumerate(order):
    s, o = scenes[sid], cut.get("scenes", {}).get(str(sid), {})
    x = LEAD + (o.get("lead", 0)) + (1.9 if n == 0 and LAND else 0)
    for i, l in enumerate(s["lines"]):
        x += say(f"s{sid:02d}_{i + 1}", l, t + x, mv=o.get("mv", 0), cd=o.get("capdelay", 0.0) if i == 0 else 0.0) + GAP
    d = q(max(x - GAP + TAIL + o.get("tail", 0), o.get("min", 0)))
    shots = o.get("shots") or [o]; tw = sum(k.get("w", 1) for k in shots); used = 0
    for j, k in enumerate(shots):
        k = {**{a: b for a, b in o.items() if a not in ("shots", "t0", "t1", "zoom")}, **k}
        dd = q(d * k.get("w", 1) / tw) if j < len(shots) - 1 else q(d - used); cp = clip_path(k.get("clip", sid))
        picture(cp, k.get("t0", 0.0), k.get("t1"), dd, k, f"s{sid:02d}_{j}"); amb.append((cp, k.get("t0", 0.0), dd, t + used, k.get("amb", 0.22), sid)); used += dd
    scene_at[sid] = t
    if s.get("chapter"): chapters.append((t if chapters else 0.0, s["chapter"]))
    t += d
end_at = t; END = 0.0 if not LAND else cut.get("end", 7.0)
if END:
    cp = clip_path(cut.get("scenes", {}).get(str(order[-1]), {}).get("clip", order[-1]))
    picture(cp, cut.get("end_t0", max(0, probe(cp) - 2.5)), None, END, {**{k: v for k, v in cut.get("scenes", {}).get(str(order[-1]), {}).items() if k in ("zoom", "zx", "zy", "grade")}, "vf": "gblur=sigma=18,eq=brightness=-0.08"}, "end"); amb.append((cp, 0, 7.0, t, 0.18, order[-1])); t += END
total = t
# ---------- captions
events.sort()
for k in range(len(events)):
    nxt = events[k + 1][0] if k + 1 < len(events) else end_at
    events[k][1] = min(max(events[k][1] + 0.25, events[k][0] + 0.7), nxt - 0.02)
size, mv, hook, hmv = (cut.get("cap", 102), 50, 132, 80) if LAND else (128, 520, 175, 1180)
head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {VW}
PlayResY: {VH}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Poppins,{size},&H00FFFFFF,&H00FFFFFF,&H00101010,&H80000000,1,0,0,0,100,100,0,0,1,{5 if LAND else 10},2,2,90,90,{mv},1
Style: Dlg,Poppins,{size},&H008CE6FF,&H00FFFFFF,&H00101010,&H80000000,1,0,0,0,100,100,0,0,1,{5 if LAND else 10},2,2,90,90,{mv},1
Style: Hook,Poppins,{hook},&H0040D8FF,&H00FFFFFF,&H00101010,&H80000000,1,0,0,0,100,100,0,0,1,{8 if LAND else 11},4,2,80,80,{hmv},1
Style: Title,Poppins,{170 if LAND else 190},&H0040D8FF,&H00FFFFFF,&H00101010,&H80000000,1,0,0,0,100,100,0,0,1,11,5,5,60,60,0,1
Style: Sub,Poppins,{cut.get('sub', 84) if LAND else 70},&H00FFFFFF,&H00FFFFFF,&H00101010,&H80000000,1,0,0,0,100,100,0,0,1,5,2,5,60,60,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
L = [f"Dialogue: 0,{ts(a)},{ts(b)},{sty},,0,0,{m},,{{\\fad(40,40)}}{c}" for a, b, c, sty, m in events]
if LAND:
    L += [f"Dialogue: 2,{ts(title_at + .15)},{ts(title_at + 2.0)},Title,,0,0,0,,{{\\fad(200,250)\\pos({VW // 2},{int(VH * cut.get("title_y", .20))})}}{st['title']}",
          f"Dialogue: 2,{ts(title_at + .15)},{ts(title_at + 2.0)},Sub,,0,0,0,,{{\\fad(200,250)\\pos({VW // 2},{int(VH * cut.get("sub_y", cut.get("title_y", .20) + .15))})}}छोटी कहानी, बड़ी सीख",
          f"Dialogue: 2,{ts(end_at + .2)},{ts(total - .1)},Sub,,0,0,0,,{{\\fad(300,300)\\pos({VW // 2},{int(VH * .16)})\\fs{cut.get("end_size", cut.get("sub", 84))}}}कहानी अच्छी लगी? चैनल को Subscribe कीजिए"] + ([f"Dialogue: 2,{ts(end_at + .2)},{ts(total - .1)},Title,,0,0,0,,{{\\fad(300,300)\\pos({VW // 2},{int(VH * .5)})}}{cut['end_title']}"] if cut.get("end_title") else [])
(tmp / "caps.ass").write_text(head + "\n".join(L) + "\n", encoding="utf-8")
# ---------- sound (own pass)
N = int(total * SR); vo, am = np.zeros(N), np.zeros(N)
def put(buf, x, at): i = int(at * SR); m = min(len(x), N - i); buf[i:i + m] += x[:m]
lev = lambda x: np.sqrt(np.mean(x[np.abs(x) > 0.01] ** 2)) if (np.abs(x) > 0.01).any() else 1
for p, a, d, at in voice:
    x = fade(pcm(p, a, d).astype(float), 0.01, 0.06); put(vo, x * (0.12 / lev(x)), at - 0.05)
# The generator's own sound is NEVER used: most clips carry babbling voices (owner heard "a call centre", 31 Dec). Our own soft breeze instead.
def breeze(total):
    n = int(total * SR); rng = np.random.default_rng(11); f = np.fft.rfftfreq(n, 1 / SR); sp = np.fft.rfft(rng.standard_normal(n))
    x = np.fft.irfft(sp * np.where(f < 40, 0, 1 / np.sqrt(np.maximum(f, 40))) / (1 + (f / 650) ** 2), n); x /= np.sqrt(np.mean(x ** 2))
    k = np.interp(np.arange(n), np.arange(0, n + 3 * SR, 3 * SR), rng.uniform(0.45, 1.0, len(np.arange(0, n + 3 * SR, 3 * SR))))
    return x * k
am = breeze(total) * st.get("breeze", 0.011)
env = np.convolve(np.abs(vo), np.ones(SR // 5) / (SR // 5), "same"); duck = 1 - 0.6 * np.clip(env / 0.03, 0, 1)
lift = np.interp(np.arange(N) / SR, [end_at - .5, end_at + 1], [1, cut.get("end_music", 1.0)])
back = am * duck + drone(total) * st.get("drone", 0.022) * lift
for e in cut.get("sfx", []):                         # our own synthesised effects (tools/sfx.py), ducked under the voice
    import sfx
    x = sfx.make(e["name"], e.get("dur"), e.get("seed")); b = np.zeros(N); put(b, x * e.get("gain", 0.3), scene_at[e["scene"]] + e["at"]); back += b * (1 - e.get("duck", 0.6) * np.clip(env / 0.03, 0, 1))
mix = vo + back
mix[-int(1.2 * SR):] *= np.linspace(1, 0, int(1.2 * SR)); mix *= min(1, 0.95 / np.abs(mix).max())
with wave.open(str(tmp / "background_only.wav"), "wb") as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.clip(back, -1, 1) * 32767).astype("<i2").tobytes())
with wave.open(str(tmp / "mix.wav"), "wb") as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((mix * 32767).astype("<i2").tobytes())
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(tmp / "mix.wav"), "-af", "loudnorm=I=-14.5:TP=-2:LRA=11:print_format=json", "-f", "null", "-"], stderr=subprocess.PIPE, text=True).stderr
m = json.loads(r[r.rindex("{"):r.rindex("}") + 1])
ff("-i", tmp / "mix.wav", "-af", f"volume={-14.5 - float(m['input_i']):.2f}dB,alimiter=limit=0.82:attack=3:release=60:level=0", "-ar", SR, "-ac", 2, tmp / "final.wav")
# ---------- picture + mux
(tmp / "list.txt").write_text("".join(f"file '{s}'\n" for s in segs)); ff("-f", "concat", "-safe", 0, "-i", tmp / "list.txt", "-c", "copy", tmp / "joined.mp4")
out = W / "out" / f"{st['out']}.mp4"; br = cut.get("bitrate", "3600k" if LAND else "4200k")
ff("-i", tmp / "joined.mp4", "-i", tmp / "final.wav", "-filter_complex", f"[0:v]ass={tmp}/caps.ass:fontsdir={FONTS},fade=t=out:st={total - .6:.3f}:d=0.6[v]", "-map", "[v]", "-map", "1:a", "-t", f"{total:.3f}",
   "-c:v", "libx264", "-preset", "veryfast" if DRAFT else "medium", "-b:v", br, "-maxrate", f"{max(5500, int(br[:-1]) * 3 // 2)}k", "-bufsize", "12000k", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out)
json.dump([[round(a, 3), round(b, 3), c, s_] for a, b, c, s_, _ in events], open(W / "out/events.json", "w"), ensure_ascii=False)
srt = lambda t: f"{int(t // 3600):02d}:{int(t % 3600 // 60):02d}:{int(t % 60):02d},{int(t % 1 * 1000):03d}"
(W / "out/captions_hi.srt").write_text("".join(f"{i + 1}\n{srt(a)} --> {srt(b)}\n{c}\n\n" for i, (a, b, c, *_ ) in enumerate(events)), encoding="utf-8")
(W / "out/chapters.txt").write_text("".join(f"{round(a) // 60}:{round(a) % 60:02d} {c}\n" for a, c in chapters), encoding="utf-8")
print(out, f"{total:.2f}s", len(events), "captions, shortest", round(min(e[1] - e[0] for e in events), 2), "| scenes end", round(end_at, 1))
