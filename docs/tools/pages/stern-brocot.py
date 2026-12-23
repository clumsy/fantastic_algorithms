import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A year lasts about $365.2422$ days, so a calendar needs extra days. One
every four years is a little too many. Is there a better rule with small
numbers? Yes: $8$ leap years in every $33$. You find it by walking down a
tree that holds every fraction there is.</p>
<p>This post describes the Stern-Brocot tree, continued fractions and
Farey sequences, three views of one structure: every positive fraction,
exactly once, in lowest terms, arranged so that walking towards a number
passes through its best rational approximations. A continued fraction
writes a number as $a_0 + 1/(a_1 + 1/(a_2 + \dots))$; cutting it off gives
the <em>convergents</em>, and no fraction with a smaller denominator comes
closer. That is how $22/7$ and $355/113$ arise for $\pi$, how gear trains approximate a
ratio with small teeth counts, and how Python's
<code>Fraction.limit_denominator</code> works. Moritz Stern (1858) and the
clockmaker Achille Brocot (1861), who used it to design gears, found the
tree independently. I like it because adding numerators and denominators
separately, the "wrong" way to add fractions, builds all of them.</p>

<h3 id="mediants">Mediants</h3>
<p>Start with $0/1$ and $1/0$ (infinity). Between every two neighbouring
fractions $a/b$ and $c/d$, insert their <em>mediant</em> $(a + c)/(b + d)$,
which always lies strictly between them. Repeating forever builds the
Stern-Brocot tree: $1/1$ at the root, and every fraction's two children
are the mediants with its nearest ancestors on either side. Neighbours
always satisfy $bc - ad = 1$, which survives every insertion, so every
mediant is already in lowest terms, and every positive fraction appears
exactly once. Searching for $p/q$ is a binary search: compare with the
current mediant and go left or right.</p>
<p>Look for $3/5$. $1/1$ is too large, so go left, to $1/2$. That is too
small, so go right, to $2/3$, the mediant of $1/2$ and $1/1$. Too large
again, so go left, to the mediant of $1/2$ and $2/3$, which is
$3/5$.</p>
<img src="img/tree.svg" alt="the first five levels of the Stern-Brocot tree, from 1/1 at the root through 1/2 and 2/1 down to 1/5 ... 5/1, with the path L R L from the root to 3/5 drawn in red" style="display: block; width: 75%; margin: 2em auto;"/>

<h3 id="continued-fractions">Continued Fractions</h3>
<p>The Euclidean algorithm on $p$ and $q$ produces the partial quotients
$a_0, a_1, \dots$ of the continued fraction: $a_0 = \lfloor p/q \rfloor$,
then the same for $q / (p - a_0 q)$, and so on. The search path to $p/q$
in the tree is the continued fraction read as runs: $a_0$ steps right,
$a_1$ steps left, $a_2$ right, and so on, with the last run one step
shorter. So the path is found in $O(\log q)$ arithmetic steps even though
it may be very long, like the nearly $10^9$ steps to $1/10^9$.</p>
<p>The <em>convergents</em> $h_k / k_k$, with
$h_k = a_k h_{k-1} + h_{k-2}$ and the same recurrence for $k_k$, are the
corners of the path. They alternate below and above the number,
neighbouring convergents again satisfy
$|h_k k_{k-1} - h_{k-1} k_k| = 1$, and each is within $1/k_k^2$ of
the target. For $\pi = [3; 7, 15, 1, 292, \dots]$ they are $3$, $22/7$,
$333/106$, $355/113$ and $103993/33102$: the large partial quotient $292$
is why $355/113$ is so good. The best approximation with denominator at
most $N$ is either the last convergent within the bound or a
<em>semiconvergent</em> $(t h_k + h_{k-1})/(t k_k + k_{k-1})$ on the path
between it and the next one; the tests check this against trying every
denominator.</p>

<h3 id="farey-sequences">Farey Sequences</h3>
<p>The Farey sequence $F_n$ lists the fractions in $[0, 1]$ with
denominator at most $n$, in increasing order: $F_5$ is $0/1, 1/5, 1/4,
1/3, 2/5, 1/2, 3/5, 2/3, 3/4, 4/5, 1/1$. It is the part of the tree
between $0/1$ and $1/1$ cut off at denominator $n$, so neighbours satisfy
$bc - ad = 1$ and whenever two fractions are neighbours in some $F_n$,
the first fraction to appear between them is their mediant. From two
consecutive terms $a/b, c/d$ the next one is
$(kc - a)/(kd - b)$ with $k = \lfloor (n + b)/d \rfloor$, so the whole
sequence is generated in order with $O(1)$ work per term. It has
$1 + \sum_{k \le n} \varphi(k) \approx 3n^2/\pi^2$ terms.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>continued_fraction(p, q) {
  while q != 0: a <- floor(p / q); output a; (p, q) <- (q, p - a * q)
}
convergents(a_0, a_1, ...) {
  (h, h') <- (1, 0); (k, k') <- (0, 1)
  for each a: (h, h') <- (a * h + h', h); (k, k') <- (a * k + k', k); output h / k
}
best_approximation(x, N): the last convergent with k <= N, or the semiconvergent
  (t * h + h') / (t * k + k') with the largest t making t * k + k' <= N, whichever is closer
</code></pre>

<h3 id="demo">Demo</h3>
<p>Enter a decimal or a fraction. The demo computes the continued
fraction exactly (a decimal is read as a fraction over a power of ten),
the convergents with their errors, the path in the Stern-Brocot tree as
runs of L and R, and the best approximation with a denominator up to the
bound you choose.</p>
'''
demo_js = ESC + r'''

function sbParse(s) {                           // a decimal or p/q, exactly, as BigInts
    s = s.trim().replace(/\s+/g, '');
    let m = s.match(/^(-?\d+)\/(\d+)$/);
    if (m) { if (BigInt(m[2]) === 0n) throw new Error('the denominator is 0'); return [BigInt(m[1]), BigInt(m[2])]; }
    m = s.match(/^(-?)(\d*)\.?(\d*)$/);
    if (!m || !(m[2] + m[3])) throw new Error('write a decimal like 3.14159 or a fraction like 355/113');
    return [BigInt(m[1] + (m[2] + m[3] || '0')), 10n ** BigInt(m[3].length)];
}
function sbFmt(x) { return x === 0 ? '0' : x.toExponential(2); }
function sbRun() {
    const out = document.getElementById('sbout');
    try {
        const [p, q] = sbParse(document.getElementById('sbx').value), N = BigInt(document.getElementById('sbn').value);
        if (N < 1n) throw new Error('the bound must be at least 1');
        const cf = continuedFraction(p, q), cv = convergents(cf), x = Number(p) / Number(q);
        const shown = cv.slice(0, 14);
        let rows = '<table class="sbtab"><tr><th>k</th><th>a<sub>k</sub></th><th>convergent</th><th>error</th></tr>';
        shown.forEach(([h, k], i) => { const e = Number(h) / Number(k) - x; rows += '<tr><td>' + i + '</td><td>' + cf[i] + '</td><td>' + h + '/' + k + '</td><td>' + sbFmt(e) + '</td></tr>'; });
        rows += '</table>';
        const path = p > 0n ? sternBrocotPath(p, q) : [];
        const pathText = p > 0n ? (path.length ? path.map(([c, r]) => c + (r > 1n ? '<sup>' + r + '</sup>' : '')).join(' ') : 'the root itself') : 'only for positive numbers';
        const [bh, bk] = bestApproximation(p, q, N);
        out.innerHTML = '<p>[' + cf.slice(0, 1).join('') + (cf.length > 1 ? '; ' + cf.slice(1, 30).join(', ') + (cf.length > 30 ? ', ...' : '') : '') + '] (' + cf.length + ' terms)</p>' + rows + (cv.length > 14 ? '<p>... ' + (cv.length - 14) + ' more convergents, the last one the number itself</p>' : '') +
            '<p>Stern-Brocot path: ' + pathText + '</p><p>best approximation with denominator at most ' + N + ': <b>' + bh + '/' + bk + '</b>, error ' + sbFmt(Number(bh) / Number(bk) - x) + '</p>';
    } catch (e) { out.innerHTML = '<p style="color: red;">' + escapeHtml(String(e.message || e)) + '</p>'; }
}
function sbSet(x) { document.getElementById('sbx').value = x; sbRun(); }
'''
demo_html = r'''
<style>.sbtab { border-collapse: collapse; font-size: 0.8em; margin: 0.5em 0; } .sbtab td, .sbtab th { padding: 0.1em 0.6em; text-align: right; }</style>
<div id="demo">
  <p><label>number <input id="sbx" value="3.14159265358979323846264338327950288" size="40" onchange="sbRun()" /></label>
  <label>denominator at most <input id="sbn" value="1000" size="8" onchange="sbRun()" /></label>
  <button onClick="sbRun()">Expand</button></p>
  <p><button onClick="sbSet('3.14159265358979323846264338327950288')">&pi;</button>
  <button onClick="sbSet('2.71828182845904523536028747135266250')">e</button>
  <button onClick="sbSet('1.41421356237309504880168872420969808')">&radic;2</button>
  <button onClick="sbSet('1.61803398874989484820458683436563812')">golden ratio</button>
  <button onClick="sbSet('365.24219')">tropical year in days</button></p>
  <div id="sbout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1515/crll.1858.55.193">Ueber eine zahlentheoretische Funktion</a> - Stern (1858).</li>',
 '<li>Concrete Mathematics, section 4.5 - Graham, Knuth and Patashnik, the Stern-Brocot tree and the number system it gives.</li>',
]
page('stern-brocot/index.html', 'Stern-Brocot Trees and Continued Fractions', body, 'cores/stern-brocot.js', demo_js, demo_html, 'sbRun();', further)
