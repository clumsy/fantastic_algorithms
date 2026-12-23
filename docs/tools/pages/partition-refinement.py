import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>People stand in a hall in groups. "Everybody with a dog, step
forward!" Every group that has dog owners in it is now two groups.
Nobody else had to move, and nobody had to count the groups.</p>
<p>This is partition refinement: maintaining a partition
of a set into classes, and splitting every class by a pivot set $S$
into the part inside $S$ and the part outside, in time proportional
to $|S|$ alone. That one operation drives Hopcroft's minimisation of
finite automata, lexicographic BFS for recognising chordal graphs,
graph isomorphism heuristics and the "refine until stable" loop of many
static analyses. I'm fond of it because a split that looks like it must
touch whole classes is done by swapping a few array entries.</p>

<h3 id="classes-as-slices">Classes as Slices</h3>
<p>Keep all elements in one array, each class a contiguous slice of it,
plus, for every element, its position and its class. To refine by $S$,
move each element of $S$ to the front of its class's slice by swapping
it with the element there, and count how many moved. Afterwards every
class $c$ met by $S$ is two adjacent slices: the moved elements, which
become a new class, and the rest, which keep the number $c$. Classes not
met by $S$ are never looked at, and a class lying entirely inside $S$
stays whole. The cost is $O(|S|)$.</p>
<p>Take the classes $\{0, 1, 2\}$ and $\{3, 4, 5, 6\}$ and refine by
$S = \{2, 5\}$. In the array $0, 1, 2, 3, 4, 5, 6$, element $2$ swaps
with $0$ and element $5$ with $3$, which gives $2, 1, 0, 5, 4, 3, 6$. The
classes are now $\{2\}$, $\{1, 0\}$, $\{5\}$ and $\{4, 3, 6\}$, after two
swaps.</p>

<h3 id="minimising-an-automaton">Minimising an Automaton</h3>
<p>Two states of a deterministic automaton are equivalent when every
input string leads both to acceptance or both to rejection. Start with
two classes, accepting and rejecting states. Whenever, for some letter
$a$, the states whose $a$-transition enters a class $C$ cut another
class in two, split it: those states behave differently. Repeat until
nothing splits. Here states $0$ and $2$ (blue) end up equivalent: both
go to $1$ on a and to $2$ on b, so they can be merged, while every
other state is distinguished by some suffix:</p>
<img src="img/dfa.svg" alt="a six-state automaton; states 0 and 2 have the same colour" style="display: block; width: 55%; margin: 2em auto;"/>
<p>Hopcroft's insight is which splitters to process. After a class
splits, only the smaller half needs to be used as a splitter again,
since splitting by the larger half and by the whole old class is
implied. Each state is then in a splitter at most $\log_2 n$ times, and
the algorithm runs in $O(nk \log n)$ for $n$ states and $k$ letters. The
demo's code agreed with a simple Moore-style fixed point on $300$
random automata.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>refine(S) {
  for x in S {
    c <- class(x)
    swap x with the element at start(c) + moved(c); moved(c) += 1
  }
  for each class c with 0 < moved(c) < size(c):
    split the first moved(c) elements of c into a new class
}

minimise(dfa) {
  P <- {accepting, others}; W <- all classes of P
  while W not empty {
    take C from W
    for each letter a {
      for each split (old, new) made by refine(states with an a-edge into C) {
        if old in W then add new to W else add the smaller of old, new to W
      }
    }
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can draw a random automaton and see its states grouped
into equivalence classes, or type pivot sets and refine a partition of
$0$ to $9$ step by step.</p>
'''
demo_js = ESC + r'''

let prP = null;
function prReset() { prP = new Partition(10); prShow('one class'); }
function prShow(msg) {
    const classes = Array.from({ length: prP.count }, (_, c) => '{' + prP.members(c).sort((a, b) => a - b).join(' ') + '}');
    document.getElementById('prout').innerHTML = '<p>' + escapeHtml(msg) + ': ' + classes.join('  ') + '</p><p style="font-family: monospace;">array: ' + prP.elems.join(' ') + '</p>';
}
function prRefine() {
    const S = [...new Set(document.getElementById('prset').value.split(/[\s,]+/).map(Number).filter(x => Number.isInteger(x) && x >= 0 && x < 10))];
    const splits = prP.refine(S);
    prShow('refined by {' + S.join(' ') + '}, ' + splits.length + ' class' + (splits.length === 1 ? '' : 'es') + ' split');
}
function prDFA() {
    // a random 4-state automaton, blown up to 12 states by giving each state copies
    // that behave the same: minimisation should find the 4 behaviours again (or fewer)
    const m = 4, n = 12, R = x => Math.floor(Math.random() * x);
    const baseDelta = Array.from({ length: m }, () => [R(m), R(m)]), baseAcc = Array.from({ length: m }, (_, i) => i === 0 || Math.random() < 0.3);
    const base = Array.from({ length: n }, (_, q) => q < m ? q : R(m)), copies = b => base.map((x, q) => x === b ? q : -1).filter(q => q >= 0);
    const delta = base.map(b => baseDelta[b].map(t => { const c = copies(t); return c[R(c.length)]; })), acc = base.map(b => baseAcc[b]);
    const cls = minimizeDFA(n, ['a', 'b'], delta, acc), groups = new Map();
    cls.forEach((c, q) => { if (!groups.has(c)) groups.set(c, []); groups.get(c).push(q); });
    const rows = delta.map((d, q) => '<tr><td>' + q + (acc[q] ? ' *' : '') + '</td><td>' + d[0] + '</td><td>' + d[1] + '</td><td>' + cls[q] + '</td></tr>').join('');
    document.getElementById('prdfa').innerHTML = '<table class="trace"><tr><th>state</th><th>on a</th><th>on b</th><th>class</th></tr>' + rows + '</table><p>* accepting. ' + n + ' states, ' + groups.size + ' after minimisation: ' + [...groups.values()].map(g => '{' + g.join(' ') + '}').join(' ') + '. (It was built as copies of a 4-state automaton.)</p>';
}
'''
demo_html = r'''
<div id="demo">
  <label>pivot set <input type="text" id="prset" value="1 3 5 7 9" size="16" /></label>
  <button onClick="prRefine()">Refine</button>
  <button onClick="prReset()">Reset</button>
  <div id="prout"></div>
  <button onClick="prDFA()">Minimise a random automaton</button>
  <div id="prdfa"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1137/0216062">Three Partition Refinement Algorithms</a> - Paige and Tarjan (1987), with coarsest-partition algorithms built on the same structure.</li>',
 '<li><a rel="external" href="https://doi.org/10.1142/S0129054199000125">Partition Refinement Techniques: An Interesting Algorithmic Tool Kit</a> - Habib, Paul and Viennot (1999), a survey of uses.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/DFA_minimization">DFA minimization</a> - Wikipedia, including Hopcroft\'s 1971 algorithm.</li>',
]
page('partition-refinement/index.html', 'Partition Refinement', body, 'cores/partition-refinement.js', demo_js, demo_html, 'prReset(); prDFA();', further)
