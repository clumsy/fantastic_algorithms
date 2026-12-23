import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You have the numbers $25, 50, 75, 100, 3$ and $6$. Make $952$. You may
add, subtract, multiply and divide, and use each number at most once.
Your thirty seconds start now.</p>
<p>That's the numbers round of the TV game
<em>Countdown</em>: given six numbers and a three-digit target, combine
some of the numbers with $+$, $-$, $\times$ and $\div$ to hit the target,
or get as close as possible. Every intermediate result must be a
positive whole number. A dynamic program over the $63$ subsets
of the numbers lists every reachable value in a few milliseconds. Graham
Hutton used the game to show how to derive a fast exhaustive search in
a functional language. I'm fond of it because the trick that makes the
search fast is to stop thinking about expressions and think about sets
of numbers instead.</p>

<h3 id="subsets-not-expressions">Subsets, Not Expressions</h3>
<p>Any expression combines its last two parts with one operation, and
those two parts use disjoint sets of the given numbers. So for every
subset $S$ of the numbers, the values reachable from exactly the numbers
in $S$ are found by splitting $S$ into two non-empty parts $A$ and $S
\setminus A$ in every way, and combining every value of one part with
every value of the other. Processing the subsets in increasing order
means both parts are always done before $S$.</p>
<p>Take $2$, $3$ and $5$. From $2$ and $3$ you can make $5$, $6$ and $1$.
Each of these can now meet the $5$. The $6$, for instance, gives
$6 + 5 = 11$, $6 \times 5 = 30$ and $6 - 5 = 1$. The groups $2, 5$ with
$3$, and $3, 5$ with $2$, are treated the same way.</p>
<p>Storing values instead of expressions is what saves the work: the
many expressions that give the same value from the same numbers, such
as $3 \times (2 + 5)$ and $3 \times 2 + 3 \times 5$, become a single
entry, kept with one expression that produces it. In a famous game,
contestant James Martin was given $25, 50, 75, 100, 3, 6$ and the
target $952$, and solved it. The full set of six numbers reaches
$17{,}465$ distinct values:</p>
<img src="img/solution.svg" alt="the expression tree of 25 + 75 × 6 ÷ 50 × (100 + 3) = 952, with the value at every inner node, and the number of values reachable from one to six numbers" style="display: block; width: 80%; margin: 2em auto;"/>

<h3 id="pruning">Pruning</h3>
<p>The rules prune the search by themselves. Subtraction is only kept
when the result is positive and division only when it is exact. Since
$a + b = b + a$, each split is taken once and both orders of $-$ and
$\div$ are tried within it; a split $\{A, S \setminus A\}$ is taken only
when $A$ holds the lowest number of $S$. Dividing by $1$ and multiplying
by $1$ add nothing new. Over all $63$ subsets, the demo's code combined
$36{,}624$ pairs of values and found $31{,}290$ distinct values for that
game.</p>
<p>The same dynamic program over subsets solves other problems in which
a result is built from two disjoint parts; database query optimisers use
it to choose the order in which to join tables. With $n$ numbers
there are $3^n$ ways to split all subsets, so it stays practical only
for small $n$, which is why Countdown uses six.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>countdown(nums, target) {
  V({i}) <- { nums[i] } for each number
  for each subset S of the numbers with two or more, in increasing order {
    for each split of S into A and B = S - A, with A holding S's lowest number {
      for a in V(A), b in V(B):
        add a + b, a * b, |a - b| if not 0, a / b and b / a if exact,
        to V(S), each with an expression that gives it
    }
  }
  return the value closest to target over all V(S), with its expression
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Enter six numbers and a target, or deal a random game: two large
numbers from $25, 50, 75, 100$, four small ones from the tiles $1$ to
$10$ (two of each), and a target from $100$ to $999$.</p>
'''
demo_js = ESC + r'''

function cdRun() {
    const nums = document.getElementById('cdn').value.split(/[\s,]+/).filter(Boolean).map(Number), target = Number(document.getElementById('cdt').value), out = document.getElementById('cdout');
    if (!nums.length || nums.length > 7 || nums.some(x => !Number.isInteger(x) || x < 1) || !Number.isInteger(target)) { out.innerHTML = '<p>Enter one to seven positive whole numbers and a whole target.</p>'; return; }
    const st = { pairs: 0 }, t = performance.now(), r = countdown(nums, target, st), ms = performance.now() - t;
    const d = Math.abs(r.value - target);
    out.innerHTML = '<p style="font-size: 1.2em;">' + escapeHtml(r.expr) + ' = <b>' + r.value + '</b>' + (d ? ' (' + d + ' away)' : '') + '</p><p>' + (d ? 'The target cannot be reached exactly; this is the closest value. ' : '') + st.pairs.toLocaleString() + ' pairs of values combined into ' + r.distinct.toLocaleString() + ' distinct values over all subsets, in ' + ms.toFixed(1) + ' ms.</p>';
}
function cdDeal() {
    const shuffle = a => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
    const big = shuffle([25, 50, 75, 100]).slice(0, 2), small = shuffle(Array.from({ length: 20 }, (_, i) => 1 + (i >> 1))).slice(0, 4);
    document.getElementById('cdn').value = big.concat(small).join(' ');
    document.getElementById('cdt').value = 100 + Math.floor(Math.random() * 900);
    cdRun();
}
'''
demo_html = r'''
<div id="demo">
  <label>numbers <input type="text" id="cdn" value="25 50 75 100 3 6" size="22" oninput="cdRun()" /></label>
  <label>target <input type="number" id="cdt" value="952" style="width: 5em;" oninput="cdRun()" /></label>
  <button onClick="cdDeal()">Deal a game</button>
  <div id="cdout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1017/S0956796801004300">The Countdown Problem</a> - Hutton (2002), an exhaustive search derived step by step.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Countdown_(game_show)">Countdown (game show)</a> - Wikipedia, with the rules of the numbers round.</li>',
 '<li><a href="../meet-in-the-middle/index.html">Meet in the Middle</a> - another exhaustive search over subsets, made fast by combining halves.</li>',
 '<li><a href="../held-karp/index.html">Held-Karp</a> - dynamic programming over subsets for the travelling salesman.</li>',
]
page('countdown/index.html', 'Countdown Numbers Game', body, 'cores/countdown.js', demo_js, demo_html, 'cdRun();', further)
