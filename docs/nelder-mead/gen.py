"""moves: the five moves on a triangle with best point B, second G and worst W, all relative to c, the
centre of B and G: reflect W through c, expand further, contract outside or inside, or shrink everything towards B."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

s = SVG(640, 205)
B, G, W = (30, 95), (70, 45), (20, 40)
def panel(k, title, new, shrink=False):
    ox = 10 + k * 126
    T = lambda p: (ox + p[0], 30 + p[1])
    pts = [B, G, W]
    s.parts.append('<polygon points="' + " ".join(f"{T(p)[0]},{T(p)[1]}" for p in pts) + '" fill="#f0f0f0" stroke="#999999"/>')
    c = ((B[0] + G[0]) / 2, (B[1] + G[1]) / 2)
    if shrink:
        sh = [B, ((B[0] + G[0]) / 2, (B[1] + G[1]) / 2), ((B[0] + W[0]) / 2, (B[1] + W[1]) / 2)]
        s.parts.append('<polygon points="' + " ".join(f"{T(p)[0]},{T(p)[1]}" for p in sh) + '" fill="#dde6ff" stroke="#2962ff" stroke-width="1.5"/>')
    else:
        P = (c[0] + new * (c[0] - W[0]), c[1] + new * (c[1] - W[1]))
        s.parts.append('<polygon points="' + " ".join(f"{T(p)[0]},{T(p)[1]}" for p in (B, G, P)) + '" fill="#dde6ff" stroke="#2962ff" stroke-width="1.5"/>')
        s.line(*T(W), *T(P), color="#d63031", dash=True, arrow=False)
        s.circle(*T(P), 3.5, stroke="#2962ff", fill="#2962ff")
    for p, lab in ((B, "B"), (G, "G"), (W, "W")):
        s.circle(*T(p), 3.5, stroke="black", fill="black"); s.text(T(p)[0] - (6 if lab == "B" else 11), T(p)[1] + (19 if lab == "B" else -6), lab, size=17)
    s.text(ox + 55, 196, title, size=17, color="gray")
panel(0, "flip", 1)
panel(1, "go further", 2)
panel(2, "half, outside", 0.5)
panel(3, "half, inside", -0.5)
panel(4, "come together", 0, True)
s.save("img/moves.svg")
