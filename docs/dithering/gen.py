"""strips: a grey gradient from black to white, 120 x 14 pixels, shown with black and white pixels only: a plain threshold,
ordered dithering with an 8 x 8 Bayer matrix, and Floyd-Steinberg error diffusion. Each black pixel is a small square."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

W, H, px = 120, 14, 4.5
img = [[j / (W - 1) for j in range(W)] for _ in range(H)]
def bayer(n):
    if n == 1: return [[0]]
    m = bayer(n // 2); h = n // 2
    return [[4 * m[i % h][j % h] + [[0, 2], [3, 1]][i // h][j // h] for j in range(n)] for i in range(n)]
B = bayer(8)
thr = [[1 if v >= 0.5 else 0 for v in r] for r in img]
ordd = [[1 if v > (B[i % 8][j % 8] + 0.5) / 64 else 0 for j, v in enumerate(r)] for i, r in enumerate(img)]
e = [r[:] for r in img]; fs = [[0] * W for _ in range(H)]
for i in range(H):
    for j in range(W):
        v = e[i][j]; q = 1 if v >= 0.5 else 0; err = v - q; fs[i][j] = q
        for dy, dx, w in ((0, 1, 7 / 16), (1, -1, 3 / 16), (1, 0, 5 / 16), (1, 1, 1 / 16)):
            y, x = i + dy, j + dx
            if y < H and 0 <= x < W: e[y][x] += err * w
s = SVG(W * px + 150, 3 * (H * px + 22) + 10)
for k, (name, out) in enumerate((("threshold", thr), ("ordered (Bayer)", ordd), ("Floyd-Steinberg", fs))):
    y0 = 10 + k * (H * px + 22)
    d = "".join(f"M{j * px:.1f},{y0 + i * px:.1f}h{px}v{px}h-{px}z" for i in range(H) for j in range(W) if not out[i][j])
    s.rect(0, y0, W * px, H * px, stroke="#999999", fill="white", sw=0.5)
    s.parts.append(f'<path d="{d}" fill="black"/>')
    s.text(W * px + 10, y0 + H * px / 2 + 5, name, size=15, color="gray", anchor="start")
s.save("img/strips.svg")
