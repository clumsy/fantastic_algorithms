"""ledger (below): a source a, b, c, d with probabilities 1/2, 1/4, 1/8, 1/8 coded two ways. Its own code spends
log2(1/p) = 1, 2, 3, 3 bits; a plain 2-bit code, which is the right code for the uniform q = 1/4 each, spends 2, 2,
2, 2. Per symbol the extra is +1, 0, -1, -1 bits, but weighted by how often each symbol occurs it averages
+0.25: entropy 1.75 + KL 0.25 = cross-entropy 2.

entropy: left, the entropy of a coin with heads probability p, H(p) = p log2(1/p) + (1 - p) log2(1/(1 - p)), with
p = 0.5 (1 bit) and p = 0.9 (0.469 bits) marked. Right, the bits per toss that a Huffman code uses on blocks of 1 to
8 tosses of the 0.9 coin, falling from 1 towards the entropy line."""
import sys, math, heapq, itertools
sys.path.insert(0, "../tools")
from svg import SVG

H = lambda p: 0 if p in (0, 1) else -p * math.log2(p) - (1 - p) * math.log2(1 - p)
def huff_avg(probs):
    h = [(q, i) for i, q in enumerate(probs)]; heapq.heapify(h); total, cnt = 0, len(h)
    while len(h) > 1:
        a, _ = heapq.heappop(h); b, _ = heapq.heappop(h); total += a + b; heapq.heappush(h, (a + b, cnt)); cnt += 1
    return total
blocks = []
for k in range(1, 9):
    probs = [math.prod(t) for t in itertools.product([0.9, 0.1], repeat=k)]
    blocks.append(huff_avg(probs) / k)
assert abs(H(0.9) - 0.469) < 1e-3 and blocks[0] == 1 and blocks[-1] < 0.5
s = SVG(660, 260)
X0, Y0, W, Hh = 50, 30, 250, 180
px = lambda p: X0 + W * p; py = lambda v: Y0 + Hh * (1 - v)
s.line(X0, Y0 + Hh, X0 + W, Y0 + Hh, color="gray", arrow=False); s.line(X0, Y0, X0, Y0 + Hh, color="gray", arrow=False)
s.path("M" + " L".join(f"{px(i / 200):.1f},{py(H(i / 200)):.1f}" for i in range(201)), color="blue", arrow=False, sw=2)
for p, lab in ((0.5, "1 bit"), (0.9, "0.469")):
    s.circle(px(p), py(H(p)), 4, stroke="red", fill="red")
    s.text(px(p) + (0 if p == 0.5 else 8), py(H(p)) + (22 if p == 0.5 else -9), f"p = {p}: {lab}", size=11, color="red", anchor="middle" if p == 0.5 else "start")
for v in (0, 0.5, 1): s.text(px(v), Y0 + Hh + 15, v, size=10, color="gray"); s.text(X0 - 6, py(v) + 4, v, size=10, color="gray", anchor="end")
s.text(X0 + W / 2, Y0 + Hh + 32, "probability of heads p", size=11, color="gray")
s.text(X0 + W / 2, 18, "entropy H(p) in bits per toss", size=12, color="gray")
X1, BW = 380, 30
for k, b in enumerate(blocks, 1):
    x = X1 + (k - 1) * BW
    s.rect(x, py(b), BW - 6, Y0 + Hh - py(b), stroke="black", fill="#eeeeee")
    s.text(x + (BW - 6) / 2, Y0 + Hh + 15, k, size=10, color="gray")
    s.text(x + (BW - 6) / 2, py(b) - 4, f"{b:.2f}", size=9, color="gray")
s.line(X1 - 6, py(H(0.9)), X1 + 8 * BW, py(H(0.9)), color="red", dash=True, arrow=False)
s.text(X1 + 8 * BW + 4, py(H(0.9)) + 4, "H", size=12, color="red", anchor="start", italic=True)
s.line(X1 - 6, Y0 + Hh, X1 + 8 * BW, Y0 + Hh, color="gray", arrow=False)
s.text(X1 + 4 * BW - 3, Y0 + Hh + 32, "tosses per Huffman block", size=11, color="gray")
s.text(X1 + 4 * BW - 3, 18, "bits per toss for the 0.9 coin", size=12, color="gray")
s.save("img/entropy.svg")
print([round(b, 3) for b in blocks])

# the bits ledger
syms, P, Q = "abcd", [0.5, 0.25, 0.125, 0.125], [0.25] * 4
own = [math.log2(1 / x) for x in P]; used = [math.log2(1 / x) for x in Q]
Hp = sum(p * l for p, l in zip(P, own)); Hpq = sum(p * l for p, l in zip(P, used)); D = Hpq - Hp
assert (Hp, Hpq, D) == (1.75, 2.0, 0.25) and [u - o for o, u in zip(own, used)] == [1, 0, -1, -1]
s = SVG(680, 300)
U = 52                                            # pixels per bit
s.text(20, 22, "symbol", size=11, color="gray", anchor="start"); s.text(80, 22, "p", size=11, color="gray", italic=True)
s.text(120, 22, "bits with its own code (blue) and with the 2-bit code (outline)", size=11, color="gray", anchor="start")
for i, (c, p, o, u) in enumerate(zip(syms, P, own, used)):
    y = 40 + i * 50
    s.text(40, y + 22, c, size=15, italic=True)
    s.text(80, y + 22, ["1/2", "1/4", "1/8", "1/8"][i], size=12)
    s.rect(120, y + 4, o * U, 14, stroke="blue", fill="#dde6ff")
    s.rect(120, y + 22, u * U, 14, stroke="black")
    s.text(120 + o * U + 6, y + 15, f"{o:g}", size=10, color="blue", anchor="start")
    s.text(120 + u * U + 6, y + 33, f"{u:g}", size=10, anchor="start")
    ex = u - o
    s.text(310, y + 25, ("+" if ex > 0 else "−" if ex < 0 else "") + f"{abs(ex):g} bit" + ("s" if abs(ex) != 1 else ""), size=12, color="red" if ex > 0 else "#2a8a2a" if ex < 0 else "gray", anchor="start")
    s.text(375, y + 25, f"× {['1/2', '1/4', '1/8', '1/8'][i]}", size=11, color="gray", anchor="start")
s.text(24, 255, "average extra = (+1)·1/2 + 0·1/4 + (−1)·1/8 + (−1)·1/8 = +0.25 bits", size=12, color="red", anchor="start")
# the stacked bar: entropy + KL = cross-entropy
X, B = 500, 130 / 2.0                             # 130 px for 2 bits
base = 250
s.rect(X, base - Hp * B, 46, Hp * B, stroke="blue", fill="#dde6ff")
s.rect(X, base - Hpq * B, 46, D * B, stroke="red", fill="#ffdede")
s.text(X + 56, base - Hp * B / 2 + 4, "H(p) = 1.75", size=12, color="blue", anchor="start")
s.text(X + 56, base - Hp * B / 2 + 20, "needed", size=10, color="gray", anchor="start")
s.text(X + 56, base - Hp * B - D * B / 2 + 4, "D(p || q) = 0.25", size=12, color="red", anchor="start")
s.text(X + 56, base - Hp * B - D * B / 2 + 18, "extra", size=10, color="gray", anchor="start")
s.line(X - 6, base - Hpq * B, X + 52, base - Hpq * B, color="black", arrow=False)
s.text(X + 23, base - Hpq * B - 10, "H(p, q) = 2: paid", size=12)
s.text(X + 23, base + 18, "average bits per symbol", size=10, color="gray")
s.save("img/ledger.svg")
