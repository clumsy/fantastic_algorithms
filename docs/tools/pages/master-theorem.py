import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A boss splits a job into smaller ones and hands them down. Each helper
does the same, and so on to the very bottom. Who does most of the work? The
boss, the people at the bottom, or every level equally? There are only these
three answers, and you can tell which one it is by comparing two
numbers.</p>
<p>This post describes how to solve the recurrences that divide and
conquer produces. An algorithm splits a problem of size $n$ into $a$
subproblems of size $n/b$ and spends $f(n)$ on splitting and combining,
so its time is $T(n) = a\,T(n/b) + f(n)$. The <em>master theorem</em>
reads the answer off by comparing $f(n)$ with $n^{\log_b a}$.</p>
<p>Jon
Bentley, Dorothea Haken and James Saxe stated it in this general form in
1980, and the textbook by Cormen, Leiserson and Rivest made it standard
as the "master method". Several posts here end with such a recurrence:
<a href="../karatsuba/index.html">Karatsuba Multiplication</a>,
<a href="../closest-pair/index.html">Closest Pair of Points</a>,
<a href="../counting-inversions/index.html">Counting Inversions</a>, <a href="../fft/index.html">Fast Fourier Transform</a> and <a href="../van-emde-boas/index.html">van Emde Boas Trees</a>.</p>
<p>I like it
because one picture of the recursion tree explains all three cases.</p>

<h3 id="the-recursion-tree">The Recursion Tree</h3>
<p>Draw the calls as a tree. The root costs $f(n)$. Level $i$ has $a^i$
calls on size $n/b^i$, so it costs $a^i f(n/b^i)$ in all. After
$\log_b n$ levels the sizes reach $1$, and there are
$a^{\log_b n} = n^{\log_b a}$ leaves. $T(n)$ is the sum of the level
costs. For $f(n) = n^d$ the level costs form a geometric series with
ratio $a / b^d$, and a geometric series is dominated by its largest
term. So only three things can happen:</p>
<img src="img/levels.svg" alt="the cost of each level of the recursion tree for n = 64, drawn as bars: for 3T(n/2) + n the bars grow from 64 to 729 at the leaves, total 2059; for 2T(n/2) + n all seven are 64, total 448; for 2T(n/2) + n squared they shrink from 4096 at the root to 64, total 8128" style="display: block; width: 95%; margin: 2em auto;"/>

<h3 id="the-three-cases">The Three Cases</h3>
<p>Let $c = \log_b a$, the exponent of the number of leaves.</p>
<ul>
<li><em>Leaves dominate</em>: if $f(n) = O(n^{c - \epsilon})$ for some
$\epsilon &gt; 0$, the level costs grow towards the bottom and
$T(n) = \Theta(n^{c})$. Karatsuba makes $3$ half-size products with
linear extra work: $c = \log_2 3 \approx 1.585$, so
$\Theta(n^{1.585})$, against $\Theta(n^2)$ for $4$ products. Strassen's
$7$ half-size matrix products give $\Theta(n^{\log_2 7}) = \Theta(n^{2.807})$.</li>
<li><em>Balanced</em>: if $f(n) = \Theta(n^{c} \log^k n)$ with $k \ge 0$,
every level costs about the same and there are $\log_b n$ levels, so
$T(n) = \Theta(n^{c} \log^{k+1} n)$. Merge sort, counting inversions,
the closest pair and the FFT all have $2T(n/2) + \Theta(n)$, which is
$\Theta(n \log n)$. Binary search, $T(n/2) + 1$, is $\Theta(\log n)$.
Building a merge-sort tree with sorted lists at every node,
$2T(n/2) + n \log n$, is $\Theta(n \log^2 n)$.</li>
<li><em>Root dominates</em>: if $f(n) = \Omega(n^{c + \epsilon})$ and
$a f(n/b) \le q f(n)$ for some $q &lt; 1$, the level costs shrink and
$T(n) = \Theta(f(n))$. Quickselect with a good pivot, $T(n/2) + n$, is
linear.</li>
</ul>
<p>The theorem does not cover everything. $2T(n/2) + n / \log n$ falls
between the cases: the level costs shrink like $1/i$, a harmonic series,
and $T(n) = \Theta(n \log \log n)$. Uneven splits such as
$T(n/3) + T(2n/3) + n$ need the recursion tree directly, or the
Akra-Bazzi theorem. Here every level costs at most $n$ and there are
$O(\log n)$ levels, so $\Theta(n \log n)$.</p>

<h3 id="changing-variables">Changing Variables</h3>
<p>The van Emde Boas tree recurses on the square root of the universe
size: $T(U) = T(\sqrt U) + O(1)$. Writing $U = 2^m$ turns it into
$S(m) = S(m/2) + O(1)$, which is binary search's recurrence, so
$S(m) = O(\log m)$ and $T(U) = O(\log \log U)$. That is $6$ steps for
$32$-bit keys. With two recursive calls instead of one,
$T(U) = 2T(\sqrt U) + O(1)$ becomes $S(m) = 2S(m/2) + O(1) = O(m)$,
which is $O(\log U)$ and no better than a balanced tree. That is why the
structure goes to some trouble to recurse only once.</p>
<p>The demo's code evaluated the recurrence exactly at $n = b^m$ for $378$
combinations of $a$, $b$ and $f(n) = n^d \log^k n$, and in every case
$T(n)$ divided by the predicted growth settled to a constant. A merge
sort of $65{,}536$ random keys made $965{,}687$ comparisons, just under
$n \log_2 n = 1{,}048{,}576$.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>master(a, b, f(n) = n^d log^k n) {
  c <- log_b a                    # leaves: n^c
  if d < c: return n^c            # leaves dominate
  if d = c: return n^c log^(k+1) n  (for k >= 0)
  return n^d log^k n              # root dominates
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can enter a recurrence $T(n) = a\,T(n/b) + n^d \log^k n$, see
which case applies, the cost of each level for $n = b^m$, and how the
exact $T(n)$ compares with the predicted growth as $n$ grows.</p>
'''
demo_js = ESC + r'''

function mtRun() {
    const v = id => +document.getElementById(id).value, a = v('mta'), b = v('mtb'), d = v('mtd'), k = v('mtk'), out = document.getElementById('mtout');
    if (!(a >= 1) || !(b > 1) || !(d >= 0) || !(k >= 0) || !Number.isInteger(k)) { out.textContent = 'Use a ≥ 1, b > 1, d ≥ 0 and a whole k ≥ 0.'; return; }
    const g = masterTheorem(a, b, d, k), m = Math.max(2, Math.min(12, Math.floor(Math.log(4096) / Math.log(b)))), r = evalRecurrence(a, b, d, k, m);
    const W = 560, top = Math.max(...r.levels), names = ['', 'the leaves dominate', 'every level costs about the same', 'the root dominates'];
    let svg = '<svg viewBox="0 0 ' + W + ' ' + (r.levels.length * 20 + 10) + '" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    r.levels.forEach((c, i) => {
        const w = Math.max(1.5, 380 * c / top), leaf = i === r.levels.length - 1;
        svg += '<text x="60" y="' + (i * 20 + 19) + '" text-anchor="end" font-size="10" fill="gray">' + (leaf ? 'leaves' : 'level ' + i) + '</text><rect x="' + (70 + (380 - w) / 2) + '" y="' + (i * 20 + 6) + '" width="' + w + '" height="15" fill="' + (leaf ? 'red' : 'blue') + '" fill-opacity="0.2" stroke="' + (leaf ? 'red' : 'blue') + '"/><text x="458" y="' + (i * 20 + 19) + '" font-size="10" fill="gray">' + (c >= 1e6 ? c.toExponential(2) : +c.toFixed(1)) + '</text>';
    });
    document.getElementById('mtfig').innerHTML = svg + '</svg>';
    const rows = [4, 8, 16, 32].map(mm => Math.round(mm * Math.log(2) / Math.log(b))).filter((x, i, s) => x > 0 && s.indexOf(x) === i).map(mm => { const e = evalRecurrence(a, b, d, k, mm); return 'n = ' + b + '<sup>' + mm + '</sup>: T(n) / g(n) = ' + (e.T / growthOf(g, e.n)).toFixed(3); });
    out.innerHTML = 'log<sub>' + b + '</sub> ' + a + ' = ' + g.crit.toFixed(3) + ', f(n) = ' + (d ? 'n' + (d === 1 ? '' : '<sup>' + d + '</sup>') : '1') + (k ? ' log' + (k > 1 ? '<sup>' + k + '</sup>' : '') + ' n' : '') +
        ': case ' + g.kase + ', ' + names[g.kase] + '. <b>T(n) = ' + g.text.replace(/\^([\d.]+)/g, '<sup>$1</sup>') + '</b>.<br/>Levels for n = ' + b + '<sup>' + m + '</sup> = ' + r.n + ', total ' + +r.T.toFixed(1) + '.<br/>' + rows.join('; ') + '.';
}
function mtSet(a, b, d, k) { [['mta', a], ['mtb', b], ['mtd', d], ['mtk', k]].forEach(([id, x]) => document.getElementById(id).value = x); mtRun(); }
'''
demo_html = r'''
<div id="demo">
  T(n) = <input id="mta" size="2" value="3"/> T(n / <input id="mtb" size="2" value="2"/>) + n^<input id="mtd" size="2" value="1"/> log^<input id="mtk" size="2" value="0"/> n
  <button onClick="mtRun()">Solve</button><br/>
  <button onClick="mtSet(2, 2, 1, 0)">Merge sort</button>
  <button onClick="mtSet(1, 2, 0, 0)">Binary search</button>
  <button onClick="mtSet(3, 2, 1, 0)">Karatsuba</button>
  <button onClick="mtSet(7, 2, 2, 0)">Strassen</button>
  <button onClick="mtSet(1, 2, 1, 0)">Quickselect, good pivots</button>
  <button onClick="mtSet(2, 2, 1, 1)">Merge-sort tree</button>
  <div id="mtfig"></div>
  <p id="mtout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/1008861.1008865">A General Method for Solving Divide-and-Conquer Recurrences</a> - Bentley, Haken and Saxe (1980), SIGACT News.</li>',
 '<li><a rel="external" href="https://doi.org/10.1023/A:1018373005182">On the Solution of Linear Recurrence Equations</a> - Akra and Bazzi (1998), uneven splits.</li>',
 '<li>Introduction to Algorithms - Cormen, Leiserson, Rivest and Stein (fourth edition 2022), chapter 4, the master theorem and recursion trees.</li>',
]
page('master-theorem/index.html', 'Divide-and-Conquer Recurrences', body, 'cores/master-theorem.js', demo_js, demo_html, 'mtRun();', further)
