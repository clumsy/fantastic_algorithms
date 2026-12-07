"""A diffusion-limited aggregation cluster of 4,000 particles, computed by the post's own code in
tools/cores/diffusion-limited-aggregation.js (run with node), coloured by arrival order from dark (early) to light
(late): the tips keep growing while the fjords between them fill in almost nothing."""
import json, subprocess, sys
sys.path.insert(0, "../tools")
from svg import SVG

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
print(len(pts), R)
