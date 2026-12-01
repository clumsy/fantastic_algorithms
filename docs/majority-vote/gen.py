import sys
sys.path.insert(0, "../tools")
from svg import SVG

STREAM = list("ABBCAABAA")
MG_STREAM = list("abcbaaebab")
MG_K = 3


def majority_trace(stream):
    cand, count, out = None, 0, []
    unmatched, pairs = [], []        # positions of uncancelled candidate copies
    for i, x in enumerate(stream):
        if count == 0:
            cand, count = x, 1
            unmatched = [i]
        elif x == cand:
            count += 1
            unmatched.append(i)
        else:
            count -= 1
            pairs.append((unmatched.pop(), i))
        out.append((x, cand, count))
    return out, pairs, unmatched


def misra_gries_trace(stream, k):
    counters, out = {}, []
    for x in stream:
        dec = False
        if x in counters:
            counters[x] += 1
        elif len(counters) < k - 1:
            counters[x] = 1
        else:
            dec = True
            counters = {y: c - 1 for y, c in counters.items() if c > 1}
        out.append((x, dict(counters), dec))
    return out


trace, pairs, survivors = majority_trace(STREAM)

# 1. cancellation arcs
STEP, R, Y = 56, 17, 76
s = SVG(40 + STEP * len(STREAM), 116)
cx = lambda i: 30 + R + i * STEP
for a, b in pairs:
    x1, x2 = cx(a), cx(b)
    h = 28 + (x2 - x1) * 0.25
    s.path(f"M{x1},{Y - R} C{x1},{Y - R - h} {x2},{Y - R - h} {x2},{Y - R}", color="red", dash=True, arrow=False)
for i, x in enumerate(STREAM):
    alive = i in survivors
    s.circle(cx(i), Y, R, stroke="black" if alive else "gray", sw=2 if alive else 1)
    s.text(cx(i), Y + 5, x, color="black" if alive else "gray")
    s.text(cx(i), Y + R + 16, i + 1, size=11, color="gray")
s.save("img/pairs.svg")


# 2. majority trace table
def table(fname, header, rows, colw, highlight=lambda r, c: None):
    rh = 24
    W = 20 + sum(colw)
    s = SVG(W, 20 + rh * (len(rows) + 1))
    x = 10
    for c, h in enumerate(header):
        s.text(x + colw[c] / 2, 26, h, italic=True, size=14)
        x += colw[c]
    for r, row in enumerate(rows):
        x = 10
        y = 20 + rh * (r + 1)
        for c, v in enumerate(row):
            col = highlight(r, c) or "black"
            s.text(x + colw[c] / 2, y + 17, v, color=col, size=14)
            x += colw[c]
    s.line(10, 34, W - 10, 34, arrow=False)
    s.save(fname)


rows = [(i + 1, x, cand, count) for i, (x, cand, count) in enumerate(trace)]
prev = [None] + [t[1] for t in trace[:-1]]


def hl_major(r, c):
    x, cand, count = trace[r]
    if c == 3 and r > 0 and count < trace[r - 1][2]:
        return "red"
    if c == 2 and cand != prev[r]:
        return "blue"
    return None


table("img/trace.svg", ["i", "x", "candidate", "count"], rows, [40, 40, 90, 60], hl_major)

# 3. Misra-Gries trace, k = 3 means two counters
mg = misra_gries_trace(MG_STREAM, MG_K)
rows = []
for i, (x, counters, dec) in enumerate(mg):
    cs = ", ".join(f"{y}:{c}" for y, c in counters.items())
    rows.append((i + 1, x, "{" + cs + "}" if cs else "∅", "decrement all" if dec else ""))
table("img/mg.svg", ["i", "x", "counters", ""], rows, [40, 40, 130, 120],
      lambda r, c: "red" if mg[r][2] and c in (1, 3) else None)

print("pairs", pairs, "survivors", [i + 1 for i in survivors], "final", trace[-1])
print("mg final", mg[-1][1], "true", {c: MG_STREAM.count(c) for c in sorted(set(MG_STREAM))})
