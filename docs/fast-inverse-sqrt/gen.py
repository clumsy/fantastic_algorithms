import math, struct, sys
sys.path.insert(0, "../tools")
from svg import SVG

bits = lambda x: struct.unpack("<I", struct.pack("<f", x))[0]
flt = lambda i: struct.unpack("<f", struct.pack("<I", i & 0xFFFFFFFF))[0]
W, H, L, B = 560, 250, 60, 40
# 1. the integer view of a float is a scaled, shifted log2
s = SVG(W, H)
xs = [2 ** (e / 20) for e in range(-80, 81)]
px = lambda x: L + (math.log2(x) + 4) / 8 * (W - L - 20)
lo, hi = bits(2 ** -4), bits(2 ** 4)
py = lambda i: H - B - (i - lo) / (hi - lo) * (H - B - 20)
s.line(L, H - B, W - 10, H - B, arrow=False); s.line(L, H - B, L, 14, arrow=False)
s.path("M" + " L".join(f"{px(x):.1f},{py(bits(x)):.1f}" for x in xs), color="blue", arrow=False, sw=1.5)
s.path("M" + " L".join(f"{px(x):.1f},{py((math.log2(x) + 127) * 2 ** 23):.1f}" for x in xs), color="red", arrow=False, dash=True)
for e in range(-4, 5, 2):
    s.text(px(2 ** e), H - B + 18, f"2^{e}", size=11)
s.text((L + W) / 2, H - 6, "x (log scale)", size=13, italic=True)
s.text(L + 6, 12, "bits of x read as an integer (blue) and 2²³ (log₂ x + 127) (red)", size=12, italic=True, anchor="start")
s.save("img/log.svg")
# 2. relative error of the initial guess and after one Newton step over [1, 4)
s = SVG(W, H)
xs = [1 + 3 * i / 600 for i in range(601)]
guess = lambda x: flt(0x5F3759DF - (bits(x) >> 1))
e0 = [guess(x) * math.sqrt(x) - 1 for x in xs]
e1 = [(lambda y: y * (1.5 - 0.5 * x * y * y))(guess(x)) * math.sqrt(x) - 1 for x in xs]
px = lambda x: L + (x - 1) / 3 * (W - L - 20)
py = lambda e: H - B - (e + 0.04) / 0.08 * (H - B - 20)
s.line(L, py(0), W - 10, py(0), color="gray", arrow=False, dash=True)
s.line(L, H - B, L, 14, arrow=False)
s.path("M" + " L".join(f"{px(x):.1f},{py(e):.1f}" for x, e in zip(xs, e0)), color="red", arrow=False, sw=1.5)
s.path("M" + " L".join(f"{px(x):.1f},{py(e):.1f}" for x, e in zip(xs, e1)), color="blue", arrow=False, sw=1.5)
for x in [1, 2, 3, 4]:
    s.text(px(x), H - B + 18, x, size=12)
for e in [-0.03, 0, 0.03]:
    s.text(L - 6, py(e) + 4, f"{e:g}", size=11, anchor="end")
s.text(px(2.5), py(-0.03), "initial guess (within ±0.035)", color="red", size=13)
s.text(px(2.4), py(0.009), "after one Newton step (within ±0.0018)", color="blue", size=13)
s.text((L + W) / 2, H - 6, "x", size=13, italic=True)
s.save("img/error.svg")
print("max e0", max(abs(e) for e in e0), "max e1", max(abs(e) for e in e1))
