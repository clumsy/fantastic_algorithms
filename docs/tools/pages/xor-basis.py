import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You have the numbers $5$, $9$, $12$ and $6$ and may XOR any of them together. There are $16$
ways to choose, but only $8$ different results. Why? Because $5 \oplus 9 = 12$. The $12$ brings
nothing new, and you can throw it away.</p>
<p>This post describes the XOR basis, Gaussian elimination over the field of two elements, where addition is XOR and
a $w$-bit number is a vector of $w$ coordinates. A basis of at most $w$ numbers describes every XOR of every subset of
a list, $2^n$ of them for $n$ numbers, so questions such as "what is the largest XOR of some of these?", "can $x$ be
made?", "how many different values arise?" or "what is the $k$-th smallest?" take $O(w)$ or $O(w^2)$ steps instead of
$2^n$.</p>
<p>The same elimination solves linear systems with bits as unknowns: error-correcting codes, the parity checks of
<a href="../random-number-generators/index.html">Pseudorandom Number Generators</a> recovered from
their output, and puzzles like Lights Out.</p>
<p>I like it because it is the linear algebra of a first-year course, done
with one machine instruction per row operation.</p>

<h3 id="the-basis">The Basis</h3>
<p>Keep at most one basis number per bit position, the number whose highest set bit is that position. To insert $x$,
look at its bits from the top: if bit $i$ is set and the basis has a number $b_i$ with leading bit $i$, replace $x$
by $x \oplus b_i$, which clears bit $i$ and changes only lower bits. If $x$ reaches a set bit with no basis number,
it becomes the basis number for that bit; if it reaches $0$, it was already a XOR of basis numbers. Inserting $5$,
$9$, $12$ and $6$:</p>
<img src="img/insert.svg" alt="four rows of 4-bit boxes: 5 = 0101 becomes the basis number for bit 2; 9 = 1001 for bit 3; 12 = 1100 xor 9 gives 0101, xor 5 gives 0000, dependent; 6 = 0110 xor 5 gives 0011, the basis number for bit 1" style="display: block; width: 95%; margin: 2em auto;"/>
<p>The basis $\{9, 5, 3\}$ has rank $3$, so the four numbers make exactly $2^3 = 8$ distinct XORs, $0$ included, and
$12$ is redundant. The span does not change when one basis number is XORed into another, which is why the reduced
numbers can replace the originals.</p>

<h3 id="queries">Queries</h3>
<ul>
<li><em>Largest XOR</em>: start from $0$ and go through the basis from the highest bit down, XORing in $b_i$ whenever
that makes the value larger. A higher bit outweighs all lower ones together, and $b_i$ only touches bit $i$ and lower
bits, so each choice is final: for $\{9, 5, 3\}$, $0 \to 9 \to 12 \to 15$.</li>
<li><em>Membership</em>: $x$ is a XOR of the list exactly when reducing it as in an insertion reaches $0$.</li>
<li><em>The $k$-th smallest</em>: first clear, in every basis number, the bits where a lower basis number leads, so
each leading bit appears in one number only. Then the binary digits of $k$ say which basis numbers to XOR together,
in order of leading bit, because the leading bits alone decide the order.</li>
</ul>
<p>The demo's code checked the count, the maximum, every $k$-th smallest value and membership against all $2^n$
subsets of $1{,}500$ random lists.</p>

<h3 id="lights-out">Lights Out</h3>
<p>In Lights Out, pressing a cell of a $5 \times 5$ board toggles it and its four neighbours, and the aim is to turn
every light off. Pressing twice undoes itself and the order does not matter, so a solution is a set of buttons: $25$
unknown bits $p_j$, with one equation per light,
$$\bigoplus_{j \text{ next to or at } i} p_j = \text{light}_i, \tag{1}$$
saying that light $i$ is toggled an odd number of times exactly when it is on. Elimination finds that the $25$
equations (1) have rank $23$, so only $2^{23}$ of the $2^{25}$ boards, a quarter, can be cleared, each in $4$ ways.
Of $4{,}000$ random boards, the demo's code found $991$ solvable and checked every solution by pressing it.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>insert(x) {                                   # b[i]: basis number with leading bit i, or 0
  for i from w - 1 down to 0:
    if bit i of x is set {
      if b[i] = 0 { b[i] <- x; return "new" }
      x <- x xor b[i]
    }
  return "dependent"                          # x was a XOR of basis numbers
}
max_xor() {
  x <- 0
  for i from w - 1 down to 0: if (x xor b[i]) > x: x <- x xor b[i]
  return x
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Click the cells of the board to switch lights on and off, then solve it: the buttons to press are outlined.
Below it, enter numbers to see their basis and largest XOR.</p>
'''
demo_js = ESC + r'''

let loOn = 0, loSol = null;
function loDraw() {
    let svg = '<svg viewBox="0 0 230 230" width="230" height="230" xmlns="http://www.w3.org/2000/svg">';
    for (let i = 0; i < 25; i++) {
        const r = Math.floor(i / 5), c = i % 5, on = loOn >> i & 1, press = loSol && (loSol.x >> i & 1);
        svg += '<rect x="' + (5 + c * 44) + '" y="' + (5 + r * 44) + '" width="40" height="40" rx="5" fill="' + (on ? 'gold' : '#eeeeee') + '" stroke="' + (press ? 'red' : '#999999') + '" stroke-width="' + (press ? 4 : 1) + '" data-i="' + i + '" style="cursor: pointer"/>';
    }
    document.getElementById('lofig').innerHTML = svg + '</svg>';
    document.getElementById('lofig').querySelectorAll('rect').forEach(el => el.onclick = () => { loOn ^= 1 << Number(el.getAttribute('data-i')); loSol = null; loDraw(); });
    document.getElementById('loout').textContent = loSol === null ? 'Lights on: ' + [...Array(25).keys()].filter(i => loOn >> i & 1).length + '.' : loSol ? 'Press the ' + [...Array(25).keys()].filter(i => loSol.x >> i & 1).length + ' outlined buttons (rank ' + loSol.rank + ' of 25).' : 'This board cannot be cleared: equation (1) has no solution.';
}
function loSolve() { loSol = lightsOut(5, loOn) || false; loDraw(); }
function loRandom() { loOn = Math.floor(Math.random() * (1 << 25)); loSol = null; loDraw(); }
function xbRun() {
    const xs = document.getElementById('xbin').value.split(/[\s,]+/).filter(Boolean).map(Number).filter(v => Number.isInteger(v) && v >= 0 && v < 2 ** 30);
    const B = new XorBasis(30); xs.forEach(x => B.insert(x));
    const basis = B.b.filter(Boolean).reverse();
    document.getElementById('xbout').textContent = xs.length + ' numbers, rank ' + B.rank + ': basis ' + basis.join(', ') + '; ' + B.count() + ' distinct XORs; the largest is ' + B.maxXor() + '.';
}
'''
demo_html = r'''
<div id="demo">
  <p><button onClick="loSolve()">Solve</button> <button onClick="loRandom()">Random board</button> <button onClick="loOn = 0; loSol = null; loDraw()">Clear</button></p>
  <div id="lofig"></div>
  <p id="loout"></p>
  <p><input id="xbin" type="text" size="30" value="5 9 12 6" oninput="xbRun()"/></p>
  <p id="xbout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1080/0025570X.1998.11996658">Turning Lights Out with Linear Algebra</a> - Anderson and Feil (1998), Mathematics Magazine.</li>',
 '<li><a rel="external" href="https://github.com/kth-competitive-programming/kactl/blob/main/content/numerical/SolveLinearBinary.h">SolveLinearBinary.h</a> - KACTL, linear systems over GF(2) with bitsets.</li>',
]
page('xor-basis/index.html', 'XOR Basis: Gaussian Elimination over GF(2)', body, 'cores/xor-basis.js', demo_js, demo_html, 'loRandom(); xbRun();', further)
