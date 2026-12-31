import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Which two numbers have been multiplied to give 437? You can try them one by one, 2, 3, 5, 7 and so on. With 19 it works, and $437 = 19 \cdot 23$.</p>
<p>But for a number with twenty digits you may have to try thousands of millions of them. And for a hundred digits nobody could ever do it that way. On this the secret keys on the internet are built.</p>
<p>There is a much quicker way for numbers of middle length. You hop around at random and wait until you come to the same place twice. That sounds as if it could take for ever. But it happens surprisingly soon.</p>
<p>You know that from birthdays. In a room with only 23 people it is quite likely that two have the same birthday, although a year has 365 days.</p>
<p>I like it because you come to the same place without knowing it, and all the same you find out.</p>

<h3 id="a-walk-modulo-a-hidden-factor">A Clock You Can't See</h3>
<p>Begin with 2. Multiply the number by itself, add 1, and if the result is larger than 437, take away 437 until it fits. Then do the same with the result, and so on:</p>
<table class="steps">
<tbody>
<tr><td>the hops</td><td>2</td><td>5</td><td>26</td><td>240</td><td>354</td></tr>
<tr><td>on a clock with 19 hours</td><td>2</td><td>5</td><td>7</td><td class="result">12</td><td class="result">12</td></tr>
</tbody>
</table>
<p>In the second row you see the same hops on a clock with 19 hours. 26 is 7 there, and 240 is 12. After four hops the hand is at 12, and after five it is at 12 again. The two numbers are different, 240 and 354. But <b>on the clock with 19 hours they are the same</b>.</p>
<p>Of course you don't know that there is a clock with 19 hours. That is just what you are looking for. But the two numbers give it away. Their difference is $354 - 240 = 114$, and this must be a whole number of rounds on the clock. So 19 divides 114, and it also divides 437. The greatest number that divides both is quickly found, with <a href="../extended-euclid/index.html">Euclid's method</a>. It is 19.</p>

<h3 id="seeing-the-collision">A Tortoise and a Hare</h3>
<p>Which two numbers do you have to compare? You don't know when the hand comes to the same place. Comparing all with all would take too long.</p>
<p>So let two run. The tortoise makes one hop each time, and the hare two. After each step look at the difference between them:</p>
<table class="steps">
<thead><tr><th>step</th><th>tortoise</th><th>hare</th><th>difference</th><th>divides it and 437</th></tr></thead>
<tbody>
<tr><td>1</td><td>5</td><td>26</td><td>21</td><td>1</td></tr>
<tr><td>2</td><td>26</td><td>354</td><td>328</td><td>1</td></tr>
<tr><td>3</td><td>240</td><td>354</td><td>114</td><td class="result">19</td></tr>
</tbody>
</table>
<p>Three steps, and 437 is taken apart. On a clock you must sooner or later go round in circles, and then the hare catches up with the tortoise from behind. You need to remember only two numbers for that.</p>
<p>If you draw the way on the clock, it looks like the Greek letter ρ, first a tail and then a ring. That is where the name comes from. This is the way for 8383, on a clock with 83 hours:</p>
<img src="img/rho.svg" alt="nine places on a clock with 83 hours; a tail of four places leads into a ring of five, and from the last one an orange arrow goes back to the first of the ring"/>

<h3 id="how-long-does-it-take">How Long Does It Take?</h3>
<p>On a clock with $p$ hours it takes about $\sqrt p$ hops until a place comes up twice. For 365 days that is about 20 people. If the smaller of the two numbers has ten digits, trying takes thousands of millions of steps, and hopping some ten thousand. In the demo a number with nineteen digits is done in a few thousandths of a second.</p>
<p>And how do you know when you are finished? The two parts may be made up of others again. So before each try you ask whether the number is prime. For that there is a <a href="../miller-rabin/index.html">quick test</a>, which doesn't look for divisors at all.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on how long the number is:</p>
<ul>
<li><b>Up to about ten digits.</b> Try 2, 3, 5, 7 and so on up to the root. That is simple and quick enough.</li>
<li><b>Ten to about thirty digits.</b> Take this.</li>
<li><b>Many numbers up to some millions.</b> Then prepare a <a href="../linear-sieve/index.html">list of smallest divisors</a>.</li>
<li><b>Fifty digits and more.</b> For that there are far more complicated ways. With 300 digits nobody can do it today.</li>
<li><b>You only want to know whether it is prime.</b> Then don't look for divisors, take the quick test.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Is the number itself prime?</b> Then you hop for ever. So test that first.</p>
<p><b>Sometimes 437 itself comes out.</b> Then both clocks came to the same place at once. Begin again and add 2 or 3 instead of 1.</p>
<p><b>The numbers get large in between.</b> If you multiply a number with nineteen digits by itself, it has thirty-eight. Your programming language must be able to do that.</p>
<p><b>Take out small divisors first.</b> With 4 or 9 the hopping often finds nothing.</p>
<p>John Pollard found this in 1975. With it a number with 78 digits was taken apart for the first time a few years later. One of its two parts had only sixteen.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>take_apart(n) {            # n isn't prime
  for c = 1, 2, 3, ... {
    tortoise <- 2
    hare <- 2
    repeat {
      tortoise <- hop(tortoise)
      hare <- hop(hop(hare))
      d <- greatest number that divides both
           the difference of the two and n
      if d = n: go on with the next c
      if d > 1: return d
    }
  }
}

hop(x) = x * x + c, minus n until it fits
</code></pre>

<h3 id="demo">Demo</h3>
<p>Take 437 apart, and then the long numbers behind the buttons. How many hops does it take? Compare that with the smallest divisor. Can you find a number with twenty digits for which it takes longer than a second?</p>
'''
demo_js = ESC + r'''

function prRun() {
    const raw = document.getElementById('prn').value.replace(/[\s,_]/g, ''), out = document.getElementById('prout');
    if (!/^\d+$/.test(raw) || raw.length > 40) { out.innerHTML = '<p>Type in a whole number with at most 40 digits.</p>'; return; }
    const n = BigInt(raw);
    if (n < 2n) { out.innerHTML = '<p>' + raw + ' can’t be taken apart.</p>'; return; }
    const st = { steps: 0 }, t = performance.now(), f = factor(n, st), ms = performance.now() - t;
    const grouped = []; f.forEach(p => { const g = grouped[grouped.length - 1]; if (g && g[0] === p) g[1]++; else grouped.push([p, 1]); });
    const small = f[0];
    out.innerHTML = '<p>' + escapeHtml(raw) + ' = <b>' + grouped.map(([p, e]) => p + (e > 1 ? '<sup>' + e + '</sup>' : '')).join(' × ') + '</b></p><p>' +
        (f.length === 1 ? 'It is prime, so there is nothing to do. ' : st.steps === 0 ? 'All its parts are smaller than 10. They were found by trying. ' : 'It took ' + st.steps.toLocaleString() + (st.steps === 1 ? ' step' : ' steps') + '. The root of the smallest part is ' + Math.round(Math.sqrt(Number(small))).toLocaleString() + '. ') +
        'All of it was done in ' + ms.toFixed(1) + ' ms.</p>';
}
function prExample(s) { document.getElementById('prn').value = s; prRun(); }
'''
demo_html = r'''
<div id="demo">
  <label>number <input type="text" id="prn" value="437" size="30" /></label>
  <button onClick="prRun()">Take it apart</button><br/>
  <button onClick="prExample('4611685975477714963')">two with ten digits</button>
  <button onClick="prExample('998244359987710471')">998,244,353 × 1,000,000,007</button>
  <button onClick="prExample('18446744073709551617')">2<sup>64</sup> + 1</button>
  <button onClick="prExample('1000000000000000000000000')">10<sup>24</sup></button>
  <div id="prout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/BF01933667">A Monte Carlo Method for Factorization</a> - Pollard (1975), the original paper.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/BF01933190">An Improved Monte Carlo Factorization Algorithm</a> - Brent (1980), with batched gcds and his cycle-finding method.</li>',
 '<li><a rel="external" href="https://cp-algorithms.com/algebra/factorization.html">Integer factorization</a> - cp-algorithms, comparing trial division, Pollard\'s p − 1 and rho.</li>',
]
page('pollard-rho/index.html', "Pollard's Rho", body, 'cores/pollard-rho.js', demo_js, demo_html, 'prRun();', further)
