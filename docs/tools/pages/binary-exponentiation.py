import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Fold a sheet of paper in half, and again, and again. If you could do it $42$ times, the stack would
reach beyond the Moon. Doubling gets you very far in very few steps.</p>
<p>Powers can be computed in the same way. For $3^{1000}$ you would multiply $999$ times, one three after the
other. With squares it takes $14$ multiplications.</p>
<p>Cryptography depends on this. RSA and Diffie-Hellman take powers with exponents of several hundred digits, and
nobody could do that one step at a time. The method itself is more than two thousand years old. Pingala used it
in India to count the rhythms of verses.</p>
<p>I like it because you never plan anything. You halve the exponent, look whether it is odd, and the rest
happens by itself.</p>

<h3 id="three-to-the-thirteen">Three to the Thirteen</h3>
<p>What is $3^{13}$? You could multiply twelve times. Or you begin with squares:</p>
$$3 \cdot 3 = 9, \quad 9 \cdot 9 = 81, \quad 81 \cdot 81 = 6561$$
<p>After three multiplications you have $3^2$, $3^4$ and $3^8$. And $13 = 8 + 4 + 1$, so multiply $3^8$, $3^4$ and
$3$: $6561 \cdot 81 \cdot 3 = 1{,}594{,}323$. That makes five multiplications instead of twelve.</p>
<p><b>How do you find the $8 + 4 + 1$?</b> You don't have to look for it. Halve the $13$ again and again, and forget what
is left over. Next to it, square the $3$. Whenever the number on the left is odd, multiply the square into the
result:</p>
<table class="steps">
<thead><tr><th>left</th><th></th><th>square</th><th>result</th></tr></thead>
<tbody>
<tr><td>13</td><td>odd</td><td>3</td><td>3</td></tr>
<tr><td>6</td><td>even</td><td>9</td><td>3</td></tr>
<tr><td>3</td><td>odd</td><td>81</td><td>243</td></tr>
<tr><td>1</td><td>odd</td><td>6,561</td><td class="result">1,594,323</td></tr>
</tbody>
</table>

<h3 id="why-it-works">Why It Works</h3>
<p>Write down thirteen threes that you want to multiply, and join them in pairs. There are six pairs, and one three is
left over. It goes into the result. Every pair is a $9$, so now there are six nines. Do the same with them:</p>
<img src="img/pairs.svg" alt="thirteen threes joined in six pairs with one left over; six nines joined in three pairs; three times 81 joined in one pair with one left over; one 6561 left over; the three that were left over, 3, 81 and 6561, multiply to 1,594,323" style="display: block; width: 90%; margin: 2em auto;"/>
<p>The product of a row, times what has been left over so far, is always the same. In the last row nothing is left to
pair, and the result is complete.</p>
<p>An odd number leaves one over, an even number doesn't. If you write $13$ in binary, $1101$, you can read this off from
the right: odd, even, odd, odd. So a method that takes the exponent bit by bit does the same.</p>
<p><b>What it costs.</b> For an exponent with ten bits there are nine squares, and at most nine more multiplications. So $x^n$
takes at most about $2 \log_2 n$. For an exponent with $300$ digits that is fewer than $2{,}000$.</p>
<p><b>It isn't always the shortest way.</b> $x^{15}$ takes six multiplications like this. But if you go $x^2, x^3, x^6, x^{12},
x^{15}$, it takes five. Nobody knows a fast way to find the shortest one for every exponent, and the gain is small.</p>

<h3 id="with-remainders">With Remainders</h3>
<p>$3^{1000}$ has $478$ digits. Often you only want to know what it leaves when divided by some number. Then take the
remainder after every multiplication, and nothing ever gets large. Here is $3^{13}$ again, divided by $7$:</p>
<table class="steps">
<thead><tr><th>left</th><th></th><th>square</th><th>result</th></tr></thead>
<tbody>
<tr><td>13</td><td>odd</td><td>3</td><td>3</td></tr>
<tr><td>6</td><td>even</td><td>2</td><td>3</td></tr>
<tr><td>3</td><td>odd</td><td>4</td><td>5</td></tr>
<tr><td>1</td><td>odd</td><td>2</td><td class="result">3</td></tr>
</tbody>
</table>
<p>$3 \cdot 3 = 9$ leaves $2$. In the third row $3 \cdot 4 = 12$ leaves $5$. In the end $3$ is left, and indeed
$1{,}594{,}323 = 7 \cdot 227{,}760 + 3$.</p>
<p>This is the form that cryptography needs, for example in <a href="../rsa/index.html">RSA</a> and in the
<a href="../miller-rabin/index.html">Miller-Rabin Primality Test</a>.</p>

<h3 id="alternative-intuition">Alternative Intuition</h3>
<p>The same trick multiplies numbers if all you can do is halve, double and add. Egyptian scribes worked like this, and in
Europe it is known as Russian peasant multiplication. For $13 \cdot 18$, halve the $13$ and double the $18$. Then add the
numbers on the right where the left one is odd: $18 + 72 + 144 = 234$. With squares in place of doubling, and
multiplying in place of adding, it is our table from above:</p>
<img src="img/peasant.svg" alt="13 times 18 by halving 13 to 6, 3, 1 and doubling 18 to 36, 72, 144; the even row 6, 36 is crossed out and 18 + 72 + 144 = 234; beside it the same rows with x, x squared, x to the 4, x to the 8, giving x to the 13 = x times x to the 4 times x to the 8" style="display: block; width: 80%; margin: 2em auto;"/>

<h3 id="a-rule-used-many-times">A Rule Used Many Times</h3>
<p>You can also "square" a rule. The Fibonacci numbers are $1, 1, 2, 3, 5, 8$ and so on, each the sum of the two before.
As a rule for the last two numbers $a$ and $b$, the newer one first: they become $a + b$ and $a$.</p>
<p>Use the rule twice, and $a + b$ and $a$ become $2a + b$ and $a + b$. That is a new rule, which makes two steps at once.
Use the new rule twice, and you have one for four steps:</p>
<table class="steps">
<thead><tr><th>steps</th><th>newer</th><th>older</th></tr></thead>
<tbody>
<tr><td>1</td><td>a + b</td><td>a</td></tr>
<tr><td>2</td><td>2a + b</td><td>a + b</td></tr>
<tr><td>4</td><td>5a + 3b</td><td>3a + 2b</td></tr>
<tr><td>8</td><td>34a + 21b</td><td>21a + 13b</td></tr>
</tbody>
</table>
<p>So you can jump, and for thirteen steps you use the rules for $1$, $4$ and $8$. The Fibonacci number at place $10^{18}$
leaves $209{,}783{,}453$ when divided by $10^9 + 7$, and it takes $82$ such products to find that.</p>
<p><b>In general</b> a rule like this is a matrix, and using one after the other is matrix multiplication:
$$\begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}^n = \begin{pmatrix} F_{n+1} & F_n \\ F_n & F_{n-1} \end{pmatrix}$$
Many counting problems are of this kind, with a rule that makes the next row of a table from the last one. If a row has $k$
numbers, $n$ steps cost $O(k^3 \log n)$ and not $O(k^2 n)$. That pays when $n$ is huge and $k$ is small.</p>
<p>For example, take a map and write a $1$ into a matrix for every road from one town to another. Its $n$-th power tells how many
ways of exactly $n$ roads there are between any two towns.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>power(x, n) {
  result <- 1; base <- x
  while n > 0 {
    # one is left over: it goes into the result
    if n is odd: result <- result * base
    n <- floor(n / 2)
    if n > 0: base <- base * base
  }
  return result
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Step through $3^{13}$, or take your own numbers. The boxes show the exponent in
binary, and the bits are used from the right. All results are remainders after
dividing by $m$. The numbers may have hundreds of digits.</p>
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
    return svg + '<p class="benums">square = ' + escapeHtml(beShow(f.base)) + '<br>result = ' + escapeHtml(beShow(f.result)) + '</p>';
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
    const r = power(x, n, mul, one, s => { frames.push({ line: 1, bits, at, base: s.base, result: s.result, note: 'bit ' + at + ' is ' + s.bit + (s.bit ? ', so what is left is odd: multiply the square into the result' : ', so what is left is even: only square') }); at++; });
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
  <label>n <input id="ben" value="13" size="14" onchange="beRun()" /></label>
  <label>m <input id="bem" value="1000000007" size="14" onchange="beRun()" /></label>
  <button onClick="beRun()">Compute</button>
  <button onClick="beExample('pow', 3, '1000000', '1000000007')">3^1000000</button>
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
