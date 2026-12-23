import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>The code of a safe is $5$. Draw a line that starts at height $5$ and
rises by $3$ with every step, then tell Ann that it is at $8$ after one step
and Bob that it is at $11$ after two. Ann alone can draw a line from her point
to any start. Together they have two points, only one line fits, and it starts
at $5$.</p>
<p>This post describes Shamir's secret sharing (1979): split a secret
into $n$ shares so that any $k$ of them recover it, while any $k - 1$
reveal <em>nothing</em> about it, not even a single bit, however much
computing power is spent. It is how a company keeps a master key that no
single employee can use, how a password manager or a cryptocurrency
wallet backs up a seed in pieces held by different people or places,
and how threshold signing and key-management services keep keys split
across machines. Adi Shamir and George Blakley published schemes
independently the same year.</p>
<p>I like it because the secrecy is not a
matter of hardness assumptions: it is a counting argument about
polynomials. The code here is for learning; real use needs shares that
are authenticated, so that a cheating holder cannot corrupt the result.</p>

<h3 id="polynomials">Polynomials</h3>
<p>Two points fix a line, three a parabola, and in general $k$ points fix
a polynomial of degree $k - 1$. To share a secret $s$ with threshold $k$,
pick random coefficients $a_1, \dots, a_{k-1}$, set
$f(x) = s + a_1 x + \dots + a_{k-1} x^{k-1}$, and give holder $i$ the
point $(i, f(i))$. Any $k$ holders recover $f$, and with it $s = f(0)$, by
Lagrange interpolation:
$$s = f(0) = \sum_{i} y_i \prod_{j \ne i} \frac{x_j}{x_j - x_i}.$$
With $k - 1$ points, every value of $s$ is still possible: for each
candidate secret there is exactly one polynomial of degree $k - 1$ through
those points and that value at $0$. Drawn over the real numbers:</p>
<img src="img/shares.svg" alt="left: a parabola through the secret f(0) = 4 and five shares at x = 1 to 5; right: through just the two shares at x = 2 and x = 4, parabolas pass through every possible secret on the vertical axis" style="display: block; width: 92%; margin: 2em auto;"/>

<h3 id="finite-fields">Finite Fields</h3>
<p>Over the real numbers, shares leak: a point's size says something about
the coefficients, and nothing can be chosen uniformly at random from all
reals. So the arithmetic is done in a finite field, where every element
is equally likely and the counting argument is exact: for $k - 1$ shares
and each of the $q$ possible secrets there is exactly one polynomial, so
the shares are equally consistent with all of them. The demo's tests
checked this exhaustively in the field of $7$ elements with $k = 3$: each
of the $49$ possible pairs of shares fits each of the $7$ secrets exactly
once.</p>
<p>For numbers the code works modulo the prime $2^{127} - 1$, where
division is multiplication by an inverse, $a^{q - 2}$ by Fermat's little
theorem. For byte strings it works in GF($2^8$), the field of $256$
elements used by AES, sharing each byte with its own polynomial. Its
addition is XOR and multiplication is done with logarithm tables, so a
share is exactly as long as the secret.</p>
<p>Shares carry no integrity check
of their own: a holder who hands in a wrong share changes the result
silently, which is what verifiable secret sharing (Feldman, Pedersen)
adds.</p>
<p>The demo's code recovered secrets from every random choice of $k$ or
more of $n$ shares in $2{,}000$ trials and got a different value from
$k - 1$, checked its GF($2^8$) arithmetic against the AES specification's
example $\texttt{57} \cdot \texttt{83} = \texttt{c1}$, and split and
recombined random byte strings for $100$ random choices of $n$ and $k$.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>split(s, n, k) {          # in a field
  a_1 .. a_(k-1) <- random
  f(x) = s + a_1 * x + ... + a_(k-1) * x^(k-1)
  return (i, f(i)) for i = 1 .. n
}

combine(k shares (x_i, y_i)) {
  return sum over i of
    y_i * prod over j != i of x_j / (x_j - x_i)
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can split a text into shares, then tick any of them to
recombine. With fewer than $k$ ticked, the result is unrelated
gibberish.</p>
'''
demo_js = ESC + r'''

let smShares = null;
function smSplit() {
    const n = +document.getElementById('smn').value, k = +document.getElementById('smk').value, text = document.getElementById('sms').value;
    if (k > n) { document.getElementById('smout').textContent = 'The threshold k cannot exceed n.'; return; }
    smShares = splitBytes(utf8(text), n, k);
    document.getElementById('smlist').innerHTML = smShares.map((s, i) => '<label style="display: block; font-family: monospace; font-size: 0.85em;"><input type="checkbox" onchange="smCombine()" ' + (i < k ? 'checked' : '') + ' data-i="' + i + '"/> share ' + s.x + ': ' + hex(s.y).slice(0, 32) + (s.y.length > 16 ? '…' : '') + '</label>').join('');
    smCombine();
}
function smCombine() {
    const chosen = [...document.querySelectorAll('#smlist input')].filter(b => b.checked).map(b => smShares[+b.dataset.i]), k = +document.getElementById('smk').value;
    const out = document.getElementById('smout');
    if (!chosen.length) { out.textContent = 'Tick some shares.'; return; }
    const back = combineBytes(chosen), text = new TextDecoder('utf-8', { fatal: false }).decode(back);
    out.textContent = chosen.length + ' of ' + smShares.length + ' shares (threshold ' + k + '): ' + (chosen.length >= k ? '"' + text + '", the secret.' : hex(back).slice(0, 40) + '…, not enough shares: every secret of this length is equally consistent with them.');
}
'''
demo_html = r'''
<div id="demo">
  <label>secret <input id="sms" size="34" value="the vault code is 4-8-15-16"/></label><br/>
  <label>shares n <select id="smn"><option>3</option><option selected>5</option><option>7</option></select></label>
  <label>threshold k <select id="smk"><option>2</option><option selected>3</option><option>4</option><option>5</option></select></label>
  <button onClick="smSplit()">Split</button>
  <div id="smlist"></div>
  <p id="smout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/359168.359176">How to Share a Secret</a> - Shamir (1979).</li>',
 '<li><a rel="external" href="https://doi.org/10.1109/MARK.1979.8817296">Safeguarding Cryptographic Keys</a> - Blakley (1979).</li>',
 '<li><a rel="external" href="https://doi.org/10.1109/SFCS.1987.4">A Practical Scheme for Non-interactive Verifiable Secret Sharing</a> - Feldman (1987).</li>',
]
page('shamir-secret-sharing/index.html', 'Shamir Secret Sharing', body, 'cores/shamir-secret-sharing.js', demo_js, demo_html, 'smSplit();', further)
