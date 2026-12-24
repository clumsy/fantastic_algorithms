import sys
sys.path.insert(0, "../tools")
from svg import SVG, Tex

PATTERN, TEXT = "abab", "aabababb"
APPROX_TEXT, K = "abxbab", 1


def masks(p):
    B = {}
    for j, c in enumerate(p):
        B[c] = B.get(c, 0) | 1 << j
    return B


def shift_and(text, p):
    B, D, out = masks(p), 0, []
    for c in text:
        D = ((D << 1) | 1) & B.get(c, 0)
        out.append(D)
    return out


def approx(text, p, k):
    B = masks(p)
    R = [(1 << d) - 1 for d in range(k + 1)]
    out = []
    for c in text:
        b = B.get(c, 0)
        nx = [((R[0] << 1) | 1) & b]
        for d in range(1, k + 1):
            nx.append((((R[d] << 1) | 1) & b) | R[d - 1] | ((R[d - 1] << 1) | 1) | ((nx[d - 1] << 1) | 1))
        R = nx
        out.append(R[:])
    return out


CW = 34
m = len(PATTERN)
mask_m = (1 << m) - 1


def matrix(fname, text, cols, title=None, red_paths=()):
    X0, Y0 = 60, 40
    s = SVG(X0 + CW * len(text) + 20, Y0 + CW * m + 30)
    for i, c in enumerate(text):
        s.text(X0 + i * CW + CW / 2, Y0 - 10, c, italic=True)
        s.text(X0 + i * CW + CW / 2, Y0 + CW * m + 18, i, size=11, color="gray")
    for j, c in enumerate(PATTERN):
        s.text(X0 - 12, Y0 + j * CW + CW / 2 + 5, c, italic=True, anchor="end")
    on_path = {cell for path in red_paths for cell in path}
    for i, D in enumerate(cols):
        D &= mask_m
        for j in range(m):
            bit = D >> j & 1
            col = "red" if (j, i) in on_path else "black"
            s.rect(X0 + i * CW, Y0 + j * CW, CW, CW, stroke=col if col == "red" else "black",
                   sw=2 if col == "red" else 1, fill="white" if bit else "#f2f2f2")
            s.text(X0 + i * CW + CW / 2, Y0 + j * CW + CW / 2 + 5, bit, color=col if bit else "gray")
    s.save(fname)


cols = shift_and(TEXT, PATTERN)
ends = [i for i, D in enumerate(cols) if D >> (m - 1) & 1]
paths = [[(j, e - (m - 1) + j) for j in range(m)] for e in ends]
matrix("img/matrix.svg", TEXT, cols, red_paths=paths)
print("exact cols", [format(D, "04b") for D in cols], "ends", ends)

# masks for each character
MX = 100
s = SVG(MX + CW * m + 20, 30 + CW * 3 + 10)
B = masks(PATTERN)
for j, c in enumerate(PATTERN):
    s.text(MX + j * CW + CW / 2, 20, c, italic=True)
for r, ch in enumerate(["a", "b", "other"]):
    y = 28 + r * CW
    s.text(MX - 12, y + CW / 2 + 5, Tex(rf"$B[\text{{{ch}}}]$"), anchor="end", italic=True)
    v = B.get(ch, 0)
    for j in range(m):
        bit = v >> j & 1
        s.rect(MX + j * CW, y, CW, CW, fill="white" if bit else "#f2f2f2")
        s.text(MX + j * CW + CW / 2, y + CW / 2 + 5, bit, color="black" if bit else "gray")
s.save("img/masks.svg")

# one update step: column i-1, shifted down with a 1 on top, AND mask, = column i
i = 4
prev = cols[i - 1]
shifted = ((prev << 1) | 1) & mask_m
mask = B.get(TEXT[i], 0)
s = SVG(470, 40 + CW * m + 40)
X = [40, 150, 260, 370]
labels = [Tex(f"$D$ after '{TEXT[i - 1]}'"), "shift, set top", Tex(rf"AND $B[\text{{{TEXT[i]}}}]$"), Tex(f"$D$ after '{TEXT[i]}'")]
vals = [prev, shifted, mask, cols[i]]
for k, (x, lab, v) in enumerate(zip(X, labels, vals)):
    s.text(x + CW / 2, 20, lab, size=12)
    for j in range(m):
        bit = v >> j & 1
        col = "blue" if (k == 1 and j == 0) else "red" if (k == 3 and j == m - 1 and bit) else "black"
        s.rect(x, 32 + j * CW, CW, CW, stroke=col, sw=2 if col != "black" else 1, fill="white" if bit else "#f2f2f2")
        s.text(x + CW / 2, 32 + j * CW + CW / 2 + 5, bit, color=col if col != "black" else ("black" if bit else "gray"))
        if k == 0:
            s.text(x - 8, 32 + j * CW + CW / 2 + 5, PATTERN[j], italic=True, anchor="end")
for k in range(3):
    s.line(X[k] + CW + 8, 32 + m * CW / 2, X[k + 1] - 8, 32 + m * CW / 2, color="gray")
# diagonal shift arrows in the first transition
for j in range(m - 1):
    s.line(X[0] + CW + 2, 32 + j * CW + CW / 2, X[1] - 2, 32 + (j + 1) * CW + CW / 2, color="gray", dash=True)
s.save("img/step.svg")

# approximate: R0 and R1 for a text with one substitution
ap = approx(APPROX_TEXT, PATTERN, K)
X0, Y0 = 90, 40
s = SVG(X0 + CW * len(APPROX_TEXT) + 20, Y0 + 2 * (CW * m + 26) + 10)
for d in range(K + 1):
    y0 = Y0 + d * (CW * m + 26)
    s.text(16, y0 + CW * m / 2 + 5, f"R{d}", anchor="start", italic=True)
    for j, c in enumerate(PATTERN):
        s.text(X0 - 12, y0 + j * CW + CW / 2 + 5, c, italic=True, anchor="end")
    for i, Rs in enumerate(ap):
        v = Rs[d] & mask_m
        if d == 0:
            s.text(X0 + i * CW + CW / 2, Y0 - 10, APPROX_TEXT[i], italic=True, color="red" if APPROX_TEXT[i] == "x" else "black")
        for j in range(m):
            bit = v >> j & 1
            col = "red" if (j == m - 1 and bit and d == K) else "black"
            s.rect(X0 + i * CW, y0 + j * CW, CW, CW, stroke=col, sw=2 if col == "red" else 1, fill="white" if bit else "#f2f2f2")
            s.text(X0 + i * CW + CW / 2, y0 + j * CW + CW / 2 + 5, bit, color=col if col == "red" else ("black" if bit else "gray"))
s.save("img/approx.svg")
print("approx R0", [format(r[0] & mask_m, "04b") for r in ap], "R1", [format(r[1] & mask_m, "04b") for r in ap])
