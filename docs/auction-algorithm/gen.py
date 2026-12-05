"""The auction on a 4 x 4 benefit matrix: the bids in order (who bid for what, raising the price
by how much), and the final assignment boxed with the final prices below each object."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

a = [[9, 8, 2, 1], [8, 9, 3, 2], [7, 6, 9, 4], [6, 7, 8, 3]]
n, K = 4, 5
owner, obj, price, queue, bids = [-1] * n, [-1] * n, [0] * n, list(range(n)), []
while queue:
    i = queue.pop(0)
    vals = [a[i][j] * K - price[j] for j in range(n)]
    j = max(range(n), key=lambda k: (vals[k], -k)); v1 = vals[j]; v2 = max(vals[k] for k in range(n) if k != j)
    inc = v1 - v2 + 1; old = owner[j]; price[j] += inc
    if old >= 0: obj[old] = -1; queue.append(old)
    owner[j] = i; obj[i] = j; bids.append((i, j, inc, old))
s = SVG(480, 290)
C, X0, Y0 = 46, 60, 40
B = "ABCD"
for j in range(n):
    s.text(X0 + j * C + C / 2, Y0 - 10, f"object {j + 1}", size=10, color="gray")
for i in range(n):
    s.text(X0 - 14, Y0 + i * C + C / 2 + 5, B[i], size=14)
    for j in range(n):
        win = obj[i] == j
        s.rect(X0 + j * C, Y0 + i * C, C, C, stroke="blue" if win else "#bbbbbb", fill="#dde6ff" if win else "none", sw=2.5 if win else 0.8)
        s.text(X0 + j * C + C / 2, Y0 + i * C + C / 2 + 5, a[i][j], size=14, color="blue" if win else "black")
for j in range(n):
    s.text(X0 + j * C + C / 2, Y0 + n * C + 18, f"price {price[j]}", size=10, color="red")
X1 = 300
s.text(X1, Y0 - 10, "bids, in order (benefits scaled by 5)", size=11, color="gray", anchor="start")
for k, (i, j, inc, old) in enumerate(bids):
    s.text(X1, Y0 + 8 + k * 17, f"{k + 1}. {B[i]} bids for {j + 1}, +{inc}" + (f", {B[old]} is out" if old >= 0 else ""), size=11, anchor="start")
total = sum(a[i][obj[i]] for i in range(n))
s.text(14, 268, f"the winning assignment (blue) has total benefit {total}, the best possible;", size=11, color="gray", anchor="start")
s.text(14, 284, "prices (red) are what the bids raised them to", size=11, color="gray", anchor="start")
s.save("img/auction.svg")
print(bids, total)
