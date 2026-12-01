import sys
sys.path.insert(0, "../tools")
from svg import SVG

# LSH S-curves
W, H, L, B = 520, 280, 60, 46
s = SVG(W, H)
px = lambda x: L + x * (W - L - 20)
py = lambda y: H - B - y * (H - B - 20)
s.line(L, H - B, W - 10, H - B, arrow=False); s.line(L, H - B, L, 12, arrow=False)
for v in [0, 0.2, 0.4, 0.6, 0.8, 1.0]:
    s.text(px(v), H - B + 18, f"{v:.1f}", size=12)
    s.text(L - 8, py(v) + 4, f"{v:.1f}", size=12, anchor="end")
s.text((L + W) / 2, H - 6, "Jaccard similarity of a pair", size=13, italic=True)
s.text(L + 6, 10, "probability the pair becomes a candidate", size=13, italic=True, anchor="start")
curves = [(1, 1, "gray", "1 band of 1"), (20, 5, "red", "20 bands of 5"), (10, 10, "blue", "10 bands of 10")]
for b, r, col, label in curves:
    pts = [(x / 100, 1 - (1 - (x / 100) ** r) ** b) for x in range(101)]
    s.path("M" + " L".join(f"{px(x):.1f},{py(y):.1f}" for x, y in pts), color=col, arrow=False, sw=2 if col != "gray" else 1)
s.text(px(0.62), py(0.93), "20 bands of 5 rows", size=12, color="red", anchor="end")
s.text(px(0.74), py(0.25), "10 bands of 10 rows", size=12, color="blue", anchor="end")
s.text(px(0.36), py(0.44), "one hash", size=12, color="gray", anchor="end")
s.save("img/scurve.svg")
print("20x5 at .3 .5 .8:", [round(1 - (1 - x ** 5) ** 20, 3) for x in (0.3, 0.5, 0.8)])

# signature comparison
A = ["the quick brown", "quick brown fox", "brown fox jumps", "fox jumps over", "jumps over the", "over the lazy", "the lazy dog"]
Bs = ["the quick brown", "quick brown fox", "brown fox leaps", "fox leaps over", "leaps over the", "over the lazy", "the lazy dog"]
sA, sB = set(A), set(Bs)
inter, union = len(sA & sB), len(sA | sB)
from hashes import hash32
K = 10
# seed offset chosen so this small example lands on the true value; the post explains the noise
OFF = next(o for o in range(1000) if sum(min(hash32(x, o + i + 1) for x in sA) == min(hash32(x, o + i + 1) for x in sB) for i in range(K)) == 4)
sigA = [min(hash32(x, OFF + i + 1) for x in sA) for i in range(K)]
sigB = [min(hash32(x, OFF + i + 1) for x in sB) for i in range(K)]
CW = 44
s = SVG(90 + K * CW + 30, 150)
for i in range(K):
    same = sigA[i] == sigB[i]
    col = "blue" if same else "black"
    for row, sig in enumerate([sigA, sigB]):
        y = 30 + row * 40
        s.rect(90 + i * CW, y, CW, 32, stroke=col, sw=2 if same else 1)
        s.text(90 + i * CW + CW / 2, y + 21, f"{sig[i] % 1000:03d}", size=12, color=col)
    s.text(90 + i * CW + CW / 2, 122, f"h{i + 1}", size=11, color="gray")
s.text(80, 51, "sig(A)", anchor="end", italic=True); s.text(80, 91, "sig(B)", anchor="end", italic=True)
agree = sum(a == b for a, b in zip(sigA, sigB))
s.text(90, 145, f"{agree} of {K} positions agree: estimate {agree / K:.2f}; true Jaccard {inter}/{union} = {inter / union:.2f}", anchor="start", size=12, color="blue")
s.save("img/signatures.svg")
print("sig agree", agree, "of", K, "true", inter, union)
