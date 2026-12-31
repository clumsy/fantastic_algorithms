"""cooling: one annealing run on 120 random cities with 2-opt moves. Left, the tour length (black) and the
temperature (orange, log scale) against moves: while hot the length wanders high, as it cools it settles. Right,
the final tour. Computed below with the same rules as the core."""
import sys, math, random
sys.path.insert(0, "../tools")
from svg import SVG

rnd = random.Random(5)
n = 120
P = [(rnd.random(), rnd.random()) for _ in range(n)]
d = lambda u, v: math.hypot(P[u][0] - P[v][0], P[u][1] - P[v][1])
tour = list(range(n)); rnd.shuffle(tour)
L = sum(d(tour[i], tour[(i + 1) % n]) for i in range(n))
start = L
mean = L / n; T0, T1, moves = 0.3 * mean, mean / 1000, 400000
alpha = (T1 / T0) ** (1 / moves); T = T0
hist = []; best = L; bestTour = tour[:]
for m in range(moves):
    i, j = sorted((rnd.randrange(n), rnd.randrange(n)))
    if j - i >= 1 and not (i == 0 and j == n - 1):
        a, b, c, e = tour[i], tour[i + 1], tour[j], tour[(j + 1) % n]
        delta = d(a, c) + d(b, e) - d(a, b) - d(c, e)
        if delta <= 0 or rnd.random() < math.exp(-delta / T):
            tour[i + 1:j + 1] = reversed(tour[i + 1:j + 1]); L += delta
            if L < best: best = L; bestTour = tour[:]
    if m % 2000 == 0: hist.append((m, T, L))
    T *= alpha
final = sum(d(bestTour[i], bestTour[(i + 1) % n]) for i in range(n))
assert final < start / 4, (start, final)

s = SVG(700, 326)
X0, Y0, W, H = 50, 30, 330, 240
hist = hist[3:]
lmax = max(l for _, _, l in hist) * 1.02; lmin = final * 0.95
m0 = hist[0][0]
px = lambda m: X0 + (m - m0) / (moves - m0) * W
py = lambda l: Y0 + (lmax - l) / (lmax - lmin) * H
t0 = hist[0][1]
pt = lambda t: Y0 + (math.log(t0) - math.log(t)) / (math.log(t0) - math.log(T1)) * H
s.line(X0, Y0 + H, X0 + W, Y0 + H, color="gray", arrow=False); s.line(X0, Y0, X0, Y0 + H, color="gray", arrow=False)
s.parts.append('<polyline points="' + " ".join(f"{px(m):.1f},{pt(t):.1f}" for m, t, _ in hist) + '" fill="none" stroke="darkorange" stroke-width="1.5" stroke-dasharray="5 3"/>')
s.parts.append('<polyline points="' + " ".join(f"{px(m):.1f},{py(l):.1f}" for m, _, l in hist) + '" fill="none" stroke="black" stroke-width="1.5"/>')
s.text(X0 - 8, py(lmax) + 12, f"{lmax:.0f}", size=16, color="gray", anchor="end"); s.text(X0 - 8, py(final) + 5, f"{final:.1f}", size=16, color="gray", anchor="end")
s.text(X0 + 74, Y0 + 20, "length of the trip", size=17, anchor="start"); s.text(X0 + 206, Y0 + 108, "temperature", size=17, color="darkorange", anchor="start")
s.text(X0, Y0 + H + 24, "hot", size=17, color="gray", anchor="start"); s.text(X0 + W, Y0 + H + 24, "cold", size=17, color="gray", anchor="end")
TX, TY, TS = 420, 30, 260
pts = " ".join(f"{TX + P[v][0] * TS:.1f},{TY + P[v][1] * TS:.1f}" for v in bestTour + bestTour[:1])
s.parts.append(f'<polyline points="{pts}" fill="none" stroke="red" stroke-width="1.5"/>')
for (x, y) in P: s.circle(TX + x * TS, TY + y * TS, 2.5, fill="black")
s.text(TX + TS / 2, TY + TS + 24, f"in the end: {final:.2f}", size=17)
s.save("img/cooling.svg")
print(f"{start:.2f} -> {final:.3f}")
