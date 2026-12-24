"""King and rook against king on the 8 x 8 board: for each square of the defending king, the longest forced
mate (in moves) over all positions with white to move, computed by the post's own code in
tools/cores/retrograde-analysis.js (run with node). The worst cases are in the middle; from a corner the
defender loses fastest."""
import json, subprocess, sys
sys.path.insert(0, "../tools")
from svg import Plain, SVG

JS = r"""
const fs = require('fs');
const m = fs.readFileSync('../tools/cores/retrograde-analysis.js', 'utf8').match(/\/\/ BEGIN core\n([\s\S]*?)\/\/ END core/);
const C = new Function(m[1] + '\nreturn {kingsEndgame};')();
const T = C.kingsEndgame(8, 'R'), mx = new Array(64).fill(0);
for (let i = 0; i < T.n; i += 2) if (T.legal[i] && T.value[i] === 1) { const d = T.decode(i); mx[d.bk] = Math.max(mx[d.bk], (T.depth[i] + 1) / 2); }
console.log(JSON.stringify(mx));
"""
mx = json.loads(subprocess.run(["node", "-e", JS], capture_output=True, text=True, check=True).stdout)
assert max(mx) == 16 and mx[0] == 12
s = SVG(420, 330)
CELL, X0, Y0 = 34, 40, 14
lo, hi = min(mx), max(mx)
for sq, v in enumerate(mx):
    r, c = divmod(sq, 8)
    x, y = X0 + c * CELL, Y0 + (7 - r) * CELL
    op = 0.06 + 0.42 * (v - lo) / (hi - lo)
    s.parts.append(f'<rect x="{x}" y="{y}" width="{CELL}" height="{CELL}" fill="red" fill-opacity="{op:.2f}" stroke="#999999" stroke-width="0.5"/>')
    s.text(x + CELL / 2, y + CELL / 2 + 5, v, size=13)
for c in range(8):
    s.text(X0 + c * CELL + CELL / 2, Y0 + 8 * CELL + 16, "abcdefgh"[c], size=12, color="gray")
for r in range(8):
    s.text(X0 - 10, Y0 + (7 - r) * CELL + CELL / 2 + 5, r + 1, size=12, color="gray")
s.text(X0 + 8 * CELL + 14, Y0 + 40, "longest mate,", size=12, color="gray", anchor="start")
s.text(X0 + 8 * CELL + 14, Y0 + 56, "in moves, by the", size=12, color="gray", anchor="start")
s.text(X0 + 8 * CELL + 14, Y0 + 72, "defending king's", size=12, color="gray", anchor="start")
s.text(X0 + 8 * CELL + 14, Y0 + 88, Plain("square (K+R v K)"), size=12, color="gray", anchor="start")
s.save("img/krk.svg")
