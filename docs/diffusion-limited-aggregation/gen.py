"""chance: where the eighth grain sticks to a lump of seven, in percent (tests/diffusion-limited-aggregation.test.js works them out).
cluster: 4,000 grains, grown by the post's own code in tools/cores/diffusion-limited-aggregation.js (run with node), the early ones
dark and the late ones light."""
import json, subprocess, sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

LUMP = [(x, 0) for x in range(-2, 3)] + [(0, 1), (0, 2)]
CHANCE = {(0, 3): 13, (1, 2): 7, (2, 1): 7, (3, 0): 14, (2, -1): 9, (1, -1): 4, (0, -1): 4, (1, 1): 0}
C = 56
s = SVG(7 * C + 4, 5 * C + 4)
X = lambda x: 2 + (x + 3) * C; Y = lambda y: 2 + (3 - y) * C
for x, y in LUMP: s.rect(X(x) + 2, Y(y) + 2, C - 4, C - 4, stroke="blue", fill="#dde6ff", sw=2)
for (x, y), n in CHANCE.items():
    for sx in {x, -x}:
        s.rect(X(sx) + 2, Y(y) + 2, C - 4, C - 4, stroke="gray", fill="white", dash=True)
        s.text(X(sx) + C / 2, Y(y) + C / 2 + 8, Plain(str(n)), size=22, color="black" if n > 10 else "gray")
s.save("img/chance.svg")

JS = r"""
const fs = require('fs');
const m = fs.readFileSync('../tools/cores/diffusion-limited-aggregation.js', 'utf8').match(/\/\/ BEGIN core\n([\s\S]*?)\/\/ END core/);
const C = new Function(m[1] + '\nreturn {dla};')();
let s = 12345; const rnd = () => (s = (s * 16807) % 2147483647) / 2147483647;
const r = C.dla(4000, 301, rnd);
console.log(JSON.stringify(r.pts));
"""
pts = json.loads(subprocess.run(["node", "-e", JS], capture_output=True, text=True, check=True).stdout)
R = max(max(abs(x), abs(y)) for x, y in pts) + 2
s = SVG(320, 320)
sc = 150 / R
d = {}
for k, (x, y) in enumerate(pts):
    band = min(4, k * 5 // len(pts))
    d.setdefault(band, []).append(f"M{160 + x * sc:.1f},{160 - y * sc:.1f}h{sc:.1f}")
for band, segs in sorted(d.items()):
    g = 40 + 45 * band
    s.parts.append(f'<path d="{"".join(segs)}" stroke="rgb({g // 3},{g // 2},{min(255, g + 60)})" stroke-width="{sc:.1f}" fill="none"/>')
s.save("img/cluster.svg")
