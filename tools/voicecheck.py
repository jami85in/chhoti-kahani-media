#!/usr/bin/env python3
"""voicecheck.py clip.mp4 ...   share of each clip's own sound that a speech detector (Silero VAD, ONNX) calls speech."""
import subprocess, sys
from pathlib import Path
import numpy as np, onnxruntime as ort
S = ort.InferenceSession("/home/claude/tools_ext/silero_vad.onnx", providers=["CPUExecutionProvider"])


def share(p):
    """Share (0..1) of the file's sound that is speech."""
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-vn", "-ac", "1", "-ar", "16000", "-af", "loudnorm=I=-20", "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout, np.float32)
    st, ctx, pr = np.zeros((2, 1, 128), np.float32), np.zeros((1, 64), np.float32), []
    for i in range(0, len(x) - 511, 512):
        c = np.concatenate([ctx, x[None, i:i + 512]], 1); o, st = S.run(None, {"input": c, "state": st, "sr": np.array(16000, np.int64)}); ctx = c[:, -64:]; pr.append(float(o[0, 0]))
    return float((np.array(pr or [0]) > .5).mean())


if __name__ == "__main__":
    for p in sys.argv[1:]:
        v = share(p); print(f"{Path(p).stem:6s} speech {100 * v:5.1f}%" + ("   <-- do not use its sound" if v > .01 else ""))
