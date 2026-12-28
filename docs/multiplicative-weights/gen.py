"""Rock, paper, scissors in which rock against scissors counts double: for runs of T rounds, what your average play is
sure to get (blue) and the most you could get against the other player's average (red) close in on 0, the game's value.
Computed by the post's own code in tools/cores/multiplicative-weights.js, run with node."""
import json, math, subprocess, sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

A = [[0, -1, 2], [1, 0, -1], [-2, 1, 0]]
JS = r"""
const fs = require('fs');
const m = fs.readFileSync('../tools/cores/multiplicative-weights.js', 'utf8').match(/\/\/ BEGIN core\n([\s\S]*?)\/\/ END core/);
const C = new Function(m[1] + '\nreturn {mwZeroSum};')();
console.log(JSON.stringify([10, 20, 50, 100, 200, 500, 1000, 2000, 5000, 20000].map(t => { const q = C.mwZeroSum(%s, t); return { t, lower: q.lower, upper: q.upper, x: q.x }; })));
""" % json.dumps(A)
B = json.loads(subprocess.run(["node", "-e", JS], capture_output=True, text=True, check=True).stdout)
shown = {b["t"]: [round(100 * v) for v in b["x"]] for b in B}
assert shown[10] == [29, 48, 23] and shown[1000] == [26, 49, 25] and shown[20000] == [25, 50, 25], shown    # the table in the post
s = SVG(470, 262)
X = lambda t: 58 + (math.log10(t) - 1) / (math.log10(20000) - 1) * 396
Y = lambda v: 118 - v * 900
for v, name in ((0.1, "0.1"), (0.05, "0.05"), (0, "0"), (-0.05, "\u22120.05"), (-0.1, "\u22120.1")):
    s.line(X(10), Y(v), X(20000), Y(v), color="#bbbbbb" if v == 0 else "#eeeeee", arrow=False)
    s.text(X(10) - 8, Y(v) + 5, Plain(name), size=15, color="gray", anchor="end")
for t in (10, 100, 1000, 10000):
    s.text(X(t), 230, Plain(f"{t:,}"), size=15, color="gray")
for key, col in (("lower", "blue"), ("upper", "red")):
    s.path("M" + " L".join(f"{X(b['t']):.1f},{Y(b[key]):.1f}" for b in B), color=col, arrow=False, sw=2.2)
s.text(X(130), Y(0.062), Plain("you get at most this"), size=16, color="red", anchor="start")
s.text(X(130), Y(-0.062), Plain("you are sure to get this"), size=16, color="blue", anchor="start")
s.text(X(450), 254, Plain("rounds"), size=16, color="gray")
s.save("img/bounds.svg")
