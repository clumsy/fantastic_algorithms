"""search: eight stations and the way to 21. insert: the same railway after station 20 has been built with two floors."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

STATIONS = [(3, 2), (7, 1), (9, 4), (12, 1), (19, 3), (21, 1), (25, 2), (26, 1)]
CW, CH = 30, 30


def draw(stations, name, ride=(), change=(), new=None):
    cols = [("start", 4)] + stations + [("end", 4)]; n = len(cols); step = 548 / n if n > 10 else 54.6
    s = SVG(n * step + 6, 4 * CH + 40); X = lambda c: 4 + c * step + (step - CW) / 2; Y = lambda l: 6 + (4 - l) * CH
    for c, (k, h) in enumerate(cols):
        for l in range(1, h + 1): s.rect(X(c), Y(l), CW, CH, stroke="blue" if k == new else "black", fill="#eeeeee" if c in (0, n - 1) else "#dde6ff" if k == new else "white", sw=1.6)
        s.text(X(c) + CW / 2, Y(0) + 24, Plain(str(k)), size=18, color="blue" if k == new else "gray" if c in (0, n - 1) else "black")
    for c in range(n - 1):
        for l in range(1, cols[c][1] + 1):
            d = next(d for d in range(c + 1, n) if cols[d][1] >= l); a, b = cols[c][0], cols[d][0]
            hot = (a, b, l) in ride; fresh = new in (a, b)
            s.line(X(c) + CW / 2 + 4, Y(l) + CH / 2, X(d) - 1, Y(l) + CH / 2, color="darkorange" if hot else "blue" if fresh else "#999999", sw=3 if hot else 2.4 if fresh else 1.3)
    for k, l in change: c = [x[0] for x in cols].index(k); s.line(X(c) + CW / 2 - 6, Y(l) + CH / 2, X(c) + CW / 2 - 6, Y(l - 1) + CH / 2 + 2, color="darkorange", sw=3)
    s.save(f"img/{name}.svg")


def way(goal):
    cols = [("start", 4)] + STATIONS; c, l, ride, change = 0, 4, [], []
    while l:
        d = next((d for d in range(c + 1, len(cols)) if cols[d][1] >= l), None)
        if d and cols[d][0] <= goal: ride.append((cols[c][0], cols[d][0], l)); c = d
        if cols[c][0] == goal: return ride, change
        if not d or cols[d][0] > goal: change.append((cols[c][0], l)); l -= 1


ride, change = way(21)
assert ride == [("start", 9, 4), (9, 19, 3), (19, 21, 1)] and change == [(9, 4), (19, 3), (19, 2)]
draw(STATIONS, "search", ride, change)
draw(STATIONS[:5] + [(20, 2)] + STATIONS[5:], "insert", new=20)
