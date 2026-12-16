"""calipers: the example hexagon with its width (the narrowest strip, flush against one edge) and its least-area
bounding rectangle, also flush against an edge; the pointers for that edge are marked."""
import math, sys
sys.path.insert(0, "../tools")
from svg import SVG

H = [(0, 7), (3, 3), (8, 2), (11, 7), (7, 9), (1, 9)]
h = len(H)
sub = lambda a, b: (a[0] - b[0], a[1] - b[1])
dot = lambda a, b: a[0] * b[0] + a[1] * b[1]
cross = lambda a, b: a[0] * b[1] - a[1] * b[0]
assert len(H) == 6 and all(cross(sub(H[(i + 1) % h], H[i]), sub(H[(i + 2) % h], H[(i + 1) % h])) > 0 for i in range(h))
rows = []
for i in range(h):
    a = H[i]; e = sub(H[(i + 1) % h], a); L = math.hypot(*e)
    hts = [cross(e, sub(p, a)) / L for p in H]; prs = [dot(e, sub(p, a)) / L for p in H]
    rows.append(dict(i=i, height=max(hts), top=hts.index(max(hts)), lo=min(prs), hi=max(prs), left=prs.index(min(prs)), right=prs.index(max(prs))))
W = min(rows, key=lambda r: r["height"]); A = min(rows, key=lambda r: r["height"] * (r["hi"] - r["lo"]))
assert W["i"] != A["i"]
area = A["height"] * (A["hi"] - A["lo"])
S, X0, Y0 = 22, 40, 270
X = lambda p: X0 + p[0] * S; Y = lambda p: Y0 - p[1] * S
s = SVG(640, 330)
for panel, r, title, col in ((0, W, f"width {W['height']:.2f}", "blue"), (1, A, f"least area {area:.1f}", "red")):
    ox = panel * 320
    a = H[r["i"]]; e = sub(H[(r["i"] + 1) % h], a); L = math.hypot(*e); u = (e[0] / L, e[1] / L); n = (-u[1], u[0])
    at = lambda sv, tv: (a[0] + sv * u[0] + tv * n[0], a[1] + sv * u[1] + tv * n[1])
    if panel == 0:
        for tv in (0, r["height"]):
            p, q = at(r["lo"] - 1.5, tv), at(r["hi"] + 1.5, tv)
            s.line(X(p) + ox, Y(p), X(q) + ox, Y(q), color=col, arrow=False, sw=1.5, dash=True)
    else:
        c = [at(r["lo"], 0), at(r["hi"], 0), at(r["hi"], r["height"]), at(r["lo"], r["height"])]
        s.parts.append('<path d="M' + " L".join(f"{X(p) + ox:.1f},{Y(p):.1f}" for p in c) + f' Z" fill="none" stroke="{col}" stroke-width="1.5" stroke-dasharray="5,2"/>')
    d = "M" + " L".join(f"{X(p) + ox},{Y(p)}" for p in H) + " Z"
    s.parts.append(f'<path d="{d}" fill="#eef2ff" stroke="black" stroke-width="2"/>')
    p, q = H[r["i"]], H[(r["i"] + 1) % h]
    s.line(X(p) + ox, Y(p), X(q) + ox, Y(q), color=col, arrow=False, sw=3.5)
    for k, pt in enumerate(H):
        s.circle(X(pt) + ox, Y(pt), 4, stroke="black", fill="black")
    tp = H[r["top"]]
    s.circle(X(tp) + ox, Y(tp), 8, stroke=col, sw=2)
    s.text(ox + 160, 324, title, size=17, color=col)
s.save("img/calipers.svg")
print("width", W, "area", A, area)
