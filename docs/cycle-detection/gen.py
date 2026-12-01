import sys
sys.path.insert(0, "../tools")
from svg import SVG

M, C, X0 = 22, 7, 0
f = lambda x: (x * x + C) % M

seq, seen = [], {}
x = X0
while x not in seen:
    seen[x] = len(seq)
    seq.append(x)
    x = f(x)
MU, LAM = seen[x], len(seq) - seen[x]

# rho-shaped graph of the sequence
with open("dot/rho.dot", "w") as fh:
    fh.write('digraph rho {\n  rankdir=LR;\n  node [shape=circle, fontname="Times", width=0.5, fixedsize=true];\n')
    for i, v in enumerate(seq):
        attrs = ' [penwidth=2, color=red, fontcolor=red]' if i == MU else ''
        fh.write(f'  n{v} [label="{v}"]{";" if not attrs else ""}\n' if not attrs else f'  n{v} [label="{v}", penwidth=2, color=red, fontcolor=red];\n')
    for i, v in enumerate(seq):
        nxt = f(v)
        back = i == len(seq) - 1
        fh.write(f'  n{v} -> n{nxt}{" [constraint=false]" if back else ""};\n')
    fh.write("}\n")


# Floyd trace: positions of tortoise (i) and hare (2i)
def floyd_trace():
    t, h, i, rows = f(X0), f(f(X0)), 1, []
    rows.append((i, t, h))
    while t != h:
        t, h, i = f(t), f(f(h)), i + 1
        rows.append((i, t, h))
    return rows


def brent_trace():
    power, lam, t, h, steps, rows = 1, 1, X0, f(X0), 1, []
    rows.append((steps, t, h, power))
    while t != h:
        if power == lam:
            t, power, lam = h, power * 2, 0
        h = f(h)
        lam += 1
        steps += 1
        rows.append((steps, t, h, power))
    return rows, lam


fr = floyd_trace()
br, blam = brent_trace()


def table(fname, header, rows, hl_last=True, widths=None):
    widths = widths or [60] * len(header)
    rh = 24
    s = SVG(20 + sum(widths), 20 + rh * (len(rows) + 1))
    x = 10
    for c, h in enumerate(header):
        s.text(x + widths[c] / 2, 24, h, italic=True, size=14)
        x += widths[c]
    s.line(10, 32, 10 + sum(widths), 32, arrow=False)
    for r, row in enumerate(rows):
        x, y = 10, 20 + rh * (r + 1)
        last = hl_last and r == len(rows) - 1
        for c, v in enumerate(row):
            s.text(x + widths[c] / 2, y + 16, v, size=14, color="red" if last else "black")
            x += widths[c]
    s.save(fname)


table("img/floyd.svg", ["step", "tortoise", "hare"], fr, widths=[60, 80, 80])
table("img/brent.svg", ["step", "tortoise", "hare", "power"], br, widths=[60, 80, 80, 70])
print("seq", seq, "mu", MU, "lambda", LAM)
print("floyd", fr)
print("brent", br, "lambda", blam)
