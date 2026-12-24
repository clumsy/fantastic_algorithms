import sys
sys.path.insert(0, "../tools")
from svg import Plain, SVG, Tex

STREAM = list("abacabdaeab")
K = 3
counts, errors, rows = {}, {}, []
for x in STREAM:
    ev = None
    if x in counts: counts[x] += 1
    elif len(counts) < K: counts[x] = 1; errors[x] = 0
    else:
        mn = min(counts, key=lambda y: (counts[y], y)); c = counts.pop(mn); errors.pop(mn); ev = mn
        counts[x] = c + 1; errors[x] = c
    rows.append((x, dict(counts), dict(errors), ev))
CWs = [40, 40, 300, 110]
s = SVG(sum(CWs) + 20, 30 + 24 * (len(rows) + 1))
xs = [10]
for w in CWs[:-1]: xs.append(xs[-1] + w)
for c, h in enumerate(["i", "x", "counters (count, error)", ""]):
    s.text(xs[c] + CWs[c] / 2, 24, h, italic=True, size=14)
s.line(10, 32, sum(CWs) + 10, 32, arrow=False)
for r, (x, cs, es, ev) in enumerate(rows):
    y = 30 + 24 * (r + 1) + 12
    s.text(xs[0] + 20, y, r + 1, size=13)
    s.text(xs[1] + 20, y, x, size=13, color="red" if ev else "black")
    s.text(xs[2] + CWs[2] / 2, y, Tex("  ".join(f"{k}:{cs[k]}" + (rf" $(\pm {es[k]})$" if es[k] else "") for k in sorted(cs))), size=13)
    if ev: s.text(xs[3] + 4, y, Plain(f"replaces {ev}"), anchor="start", size=13, color="red")
s.save("img/trace.svg")
print(rows[-1])
