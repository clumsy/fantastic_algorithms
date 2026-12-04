"""A 0/1 grid with the histogram of row 4: for each column, the run of ones ending at that
row (blue), and the largest rectangle standing on it (red)."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

G = ["10110110",
     "11111010",
     "01111011",
     "11110111",
     "11111111",
     "00101100"]
G = [[int(c) for c in row] for row in G]
R0 = 4
rows, cols = len(G), len(G[0])
h = [0] * cols
for r in range(R0 + 1):
    h = [h[c] + 1 if G[r][c] else 0 for c in range(cols)]
# largest rectangle in h
best = (0, 0, 0, 0)
st = []
for i in range(cols + 1):
    cur = h[i] if i < cols else -1
    while st and h[st[-1]] >= cur:
        t = st.pop(); left = st[-1] + 1 if st else 0
        if h[t] * (i - left) > best[0]:
            best = (h[t] * (i - left), left, i, h[t])
    st.append(i)
S, L, T = 34, 70, 20
s = SVG(480, T + (R0 + 1) * S + 56)
for r in range(R0 + 1):
    for c in range(cols):
        s.rect(L + c * S, T + r * S, S, S, stroke="#999999", fill="#e6e6e6" if G[r][c] else "none")
        s.text(L + c * S + S / 2, T + r * S + S / 2 + 5, G[r][c], size=12, color="#999999")
for c in range(cols):
    if h[c]:
        s.rect(L + c * S + 5, T + (R0 + 1 - h[c]) * S + 3, S - 10, h[c] * S - 6, stroke="blue", fill="#dde6ff", sw=1.5)
        s.text(L + c * S + S / 2, T + (R0 + 1) * S + 20, h[c], size=13, color="blue")
area, lft, rgt, ht = best
s.rect(L + lft * S + 1, T + (R0 + 1 - ht) * S + 1, (rgt - lft) * S - 2, ht * S - 2, stroke="red", sw=2.5)
s.line(L - 8, T + (R0 + 1) * S, L + cols * S + 8, T + (R0 + 1) * S, color="black", arrow=False, sw=2)
s.text(L - 12, T + R0 * S + S / 2 + 5, f"row {R0}", size=12, anchor="end")
s.text(L + cols * S + 12, T + (R0 + 1) * S + 20, "h", size=13, color="blue", italic=True, anchor="start")
s.text(14, T + (R0 + 1) * S + 46, f"the runs of ones ending at row {R0}: the largest rectangle on them is {ht} high over columns {lft}-{rgt - 1}, area {area}", size=11, color="gray", anchor="start")
s.save("img/grid.svg")
print(h, best)
