import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Multiply two numbers with a million digits each. In the way you learned at school, that is a million times a million small steps, and a computer needs minutes for it. There is a way that needs less than a second, and it is one of the finest ideas in computing.</p>
<p>It is the <a href="../fft/index.html">fast Fourier transform</a>. But that works with waves and decimal places, and decimal places get rounded. If a single digit is wrong, the whole result is wrong.</p>
<p>So take a clock instead of waves. On a clock there are only whole numbers, and nothing is ever rounded.</p>
<p>Every web page that your browser opens today probably uses this. The new method for exchanging keys, which is meant to hold against quantum computers, multiplies on such a clock many times.</p>
<p>I like it because you leave out everything that you don't need, and it still works.</p>

<h3 id="twenty-one-times-thirteen">21 Times 13</h3>
<p>Write $21$ as $1 + 2x$ and $13$ as $3 + x$, where $x$ stands for ten. The last digit comes first. The product must look like $\square + \square x + \square x^2$. How do you find the three numbers without multiplying each digit by each?</p>
<p><b>Put in some values for $x$.</b> If you know a curve like this at three places or more, you know it everywhere. And at one place you only have to multiply two numbers.</p>
<p>Take a clock with $17$ hours, and the places $1$, $4$, $16$ and $13$. All sums and products go round the clock:</p>
<table class="steps">
<thead><tr><th>x</th><th>1 + 2x</th><th>3 + x</th><th>product</th></tr></thead>
<tbody>
<tr><td>1</td><td>3</td><td>4</td><td class="result">12</td></tr>
<tr><td>4</td><td>9</td><td>7</td><td class="result">63 = 12</td></tr>
<tr><td>16</td><td>33 = 16</td><td>19 = 2</td><td class="result">32 = 15</td></tr>
<tr><td>13</td><td>27 = 10</td><td>16</td><td class="result">160 = 7</td></tr>
</tbody>
</table>
<p>Now go back from the four products to the numbers in the squares. You get $3$, $7$ and $2$. So the product is $3 + 7x + 2x^2$, and with $x = 10$ that is $273$. Indeed $21 \cdot 13 = 273$.</p>
<p>For such small numbers this is a detour. For long ones it is a short cut, because going there and going back are both very fast.</p>

<h3 id="roots-of-unity-modulo-a-prime">Why These Four Places?</h3>
<p>$1, 4, 16, 13$ are no accident. Begin with $1$ and always multiply by $4$. You get $4$, then $16$, then $64 = 13$, and then $52 = 1$. <b>After four steps you are back at the beginning.</b></p>
<p>Now square all four. You get $1, 16, 1, 16$. There are only two different values left. So half of the work for four places is the same as for two places, and half of that is the same as for one. This is what makes it fast. For a million places there are $20$ such halvings.</p>
<p>The usual transform takes waves, because they come back to the beginning too. But nothing else about waves is needed. Here is the whole clock of $17$, if you always multiply by $3$:</p>
<img src="img/roots.svg" alt="sixteen numbers in a ring, the powers of 3 on a clock with 17 hours; every other one is blue, and every fourth one is red: 1, 13, 16 and 4"/>
<p>There is a ring of sixteen. Every other one makes a ring of eight, in blue and red. Every fourth one makes our ring of four, in red.</p>

<h3 id="the-usual-clock">A Larger Clock</h3>
<p>For real work the clock must have more hours. Everybody takes $998{,}244{,}353$. Why this one? It is a prime, and it is $119 \cdot 2^{23} + 1$. So there are rings of length $2, 4, 8$ and so on, up to about eight million. That is just what you need for halving.</p>
<p><b>The result must fit on the clock.</b> If a number in the product is larger than the clock, it goes round, and you see only what is left. Then multiply on three clocks of different size. The three remainders together tell you the true number. That is the <a href="../chinese-remainder/index.html">Chinese remainder theorem</a>.</p>
<p>With that, two lists of $131{,}072$ numbers are multiplied in half a second, and every digit is right.</p>

<h3 id="newton-for-power-series">Dividing, Too</h3>
<p>If you can multiply fast, you can also divide fast. The trick comes from <a href="../newtons-method/index.html">Newton</a>. Guess the answer, and improve the guess with two multiplications. Each time twice as many digits are right.</p>
<p>So you begin with one digit. Then you have two, four, eight, and after $20$ rounds a million. All rounds together cost only a few times as much as the last one.</p>
<p>On top of that there are fast roots and logarithms, and ways to count things that nobody could count by hand.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>Do you need every digit?</p>
<ul>
<li><b>Sound, pictures, measurements.</b> Take the usual transform with waves. It is faster, and a tiny error doesn't matter.</li>
<li><b>Every digit counts</b>, as with long numbers, counting problems or secret codes. Take this one.</li>
<li><b>Fewer than about $50$ numbers.</b> Multiply as at school. It is faster, because it needs no preparation.</li>
</ul>
<p><b>Leave enough room.</b> A product has more digits than each factor. If you take too few places, the end runs over into the beginning. So take the next power of two that is large enough for the result.</p>
<p><b>Take care with large products.</b> Two numbers below $10^9$ make a product up to $10^{18}$. In a language where numbers have only $53$ exact bits, as in JavaScript, you have to split them first.</p>
<p>In books the ring is made of roots of unity, a number whose ring reaches every hour is a primitive root, and the whole is called the NTT.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># all on a clock with p hours
multiply(f, g) {
  n <- a power of 2, large enough for the result
  fill f and g with zeros up to n
  F <- values(f)
  G <- values(g)
  for each place: H <- F * G
  return values(H), read backwards after the
         first, and divided by n
}

values(a) {              # at the n places of the ring
  n <- length of a
  if n = 1: return a
  even <- values(a[0], a[2], a[4], ...)
  odd  <- values(a[1], a[3], a[5], ...)
  w <- a number whose ring has length n
  x <- 1
  for i in 0..n/2-1 {
    v[i]       <- even[i] + x * odd[i]
    v[i + n/2] <- even[i] - x * odd[i]
    x <- x * w
  }
  return v
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Write two lists of numbers, the one without $x$ first. $21$ is 1 2, and $13$ is 3 1. The page multiplies them on three clocks and puts the results together. Then try the long random ones.</p>
'''
demo_js = ESC + r'''

function ntRun() {
    const read = id => document.getElementById(id).value.trim().split(/[\s,]+/).filter(Boolean).map(Number), f = read('ntf'), g = read('ntg'), out = document.getElementById('ntout');
    if (!f.length || !g.length || f.length > 5000 || g.length > 5000 || [...f, ...g].some(x => !Number.isInteger(x) || Math.abs(x) > 1e9)) { out.textContent = 'Write up to 5,000 whole numbers in each list, between -10^9 and 10^9.'; return; }
    const t0 = performance.now(), h = polyMulExact(f, g), ms = performance.now() - t0, show = (a, k = 14) => a.slice(0, k).join(', ') + (a.length > k ? ', …' : '');
    let inv = 'the inverse needs a nonzero constant term.';
    if (((f[0] % NTT_P) + NTT_P) % NTT_P !== 0) {
        const n = 10, ginv = polyInverse(f.map(x => ((x % NTT_P) + NTT_P) % NTT_P), n), back = polyMul(f, ginv).slice(0, n);
        inv = '1 / f mod x^' + n + ' = ' + show(ginv, n) + ' (mod 998244353); f times it starts ' + show(back, n) + '.';
    }
    out.innerHTML = escapeHtml('f g = ' + show(h.map(String)) + ' (' + h.length + ' coefficients, ' + ms.toFixed(0) + ' ms).') + '<br/>' + escapeHtml(inv);
}
function ntRandom() { document.getElementById('ntf').value = Array.from({ length: 2000 }, () => Math.floor(Math.random() * 2e9) - 1e9).join(' '); document.getElementById('ntg').value = Array.from({ length: 2000 }, () => Math.floor(Math.random() * 2e9) - 1e9).join(' '); ntRun(); }
'''
demo_html = r'''
<div id="demo">
  first <input id="ntf" value="1 2" size="30"/> second <input id="ntg" value="3 1" size="30"/> <button onClick="ntRun()">Multiply</button>
  <button onClick="ntRandom()">Random, 2,000 numbers each</button>
  <p id="ntout" style="overflow-wrap: anywhere;"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/BF02242355">Schnelle Multiplikation großer Zahlen</a> - Schönhage and Strassen (1971), Computing: multiplication by transforms modulo Fermat numbers.</li>',
 '<li><a rel="external" href="https://doi.org/10.1017/CBO9781139856065">Modern Computer Algebra</a> - von zur Gathen and Gerhard (third edition, 2013), chapters 8 and 9 on fast multiplication and Newton iteration.</li>',
 '<li><a rel="external" href="https://cp-algorithms.com/algebra/fft.html">Fast Fourier Transform</a> and <a rel="external" href="https://cp-algorithms.com/algebra/polynomial.html">Operations on Polynomials and Series</a> - cp-algorithms (e-maxx).</li>',
]
page('number-theoretic-transform/index.html', 'Number-Theoretic Transform', body, 'cores/number-theoretic-transform.js', demo_js, demo_html, 'ntRun();', further)
