"""stuck: Lloyd's algorithm from a bad start (left) keeps two centres in one blob and one centre for two blobs, a local
minimum it cannot leave; from a k-means++ start (right) it finds the four blobs. Crosses are the final centres."""
import sys, random, math
sys.path.insert(0, "../tools")
from svg import SVG

rnd = random.Random(3)
means = [(20, 25), (75, 25), (25, 75), (78, 72)]
P = [(mx + rnd.gauss(0, 6), my + rnd.gauss(0, 6)) for mx, my in means for _ in range(30)]
def lloyd(C):
    for _ in range(50):
        A = [min(range(len(C)), key=lambda j: (p[0] - C[j][0]) ** 2 + (p[1] - C[j][1]) ** 2) for p in P]
        C = [(sum(p[0] for p, a in zip(P, A) if a == j) / max(1, A.count(j)), sum(p[1] for p, a in zip(P, A) if a == j) / max(1, A.count(j))) if A.count(j) else C[j] for j in range(len(C))]
    return C, A
bad, Ab = lloyd([P[0], P[1], P[2], P[40]])              # two starts in the first blob, two in the second, none in the others
def pp():
    C = [P[rnd.randrange(len(P))]]
    while len(C) < 4:
        D = [min((p[0] - c[0]) ** 2 + (p[1] - c[1]) ** 2 for c in C) for p in P]; u = rnd.random() * sum(D); i = 0
        while u >= D[i]: u -= D[i]; i += 1
        C.append(P[i])
    return C
good, Ag = lloyd(pp())
cols = ["#2962ff", "#d63031", "darkgreen", "#e67e22"]
s = SVG(620, 300)
for ox, (C, A), title in ((10, (bad, Ab), "random start: stuck"), (320, (good, Ag), "k-means++ start")):
    for p, a in zip(P, A): s.circle(ox + 20 + p[0] * 2.6, 10 + p[1] * 2.6, 3, stroke=cols[a], fill=cols[a])
    for j, c in enumerate(C):
        x, y = ox + 20 + c[0] * 2.6, 10 + c[1] * 2.6
        s.line(x - 7, y - 7, x + 7, y + 7, color="black", arrow=False, sw=3); s.line(x - 7, y + 7, x + 7, y - 7, color="black", arrow=False, sw=3)
    s.text(ox + 150, 292, title, size=16, color="gray")
s.save("img/stuck.svg")
