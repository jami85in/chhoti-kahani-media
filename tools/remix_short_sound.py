"""Rebuild a Short's sound without clips that contain generated speech; keep the finished picture as it is."""
import subprocess, sys, re, shutil
from pathlib import Path
sys.path.insert(0, "/home/claude/chhoti-kahani-media/tools")
n = int(sys.argv[1]); root = Path(f"/home/claude/fable{n}"); src = (root / "assemble.py").read_text(encoding="utf-8")
name = re.search(r'"?(?:out/)?([A-Za-z_]+\.mp4)"', src[src.index("out = ROOT"):]).group(1); final = root / "out" / name; keep = root / "out" / (Path(name).stem + "_before_sound_fix.mp4")
if not keep.exists(): shutil.copy(final, keep)
s = src.replace("for (p, a, d, at, vol) in amb:", "from voicecheck import share\n    seen = {}\n    for (p, a, d, at, vol) in amb:\n        seen.setdefault(str(p), share(p)); bad = seen[str(p)] > 0.01\n        if bad: print('muted', Path(p).name, 'at', round(at, 2), f'{seen[str(p)]:.0%}'); vol = 0")
s = s.replace('anullsrc=r=44100:cl=stereo,atrim', 'anoisesrc=r=44100:c=pink:a=0.03:s=7,lowpass=f=1400,aformat=channel_layouts=stereo,atrim')
i = s.index("out = ROOT"); j = s.index("\n", i); s = s[:i] + f'out = ROOT / "out/tmp_sound.mp4"' + s[j:]
s = s.replace('"-b:v", "4200k"', '"-preset", "ultrafast", "-b:v", "1000k"')
s = "import sys\nsys.path.insert(0, '/home/claude/chhoti-kahani-media/tools')\n" + s.replace("Path(__file__).resolve().parent", f"Path('{root}')").replace("Path(__file__).parent", f"Path('{root}')")
t = root / "assemble_soundfix.py"; t.write_text(s, encoding="utf-8")
subprocess.run([sys.executable, str(t)], check=True, cwd=root)
d = lambda p: float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)]))
a, b = d(keep), d(root / "out/tmp_sound.mp4"); print(n, name, "old", round(a, 2), "new", round(b, 2)); assert abs(a - b) < 0.06
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(keep), "-i", str(root / "out/tmp_sound.mp4"), "-map", "0:v", "-map", "1:a", "-c", "copy", "-movflags", "+faststart", str(final)], check=True)
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(final), "-af", "ebur128=peak=true", "-f", "null", "-"], stderr=subprocess.PIPE, text=True).stderr
print("  ", re.findall(r"I:\s+(-[\d.]+) LUFS", r)[-1], "LUFS, peak", re.findall(r"Peak:\s+(-?[\d.]+)", r)[-1])
