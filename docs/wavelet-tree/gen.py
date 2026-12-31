"""rows: eight temperatures split into lower and upper halves; the days 2 to 6 are blue on the way down, and the middle one of them is orange."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

DAYS, FROM, TO, K = [7, 2, 5, 8, 6, 3, 1, 4], 1, 6, 3            # days 2 to 6, the third coldest
levels, mine, answer = [], [], None


def split(row, lo, hi, d, own, k):
    global answer
    if len(levels) <= d: levels.append([])
    levels[d].append((lo, hi, row, own))
    if own and k: mine.append([row[i] for i in own])
    half = (lo + hi) // 2
    parts = [[(i, x) for i, x in enumerate(row) if x <= half], [(i, x) for i, x in enumerate(row) if x > half]]
    owns = [[j for j, (i, _) in enumerate(p) if i in own] for p in parts]
    down = k and (0 if k <= len(owns[0]) else 1)
    if hi - lo == 1:
        if k: answer = (lo, hi)[down]
        return
    for s, (p, (a, b)) in enumerate(zip(parts, ((lo, half), (half + 1, hi)))):
        go = k and s == down; split([x for _, x in p], a, b, d + 1, owns[s] if go else [], (k - (len(owns[0]) if s else 0)) if go else 0)


split(DAYS, 1, 8, 0, list(range(FROM, TO)), K)
assert mine == [[2, 5, 8, 6, 3], [5, 8, 6], [5, 6]] and answer == 5 == sorted(DAYS[FROM:TO])[K - 1]
CW, CH = 44, 38
s = SVG(500, 268)
for d, parts in enumerate(levels):
    gap = (0, 60, 24)[d]; w = 8 * CW + (len(parts) - 1) * gap; x = 72 + (424 - w) / 2; y = 34 + d * 86
    for lo, hi, row, own in parts:
        for i, v in enumerate(row):
            hot = d == 2 and i in own and v == answer
            s.rect(x + i * CW, y, CW, CH, stroke="darkorange" if hot else "blue" if i in own else "#999999", fill="#ffe2d9" if hot else "#dde6ff" if i in own else "white", sw=2.2 if i in own else 1.2)
            s.text(x + i * CW + CW / 2, y + 26, Plain(str(v)), size=20)
            if d == 0: s.text(x + i * CW + CW / 2, y - 9, Plain(str(i + 1)), size=15, color="gray")
        if d: s.text(x + len(row) * CW / 2, y - 9, Plain(f"{lo} to {hi}"), size=15, color="gray")
        x += len(row) * CW + gap
s.text(8, 25, Plain("day"), size=15, color="gray", anchor="start"); s.text(8, 60, Plain("degrees"), size=15, color="gray", anchor="start")
s.save("img/rows.svg")
