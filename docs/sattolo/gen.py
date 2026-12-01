import itertools, random, sys
sys.path.insert(0, "../tools")
from svg import SVG

CW = 36


def fy_steps(a, js):
    a, rows = list(a), []
    for i, j in zip(range(len(a) - 1, 0, -1), js):
        a[i], a[j] = a[j], a[i]
        rows.append((i, j, list(a)))
    return rows


def draw_steps(fname, start, js, note):
    rows = fy_steps(start, js)
    X0, Y0 = 120, 30
    s = SVG(X0 + CW * len(start) + 30, Y0 + (len(rows) + 1) * (CW + 10) + 10)
    for k in range(len(start)):
        s.text(X0 + k * CW + CW / 2, Y0 - 8, k, size=11, color="gray")
    s.text(X0 - 14, Y0 + CW / 2 + 5, "start", anchor="end", italic=True)
    for k, v in enumerate(start):
        s.rect(X0 + k * CW, Y0, CW, CW)
        s.text(X0 + k * CW + CW / 2, Y0 + CW / 2 + 5, v)
    for r, (i, j, a) in enumerate(rows, 1):
        y = Y0 + r * (CW + 10)
        s.text(X0 - 14, y + CW / 2 + 5, f"i = {i}, j = {j}", anchor="end", size=13)
        for k, v in enumerate(a):
            settled = k > i
            col = "red" if k in (i, j) else "black"
            s.rect(X0 + k * CW, y, CW, CW, stroke=col, sw=2 if col == "red" else 1, fill="#f2f2f2" if settled else "white")
            s.text(X0 + k * CW + CW / 2, y + CW / 2 + 5, v, color=col if col == "red" else ("gray" if settled else "black"))
    s.save(fname)


draw_steps("img/fy.svg", "ABCDE", [1, 3, 0, 1], None)

# naive shuffle on 3 elements: enumerate all 27 equally likely swap sequences
counts = {}
for js in itertools.product(range(3), repeat=3):
    a = [0, 1, 2]
    for i, j in enumerate(js):
        a[i], a[j] = a[j], a[i]
    counts["".join("ABC"[x] for x in a)] = counts.get("".join("ABC"[x] for x in a), 0) + 1
perms = ["".join(p) for p in itertools.permutations("ABC")]
W, H, L, B = 480, 220, 40, 40
s = SVG(W, H)
bw = (W - L - 20) / len(perms)
py = lambda v: H - B - v / 6 * (H - B - 20)
for k, p in enumerate(perms):
    x = L + k * bw
    c = counts[p]
    s.rect(x + bw * 0.15, py(c), bw * 0.7, py(0) - py(c), stroke="red" if c == 5 else "black", sw=2 if c == 5 else 1)
    s.text(x + bw / 2, py(c) - 6, f"{c}/27", size=12, color="red" if c == 5 else "black")
    s.text(x + bw / 2, H - B + 18, p, size=13)
s.line(L, py(4.5), W - 20, py(4.5), color="blue", dash=True, arrow=False)
s.text(W - 22, py(4.5) - 6, "uniform: 4.5/27", anchor="end", size=12, color="blue")
s.line(L, H - B, W - 20, H - B, arrow=False)
s.save("img/naive.svg")
print("naive counts", counts)

# cycle structure: a Fisher-Yates permutation vs a Sattolo one on 8 elements
rng = random.Random(11)


def fy(a):
    for i in range(len(a) - 1, 0, -1):
        j = rng.randrange(i + 1); a[i], a[j] = a[j], a[i]
    return a


def sat(a):
    for i in range(len(a) - 1, 0, -1):
        j = rng.randrange(i); a[i], a[j] = a[j], a[i]
    return a


def ncycles(p):
    seen, c = set(), 0
    for s0 in range(len(p)):
        if s0 in seen: continue
        c += 1
        x = s0
        while x not in seen: seen.add(x); x = p[x]
    return c


while True:
    p_fy = fy(list(range(8)))
    if ncycles(p_fy) == 3:
        break
p_sat = sat(list(range(8)))
for name, p in [("fy", p_fy), ("sattolo", p_sat)]:
    with open(f"dot/cycles-{name}.dot", "w") as f:
        f.write('digraph c {\n  layout=circo;\n  node [shape=circle, fontname="Times", width=0.4, fixedsize=true];\n  edge [arrowsize=0.7];\n')
        for i, v in enumerate(p):
            f.write(f'  {i} -> {v}{" [color=red]" if name == "sattolo" else ""};\n')
        f.write("}\n")
    print(name, p, "cycles", ncycles(p))
