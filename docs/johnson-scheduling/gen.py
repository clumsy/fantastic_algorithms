"""Five jobs on two machines as Gantt charts: in the given order machine B waits (gaps), in
Johnson's order it starts early and runs without a break."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Tex

jobs = [(4, 2), (1, 5), (6, 6), (3, 1), (2, 4)]                # (time on A, time on B)
COL = ["#dde6ff", "#f4d6b0", "#d4ecd4", "#ecd4ec", "#eeeeee"]


def sched(order):
    a = b = 0; out = []
    for i in order:
        sa = a; a += jobs[i][0]; sb = max(b, a); b = sb + jobs[i][1]
        out.append((i, sa, a, sb, b))
    return out, b


first = sorted([i for i, (a, b) in enumerate(jobs) if a <= b], key=lambda i: jobs[i][0])
last = sorted([i for i, (a, b) in enumerate(jobs) if a > b], key=lambda i: -jobs[i][1])
J = first + last
s = SVG(480, 250)
U = 15                                            # pixels per time unit
rows = [(list(range(len(jobs))), "given order"), (J, "Johnson's order")]
for k, (order, name) in enumerate(rows):
    S, end = sched(order)
    y0 = 24 + k * 105
    s.text(14, y0 - 6, f"{name}: {', '.join(str(i + 1) for i in order)} - finishes at {end}", size=12, anchor="start")
    for m, label in enumerate(("A", "B")):
        y = y0 + m * 34
        s.text(30, y + 18, label, size=12, color="gray")
        s.rect(45, y, 28 * U, 26, stroke="#dddddd")
        for (i, sa, ea, sb, eb) in S:
            st, en = (sa, ea) if m == 0 else (sb, eb)
            s.rect(45 + st * U, y, (en - st) * U, 26, stroke="black", fill=COL[i])
            s.text(45 + (st + en) / 2 * U, y + 18, i + 1, size=12)
    s.line(45 + end * U, y0 - 2, 45 + end * U, y0 + 64, color="red", dash=True, arrow=False)
s.text(14, 242, Tex("jobs $(a, b)$: " + ", ".join(f"{i + 1} ({a}, {b})" for i, (a, b) in enumerate(jobs)) + r"; jobs with $a \le b$ first by $a$, then the rest by $b$ descending"), size=10, color="gray", anchor="start")
s.save("img/gantt.svg")
print(J, sched(list(range(5)))[1], sched(J)[1])
