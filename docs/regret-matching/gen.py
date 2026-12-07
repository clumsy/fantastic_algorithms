"""Exploitability of the average strategy in Kuhn poker after T iterations of CFR and CFR+, on log-log axes,
computed by the post's own code in tools/cores/regret-matching.js (run with node). Exploitability is the average
of what the two players could gain by switching to a best response; 0 is an equilibrium."""
import json, math, subprocess, sys
sys.path.insert(0, "../tools")
from svg import SVG

TS = [10, 20, 50, 100, 200, 500, 1000, 2000, 5000, 10000]
JS = r"""
const fs = require('fs');
const m = fs.readFileSync('../tools/cores/regret-matching.js', 'utf8').match(/\/\/ BEGIN core\n([\s\S]*?)\/\/ END core/);
const C = new Function(m[1] + '\nreturn {kuhnCFR, kuhnExploitability};')();
const TS = %s;
console.log(JSON.stringify([false, true].map(p => TS.map(t => C.kuhnExploitability(C.kuhnCFR(t, p))))));
""" % json.dumps(TS)
cfr, plus = json.loads(subprocess.run(["node", "-e", JS], capture_output=True, text=True, check=True).stdout)
s = SVG(480, 250)
X = lambda t: 50 + (math.log10(t) - 1) / 3 * 380
Y = lambda e: 20 + (-math.log10(e) - 0.5) / 4 * 190
for e in (0.1, 0.01, 0.001, 0.0001):
    s.line(X(10), Y(e), X(10000), Y(e), color="#eeeeee", arrow=False)
    s.text(X(10) - 6, Y(e) + 4, e, size=10, color="gray", anchor="end")
for t in (10, 100, 1000, 10000):
    s.text(X(t), 230, f"{t:,}", size=10, color="gray")
s.text(X(316), 246, "iterations", size=11, color="gray")
for data, col, label, dash in ((cfr, "blue", "CFR", False), (plus, "red", "CFR+", True)):
    s.path("M" + " L".join(f"{X(t):.1f},{Y(e):.1f}" for t, e in zip(TS, data)), color=col, arrow=False, sw=2, dash=dash)
    s.text(X(10000) + 4, Y(data[-1]) + (0 if col == "blue" else 12), label, size=12, color=col, anchor="start")
s.save("img/convergence.svg")
print(cfr[-1], plus[-1])
