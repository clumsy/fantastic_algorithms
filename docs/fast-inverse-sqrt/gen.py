"""log: what the bits of a number say when read as one whole number, against the number of twos in it. error: how far off the first guess
is, and the result after one step."""
import math, struct, sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

bits = lambda x: struct.unpack("<I", struct.pack("<f", x))[0]
flt = lambda i: struct.unpack("<f", struct.pack("<I", i & 0xFFFFFFFF))[0]
W, H, L, B = 560, 300, 62, 40
s = SVG(W, H)
xs = [1 + k / 40 for k in range(281)]
px = lambda x: L + (x - 1) / 7 * (W - L - 20)
py = lambda v: H - B - v / 3.1 * (H - B - 12)
s.line(L, H - B, W - 8, H - B, color="gray", arrow=False); s.line(L, H - B, L, 8, color="gray", arrow=False)
s.path("M" + " L".join(f"{px(x):.1f},{py(math.log2(x)):.1f}" for x in xs), color="darkorange", arrow=False, dash=True, sw=2.4)
s.path("M" + " L".join(f"{px(x):.1f},{py(bits(x) / 2 ** 23 - 127):.1f}" for x in xs), color="blue", arrow=False, sw=2.4)
for x in (1, 2, 4, 8): s.circle(px(x), py(math.log2(x)), 5, fill="blue", stroke="blue"); s.text(px(x), H - 14, Plain(str(x)), size=19, color="gray")
for v in range(4): s.text(L - 14, py(v) + 6, Plain(str(v)), size=19, color="gray", anchor="end")
s.text(L + 12, py(2.4), Plain("number of twos"), size=19, color="darkorange", anchor="start"); s.text(px(5.4), py(1.7), Plain("what the bits say"), size=19, color="blue", anchor="start")
s.save("img/log.svg")

xs = [1 + 3 * i / 600 for i in range(601)]
guess = lambda x: flt(0x5F3759DF - (bits(x) >> 1))
e0 = [100 * (guess(x) * math.sqrt(x) - 1) for x in xs]
e1 = [100 * ((lambda y: y * (1.5 - 0.5 * x * y * y))(guess(x)) * math.sqrt(x) - 1) for x in xs]
assert 3.3 < max(map(abs, e0)) < 3.5 and max(map(abs, e1)) < 0.18 and abs(flt(0x5F400000 - (bits(3.0) >> 1)) - 0.625) < 1e-6
s = SVG(W, H)
px = lambda x: L + (x - 1) / 3 * (W - L - 20)
py = lambda e: H - B - (e + 4) / 8 * (H - B - 12)
s.line(L, H - B, W - 8, H - B, color="gray", arrow=False); s.line(L, H - B, L, 8, color="gray", arrow=False)
s.path("M" + " L".join(f"{px(x):.1f},{py(e):.1f}" for x, e in zip(xs, e0)), color="darkorange", arrow=False, sw=2.4)
s.path("M" + " L".join(f"{px(x):.1f},{py(e):.1f}" for x, e in zip(xs, e1)), color="blue", arrow=False, sw=3)
for x in (1, 2, 3, 4): s.text(px(x), H - 14, Plain(str(x)), size=19, color="gray")
for e in (-3, 0, 3): s.text(L - 10, py(e) + 6, Plain(f"{e} %".replace("-", "\u2212")), size=17, color="gray", anchor="end")
s.text(px(3.15), py(2.9), Plain("first guess"), size=19, color="darkorange", anchor="start"); s.text(px(1.9), py(-1.1), Plain("after one step"), size=19, color="blue", anchor="start")
s.save("img/error.svg")
