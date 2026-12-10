"""The butterfly network of an 8-point FFT: inputs in bit-reversed order, three stages of butterflies."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG
N = 8
rev = [int(f"{i:03b}"[::-1], 2) for i in range(N)]
X0, Y0, DX, DY = 70, 30, 150, 40
s = SVG(X0 + 3 * DX + 120, Y0 + N * DY + 30)
for i in range(N):
    s.text(X0 - 14, Y0 + i * DY + 5, f"a{rev[i]}", anchor="end", size=13, italic=True)
    s.text(X0 + 3 * DX + 14, Y0 + i * DY + 5, f"A{i}", anchor="start", size=13, italic=True)
COL = ["blue", "red", "#2a8a2a"]
for st in range(3):
    half = 1 << st
    x1, x2 = X0 + st * DX, X0 + (st + 1) * DX
    for i in range(N):
        s.line(x1, Y0 + i * DY, x2, Y0 + i * DY, color="#cccccc", arrow=False)
    for blk in range(0, N, 2 * half):
        for k in range(half):
            a, b = blk + k, blk + k + half
            s.line(x1, Y0 + a * DY, x2, Y0 + b * DY, color=COL[st], arrow=False)
            s.line(x1, Y0 + b * DY, x2, Y0 + a * DY, color=COL[st], arrow=False)
            if k == 0 and blk == 0: s.text((x1 + x2) / 2, Y0 + N * DY, f"stage {st + 1}: size {2 * half}", size=11, color=COL[st])
for st in range(4):
    for i in range(N):
        s.circle(X0 + st * DX, Y0 + i * DY, 3, stroke="black", fill="black")
s.save("img/butterfly.svg")

# spectrum: 256 samples of 3 cos(2 pi 20 t / 256) + cos(2 pi 45 t / 256 + 1) plus uniform noise, and the
# magnitude of its DFT, |X[f]| for f = 0 .. 128, computed directly; the two tones stand at bins 20 and 45 with
# heights n a / 2 = 384 and 128 above a noise floor
import math, random
rnd = random.Random(7)
n = 256
x = [3 * math.cos(2 * math.pi * 20 * t / n) + math.cos(2 * math.pi * 45 * t / n + 1) + 2 * (rnd.random() * 2 - 1) for t in range(n)]
mag = []
for f in range(n // 2 + 1):
    re = sum(x[t] * math.cos(2 * math.pi * f * t / n) for t in range(n)); im = -sum(x[t] * math.sin(2 * math.pi * f * t / n) for t in range(n))
    mag.append(math.hypot(re, im))
assert max(range(len(mag)), key=lambda f: mag[f]) == 20 and abs(mag[20] - 384) < 40 and abs(mag[45] - 128) < 40
s = SVG(660, 260)
X0, W = 40, 270
s.text(X0 + W / 2, 18, "signal: two tones and noise, 256 samples", size=12, color="gray")
lo, hi = min(x), max(x)
s.path("M" + " L".join(f"{X0 + W * t / (n - 1):.1f},{130 - 90 * (v - lo) / (hi - lo) + 45:.1f}" for t, v in enumerate(x)), color="black", arrow=False)
s.line(X0, 220, X0 + W, 220, color="gray", arrow=False)
s.text(X0 + W / 2, 240, "time t", size=11, color="gray")
X1 = 360
s.text(X1 + W / 2, 18, "|X[f]|: the tones stand out of the noise", size=12, color="gray")
for f, v in enumerate(mag):
    xx = X1 + W * f / (n // 2); h = 180 * v / max(mag)
    s.line(xx, 220, xx, 220 - h, color="red" if f in (20, 45) else "blue", arrow=False, sw=2 if f in (20, 45) else 1)
for f, lab in ((20, "f = 20"), (45, "f = 45")):
    s.text(X1 + W * f / (n // 2) + 6, 220 - 180 * mag[f] / max(mag) + 4, lab, size=11, color="red", anchor="start")
s.line(X1, 220, X1 + W, 220, color="gray", arrow=False)
s.text(X1 + W / 2, 240, "frequency bin f, 0 to n/2", size=11, color="gray")
s.save("img/spectrum.svg")
