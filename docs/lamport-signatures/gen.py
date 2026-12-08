"""Left: a Lamport signature on the first 8 of the 256 bits of a message hash. Each bit position has two secrets,
for 0 and for 1; the signature reveals the one matching the bit (filled), and the public key is the hashes of all
of them. Right: the Merkle signature scheme, 8 one-time public keys as the leaves of a Merkle tree whose root is the
long-term public key; signing with key 5 also sends its 3 sibling hashes (blue)."""
import hashlib, sys
sys.path.insert(0, "../tools")
from svg import SVG

h = hashlib.sha256(b"pay bob 5").digest()
bits = [h[0] >> (7 - i) & 1 for i in range(8)]
s = SVG(560, 230)
for i, b in enumerate(bits):
    x = 20 + i * 34
    s.text(x + 12, 22, b, size=14, color="red")
    for v in (0, 1):
        y = 40 + v * 40
        rev = v == b
        s.rect(x, y, 24, 28, stroke="red" if rev else "#999999", fill="#ffdede" if rev else "none", sw=1.6 if rev else 1)
        s.text(x + 12, y + 19, f"s{v}", size=10, color="red" if rev else "gray")
        s.rect(x, 125 + v * 24, 24, 20, stroke="#999999", fill="none")
        s.text(x + 12, 139 + v * 24, f"H{v}", size=9, color="gray")
s.text(20 + 4 * 34, 190, "hash bits (top), secrets for 0 and 1, revealed ones in red;", size=11, color="gray")
s.text(20 + 4 * 34, 206, "public key: the hash of every secret, H0 and H1 (bottom)", size=11, color="gray")
# the Merkle tree of 8 keys
X0, W = 330, 210
leaf = lambda j: X0 + j * W / 7
path = [5]
lv = [(leaf(j), 160) for j in range(8)]
levels = [lv]
while len(lv) > 1:
    lv = [((lv[i][0] + lv[i + 1][0]) / 2, lv[i][1] - 45) for i in range(0, len(lv), 2)]; levels.append(lv)
idx, sib = 5, []
for d in range(3): sib.append((d, idx ^ 1)); idx //= 2
pidx = [5 >> d for d in range(4)]
for d in range(3):
    for i, (x, y) in enumerate(levels[d]):
        px, py = levels[d + 1][i // 2]
        on = pidx[d] == i
        s.line(x, y - 8, px, py + 8, color="red" if on else "#999999", arrow=False, sw=2 if on else 1)
for d, lvl in enumerate(levels):
    for i, (x, y) in enumerate(lvl):
        col = "red" if pidx[min(d, 3)] == i else "blue" if (d, i) in sib else "black"
        s.circle(x, y, 8, stroke=col, fill="white", sw=2 if col != "black" else 1)
        if d == 0: s.text(x, y + 24, f"pk{i}", size=10, color=col)
s.text(levels[3][0][0], levels[3][0][1] - 14, "public key = root", size=11, color="red")
s.text(X0 + W / 2, 214, "signing with key 5: send pk5 and the blue hashes", size=11, color="gray")
s.save("img/schemes.svg")
