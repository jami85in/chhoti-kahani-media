#!/usr/bin/env python3
"""voicecheck.py clip.mp4 ...   share of each clip's own sound that a speech detector (Silero VAD, ONNX) calls speech."""
import subprocess, sys
from pathlib import Path
import numpy as np, onnxruntime as ort
S = ort.InferenceSession("/home/claude/tools_ext/silero_vad.onnx", providers=["CPUExecutionProvider"])
for p in sys.argv[1:]:
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-vn", "-ac", "1", "-ar", "16000", "-af", "loudnorm=I=-20", "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout, np.float32)
    st, ctx, pr = np.zeros((2, 1, 128), np.float32), np.zeros((1, 64), np.float32), []
    x = x[: len(x) // 512 * 512] if len(x) >= 512 else x
    for i in range(0, len(x) - 511, 512):
        c = np.concatenate([ctx, x[None, i:i + 512]], 1); o, st = S.run(None, {"input": c, "state": st, "sr": np.array(16000, np.int64)}); ctx = c[:, -64:]; pr.append(float(o[0, 0]))
    pr = np.array(pr or [0]); print(f"{Path(p).stem:5s} speech {100 * (pr > .5).mean():5.1f}%  max {pr.max():.2f}" + ("   <-- mute" if (pr > .5).mean() > .03 else ""))
