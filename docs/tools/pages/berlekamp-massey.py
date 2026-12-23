import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>$1, 3, 11, 41, 153$. What comes next? Try four times the last number
minus the one before it: $4 \cdot 11 - 3 = 41$ and $4 \cdot 41 - 11 = 153$.
So the next should be $571$. You can spot such a rule by eye when it is
short. The Berlekamp-Massey algorithm spots it when it isn't.</p>
<p>It finds the
shortest linear recurrence $s_i = c_1 s_{i-1} + \dots + c_L s_{i-L}$
that generates a given sequence, in $O(N^2)$ time for $N$ terms.
Berlekamp devised it in 1968 for decoding BCH and Reed-Solomon codes, and
Massey recast it in 1969 as finding the shortest linear feedback shift
register that outputs a sequence. In programming it has a second life:
many counting problems (tilings, paths in a fixed graph, numbers of
strings avoiding a pattern) have answers that obey some recurrence, so a
slow program that computes the first few dozen terms, followed by
Berlekamp-Massey and a fast way to jump ahead, gives the $10^{18}$-th
term. I like it because it finds the rule behind a sequence without
being told how long the rule is.</p>

<h3 id="discrepancies">Discrepancies</h3>
<p>The algorithm reads the terms one at a time and keeps the shortest
recurrence $C$, of length $L$, that produces all the terms so far. For
the next term it computes the <em>discrepancy</em> $d$: the term minus
what $C$ predicts. If $d = 0$, $C$ still works. Otherwise it repairs
$C$ with the recurrence $B$ it had just before its length last changed.
$B$ was off by some $b \ne 0$ at that point, so subtracting $d/b$ times
$B$, shifted to line up with the current term, cancels this
discrepancy and leaves all the earlier predictions as they were.</p>
<p>Watch it find the rule from the beginning of this post. After $1, 3$ it
believes in "three times the last". That gives $9$, but the term is $11$, a
miss of $2$. Adding twice the term before the last repairs it:
$3 \cdot 3 + 2 \cdot 1 = 11$. The next prediction is
$3 \cdot 11 + 2 \cdot 3 = 39$, but the term is $41$, again a miss of $2$.
The old rule had missed by $2$ as well, so blend it in once, moved along by
one term: add the last term and take away three times the one before.
$3$ and $2$ become $4$ and $-1$, and that is the rule.</p>
<p>The repaired recurrence may need to be longer. Massey proved that if
a recurrence of length $L$ fails on term $i$, every recurrence that
produces the first $i + 1$ terms has length at least $i + 1 - L$. So the
length becomes $\max(L, i + 1 - L)$, and the algorithm always meets the
lower bound. A consequence: if a sequence obeys some recurrence of
length $L$, any $2L$ consecutive terms determine it. Each term costs
$O(L)$, so $N$ terms cost $O(N^2)$.</p>
<img src="img/profile.svg" alt="the length L after each of 30 terms: for a sequence from an order-4 recurrence L climbs in steps to 4 by the 8th term and stays; for random terms it keeps climbing, about i/2" style="display: block; width: 85%; margin: 2em auto;"/>
<p>The plot shows the length after each term. A sequence from a
recurrence of order $4$ settles at $4$ after $8$ terms; for random terms
the length keeps growing at about half the number of terms seen. That
length, the <em>linear complexity</em>, is the basis of one of NIST's
statistical tests for random bit generators: a generator whose output
has a short recurrence is predictable.</p>

<h3 id="the-nth-term">The n-th Term</h3>
<p>With the recurrence in hand, the $n$-th term follows from
$x^n \bmod \chi(x)$, where $\chi(x) = x^L - c_1 x^{L-1} - \dots - c_L$ is
the characteristic polynomial. Shifting the sequence by one is
multiplication by $x$, and $\chi(x)$ is zero on it, so if
$x^n \equiv \sum_j a_j x^j \pmod{\chi}$ then $s_n = \sum_j a_j s_j$.
<a href="../binary-exponentiation/index.html">Binary Exponentiation</a>
on polynomials gives $x^n \bmod \chi$ in $O(L^2 \log n)$, faster than
raising the $L \times L$ companion matrix to the $n$-th power in
$O(L^3 \log n)$.</p>
<p>The demo works modulo the prime $998{,}244{,}353$, as contest problems
usually ask, so every discrepancy can be divided by. Over the rationals
the same algorithm works but the fractions grow. It found the shortest
recurrence for $600$ random sequences of order up to $6$: it reproduced
every term, and Gaussian elimination confirmed that no shorter
recurrence fits. Its $n$-th terms matched direct iteration.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>berlekamp_massey(s) {
  C <- 1; B <- 1; L <- 0; m <- 1; b <- 1
  for i = 0 .. N - 1 {
    d <- s[i] + sum_j C[j] * s[i - j]   # C[0] = 1
    if d = 0 { m <- m + 1; continue }
    T <- C
    C <- C - (d / b) * x^m * B
    if 2 * L <= i {
      L <- i + 1 - L; B <- T; b <- d; m <- 1
    } else m <- m + 1
  }
  return c_j = -C[j], j = 1 .. L
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can enter the first terms of a sequence. The demo finds the
shortest recurrence modulo $998{,}244{,}353$, shows the discrepancy and
length after each term, extends the sequence and computes the $n$-th
term. The default is the number of domino tilings of a $3 \times 2k$
board.</p>
'''
demo_js = ESC + r'''

function bmRun() {
    const out = document.getElementById('bmout'), terms = document.getElementById('bms').value.split(/[\s,]+/).filter(x => x !== '');
    if (!terms.length || terms.some(x => !/^-?\d+$/.test(x))) { out.textContent = 'Enter integers separated by commas or spaces.'; return; }
    const s = terms.map(x => Number(BigInt(x) % BigInt(P))), steps = [], c = berlekampMassey(s, steps), L = c.length;
    const nStr = document.getElementById('bmn').value.trim();
    let html = '<p>Shortest recurrence, length ' + L + ': ' + (L ? 's<sub>i</sub> = ' + c.map((x, j) => { const v = x > P / 2 ? P - x : x; return (x > P / 2 ? '−' : '') + (v === 1 ? '' : v + ' ') + 's<sub>i−' + (j + 1) + '</sub>'; }).join(' + ').replace(/\+ −/g, '− ') : 'all zero') + ' (mod ' + P + ').' +
        (2 * L > s.length ? ' Only ' + s.length + ' terms for a recurrence of length ' + L + ': give at least ' + 2 * L + ' to trust it.' : '') + '</p>';
    const more = []; for (let k = s.length; k < s.length + 8; k++) more.push(nthTerm(c, s, k));
    html += '<p>Next terms: ' + more.join(', ') + '.</p>';
    if (/^\d+$/.test(nStr)) { const n = Number(BigInt(nStr) > 9007199254740991n ? 9007199254740991n : BigInt(nStr)); html += '<p>Term ' + n + ' (counting from 0) mod ' + P + ': ' + nthTerm(c, s, n) + '.</p>'; }
    html += '<table style="font-size: 0.85em; border-collapse: collapse;"><tr><th style="text-align: left; padding-right: 1em;">term i</th><th style="text-align: left; padding-right: 1em;">discrepancy</th><th style="text-align: left;">length L</th></tr>' +
        steps.map(st => '<tr><td>' + st.i + '</td><td>' + (st.d ? st.d : '0') + '</td><td>' + st.L + '</td></tr>').join('') + '</table>';
    out.innerHTML = html;
}
'''
demo_html = r'''
<div id="demo">
  <label>terms <input id="bms" size="50" value="1, 3, 11, 41, 153, 571, 2131, 7953"/></label><br/>
  <label>n <input id="bmn" size="22" value="1000000000000000"/></label>
  <button onClick="bmRun()">Find recurrence</button>
  <div id="bmout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1109/TIT.1969.1054260">Shift-Register Synthesis and BCH Decoding</a> - Massey (1969).</li>',
 '<li>Algebraic Coding Theory - Berlekamp (1968), the original decoding algorithm.</li>',
 '<li><a rel="external" href="https://doi.org/10.1109/TIT.1986.1057137">Solving Sparse Linear Equations over Finite Fields</a> - Wiedemann (1986), which uses it to solve large sparse linear systems.</li>',
]
page('berlekamp-massey/index.html', 'Berlekamp-Massey', body, 'cores/berlekamp-massey.js', demo_js, demo_html, 'bmRun();', further)
