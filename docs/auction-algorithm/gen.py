"""auction: what the three rooms are worth to Ann, Bob and Cleo, who gets which (blue), and the prices at the end."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

NAMES, ROOMS = ["Ann", "Bob", "Cleo"], ["large", "balcony", "small"]
A = [[100, 80, 40], [90, 50, 30], [80, 60, 50]]
price, has, waits, bids = [0] * 3, {}, [0, 1, 2], []
while waits:
    i = waits.pop(0); left = [A[i][j] - price[j] for j in range(3)]; j = left.index(max(left))
    price[j] += left[j] - sorted(left)[1] + 1
    if j in has: waits.append(has[j])
    has[j] = i; bids.append((NAMES[i], ROOMS[j], price[j]))
assert bids == [("Ann", "large", 21), ("Bob", "large", 41), ("Cleo", "balcony", 11), ("Ann", "balcony", 22), ("Cleo", "small", 12)]
s = SVG(470, 262)
W, H, X0, Y0 = 116, 54, 100, 42
for j in range(3):
    s.text(X0 + (j + 0.5) * W, 28, Plain(ROOMS[j]), size=20)
    s.text(X0 + (j + 0.5) * W, Y0 + 3 * H + 36, Plain(str(price[j])), size=20, color="gray")
s.text(14, Y0 + 3 * H + 36, Plain("price"), size=20, color="gray", anchor="start")
for on in (False, True):
    for i in range(3):
        for j in range(3):
            if (has[j] == i) != on: continue
            s.rect(X0 + j * W, Y0 + i * H, W, H, stroke="blue" if on else "gray", fill="#dde6ff" if on else "white", sw=2.8 if on else 1)
            s.text(X0 + (j + 0.5) * W, Y0 + i * H + 35, Plain(str(A[i][j])), size=22, color="blue" if on else "black")
for i in range(3): s.text(14, Y0 + i * H + 35, Plain(NAMES[i]), size=20, anchor="start")
s.save("img/auction.svg")
