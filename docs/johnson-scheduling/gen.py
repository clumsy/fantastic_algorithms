"""gantt: the five loads in the order of the list and in the best order, washing above and drying below."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

LOADS = [("shirts", 60, 20), ("towels", 30, 60), ("jeans", 40, 50), ("wool", 50, 10), ("bedding", 50, 40)]
COL = {"shirts": "#dde6ff", "towels": "#ffe2d9", "jeans": "#cfd8e6", "wool": "#f3e3f5", "bedding": "#fff2cc"}


def plan(order):
    a = b = 0; out = []
    for n, w, d in order:
        sa = a; a += w; sb = max(b, a); b = sb + d; out.append((n, sa, a, sb, b))
    return out, b


front = sorted((x for x in LOADS if x[1] <= x[2]), key=lambda x: x[1])
best = front + sorted((x for x in LOADS if x[1] > x[2]), key=lambda x: -x[2])
assert [x[0] for x in best] == ["towels", "jeans", "bedding", "shirts", "wool"] and plan(LOADS)[1] == 270 and plan(best)[1] == 240
U, X0, H = 1.9, 52, 30
s = SVG(X0 + 270 * U + 16, 250)
for k, (order, title) in enumerate(((LOADS, "in the order of the list"), (best, "in the best order"))):
    P, end = plan(order); y0 = 26 + k * 124
    s.text(X0, y0 - 8, Plain(f"{title}: {end} minutes"), size=17, anchor="start", color="gray" if k == 0 else "blue")
    for m, name in enumerate(("wash", "dry")):
        y = y0 + m * (H + 6)
        s.text(X0 - 8, y + 20, Plain(name), size=16, color="gray", anchor="end")
        s.line(X0, y + H, X0 + 270 * U, y + H, color="#dddddd", arrow=False)
        for n, sa, ea, sb, eb in P:
            a, b = (sa, ea) if m == 0 else (sb, eb)
            s.rect(X0 + a * U, y, (b - a) * U, H, fill=COL[n], sw=1.2)
            if b - a >= 30: s.text(X0 + (a + b) / 2 * U, y + 20, Plain(n), size=15)
    s.line(X0 + end * U, y0 - 4, X0 + end * U, y0 + 2 * H + 12, color="darkorange", dash=True, arrow=False, sw=2.4)
s.save("img/gantt.svg")
