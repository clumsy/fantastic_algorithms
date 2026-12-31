"""tickets: twelve stream items, each given a uniformly random ticket; the reservoir of k = 4 is the items holding the
four smallest tickets so far. A new item gets in exactly when its ticket beats the largest ticket inside, and every
4-subset is equally likely to hold the four smallest tickets, so the sample is uniform at every moment."""
import random, sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

rng = random.Random(11)
items = list("abcdefghijkl")
tickets = [round(rng.random(), 2) for _ in items]
k = 4
keep = sorted(range(len(items)), key=lambda i: tickets[i])[:k]
thr = sorted(tickets)[k - 1]
s = SVG(640, 252)
X0, Y0, H, w = 64, 222, 196, 47
s.line(X0 - 10, Y0, X0 + len(items) * w, Y0, color="gray", arrow=False)
s.line(X0 - 10, Y0 - thr * H, X0 + len(items) * w, Y0 - thr * H, color="red", arrow=False, dash=True)
s.text(X0 - 14, Y0 - thr * H + 5, Plain(f"{thr:.2f}"), size=18, color="red", anchor="end")
for i, (it, t) in enumerate(zip(items, tickets)):
    x = X0 + i * w + w / 2; inside = i in keep
    s.rect(x - 14, Y0 - t * H, 28, t * H, stroke="blue" if inside else "#999999", fill="#dde6ff" if inside else "white", sw=1.5)
    s.text(x, Y0 + 22, Plain(it), size=20, color="blue" if inside else "black")
    s.text(x, Y0 - t * H - 8, Plain(f"{t:.2f}"), size=16, color="blue" if inside else "gray")
s.save("img/tickets.svg")

# chair: the chance to sit on the only chair, after each person who comes in
from fractions import Fraction as F
s = SVG(560, 236); names, cols = ["Ann", "Bob", "Cleo", "Dan"], [("blue", "#dde6ff"), ("red", "#ffe5e5"), ("darkgreen", "#dff2dd"), ("#999999", "#eeeeee")]
p = []
for i in range(1, 5):
    p = [q * F(i - 1, i) for q in p] + [F(1, i)]
    assert all(q == F(1, i) for q in p)
    x, y = 20 + (i - 1) * 134, 10
    for who, q in enumerate(p):
        h = float(q) * 184
        s.rect(x, y, 100, h, stroke=cols[who][0], fill=cols[who][1], sw=1.6); s.text(x + 50, y + h / 2 + 7, Plain(names[who]), size=19)
        y += h
    s.text(x + 50, 222, Plain(["one", "two", "three", "four"][i - 1]), size=19, color="gray")
s.save("img/chair.svg")
