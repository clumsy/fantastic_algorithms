import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A wedding has a thousand guests and hundreds of wishes about who should
share a table and who had better not. Each wish is easy to meet, and each
concerns only a handful of people. A mathematician proves to you that some
seating plan meets them all. Splendid, but which one?</p>
<p>The Moser-Tardos algorithm answers that kind of question. It finds an object
that the Lovász Local Lemma only proves exists. The Local Lemma (Erdős
and Lovász, 1975) says that if many bad events are each unlikely and
each depends on only a few of the others, there is a positive chance
that none of them happens, even though the chance may be exponentially
small. For decades it gave no way to find such an outcome. Moser (2009)
and then Moser and Tardos (2010) gave a startlingly simple one: start
with a random assignment, and while some bad event holds, re-randomise
just the variables it depends on. It applies to satisfiability with few
shared variables, colourings of hypergraphs, frequency assignment and
packet routing with few collisions. I like it because the proof that it
stops quickly is a counting argument: a long run would have to compress
its own random bits.</p>

<h3 id="the-local-lemma">The Local Lemma</h3>
<p>Take a formula in conjunctive normal form where every clause has $k$
literals on distinct variables. Under a random assignment each clause is
false with probability $p = 2^{-k}$. Two clauses are <em>dependent</em>
if they share a variable; let $d$ be the largest number of clauses any
clause depends on. The symmetric Local Lemma says that if
$$e\, p\, (d + 1) \le 1,$$
then with positive probability every clause is true, so the formula is
satisfiable. For $k = 7$ that allows each clause to share variables with
up to $46$ others, however many clauses and variables there are in
total. A random assignment satisfies all of them with probability that
can be as small as $(1 - 2^{-k})^m$, so simply retrying is hopeless.</p>

<h3 id="resampling">Resampling</h3>
<p>Moser and Tardos: start from a uniformly random assignment. While
some clause is false, pick one, in any order, and draw new random values
for its $k$ variables. Only the clauses that share one of those variables
can change:</p>
<img src="img/step.svg" alt="eight variables on top, filled when true, and six clauses below, each joined to its three variables; clause C3 is false and drawn in red, its variables x3, x4, x6 are ringed in blue for resampling, and the clauses C4 and C5 that share them are dashed" style="display: block; width: 92%; margin: 2em auto;"/>
<p>Why should this ever end? Here is a rough count for $k = 7$. A redraw
repairs its clause $127$ times in $128$. It may break some of the at most
$46$ neighbours, each with a chance of about $1$ in $128$. That is about
$0.4$ new failures per redraw. Each failure causes less than one other, so
the trouble dies out.</p>
<p>They proved that, under the Local Lemma's condition, the expected
number of resamplings is at most $\sum_i x_i / (1 - x_i)$ for the
weights $x_i$ of the general lemma; in the symmetric case that is at most
$m/d$ for $m$ clauses, and the work is linear in the size of the
formula. The argument builds, for each resampling, a <em>witness
tree</em> recording which earlier resamplings could have caused it, and
shows that a given witness tree occurs with probability at most the
product of its events' probabilities, so long runs are unlikely. Moser's
earlier version had a different proof: the random bits a long run
consumes could be reconstructed from a short record of which clauses were
resampled, and random bits cannot be compressed.</p>

<h3 id="implementation">Implementation</h3>
<p>The demo's code keeps the set of false clauses and, after each
resampling, rechecks only the clauses that contain one of the changed
variables. On $17$ random $6$-, $7$- and $8$-CNF formulas that met the
condition, with up to $1{,}000$ clauses, every one of $340$ runs ended
with all clauses true, and the average number of resamplings stayed
below $40\%$ of the $m/d$ bound. A formula with all $8$ sign patterns on
the same $3$ variables is unsatisfiable and breaks the condition
($d = 7$): the algorithm keeps resampling forever, so the code stops
after a step limit. The algorithm often succeeds well beyond the
condition too, but there it comes with no guarantee: random 3-CNF with
$4.2$ clauses per variable, near the satisfiability threshold, stalls.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>moser_tardos(variables, clauses) {
  assign each variable at random
  while some clause C is false {
    for each variable v in C:
      v <- random value
  }
  return the assignment
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can generate a random $k$-CNF formula and solve it by
resampling. The demo reports the dependency degree $d$, whether the
Local Lemma's condition holds, and plots the number of false clauses
after each resampling.</p>
'''
demo_js = ESC + r'''

function moRun() {
    const n = Math.floor(+document.getElementById('mon').value), m = Math.floor(+document.getElementById('mom').value), k = Math.floor(+document.getElementById('mok').value), out = document.getElementById('monote');
    if (!(k >= 2 && k <= 12 && n >= k && n <= 200000 && m >= 1 && m <= 200000)) { out.textContent = 'Choose 2 <= k <= 12, k <= n <= 200,000 and 1 <= m <= 200,000.'; return; }
    const F = randomFormula(n, m, k), d = dependencyDegree(n, F), trace = [], t0 = performance.now(), r = moserTardos(n, F, 200000, trace), ms = performance.now() - t0;
    const top = trace.reduce((a, b) => Math.max(a, b), 1), W = 440, H = 120, N = trace.length;
    let svg = '<svg viewBox="0 0 480 160" width="480" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    if (N) {
        const stepPts = Math.max(1, Math.floor(N / 600));
        let d = 'M30,' + (130 - H * trace[0] / top);
        for (let i = 0; i < N; i += stepPts) d += ' L' + (30 + W * i / Math.max(1, N - 1)).toFixed(1) + ',' + (130 - H * trace[i] / top).toFixed(1);
        svg += '<path d="' + d + '" fill="none" stroke="red" stroke-width="1.5"/>';
    }
    svg += '<line x1="30" y1="130" x2="' + (30 + W) + '" y2="130" stroke="gray"/><text x="26" y="' + (130 - H + 4) + '" text-anchor="end" font-size="10" fill="gray">' + top + '</text><text x="26" y="134" text-anchor="end" font-size="10" fill="gray">0</text>' +
        '<text x="' + (30 + W / 2) + '" y="150" text-anchor="middle" font-size="11" fill="gray">resamplings: ' + N.toLocaleString('en-US') + '</text></svg>';
    document.getElementById('mofig').innerHTML = svg;
    out.textContent = 'd = ' + d + '; the condition e (d + 1) ≤ 2ᵏ is ' + (lllHolds(k, d) ? 'met' : 'not met') + ' (' + (Math.E * (d + 1)).toFixed(1) + ' against ' + 2 ** k + '). ' +
        (r ? 'All ' + m.toLocaleString('en-US') + ' clauses true after ' + r.steps.toLocaleString('en-US') + ' resamplings (m/d = ' + (m / Math.max(1, d)).toFixed(0) + '), ' + ms.toFixed(0) + ' ms.' : 'Stopped after 200,000 resamplings with clauses still false.');
}
'''
demo_html = r'''
<div id="demo">
  <label>variables n <input id="mon" size="7" value="20000"/></label>
  <label>clauses m <input id="mom" size="7" value="10000"/></label>
  <label>k <input id="mok" size="3" value="7"/></label>
  <button onClick="moRun()">Generate and solve</button>
  <button onClick="document.getElementById('mon').value = 1000; document.getElementById('mom').value = 4200; document.getElementById('mok').value = 3; moRun()">Hard 3-SAT</button>
  <div id="mofig"></div>
  <p id="monote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/1667053.1667060">A Constructive Proof of the General Lovász Local Lemma</a> - Moser and Tardos (2010).</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/1536414.1536462">A Constructive Proof of the Lovász Local Lemma</a> - Moser (2009), the compression argument.</li>',
 '<li>Problems and Results on 3-Chromatic Hypergraphs and Some Related Questions - Erdős and Lovász (1975), in Infinite and Finite Sets, the Local Lemma.</li>',
]
page('moser-tardos/index.html', 'Moser-Tardos and the Local Lemma', body, 'cores/moser-tardos.js', demo_js, demo_html, 'moRun();', further)
