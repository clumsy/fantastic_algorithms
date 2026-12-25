import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Fold a sheet of paper in half, and again, and again. If you could do it
$42$ times, the stack would reach beyond the Moon. Doubling gets you very
far in very few steps.</p>
<p>Binary exponentiation, also called square and multiply, does this with
exponents. It computes $x^{1000}$ with $14$ multiplications and not $999$,
and $x^n$ in general with at most about $2 \log_2 n$. It works for anything with an associative
multiplication: integers modulo $m$, matrices, polynomials,
permutations. RSA and Diffie-Hellman rest on it, since they raise numbers
to exponents with hundreds of digits; <a href="../miller-rabin/index.html">Miller-Rabin Primality Test</a> needs it for
every base; and matrix powers turn linear recurrences and many dynamic
programs from $O(n)$ steps into $O(\log n)$ matrix products. The method
is old: Pingala's treatise on Sanskrit prosody, more than two thousand
years ago, already computes $2^n$ this way. I like it because the binary
digits of the exponent are the whole algorithm.</p>

<h3 id="squares-and-bits">Squares and Bits</h3>
<p>Write $n$ in binary, $n = \sum_i b_i 2^i$. Then
$x^n = \prod_{i : b_i = 1} x^{2^i}$, and the powers $x, x^2, x^4, x^8,
\dots$ each come from the previous one by squaring. Walk the bits from the
lowest: square the base at every step, and multiply it into the result
when the bit is $1$. For $n$ with $L$ bits, $\nu$ of them ones, that is
$L - 1$ squarings and $\nu - 1$ multiplications: at most
$2 \lfloor \log_2 n \rfloor$.</p>
<img src="img/bits.svg" alt="x to the 13: the bits of 13 from the lowest are 1, 0, 1, 1; x is squared to x squared, x to the 4, x to the 8, and x, x to the 4 and x to the 8 are multiplied into x to the 13" style="display: block; width: 60%; margin: 2em auto;"/>
<p>The same idea also runs from the highest bit: square the result at
every bit and multiply by $x$ when the bit is $1$. That version always
multiplies by the same $x$, which helps when $x$ is small or fixed. Neither
is always optimal. The shortest <em>addition chain</em> for $15$ takes $5$
multiplications ($x^2, x^3, x^6, x^{12}, x^{15}$) where binary
exponentiation takes $6$, and no fast method is known for finding the
shortest chain in general. Window methods, which take the bits a few at a time, get closer
for the large exponents of cryptography.</p>

<h3 id="alternative-intuition">Alternative Intuition</h3>
<p>Replace multiplication by addition and squaring by doubling, and square
and multiply becomes a multiplication method that needs no times table.
Egyptian scribes used it, and it is still taught as Russian peasant
multiplication. To compute $13 \cdot 18$, write the two numbers side by
side. Halve the left one, dropping remainders, and double the right one
until the left reaches $1$. Then add the right-hand numbers in the rows
where the left one is odd. The odd rows are the $1$ bits of $13$, and the
right column holds $18, 2 \cdot 18, 4 \cdot 18, 8 \cdot 18$, so the sum is
$(1 + 4 + 8) \cdot 18$. The same table with powers in the right column
gives $x^{13} = x \cdot x^4 \cdot x^8$:</p>
<img src="img/peasant.svg" alt="13 times 18 by halving 13 to 6, 3, 1 and doubling 18 to 36, 72, 144; the even row 6, 36 is crossed out and 18 + 72 + 144 = 234; beside it the same rows with x, x squared, x to the 4, x to the 8, giving x to the 13 = x times x to the 4 times x to the 8" style="display: block; width: 80%; margin: 2em auto;"/>

<h3 id="matrix-powers">Matrix Powers and DP</h3>
<p>A DP whose next row is a fixed linear function of the current row is
a matrix multiplication: $v_{t+1} = M v_t$, so $v_n = M^n v_0$. With
binary exponentiation, $n$ steps cost $O(k^3 \log n)$ for a $k \times k$
matrix instead of $O(k^2 n)$, which matters when $n$ is huge and $k$
small. Fibonacci is the smallest case:
$$\begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}^n = \begin{pmatrix} F_{n+1} & F_n \\ F_n & F_{n-1} \end{pmatrix},$$
so $F_{10^{18}} \bmod (10^9 + 7) = 209783453$ takes $82$ products of
$2 \times 2$ matrices. The number of walks with exactly $n$ steps from
$u$ to $v$ in a graph is entry $(u, v)$ of the adjacency matrix to the
$n$-th power, which counts tilings, strings avoiding a pattern (the
states of the automaton in <a href="../kmp/index.html">Knuth-Morris-Pratt</a>), and
anything else a small automaton can track. Replacing $(+, \times)$ with
$(\min, +)$ gives shortest paths with exactly $n$ edges the same way.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>power(x, n) {
  result <- 1; base <- x
  while n > 0 {
    if n is odd: result <- result * base
    n <- floor(n / 2)
    if n > 0: base <- base * base
  }
  return result
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Raise a number to a power modulo $m$ and step through the bits; or
choose Fibonacci to see the same steps on $2 \times 2$ matrices. Numbers
are BigInts, so exponents and moduli can have hundreds of digits.</p>
'''
demo_js = ESC + r'''

const BE_CODE = ['result <- 1; base <- x', 'n odd: result <- result * base', 'n <- n / 2; base <- base * base', 'n = 0: return result'];
let bePlayer = null;
const beShort = v => { const s = String(v); return s.length > 40 ? s.slice(0, 18) + '...' + s.slice(-18) + ' (' + s.length + ' digits)' : s; };
function beShow(v) { return Array.isArray(v) ? '[[' + v.map(r => r.map(beShort).join(', ')).join('], [') + ']]' : beShort(v); }
function beDraw(f) {
    const bits = f.bits, W = 480, step = Math.max(14, Math.min(28, Math.floor(440 / bits.length))), per = Math.floor(440 / step), rows = Math.ceil(bits.length / per), fs = Math.min(14, step - 3);
    let svg = '<svg viewBox="0 0 ' + W + ' ' + (rows * 30 + 22) + '" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the bits of the exponent">';
    bits.forEach((b, i) => {                     // highest bit first, as n is written, wrapping onto more rows
        const pos = bits.length - 1 - i, x = 20 + (i % per) * step, y = 8 + Math.floor(i / per) * 30, done = pos < f.at, cur = pos === f.at;
        svg += '<rect x="' + x + '" y="' + y + '" width="' + (step - 3) + '" height="24" fill="' + (cur ? '#dde6ff' : 'none') + '" stroke="' + (cur ? 'blue' : '#999999') + '" stroke-width="' + (cur ? 2 : 1) + '"/>';
        svg += '<text x="' + (x + (step - 3) / 2) + '" y="' + (y + 12 + fs / 3) + '" text-anchor="middle" font-size="' + fs + '"' + (done ? ' fill="gray"' : '') + '>' + b + '</text>';
    });
    svg += '<g transform="translate(20,' + (rows * 30 + 16) + ')">' + /*text 11 gray start the bits of $n$, highest first; the algorithm reads them from the end*/'' + '</g></svg>';
    return svg + '<p class="benums">base = ' + escapeHtml(beShow(f.base)) + '<br>result = ' + escapeHtml(beShow(f.result)) + '</p>';
}
function beRun() {
    const mode = document.getElementById('bemode').value;
    document.getElementById('bex').disabled = mode === 'fib';
    let n, x, mul, one, label;
    try {
        n = BigInt(document.getElementById('ben').value.trim());
        const m = BigInt(document.getElementById('bem').value.trim());
        if (n < 0n || m <= 0n) throw new Error('n must be at least 0 and m at least 1');
        if (mode === 'fib') { x = [[1n, 1n], [1n, 0n]]; mul = (A, B) => matMul(A, B, m); one = [[1n % m, 0n], [0n, 1n % m]]; label = 'F(n) mod m'; }
        else { x = BigInt(document.getElementById('bex').value.trim()) % m; if (x < 0n) x += m; mul = (a, b) => a * b % m; one = 1n % m; label = 'x^n mod m'; }
    } catch (e) { document.getElementById('beerr').textContent = String(e.message || e); return; }
    document.getElementById('beerr').textContent = '';
    const bits = n.toString(2).split(''), frames = [{ line: 0, bits, at: -1, base: x, result: one, note: 'n has ' + (n ? bits.length : 0) + ' bits; result starts at 1' }];
    let at = 0;
    const r = power(x, n, mul, one, s => { frames.push({ line: 1, bits, at, base: s.base, result: s.result, note: 'bit ' + at + ' is ' + s.bit + (s.bit ? ': multiply the base into the result' : ': skip') }); at++; });
    const value = mode === 'fib' ? r.value[0][1] : r.value;
    frames.push({ line: 3, bits, at: bits.length, base: frames[frames.length - 1].base, result: r.value, note: label + ' = ' + beShort(value) + ', after ' + r.muls + ' multiplications' + (mode === 'pow' ? ' (powMod agrees: ' + (powMod(x, n, BigInt(document.getElementById('bem').value.trim())) === value) + ')' : '') });
    if (!bePlayer) bePlayer = new Player(document.getElementById('beplayer'), { code: BE_CODE, frames: [], draw: beDraw });
    bePlayer.load(frames);
    bePlayer.go(1e9);
}
function beExample(mode, x, n, m) { document.getElementById('bemode').value = mode; document.getElementById('bex').value = x; document.getElementById('ben').value = n; document.getElementById('bem').value = m; beRun(); }
'''
demo_html = r'''
<script src="../player.js"></script>
<style>.benums { font-family: var(--mono, monospace); font-size: 0.75em; overflow-wrap: anywhere; }</style>
<div id="demo">
  <label><select id="bemode" onchange="beRun()"><option value="pow" selected>x^n mod m</option><option value="fib">Fibonacci F(n) mod m</option></select></label>
  <label>x <input id="bex" value="3" size="6" onchange="beRun()" /></label>
  <label>n <input id="ben" value="1000000" size="14" onchange="beRun()" /></label>
  <label>m <input id="bem" value="1000000007" size="14" onchange="beRun()" /></label>
  <button onClick="beRun()">Compute</button>
  <button onClick="beExample('fib', 1, '1000000000000000000', '1000000007')">F(10^18)</button>
  <button onClick="beExample('pow', 2, '170141183460469231731687303715884105726', '170141183460469231731687303715884105727')">Fermat: 2^(p-1) mod p</button>
  <p id="beerr" style="color: red;"></p>
  <div id="beplayer"></div>
</div>'''
further = [
 '<li><a href="../miller-rabin/index.html">Miller-Rabin Primality Test</a> - one modular exponentiation per base.</li>',
 '<li><a href="../extended-euclid/index.html">Extended Euclidean Algorithm</a> - the other workhorse of modular arithmetic.</li>',
 '<li><a href="../dynamic-programming/index.html">Dynamic Programming, Pattern by Pattern</a> - the state machine DPs that matrix powers speed up.</li>',
]
page('binary-exponentiation/index.html', 'Binary Exponentiation', body, 'cores/binary-exponentiation.js', demo_js, demo_html, 'beRun();', further)
