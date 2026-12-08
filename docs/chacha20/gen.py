"""The ChaCha20 state as a 4 x 4 grid of 32-bit words: 4 constants, 8 of key, the block counter and 3 of nonce.
A column round applies the quarter round to each column (left), a diagonal round to each diagonal (right,
one diagonal per colour); twenty rounds alternate the two."""
import sys
sys.path.insert(0, "../tools")
import svg
from svg import SVG

svg.COLORS["green"] = "#2a8a2a"
s = SVG(560, 220)
KIND = ["c", "c", "c", "c", "k", "k", "k", "k", "k", "k", "k", "k", "n", "N", "N", "N"]
COL = {"c": "gray", "k": "blue", "n": "red", "N": "green"}
LAB = {"c": "const", "k": "key", "n": "count", "N": "nonce"}
diag = [[0, 5, 10, 15], [1, 6, 11, 12], [2, 7, 8, 13], [3, 4, 9, 14]]
DC = ["#d9534f", "#2a8a2a", "#2563eb", "#b8860b"]
for panel in range(2):
    x0 = 20 + panel * 290
    for i in range(16):
        r, c = divmod(i, 4)
        group = c if panel == 0 else next(g for g, d in enumerate(diag) if i in d)
        s.rect(x0 + c * 60, 20 + r * 40, 54, 34, stroke=DC[group], fill="none", sw=2)
        s.text(x0 + c * 60 + 27, 20 + r * 40 + 16, i, size=10, color="gray")
        s.text(x0 + c * 60 + 27, 20 + r * 40 + 28, LAB[KIND[i]], size=11, color="black")
    s.text(x0 + 117, 196, "column round: 4 quarter rounds" if panel == 0 else "diagonal round: 4 quarter rounds", size=12, color="gray")
s.text(280, 214, "outline colour: which quarter round uses the word", size=11, color="gray")
s.save("img/state.svg")
