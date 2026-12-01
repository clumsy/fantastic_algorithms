import math, sys
sys.path.insert(0, "../tools")
from svg import SVG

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
W, H, L, B = 560, 260, 60, 44
s = SVG(W, H)
px = lambda n: L + (math.log10(n) - 1) / 6 * (W - L - 20)
py = lambda e: H - B - (math.log10(max(e, 1e-17)) + 17) / 9 * (H - B - 20)
s.line(L, H - B, W - 10, H - B, arrow=False); s.line(L, H - B, L, 14, arrow=False)
for e in range(1, 8):
    s.text(px(10 ** e), H - B + 18, f"10^{e}", size=11)
for e in [-16, -13, -10]:
    s.text(L - 6, py(10 ** e) + 4, f"1e{e}", size=11, anchor="end")
s.text((L + W) / 2, H - 6, "number of terms (each 0.1)", size=13, italic=True)
s.text(L + 6, 12, "relative error of the sum", size=13, italic=True, anchor="start")
for data, col, label, at in [(naive, "red", "naive", -9), (kahan, "blue", "Kahan", -16)]:
    s.path("M" + " L".join(f"{px(n):.1f},{py(e):.1f}" for n, e in zip(ns, data)), color=col, arrow=False, sw=1.5)
    s.text(px(ns[-1]) - 4, py(10 ** at) - 6, label, color=col, size=13, anchor="end")
s.save("img/error.svg")
print("naive at 1e7", naive[-1], "kahan", kahan[-1])
