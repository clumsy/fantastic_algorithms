import math, sys
sys.path.insert(0, "../tools")
from svg import SVG

S = 8
NOW = 20
TIMERS = {"A": 22, "B": 29, "C": 83, "D": 150}


def digits(t, n=3):
    return [t // S ** l % S for l in range(n)]


def level_of(t, now):
    for l in range(3):
        if t // S ** (l + 1) == now // S ** (l + 1):
            return l
    return 3


def wheel(s, cx, cy, r, now_slot, contents, title, r_in=None, highlight=None):
    r_in = r_in or r * 0.45
    for k in range(S):
        a0 = -math.pi / 2 + (k - 0.5) * 2 * math.pi / S
        a1 = a0 + 2 * math.pi / S
        p = lambda a, rr: (cx + rr * math.cos(a), cy + rr * math.sin(a))
        (x0, y0), (x1, y1), (x2, y2), (x3, y3) = p(a0, r), p(a1, r), p(a1, r_in), p(a0, r_in)
        col = "red" if k == now_slot else "blue" if highlight == k else "black"
        fill = "#ffeeee" if k == now_slot else "white"
        s.parts.append(f'<path d="M{x0:.1f},{y0:.1f} A{r},{r} 0 0 1 {x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f} '
                       f'A{r_in},{r_in} 0 0 0 {x3:.1f},{y3:.1f} Z" fill="{fill}" stroke="{col}" stroke-width="{2 if col != "black" else 1}"/>')
        am = (a0 + a1) / 2
        lx, ly = p(am, r + 12)
        s.text(lx, ly + 4, k, size=10, color="gray")
        if k in contents:
            tx, ty = p(am, (r + r_in) / 2)
            s.text(tx, ty + 5, contents[k], size=13, color="blue")
    s.text(cx, cy + 5, title, size=12, italic=True)


# 1. one wheel, delays below 8
s = SVG(300, 260)
contents = {(NOW + d) % S: n for n, d in [("A", 2), ("E", 5)]}
wheel(s, 150, 130, 100, NOW % S, contents, f"now = {NOW}")
s.save("img/single.svg")

# 2. three levels with the four timers
s = SVG(760, 300)
places = {}
for name, t in TIMERS.items():
    l = level_of(t, NOW)
    places.setdefault(l, {}).setdefault(digits(t)[l], []).append(name)
nd = digits(NOW)
for l in range(3):
    cx = 130 + l * 250
    wheel(s, cx, 140, 95, nd[l], {k: ",".join(v) for k, v in places.get(l, {}).items()},
          ["ticks", "×8", "×64"][l])
    s.text(cx, 272, f"level {l}: 1 slot = {S ** l} tick{'s' if l else ''}", size=13)
s.save("img/levels.svg")
print("now digits", nd, {n: (t, digits(t), level_of(t, NOW)) for n, t in TIMERS.items()})

# 3. the life of timer C (expiry 83 = digits 3, 2, 1)
rows = [(20, "start", 2, 1), (64, "level 2 slot 1 opens", 1, 2), (80, "level 1 slot 2 opens", 0, 3), (83, "level 0 slot 3: fires", None, None)]
CWs = [70, 200, 70, 60]
hdr = ["now", "event", "level", "slot"]
s = SVG(sum(CWs) + 30, 30 + 26 * (len(rows) + 1))
x = 15
for c, h in enumerate(hdr):
    s.text(x + CWs[c] / 2, 24, h, italic=True, size=14)
    x += CWs[c]
s.line(15, 32, 15 + sum(CWs), 32, arrow=False)
for r, (now, ev, lvl, slot) in enumerate(rows):
    x, y = 15, 30 + 26 * (r + 1)
    for c, val in enumerate([now, ev, "–" if lvl is None else lvl, "–" if slot is None else slot]):
        s.text(x + CWs[c] / 2, y + 12, val, size=14, color="red" if r == len(rows) - 1 else "black")
        x += CWs[c]
s.save("img/life.svg")
