import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>How many small multiplications do you need for $12 \cdot 34$? At school you learned four. $1 \cdot 3$, $1 \cdot 4$, $2 \cdot 3$ and $2 \cdot 4$, and then you add up. Every digit meets every other.</p>
<p>For two numbers with a thousand digits that makes a million. Computers have to do such things all the time, for example for secret keys or for the digits of $\pi$.</p>
<p>In 1960 a famous mathematician in Moscow said in front of his students that it couldn't be done any better. A week later one of them, Anatoly Karatsuba, 23 years old, came back with a better way. <b>Three small multiplications are enough.</b></p>
<p>Three in place of four doesn't sound like much. But with a thousand digits it saves nine out of ten.</p>
<p>I like it because people have been multiplying for thousands of years, and nobody had noticed.</p>

<h3 id="three-products">12 · 34 with Three</h3>
<p>Multiply the two front digits, and multiply the two back digits. For the third one add up the digits of each number first:</p>
<table class="steps words">
<thead><tr><th>what</th><th></th><th>result</th></tr></thead>
<tbody>
<tr><td>front times front</td><td>1 · 3</td><td>3</td></tr>
<tr><td>back times back</td><td>2 · 4</td><td>8</td></tr>
<tr><td>sum times sum</td><td>(1 + 2) · (3 + 4) = 3 · 7</td><td>21</td></tr>
<tr><td>the middle</td><td>21 − 3 − 8</td><td class="result">10</td></tr>
</tbody>
</table>
<p>So there are 3 hundreds, 10 tens and 8 ones. That makes $300 + 100 + 8 = 408$, and that is right.</p>
<p>Why is the middle $10$? At school you calculate $1 \cdot 4 = 4$ and $2 \cdot 3 = 6$ for it. But you never need them one by one. Both are tens, and you add them up anyway. You only need their sum.</p>

<h3 id="alternative-intuition">Look at It as a Floor</h3>
<p>Draw a floor that is $1 + 2$ wide and $3 + 4$ long. It falls into four pieces, and those are just the four small products:</p>
<img src="img/tiles.svg" alt="a floor 3 wide and 7 long, cut into four pieces; the corner pieces 1 times 3 = 3 and 2 times 4 = 8 are blue; the other two, 2 times 3 = 6 and 1 times 4 = 4, are orange and together make 10"/>
<p>You know the two blue ones. You get the whole floor with a single multiplication, $3 \cdot 7 = 21$. Take the blue ones away, and what is left is the two orange ones together. You never have to know how large each of them is.</p>

<h3 id="longer-numbers">Longer Numbers</h3>
<p>For $1234 \cdot 5678$ do exactly the same with two digits at a time. The front of the first number is now $12$ and its back is $34$:</p>
<table class="steps words">
<thead><tr><th>what</th><th></th><th>result</th></tr></thead>
<tbody>
<tr><td>front times front</td><td>12 · 56</td><td>672</td></tr>
<tr><td>back times back</td><td>34 · 78</td><td>2652</td></tr>
<tr><td>sum times sum</td><td>46 · 134</td><td>6164</td></tr>
<tr><td>the middle</td><td>6164 − 672 − 2652</td><td>2840</td></tr>
</tbody>
</table>
<p>Now $672$ counts ten thousands, $2840$ counts hundreds, and $2652$ counts ones. In all it is $7{,}006{,}652$.</p>
<p>And how do you calculate $12 \cdot 56$? In the same way again, with three smaller ones. So you save a quarter at <em>every</em> step. At first hardly anything comes of it, because the sums get longer. $134$ already has three digits. But the longer the numbers, the better it gets. Here I let the program count:</p>
<table class="steps">
<thead><tr><th>digits</th><th>as at school</th><th>with three</th></tr></thead>
<tbody>
<tr><td>4</td><td>16</td><td>16</td></tr>
<tr><td>8</td><td>64</td><td>50</td></tr>
<tr><td>64</td><td>4,096</td><td>1,400</td></tr>
<tr><td>1,024</td><td>1,048,576</td><td class="result">115,000</td></tr>
</tbody>
</table>
<p>If the length doubles, the work at school is four times as much. Here it is only about three times.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on how long the numbers are:</p>
<ul>
<li><b>Short numbers, up to a few dozen digits.</b> As at school. Karatsuba saves a multiplication, but it needs more additions, and here they cost more than they save.</li>
<li><b>Hundreds or thousands of digits.</b> Take this. Python does it by itself, and so do the libraries for long numbers.</li>
<li><b>Even longer.</b> You can also cut into three pieces instead of two. That is called Toom-Cook.</li>
<li><b>Hundreds of thousands of digits.</b> Then the <a href="../fft/index.html">Fourier transform</a> wins, or its <a href="../number-theoretic-transform/index.html">sister with whole numbers</a>.</li>
<li><b>Large tables.</b> The same trick also exists for matrices. There seven multiplications do the work of eight.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Stop in time.</b> If you go on cutting down to single digits, it takes longer than at school. The program below changes over at 32 digits.</p>
<p><b>Cut both numbers at the same place.</b> For $1234 \cdot 56$ the front of the second number is $0$. Otherwise hundreds and tens get mixed up.</p>
<p><b>The sums may be longer.</b> $99 + 99$ has three digits. Leave room for that.</p>
<p><b>For secret keys, time must not tell anything.</b> If the program is quicker with some numbers than with others, somebody can listen. Cryptographic libraries take care of that.</p>
<p>The famous mathematician was Andrey Kolmogorov. He wrote the first paper about it himself, and put his student's name on it.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>multiply(x, y) {
  if both are short: multiply as at school
  h <- half the number of digits
  cut x into front a and back b, h digits from the end
  cut y into front c and back d at the same place
  front <- multiply(a, c)
  back <- multiply(b, d)
  whole <- multiply(a + b, c + d)
  middle <- whole - front - back
  return front, then 2h zeros
       + middle, then h zeros
       + back
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Type in two numbers and see the first three products. Below them it says how many small ones it takes in all, down to single digits. Then let both ways race with long numbers. With how many digits does it begin to pay?</p>
'''
demo_js = ESC + r'''

function kaGrowth() {
    growthChart(document.getElementById('kagrowth'), { sizes: [1000, 10000, 100000],
        make: n => [0, 1].map(() => Array.from({ length: n }, (_, i) => i === n - 1 ? 1 + Math.floor(Math.random() * 9) : Math.floor(Math.random() * 10))),
        methods: [{ name: 'with three', run: ([a, b]) => karatsuba(a, b), order: n => Math.pow(n, Math.log2(3)) },
                  { name: 'as at school', run: ([a, b]) => schoolbook(a, b), order: n => n * n }],
        same: (a, b) => a.join('') === b.join(''), budget: 6000 });
}

function kaRun() {
    const x = document.getElementById('kax').value.replace(/\D/g, '') || '0', y = document.getElementById('kay').value.replace(/\D/g, '') || '0';
    const st = { mults: 0 }, s2 = { mults: 0 }, p = fromDigits(karatsuba(toDigits(x), toDigits(y), st, 1)); schoolbook(toDigits(x), toDigits(y), s2);
    const ok = p === (BigInt(x) * BigInt(y)).toString();
    const len = Math.max(BigInt(x).toString().length, BigInt(y).toString().length), B = 10n ** BigInt(len >> 1), [a, b, c, e] = [BigInt(x) / B, BigInt(x) % B, BigInt(y) / B, BigInt(y) % B], row = (what, how, v) => '<tr><td>' + what + '</td><td>' + how + '</td><td>' + v + '</td></tr>';
    document.getElementById('kaout').innerHTML = (len > 1 && len <= 12 ? '<table class="trace">' + row('front times front', a + ' · ' + c, a * c) + row('back times back', b + ' · ' + e, b * e) + row('sum times sum', (a + b) + ' · ' + (c + e), (a + b) * (c + e)) + row('the middle', (a + b) * (c + e) + ' − ' + a * c + ' − ' + b * e, a * e + b * c) + '</table>' : '') + '<p style="word-break: break-all;">The result is ' + escapeHtml(p) + '.' + (ok ? '' : ' <b>That is wrong!</b>') + '</p><p>Down to single digits it takes ' + st.mults.toLocaleString() + ' small multiplications. As at school it would be ' + s2.mults.toLocaleString() + '.</p>';
}
function kaRace() {
    const d = parseInt(document.getElementById('kad').value, 10) || 4000, num = () => { let s = '9'; for (let i = 1; i < d; i++) s += Math.floor(Math.random() * 10); return toDigits(s); };
    const a = num(), b = num();
    let t = performance.now(); const p1 = karatsuba(a, b); const tk = performance.now() - t;
    t = performance.now(); const p2 = schoolbook(a, b); const ts = performance.now() - t;
    document.getElementById('kaout').innerHTML = '<p>' + d.toLocaleString() + ' digits took ' + tk.toFixed(0) + ' ms with three and ' + ts.toFixed(0) + ' ms as at school. ' + (fromDigits(p1) === fromDigits(p2) ? 'Both give the same result.' : 'The results differ!') + '</p>';
}
'''
demo_html = r'''
<script src="../growth.js"></script>
<div id="demo">
  <label>first number <input type="text" id="kax" value="12" size="24" oninput="kaRun()" /></label>
  <label>second number <input type="text" id="kay" value="34" size="24" oninput="kaRun()" /></label><br/>
  <label>race with <select id="kad"><option>1000</option><option selected>4000</option><option>16000</option></select> digits</label>
  <button onClick="kaRace()">Race</button>
  <div id="kaout"></div>
  <p>Here both multiply two numbers with $n$ digits each.</p>
  <div id="kagrowth"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Karatsuba_algorithm">Karatsuba algorithm</a> - Wikipedia, with the history of Kolmogorov\'s seminar.</li>',
 '<li><a href="../dynamic-programming/index.html">Dynamic Programming, Pattern by Pattern</a> - another way to trade recomputation for reuse.</li>',
]
page('karatsuba/index.html', 'Karatsuba Multiplication', body, 'cores/karatsuba.js', demo_js, demo_html, 'kaRun(); kaGrowth();', further)
