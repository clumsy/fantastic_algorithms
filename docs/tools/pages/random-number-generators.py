import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A computer can't throw dice. It does what it is told, and always the same. So where do the random numbers in a game come from, and how random are they?</p>
<p>They come from a small calculation that makes a mess on purpose. For a game that is good enough. For a password it isn't. And some of these calculations are so bad that people had to throw away years of results.</p>
<p>I like it because every bad one gives itself away in a single picture or in four numbers, once you know where to look.</p>

<h3 id="linear-congruential">Times Five Plus Three</h3>
<p>Start with $0$. Multiply by $5$, add $3$, and keep what is left over when you divide by $16$. Do it again with the result, and again:</p>
<table class="steps">
<tbody>
<tr><td>0</td><td>3</td><td>2</td><td>13</td><td>4</td><td>7</td><td>6</td><td>1</td></tr>
<tr><td>8</td><td>11</td><td>10</td><td>5</td><td>12</td><td>15</td><td>14</td><td>9</td></tr>
</tbody>
</table>
<p>It looks random. Every number below $16$ comes once, and then everything starts again.</p>
<p><b>Now look at which ones are odd.</b> Even, odd, even, odd, all the way. If you use this for heads and tails, nobody will be fooled.</p>
<p><b>It is the same with large numbers.</b> For decades the random numbers of many programs were made like this, only with $2^{32}$ and not with $16$. Then it takes four billion steps until it starts again. But the last digit in binary still goes $0, 1, 0, 1$. The one before repeats
after four steps, and the next after eight. So never write <code>rand() % 2</code> with such a generator. Take the digits at the front, which are much better.</p>

<h3 id="planes">Fifteen Sheets</h3>
<p>In the 1960s everybody used a generator by IBM called RANDU. It multiplies by $65{,}539$ and does nothing else. Take three numbers in a row as a point in space, and look from the right side:</p>
<img src="img/planes.svg" alt="left, 4000 triples of RANDU outputs viewed edge-on to the planes 9x - 6y + z = constant, forming 15 horizontal lines; middle, the same view of xoshiro128** triples, an even cloud; right, a 16 by 16 grid of pairs of low 4-bit LCG outputs with only 16 cells filled, in a lattice" style="display: block; width: 95%; margin: 2em auto;"/>
<p>All the points lie on $15$ thin sheets, and between them is nothing. A simulation of gas in a box never saw most of the box. In the middle is a modern generator, and there is nothing to be seen. On the right are the last four digits of a simple generator. Of $256$ pairs only
$16$ ever come up.</p>

<h3 id="xorshift-and-xoshiro">Better Ones</h3>
<p>All generators work in the same way. They have a <b>state</b>, a few numbers in memory. With each step they stir the state, and then they make an output from it. The good ones do two things differently.</p>
<p><b>They have a larger state.</b> xoshiro128** has $128$ bits. If you took a billion numbers each second, it would start again after a time that is far longer than the age of the universe.</p>
<p><b>They don't show the state.</b> They stir it once more before you see anything. xoshiro shifts the bits of its state around, which is very fast, and then multiplies the output. PCG does it the other way round. It has the old "times and plus" inside, with $64$ bits, and gives you only the front
part, turned round by a random amount.</p>
<p>In most languages you get one of these today. If yours still has <code>rand()</code>, look for something better.</p>

<h3 id="from-bits-to-numbers">A Fair Die</h3>
<p>You have a random number from $0$ to $7$ and want one from $0$ to $2$. The obvious way is to divide by $3$ and take what is left. But look what happens:</p>
<table class="steps">
<tbody>
<tr><td>number</td><td>0</td><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td><td>6</td><td>7</td></tr>
<tr><td>left over</td><td>0</td><td>1</td><td>2</td><td>0</td><td>1</td><td>2</td><td>0</td><td>1</td></tr>
</tbody>
</table>
<p>$0$ and $1$ come three times, and $2$ only twice. It isn't fair.</p>
<p><b>Throw away what is too much.</b> If you get a $6$ or a $7$, take a new number. Then all three are equally likely.</p>
<p><b>Does that matter with large numbers?</b> For a die hardly at all. But if you want a number below three billion out of $32$ bits, the small ones come twice as often as the others. Good libraries take care of that. Use theirs, and don't take the remainder yourself.</p>
<p><b>For a number between $0$ and $1$</b> take $53$ random bits and divide by $2^{53}$. That is as fine as a computer can write it. The $1$ itself never comes.</p>

<h3 id="testing">How Do You Test One?</h3>
<p>You can't prove that a generator is good. You can only look for patterns. Take pairs of numbers, sort them into $256$ boxes, and count. If all boxes are about equally full, it has passed this test. The picture above shows one that hasn't.</p>
<p>There are collections with more than a hundred such tests. The last digits of the simple generator fail after a few thousand numbers. xoshiro and PCG pass them all.</p>

<h3 id="not-for-secrets">Never for Secrets</h3>
<p>Passing all tests only means that it looks random. It doesn't mean that nobody can work out the next number.</p>
<p><b>The simple generator shows everything.</b> Its output is its state. If you know one number, you know all the following ones.</p>
<p><b>xoshiro takes four numbers.</b> From four outputs in a row the demo computes the whole state, and then it tells you the next ones. Somebody who plays poker on a web site with such a generator knows the cards.</p>
<p>So for passwords, keys and games for money take the generator of the operating system. It collects real chance from the machine, and it uses a cipher such as <a href="../chacha20/index.html">ChaCha20</a>. Nobody knows how to look into that.</p>

<h3 id="seeds">Seeds</h3>
<p>The number that you start with is called the seed. The same seed gives the same numbers.</p>
<p><b>That is a good thing.</b> Write down the seed, and you can repeat a simulation or a bug exactly. Two players with the same seed see the same world.</p>
<p><b>For several workers</b> don't take the seeds $1, 2, 3$ and hope for the best. Let the generator jump. "Times $5$ plus $3$" done twice is "times $25$ plus $18$", which is again of the same kind. So with <a href="../binary-exponentiation/index.html">Binary Exponentiation</a> you can jump a
billion steps at once, and give each worker a stretch of its own.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># the simple one: its output is its state
simple() {
  x <- (a * x + c) mod 2^32
  return x
}

# xoshiro128**: four words, not all zero
better() {
  result <- rotate(s1 * 5, 7) * 9
  t <- s1 &lt;&lt; 9
  s2 ^= s0; s3 ^= s1; s1 ^= s2; s0 ^= s3
  s2 ^= t
  s3 <- rotate(s3, 11)
  return result
}

# a fair number below n
fair(n) {
  repeat {
    x <- next()                  # 32 bits
    if x &lt; 2^32 - (2^32 mod n): return x mod n
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Choose a generator and look for a pattern. The number behind each test says how far it is from a good one, and more than $5$ is bad. Then let the program
see four numbers of xoshiro128** and guess the next.</p>
'''
demo_js = ESC + r'''

const RG_GENS = { randu: ['RANDU', s => randu(s)], lcg: ['LCG mod 2^32', s => lcg32(s)], xorshift: ['xorshift32', s => xorshift32(s)], xoshiro: ['xoshiro128**', s => xoshiro128ss(s)], pcg: ['PCG32', s => pcg32(s)] };
function rgSeed() { const v = Math.floor(Number(document.getElementById('rgseed').value)); return isFinite(v) ? v >>> 0 : 1; }
function rgRun() {
    const key = document.getElementById('rggen').value, view = document.getElementById('rgview').value, [name, mk] = RG_GENS[key], seed = rgSeed();
    const cv = document.getElementById('rgcv'), g = cv.getContext('2d'), W = cv.width, H = cv.height, gen = mk(seed);
    g.fillStyle = getComputedStyle(document.body).backgroundColor || 'white'; g.fillRect(0, 0, W, H);
    g.fillStyle = key === 'randu' || key === 'lcg' ? '#d63031' : '#2962ff';
    if (view === 'planes') {                 // triples viewed along the RANDU plane normal (9, -6, 1)
        const n = [9, -6, 1], nn = Math.hypot(...n), u1 = n.map(c => c / nn), v = [2, 3, 0], u2r = [n[1] * v[2] - n[2] * v[1], n[2] * v[0] - n[0] * v[2], n[0] * v[1] - n[1] * v[0]], l2 = Math.hypot(...u2r), u2 = u2r.map(c => c / l2);
        const pts = []; for (let i = 0; i < 6000; i++) { const p = [gen() / 4294967296, gen() / 4294967296, gen() / 4294967296]; pts.push([p[0] * u2[0] + p[1] * u2[1] + p[2] * u2[2], p[0] * u1[0] + p[1] * u1[1] + p[2] * u1[2]]); }
        const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]), x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys);
        pts.forEach(([a, b]) => g.fillRect(5 + (a - x0) / (x1 - x0) * (W - 10), H - 5 - (b - y0) / (y1 - y0) * (H - 10), 1.5, 1.5));
    } else if (view === 'low') {             // pairs of the low 4 bits
        const seen = new Set(); let prev = gen() & 15; for (let i = 0; i < 20000; i++) { const x = gen() & 15; seen.add(prev * 16 + x); prev = x; }
        const c = W / 16; seen.forEach(k => g.fillRect((k >> 4) * c + 1, H - ((k & 15) + 1) * c + 1, c - 2, c - 2));
    } else {                                 // pairs of whole outputs
        for (let i = 0; i < 8000; i++) { const a = gen() / 4294967296, b = gen() / 4294967296; g.fillRect(a * W, H - b * H, 1.5, 1.5); }
    }
    const z = [serialChiSquare(mk(seed), 300000, 3, 4, 28).z, serialChiSquare(mk(seed), 150000, 2, 4, 0).z, serialChiSquare(mk(seed), 150000, 1, 8, 0).z];
    const L = linearComplexity(bitStream(mk(seed), 0, 400)), verdict = z.every(v => Math.abs(v) < 5) ? 'passes' : 'fails';
    document.getElementById('rgout').innerHTML = '<p>' + name + ', seed ' + seed + '. First digits, three in a row: ' + z[0].toFixed(1) + '. Last digits, in pairs: ' + z[1].toFixed(1) + '. Last eight digits: ' + z[2].toFixed(1) + '. So it is ' + verdict + '.</p>';
}
function rgPredict() {
    const seed = rgSeed(), g = xoshiro128ss(seed), seen = Array.from({ length: 4 }, () => g()), st = xoshiroRecover(seen), out = document.getElementById('rgpred');
    if (!st) { out.textContent = 'That was not enough. Try another seed.'; return; }
    const h = xoshiroFromState(st); for (let i = 0; i < 4; i++) h();
    const next = Array.from({ length: 6 }, () => g()), pred = Array.from({ length: 6 }, () => h());
    out.innerHTML = '<p>It saw ' + seen.join(', ') + ' and found the state ' + [...st].map(w => '0x' + w.toString(16).padStart(8, '0')).join(' ') + '.</p><p>Its guess: ' + pred.join(', ') + '<br/>The truth: ' + next.join(', ') + (pred.join() === next.join() ? ' (all right)' : '') + '</p>';
}
'''
demo_html = r'''
<div id="demo">
  <select id="rggen" onchange="rgRun()">
    <option value="randu">RANDU</option>
    <option value="lcg">times and plus</option>
    <option value="xorshift">xorshift32</option>
    <option value="xoshiro">xoshiro128**</option>
    <option value="pcg">PCG32</option>
  </select>
  <select id="rgview" onchange="rgRun()">
    <option value="planes">three in a row, as a point</option>
    <option value="low">pairs of the last four digits</option>
    <option value="pairs">pairs</option>
  </select>
  seed <input id="rgseed" value="1" size="10"/>
  <button onClick="rgRun()">Look</button>
  <div><canvas id="rgcv" width="320" height="320" style="width: 320px; max-width: 100%; border: 1px solid gray;"></canvas></div>
  <div id="rgout"></div>
  <button onClick="rgPredict()">Guess the next ones</button>
  <div id="rgpred"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1073/pnas.61.1.25">Random Numbers Fall Mainly in the Planes</a> - Marsaglia (1968), PNAS.</li>',
 '<li><a rel="external" href="https://doi.org/10.1137/1004061">Random Number Generators</a> - Hull and Dobell (1962), SIAM Review, the full-period conditions.</li>',
 '<li><a rel="external" href="https://doi.org/10.18637/jss.v008.i14">Xorshift RNGs</a> - Marsaglia (2003), Journal of Statistical Software.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/3460772">Scrambled Linear Pseudorandom Number Generators</a> - Blackman and Vigna (2021), the xoshiro family.</li>',
 '<li><a rel="external" href="https://www.pcg-random.org/paper.html">PCG: A Family of Simple Fast Space-Efficient Statistically Good Algorithms for Random Number Generation</a> - O\'Neill (2014).</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/3230636">Fast Random Integer Generation in an Interval</a> - Lemire (2019).</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/1268776.1268777">TestU01: A C Library for Empirical Testing of Random Number Generators</a> - L\'Ecuyer and Simard (2007).</li>',
]
page('random-number-generators/index.html', 'Pseudorandom Number Generators', body, 'cores/random-number-generators.js', demo_js, demo_html, 'rgRun();', further)
