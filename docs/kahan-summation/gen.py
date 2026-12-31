"""error: how far off the sum of many 0.1 is, simply added and with the crumbs put back."""
import math, sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

# error of summing 0.1 n times, against the exactly rounded sum (math.fsum)
ns = [int(10 ** (e / 4)) for e in range(4, 29)]
naive, kahan = [], []
for n in ns:
    exact = math.fsum([0.1] * n)
    s, t, c = 0.0, 0.0, 0.0
    for _ in range(n):
        s += 0.1
        y = 0.1 - c; tt = t + y; c = (tt - t) - y; t = tt
    naive.append(abs(s - exact) / exact); kahan.append(abs(t - exact) / exact)
assert max(kahan) == 0 and naive[-1] > 1e-11
W, H, L, B = 560, 300, 74, 62
s = SVG(W, H)
px = lambda n: L + (math.log10(n) - 1) / 6 * (W - L - 24)
py = lambda e: H - B - (math.log10(max(e, 1e-17)) + 17) / 8 * (H - B - 20)
s.line(L, H - B, W - 10, H - B, color="gray", arrow=False); s.line(L, H - B, L, 12, color="gray", arrow=False)
for e, t in ((1, "10"), (3, "1,000"), (5, "100,000"), (7, "10,000,000")): s.text(px(10 ** e), H - B + 22, Plain(t), size=16, color="gray", anchor="end" if e == 7 else "middle")
s.text(L - 8, H - B + 5, Plain("0"), size=16, color="gray", anchor="end")
for e in (-15, -12, -9): s.text(L - 8, py(10 ** e) + 5, Plain(f"1e\u2212{-e}"), size=16, color="gray", anchor="end")
s.text((L + W) / 2, H - 10, Plain("how many times 0.1 is added"), size=17)
for data, col in ((naive, "darkorange"), (kahan, "blue")): s.path("M" + " L".join(f"{px(n):.1f},{py(e):.1f}" for n, e in zip(ns, data)), color=col, arrow=False, sw=3)
s.text(px(10 ** 4.2), py(10 ** -11.2), Plain("simply added"), size=18, color="darkorange", anchor="end"); s.text(px(10 ** 6.9), H - B - 12, Plain("with the crumbs"), size=18, color="blue", anchor="end")
s.save("img/error.svg")
