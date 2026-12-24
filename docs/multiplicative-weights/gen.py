"""Freund and Schapire's scheme on a 4 x 4 zero-sum game (rock-paper-scissors-like, with a fourth action):
for runs of T rounds, the value the row player's average strategy guarantees (lower bound, blue) and the most
the row player could get against the column player's average (upper bound, red) close in on the game's value.
Computed by the post's own code in tools/cores/multiplicative-weights.js, run with node."""
import json, math, subprocess, sys
sys.path.insert(0, "../tools")
from svg import SVG, Tex

A = [[0, -1, 1, 0.3], [1, 0, -1, -0.2], [-1, 1, 0, 0.1], [-0.5, 0.4, 0.2, 0]]
JS = r"""
const fs = require('fs');
const m = fs.readFileSync('../tools/cores/multiplicative-weights.js', 'utf8').match(/\/\/ BEGIN core\n([\s\S]*?)\/\/ END core/);
const C = new Function(m[1] + '\nreturn {mwZeroSum};')();
const r = C.mwZeroSum(%s, 20000), out = [];
for (const t of [10, 20, 50, 100, 200, 500, 1000, 2000, 5000]) { const q = C.mwZeroSum(%s, t); out.push({ t, lower: q.lower, upper: q.upper }); }
out.push({ t: 20000, lower: r.lower, upper: r.upper });
console.log(JSON.stringify(out));
""" % (json.dumps(A), json.dumps(A))
B = json.loads(subprocess.run(["node", "-e", JS], capture_output=True, text=True, check=True).stdout)
s = SVG(560, 245)
X = lambda t: 50 + (math.log10(t) - 1) / (math.log10(20000) - 1) * 380
Y = lambda v: 200 - (v + 0.1) * 450
for v in (-0.1, -0.05, 0, 0.05, 0.1, 0.15, 0.2, 0.25):
    s.line(X(10), Y(v), X(20000), Y(v), color="#eeeeee", arrow=False)
    s.text(X(10) - 6, Y(v) + 4, f"{v:g}", size=10, color="gray", anchor="end")
for t in (10, 100, 1000, 10000):
    s.text(X(t), 224, f"{t:,}", size=10, color="gray")
pts = [b for b in B if b["t"] >= 10]
for key, col, label in (("lower", "blue", Tex(r"guaranteed by $\bar x$")), ("upper", "red", Tex(r"best reply to $\bar y$"))):
    s.path("M" + " L".join(f"{X(b['t']):.1f},{Y(b[key]):.1f}" for b in pts), color=col, arrow=False, sw=2)
    s.text(X(20000) + 4, Y(pts[-1][key]) + (14 if key == "lower" else -4), label, size=11, color=col, anchor="start")
s.text(X(450), 242, Tex("rounds $T$ (each point a separate run of $T$ rounds)"), size=11, color="gray")
s.save("img/bounds.svg")
print(pts[-1])
