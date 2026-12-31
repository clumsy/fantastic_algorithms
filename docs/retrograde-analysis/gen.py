"""krk: king and rook against king. For each square of the black king, how many moves it takes at most, worked out by the post's own code
in tools/cores/retrograde-analysis.js (run with node)."""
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
C, X0, Y0 = 50, 34, 6
s = SVG(X0 + 8 * C + 8, Y0 + 8 * C + 34)
lo, hi = min(mx), max(mx)
for sq, v in enumerate(mx):
    r, c = divmod(sq, 8); x, y = X0 + c * C, Y0 + (7 - r) * C
    s.parts.append(f'<rect x="{x}" y="{y}" width="{C}" height="{C}" fill="blue" fill-opacity="{0.03 + 0.3 * (v - lo) / (hi - lo):.2f}" stroke="#999999" stroke-width="1"/>')
    s.text(x + C / 2, y + C / 2 + 7, Plain(str(v)), size=20)
for k in range(8): s.text(X0 + k * C + C / 2, Y0 + 8 * C + 25, Plain("abcdefgh"[k]), size=19, color="gray"); s.text(17, Y0 + (7 - k) * C + C / 2 + 7, Plain(str(k + 1)), size=19, color="gray")
s.save("img/krk.svg")
