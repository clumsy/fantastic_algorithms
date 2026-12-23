import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You are writing a guest list. Ann or Bob has to be there. If Ann
comes, so must Cy. Bob and Cy can't be in the same room. Is there a list
that works? As long as every condition is about two people, you can find
out in linear time. With three people in a condition, nobody knows a
fast way.</p>
<p>This is 2-SAT: deciding
whether a formula made of clauses with two literals each, such as $(a
\lor b) \land (\lnot a \lor c)$, can be satisfied, and finding a
satisfying assignment. General satisfiability is NP-complete, but with
two literals per clause it reduces to
<a href="../tarjan-scc/index.html">Tarjan's Strongly Connected Components</a>.
Many puzzles and scheduling problems with "either this or that"
constraints, such as placing labels on a map so that none overlap or
choosing one of two time slots per meeting, are 2-SAT. I'm fond of it
because a logic problem becomes a reachability question in a graph.</p>

<h3 id="implications">Implications</h3>
<p>The clause $a \lor b$ says: if $a$ is false then $b$ must be true,
and if $b$ is false then $a$ must be true. Make a vertex for every
literal, $x$ and $\lnot x$ for every variable, and two edges per
clause: $\lnot a \to b$ and $\lnot b \to a$. Here is the implication
graph of
$$ (a \lor b) \land (\lnot a \lor c) \land (\lnot b \lor \lnot c) \land (\lnot c \lor d) \land (b \lor \lnot d), $$
with the two strongly connected components of more than one literal in
colour:</p>
<img src="img/implications.svg" alt="the implication graph; one component holds b, not a and not c, another holds a, c and not b" style="display: block; width: 75%; margin: 2em auto;"/>
<p>Literals in one component imply each other, so they must all have the
same value. The formula is unsatisfiable exactly when some variable and
its negation land in the same component: then $x$ implies $\lnot x$
and $\lnot x$ implies $x$.</p>

<h3 id="choosing-values">Choosing Values</h3>
<p>Otherwise, an assignment comes from the order of the components.
Contract each component to a vertex; the result is acyclic. For every
variable, set $x$ true when $x$'s component comes <em>after</em>
$\lnot x$'s in topological order, and false otherwise. So if $\lnot x$
leads to $x$, then $x$ becomes true. It has to: assuming that it is
false would force it to be true.</p>
<p>A true literal never implies a false one. Suppose $p$ is true, $q$ is
false and $p \to q$. Then $\lnot p$ comes before $p$, $p$ is not later
than $q$, and $q$ comes before $\lnot q$. But the same clause also gives
$\lnot q \to \lnot p$, so $\lnot q$ is not later than $\lnot p$. That
closes a circle, and an order has none.</p>
<p>Tarjan's algorithm already outputs components in reverse topological
order, so the rule is a comparison of component numbers. In the example
that sets $b$ true and $a$, $c$, $d$ false (shaded, bold): every clause
holds.</p>
<p>The whole procedure is linear in the number of clauses. On $1{,}000$
random formulas of up to $7$ variables, the demo's code agreed with
trying all assignments every time.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>two_sat(clauses) {
  for each clause (a or b): add edges not a -> b and not b -> a
  comp <- strongly connected components (Tarjan: reverse topological numbering)
  for each variable x {
    if comp(x) = comp(not x) then return unsatisfiable
    x <- (comp(x) < comp(not x))          # x's component is later in topological order
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can enter clauses, one pair of literals per line or
comma-separated, with "-" for negation, such as "-a b".</p>
'''
demo_js = ESC + r'''

function tsRun() {
    const vars = [], id = {}, clauses = [], bad = [];
    const litOf = s => { const neg_ = s.startsWith('-') || s.startsWith('!') || s.startsWith('¬'), v = neg_ ? s.slice(1) : s; if (!v) return null; if (!(v in id)) { id[v] = vars.length; vars.push(v); } return neg_ ? neg(id[v]) : lit(id[v]); };
    document.getElementById('tsin').value.split(/[\n,]+/).map(s => s.trim()).filter(Boolean).forEach(c => {
        const p = c.split(/\s+|\s*(?:or|∨|\|)\s*/).filter(Boolean);
        const ls = p.map(litOf);
        if (ls.length === 1 && ls[0] !== null) clauses.push([ls[0], ls[0]]);
        else if (ls.length === 2 && ls.every(l => l !== null)) clauses.push(ls); else bad.push(c);
    });
    const v = twoSat(vars.length, clauses), name = l => (l & 1 ? '¬' : '') + vars[l >> 1];
    let msg;
    if (!v) msg = '<b>Unsatisfiable</b>: some variable and its negation imply each other.';
    else msg = '<b>Satisfiable</b>: ' + vars.map((x, i) => escapeHtml(x) + ' = ' + (v[i] ? 'true' : 'false')).join(', ') + '.<br/>Check: ' +
        clauses.map(([a, b]) => { const ok = (l => (l & 1) ? !v[l >> 1] : v[l >> 1]); return '(' + escapeHtml(name(a)) + (a === b ? '' : ' ∨ ' + escapeHtml(name(b))) + ') ' + (ok(a) || ok(b) ? '✓' : '✗'); }).join(' ');
    document.getElementById('tsout').innerHTML = '<p>' + clauses.length + ' clauses over ' + vars.length + ' variables. ' + msg + (bad.length ? '<br/>Skipped (need one or two literals): ' + bad.map(escapeHtml).join(', ') : '') + '</p>';
}
function tsExample(s) { document.getElementById('tsin').value = s; tsRun(); }
'''
demo_html = r'''
<div id="demo">
  <textarea id="tsin" rows="3" cols="60" oninput="tsRun()">a b, -a c, -b -c, -c d, b -d</textarea><br/>
  <button onClick="tsExample('a b, -a b, a -b, -a -b')">An unsatisfiable one</button>
  <button onClick="tsExample('x1 x2, -x1 x3, -x2 -x3, x3 x4, -x4 -x1, x2 x4')">Another</button>
  <div id="tsout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1016/0020-0190(79)90002-4">A Linear-Time Algorithm for Testing the Truth of Certain Quantified Boolean Formulas</a> - Aspvall, Plass and Tarjan (1979), the algorithm.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/2-satisfiability">2-satisfiability</a> - Wikipedia, with many applications.</li>',
]
page('two-sat/index.html', '2-SAT', body, 'cores/two-sat.js', demo_js, demo_html, 'tsRun();', further)
