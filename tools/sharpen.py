"""sharpen.py in.mp4 out.mp4 [seconds]   864x480 -> 1920x1080 (portrait: 480x864 -> 1080x1920) with Real-ESRGAN's small photo/video model (realesr-general-x4v3), CPU only."""
import subprocess, sys, time
import numpy as np, torch
from torch import nn
d = [int(x) for x in subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", sys.argv[1]], text=True).strip().strip(",").split(",")]
W, H, FIT = (864, 480, "scale=1944:1080:flags=lanczos,crop=1920:1080") if d[0] > d[1] else (480, 864, "scale=1080:1944:flags=lanczos,crop=1080:1920")


class Net(nn.Module):
    """SRVGGNetCompact as in Real-ESRGAN: 32 conv layers, 64 features, x4."""
    def __init__(s):
        super().__init__()
        b = [nn.Conv2d(3, 64, 3, 1, 1), nn.PReLU(64)]
        for _ in range(32): b += [nn.Conv2d(64, 64, 3, 1, 1), nn.PReLU(64)]
        s.body = nn.ModuleList(b + [nn.Conv2d(64, 48, 3, 1, 1)])
        s.up = nn.PixelShuffle(4)

    def forward(s, x):
        o = x
        for m in s.body: o = m(o)
        return s.up(o) + nn.functional.interpolate(x, scale_factor=4, mode="nearest")


a, b = (torch.load(f"/tmp/w/{n}.pth", map_location="cpu", weights_only=True)["params"] for n in ("realesr-general-x4v3", "realesr-general-wdn-x4v3"))
net = Net(); net.load_state_dict({k: 0.5 * a[k] + 0.5 * b[k] for k in a}); net.eval()
src, out = sys.argv[1:3]; lim = ["-t", sys.argv[3]] if len(sys.argv) > 3 else []
r = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, *lim, "-an", "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
w = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W*4}x{H*4}", "-r", "24", "-i", "-", "-vf", FIT + ",format=yuv420p", "-c:v", "libx264", "-crf", "17", "-preset", "medium", out], stdin=subprocess.PIPE)
n, t = 0, time.time()
with torch.inference_mode():
    while len(f := r.stdout.read(W * H * 3)) == W * H * 3:
        x = torch.from_numpy(np.frombuffer(f, np.uint8).copy()).view(1, H, W, 3).permute(0, 3, 1, 2).float() / 255
        y = (net(x).clamp(0, 1)[0].permute(1, 2, 0) * 255).round().byte().numpy(); w.stdin.write(y.tobytes()); n += 1
w.stdin.close(); w.wait(); print(src, n, "frames", round((time.time() - t) / max(n, 1), 2), "s per frame")
