"""tickets: twelve stream items, each given a uniformly random ticket; the reservoir of k = 4 is the items holding the
four smallest tickets so far. A new item gets in exactly when its ticket beats the largest ticket inside, and every
4-subset is equally likely to hold the four smallest tickets, so the sample is uniform at every moment."""
import random, sys
sys.path.insert(0, "../tools")
from svg import SVG

rng = random.Random(11)
items = list("abcdefghijkl")
tickets = [round(rng.random(), 2) for _ in items]
k = 4
keep = sorted(range(len(items)), key=lambda i: tickets[i])[:k]
thr = sorted(tickets)[k - 1]
s = SVG(640, 300)
X0, Y0, H, w = 60, 250, 200, 46
s.line(X0 - 10, Y0, X0 + len(items) * w, Y0, color="gray", arrow=False)
s.line(X0 - 10, Y0 - thr * H, X0 + len(items) * w, Y0 - thr * H, color="red", arrow=False, dash=True)
s.text(X0 - 14, Y0 - thr * H + 5, f"{thr:.2f}", size=15, color="red", anchor="end")
for i, (it, t) in enumerate(zip(items, tickets)):
    x = X0 + i * w + w / 2; inside = i in keep
    s.rect(x - 14, Y0 - t * H, 28, t * H, stroke="blue" if inside else "#999999", fill="#dde6ff" if inside else "white", sw=1.5)
    s.text(x, Y0 + 22, it, size=17, color="blue" if inside else "black", italic=True)
    s.text(x, Y0 - t * H - 8, f"{t:.2f}", size=13, color="blue" if inside else "gray")
s.text(320, 22, "each item draws a random ticket; the 4 smallest tickets so far are the sample", size=16, color="gray")
s.save("img/tickets.svg")
print("tickets", list(zip(items, tickets)), [items[i] for i in keep], thr)
