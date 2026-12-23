import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Multiply two thousand-digit numbers the way you learned at school, and
every digit meets every other: a million small products. In 1960
Kolmogorov conjectured, at a seminar in Moscow, that nothing essentially
better was possible. Within a week Karatsuba, a 23-year-old student
there, refuted it.</p>
<p>His algorithm multiplies two $n$-digit numbers with about $n^{1.585}$
digit multiplications instead of $n^2$. Big-number libraries such as GMP and Python's
integers switch to it beyond a few dozen machine words. I'm fond of it
because one subtraction saves a quarter of the work, and recursion
compounds the saving.</p>

<h3 id="three-products">Three Products</h3>
<p>Split both numbers in half: $x = a \cdot B + b$ and $y = c \cdot B +
d$, where $B$ is a power of the base. The product is
$$ x y = ac \cdot B^2 + (ad + bc) \cdot B + bd, \tag{1}$$
which looks like four half-size products. But multiplying out $(a + b)(c + d) = ac + ad + bc + bd$ and taking
away the two outer products leaves the middle term of (1):
$$ ad + bc = (a + b)(c + d) - ac - bd, $$
and $ac$ and $bd$ are needed anyway, so three products suffice:</p>
<img src="img/steps.svg" alt="1234 times 5678 with three two-digit products" style="display: block; width: 70%; margin: 2em auto;"/>
<p>Double the length, and the school method has four times the work, this
one three times. After ten doublings that is $4^{10} \approx 1{,}050{,}000$
against $3^{10} \approx 59{,}000$.</p>
<p>Applied recursively, $T(n) = 3T(n/2) + O(n)$ gives $O(n^{\log_2 3})
= O(n^{1.585})$. Squaring two $4{,}096$-digit numbers, recursing all
the way down to single digits, took $1{,}032{,}027$ digit products, against
$16{,}777{,}216$ for the school method; the count exceeds $3^{12} =
531{,}441$ because $a + b$ can have one more digit than $a$.</p>
<p>The extra additions make recursion to single digits wasteful, so
real implementations stop at a cutoff and multiply small numbers the
school way. The demo's code uses $32$ decimal digits; it multiplied two
$16{,}000$-digit numbers in $128$ milliseconds against $385$ for the
school method. Toom-Cook splits into more parts, and the FFT goes
further for very large numbers.</p>

<h3 id="alternative-intuition">Alternative Intuition</h3>
<p>Draw the product as a rectangle. Splitting $x$ into $a$ and $b$ and $y$ into $c$
and $d$ cuts it into four tiles, $ac$, $ad$, $bc$ and $bd$, and the
schoolbook method computes all four. The answer needs only the corner tiles
on their own. The middle two are added together anyway. One multiplication,
$(a + b)(c + d)$, gives the area of the whole rectangle, and taking away the
two corners leaves exactly the two middle tiles together. So three
multiplications give everything:</p>
<img src="img/tiles.svg" alt="a rectangle with sides a = 12, b = 34 across and c = 56, d = 78 down, cut into tiles ac = 672 and bd = 2652 in blue and bc = 1904 and ad = 936 in gray; the whole is 46 times 134 = 6164, and 6164 minus 672 minus 2652 = 2840 is the gray pair" style="display: block; width: 80%; margin: 2em auto;"/>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>karatsuba(x, y) {
  if x and y are short then return schoolbook(x, y)
  let h = half the number of digits; split x = a * B + b, y = c * B + d with B = base^h
  let ac = karatsuba(a, c)
  let bd = karatsuba(b, d)
  let mid = karatsuba(a + b, c + d) - ac - bd
  return ac * B^2 + mid * B + bd
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can multiply two numbers and compare with JavaScript's
BigInt, or race the two methods on random numbers.</p>
'''
demo_js = ESC + r'''

function kaGrowth() {
    growthChart(document.getElementById('kagrowth'), { sizes: [1000, 10000, 100000],
        make: n => [0, 1].map(() => Array.from({ length: n }, (_, i) => i === n - 1 ? 1 + Math.floor(Math.random() * 9) : Math.floor(Math.random() * 10))),
        methods: [{ name: 'Karatsuba', run: ([a, b]) => karatsuba(a, b), order: n => Math.pow(n, Math.log2(3)) },
                  { name: 'schoolbook', run: ([a, b]) => schoolbook(a, b), order: n => n * n }],
        same: (a, b) => a.join('') === b.join(''), budget: 6000 });
}

function kaRun() {
    const x = document.getElementById('kax').value.replace(/\D/g, '') || '0', y = document.getElementById('kay').value.replace(/\D/g, '') || '0';
    const st = { mults: 0 }, s2 = { mults: 0 }, p = fromDigits(karatsuba(toDigits(x), toDigits(y), st, 1)); schoolbook(toDigits(x), toDigits(y), s2);
    const ok = p === (BigInt(x) * BigInt(y)).toString();
    document.getElementById('kaout').innerHTML = '<p style="font-family: monospace; word-break: break-all;">' + escapeHtml(p) + '</p><p>' + (ok ? 'Agrees with BigInt.' : '<b>Differs from BigInt!</b>') + ' Digit products: ' + st.mults + ' with Karatsuba down to single digits, ' + s2.mults + ' with the school method.</p>';
}
function kaRace() {
    const d = parseInt(document.getElementById('kad').value, 10) || 4000, num = () => { let s = '9'; for (let i = 1; i < d; i++) s += Math.floor(Math.random() * 10); return toDigits(s); };
    const a = num(), b = num();
    let t = performance.now(); const p1 = karatsuba(a, b); const tk = performance.now() - t;
    t = performance.now(); const p2 = schoolbook(a, b); const ts = performance.now() - t;
    document.getElementById('kaout').innerHTML = '<p>' + d.toLocaleString() + ' digits: Karatsuba ' + tk.toFixed(0) + ' ms, school method ' + ts.toFixed(0) + ' ms; same result: ' + (fromDigits(p1) === fromDigits(p2)) + '.</p>';
}
'''
demo_html = r'''
<script src="../growth.js"></script>
<div id="demo">
  <label>x <input type="text" id="kax" value="1234" size="24" oninput="kaRun()" /></label>
  <label>y <input type="text" id="kay" value="5678" size="24" oninput="kaRun()" /></label><br/>
  <label>race with <select id="kad"><option>1000</option><option selected>4000</option><option>16000</option></select> digits</label>
  <button onClick="kaRace()">Race</button>
  <div id="kaout"></div>
  <p>The growth chart times both methods on two random numbers of n digits each, at three sizes, in this browser.</p>
  <div id="kagrowth"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Karatsuba_algorithm">Karatsuba algorithm</a> - Wikipedia, with the history of Kolmogorov\'s seminar.</li>',
 '<li><a href="../dynamic-programming/index.html">Dynamic Programming, Pattern by Pattern</a> - another way to trade recomputation for reuse.</li>',
]
page('karatsuba/index.html', 'Karatsuba Multiplication', body, 'cores/karatsuba.js', demo_js, demo_html, 'kaRun(); kaGrowth();', further)
