"""Shorts 2 and 4 (assemble2.py): same picture, narration + own breeze + own drone only. usage: remix_old_short.py N"""
import subprocess, sys, re, shutil
from pathlib import Path
n = int(sys.argv[1]); root = Path(f"/home/claude/fable{n}")
name = {2: "Bandar_aur_Magarmachh.mp4", 4: "Neela_Siyar.mp4"}[n]; final = root / "out" / name; keep = root / "out" / (final.stem + "_before_sound_fix.mp4")
if not keep.exists(): shutil.copy(final, keep)
s = (root / "assemble2.py").read_text(encoding="utf-8")
if n == 2:
    a = s.count("[0:a]volume=0.22") + s.count("[0:a]volume=0.20") + s.count("[1:a]volume=0.20"); assert a == 3, a
    s = s.replace("[0:a]volume=0.22", "[0:a]volume=0").replace("[0:a]volume=0.20", "[0:a]volume=0").replace("[1:a]volume=0.20", "[1:a]volume=0")
else:
    assert "for (p, a, d, at, vol) in amb:" in s or 'f"volume={vol},' in s; s = s.replace('f"volume={vol},', 'f"volume=0,')
i = s.index("    out = ROOT"); j = s.index("\n", i); s = s[:i] + '    out = ROOT / "out/tmp_sound.mp4"' + s[j:]
s = s.replace('"work"', '"work_sf"').replace('"work2"', '"work_sf"')
t = root / "assemble_soundfix.py"; t.write_text(s, encoding="utf-8"); (root / "work_sf").mkdir(exist_ok=True)
subprocess.run([sys.executable, str(t)], check=True, cwd=root)
d = lambda p: float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)]))
a, b = d(keep), d(root / "out/tmp_sound.mp4"); print(n, name, "old", round(a, 2), "new", round(b, 2)); assert abs(a - b) < 0.06
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(keep), "-i", str(root / "out/tmp_sound.mp4"), "-stream_loop", "-1", "-i", "/home/claude/remix/drone.wav", "-filter_complex",
  f"anoisesrc=r=44100:c=pink:a=0.02:s=7:d={a:.2f},lowpass=f=1400,aformat=channel_layouts=stereo[w];[2:a]atrim=0:{a:.2f},volume='if(lt(t,1.9),0.30,0.06)':eval=frame,aformat=channel_layouts=stereo,afade=t=out:st={a-0.8:.2f}:d=0.8[d];[1:a][d][w]amix=inputs=3:normalize=0:duration=first,alimiter=limit=0.79:level=0[o]",
  "-map", "0:v", "-map", "[o]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(final)], check=True)
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(final), "-af", "ebur128=peak=true", "-f", "null", "-"], stderr=subprocess.PIPE, text=True).stderr
print("  ", re.findall(r"I:\s+(-[\d.]+) LUFS", r)[-1], "LUFS, peak", re.findall(r"Peak:\s+(-?[\d.]+)", r)[-1])
