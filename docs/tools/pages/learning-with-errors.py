import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Three apples and two pears cost $12$. One apple and four pears cost $14$. What does an apple cost? It is $2$, and a pear is $3$. You learned at school how to find that.</p>
<p>Now suppose that every total is wrong by a little, and nobody says by how much. With two unknown prices you can still guess. With $256$ of them nobody on Earth can, and no computer either. That makes a good lock.</p>
<p>Your browser uses a lock like this when it opens a secure page. It is built to hold even against quantum computers, which would break <a href="../rsa/index.html">RSA</a> and <a href="../diffie-hellman/index.html">Diffie-Hellman</a>. It can also do something odd. You can add two locked numbers without opening them.</p>
<p>Oded Regev found it in 2005. The version in browsers is called ML-KEM and became a standard in 2024.</p>
<p>I like it because what protects your data is a small mistake, made on purpose.</p>

<h3 id="noisy-linear-equations">Prices That Are a Little Wrong</h3>
<p>Take two secret prices, $3$ and $5$. All sums go round like a clock, here with $97$ instead of $12$. So after $96$ comes $0$ again. Now write down three bills. The first one has $12$ of one thing and $40$ of the other. That makes $12 \cdot 3 + 40 \cdot 5 = 236$, which is $42$ on the clock. Then change each total by a little:</p>
<table class="steps">
<thead><tr><th>bill</th><th>amounts</th><th>true total</th><th>mistake</th><th>published</th></tr></thead>
<tbody>
<tr><td>1</td><td>12, 40</td><td>42</td><td>+1</td><td class="result">43</td></tr>
<tr><td>2</td><td>7, 61</td><td>35</td><td>&minus;2</td><td class="result">33</td></tr>
<tr><td>3</td><td>55, 9</td><td>16</td><td>+1</td><td class="result">17</td></tr>
</tbody>
</table>
<p>The amounts and the published totals are for everyone. The prices and the mistakes are secret.</p>
<p><b>With the true totals</b> two bills are enough. The method from school gives $3$ and $5$.</p>
<p><b>With the published totals</b> the same method gives $34$ and $3$. The mistakes were only $1$ and $2$, but the answer is far off. The method multiplies the bills and subtracts them, and it does the same to the mistakes. On a clock a small mistake can end up anywhere.</p>
<p>And you can't see that anything went wrong. $34$ looks as good as $3$.</p>

<h3 id="hiding-a-message-in-the-high-bits">Locking a Number</h3>
<p>Someone wants to send you a $3$. She has only the three published bills. The clock is cut into four parts, one for each of $0$, $1$, $2$ and $3$. Each part is $24$ wide, so the $3$ becomes $3 \cdot 24 = 72$.</p>
<p>She picks a few bills at random, say the first and the third, and adds them. Then she adds the $72$ to the total:</p>
<table class="steps">
<thead><tr><th></th><th>amounts</th><th>total</th></tr></thead>
<tbody>
<tr><td>bill 1</td><td>12, 40</td><td>43</td></tr>
<tr><td>bill 3</td><td>55, 9</td><td>17</td></tr>
<tr><td>the message</td><td></td><td>72</td></tr>
<tr><td>she sends</td><td class="result">67, 49</td><td class="result">132 = 35</td></tr>
</tbody>
</table>
<p><b>You know the prices.</b> So you work out what $67$ and $49$ should cost. It is $67 \cdot 3 + 49 \cdot 5 = 446$, or $58$ on the clock. You take that away from $35$ and get $-23$, which is $74$. And $74 / 24 = 3.08$. Round it, and there is the $3$.</p>
<p><b>The mistakes are still in there.</b> They make up the $2$ between $72$ and $74$. Rounding throws them away.</p>
<p><b>Anyone else</b> sees one more bill with a strange total. Without the prices it looks like all the others.</p>

<h3 id="how-wide-is-a-part">How Much Can Go Wrong</h3>
<p>Rounding works as long as the mistake is less than half a part. Here that is $12$. With a mistake of $13$ you would have $85 / 24 = 3.54$, and you would read $4$ instead of $3$.</p>
<img src="img/phase.svg" alt="the clock cut into eight parts, one per message; a freshly locked 3 lies in a narrow bell in the middle of its part, a sum of many is a wider bell, and too much noise spreads over the borders so that rounding gives the wrong message"/>
<p>In practice there is far more room. The demo uses $256$ secret prices and a clock with $2^{26}$ numbers, about $67$ million. A part is $262{,}144$ wide, and the mistake in a locked number is about $60$.</p>

<h3 id="adding-and-the-noise-budget">Adding Without Opening</h3>
<p>Lock a $1$ with the first bill, and you send $(12, 40)$ and $43 + 24 = 67$. Lock a $2$ with the third bill, and you send $(55, 9)$ and $17 + 48 = 65$. Now add the two, place by place. You get $(67, 49)$ and $132$, which is $35$ on the clock. That is exactly the locked $3$ from above.</p>
<p><b>So a stranger can add for you.</b> A server can count votes or add up salaries, and it never sees a single one. Only you can open the sum. <a href="../paillier/index.html">Paillier</a> can do that too, but a quantum computer would break it.</p>
<p><b>The mistakes add up as well.</b> But some are positive and some negative, so they partly cancel. The demo's code measured how large they get:</p>
<table class="steps">
<thead><tr><th>locked numbers added</th><th>usual mistake</th></tr></thead>
<tbody>
<tr><td>1</td><td>62</td></tr>
<tr><td>16</td><td>262</td></tr>
<tr><td>256</td><td>914</td></tr>
<tr><td>the limit</td><td class="result">131,072</td></tr>
</tbody>
</table>
<p>Sixteen times as many numbers make it only four times as large. So there is room for about $300{,}000$ of them.</p>
<p><b>Multiplying is worse.</b> If you multiply a locked number by $1{,}001$, the mistake becomes $1{,}001$ times as large. In the test, $2\%$ came out wrong. With $5{,}001$ it was $67\%$.</p>

<h3 id="computing-anything">Computing Anything</h3>
<p>If you can add and multiply locked numbers, you can compute anything with them. You can also multiply two locked numbers with each other, but then the mistakes grow so fast that you have to stop after a few steps.</p>
<p>In 2009 Craig Gentry found a way out. You lock the key itself and give that to the server. The server then runs the whole unlocking on locked data. Out comes the same number, still locked, but with a small mistake again. This is called bootstrapping. With it you can go on for ever.</p>
<p>It is slow, so people do it as rarely as they can. The best-known systems are called BFV, BGV and CKKS.</p>

<h3 id="in-general">In General</h3>
<p>The secret is a list $s$ of $n$ small numbers. A bill is a random list $a$ with the total $b = \langle a, s \rangle + e \bmod q$. Here $\langle a, s \rangle$ is the sum of amount times price, and $e$ is the small mistake. To find $s$ from many such bills is the problem that is called learning with errors. A message $m$ is added as $m \Delta$, where $\Delta$ is the width of a part.</p>
<p><b>How sure are we that it is hard?</b> All known ways take time that doubles with every few extra prices, on quantum computers too. And Regev proved something stronger. If you could do it for random bills, you could also solve the hardest cases of some old problems about grids of points, which people have tried for a long time.</p>
<p><b>It has a price in size.</b> One byte becomes a list of $257$ numbers, about $835$ bytes. ML-KEM is cleverer and locks a $32$-byte key in about $1{,}100$ bytes. That is still many times more than Diffie-Hellman needs.</p>
<p><b>Don't write your own for real use.</b> The demo is for learning. Real code must also take the same time for every key, or someone can read the key from the clock on the wall.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>make_key() {
  s <- n random numbers from -1, 0, 1       # secret
  for j in 1..m {
    A[j] <- n random numbers from 0 to q - 1
    b[j] <- sum of A[j] * s, plus a small mistake
  }
  publish A and b
}

lock(message) {
  for each j: x[j] <- random from -1, 0, 1
  a <- sum of x[j] * A[j]
  t <- sum of x[j] * b[j]
  return a, t + message * width
}

unlock(a, t) {
  return round((t - sum of a * s) / width)
}

add((a1, t1), (a2, t2)) {
  return a1 + a2, t1 + t2
}
# all of it on a clock with q numbers
</code></pre>

<h3 id="demo">Demo</h3>
<p>Each button locks numbers from $0$ to $255$, adds them while they are locked, and opens the sum. The bar shows how much of the room is used up. If you multiply by a large number, the bar gets full and the answers go wrong.</p>
'''
demo_js = ESC + r'''

let lwP = null, lwK = null, lwR = null;
function lwInit() { lwP = lweParams(); lwR = seeded(Math.floor(Math.random() * 4294967296)); lwK = lweKeygen(lwP, lwR); }
function lwShow(label, c, want) {
    const e = Math.abs(lweNoise(lwP, lwK.s, c, want)), frac = e / (lwP.delta / 2), got = lweDecrypt(lwP, lwK.s, c);
    const W = 400, bar = Math.min(1, frac) * W;
    document.getElementById('lwout').innerHTML = '<svg viewBox="0 0 ' + (W + 2) + ' 24" width="' + (W + 2) + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg"><rect x="1" y="4" width="' + W + '" height="16" fill="none" stroke="gray"/><rect x="1" y="4" width="' + Math.max(1, bar).toFixed(1) + '" height="16" fill="' + (frac < 0.5 ? '#2962ff' : frac < 1 ? '#e67e22' : '#d63031') + '"/></svg><p>' +
        escapeHtml(label + ' Decrypts to ' + got + (got === want ? ', correct.' : ', but the true answer is ' + want + ': the error passed half a slot.') + ' Error ' + e.toLocaleString('en-US') + ', ' + (100 * frac).toFixed(frac < 0.01 ? 3 : 1) + '% of the budget of ' + (lwP.delta / 2).toLocaleString('en-US') + '.') + '</p>';
}
function lwSum(k) {
    if (!lwK) lwInit();
    const t0 = performance.now(); let c = lweEncrypt(lwP, lwK.pub, 0, lwR), total = 0;
    const ms = [];
    for (let i = 0; i < k; i++) { const m = Math.floor(lwR() * lwP.t); ms.push(m); total = (total + m) % lwP.t; c = lweAdd(lwP, c, lweEncrypt(lwP, lwK.pub, m, lwR)); }
    lwShow('Encrypted ' + k + ' numbers (' + ms.slice(0, 5).join(', ') + (k > 5 ? ', …' : '') + ') and added the ciphertexts in ' + (performance.now() - t0).toFixed(0) + ' ms; their sum modulo 256 is ' + total + '.', c, total);
}
function lwScale(f) {
    if (!lwK) lwInit();
    const m = 1 + Math.floor(lwR() * 9), c = lweScale(lwP, lweEncrypt(lwP, lwK.pub, m, lwR), f), want = (m * f) % lwP.t;
    let good = 0;
    for (let i = 0; i < 100; i++) { const x = 1 + Math.floor(lwR() * 9); if (lweDecrypt(lwP, lwK.s, lweScale(lwP, lweEncrypt(lwP, lwK.pub, x, lwR), f)) === (x * f) % lwP.t) good++; }
    lwShow('Encrypted ' + m + ' and multiplied the ciphertext by ' + f.toLocaleString('en-US') + '; the product modulo 256 is ' + want + '. Of 100 more ciphertexts scaled the same way, ' + good + ' decrypted correctly.', c, want);
}
'''
demo_html = r'''
<div id="demo">
  Add <button onClick="lwSum(2)">2</button> <button onClick="lwSum(100)">100</button> <button onClick="lwSum(1000)">1,000</button> locked numbers;
  multiply one by <button onClick="lwScale(3)">3</button> <button onClick="lwScale(1001)">1,001</button> <button onClick="lwScale(5001)">5,001</button> <button onClick="lwScale(20001)">20,001</button>
  <button onClick="lwInit(); lwSum(100)">New key</button>
  <div id="lwout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/1568318.1568324">On Lattices, Learning with Errors, Random Linear Codes, and Cryptography</a> - Regev (2009), Journal of the ACM; first presented at STOC 2005.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/1536414.1536440">Fully Homomorphic Encryption Using Ideal Lattices</a> - Gentry (2009), STOC: bootstrapping.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/2090236.2090262">(Leveled) Fully Homomorphic Encryption without Bootstrapping</a> - Brakerski, Gentry and Vaikuntanathan (2012), ITCS: the BGV scheme.</li>',
 '<li><a rel="external" href="https://doi.org/10.6028/NIST.FIPS.203">FIPS 203: Module-Lattice-Based Key-Encapsulation Mechanism Standard</a> - NIST (2024), ML-KEM.</li>',
]
page('learning-with-errors/index.html', 'Learning with Errors and Homomorphic Encryption', body, 'cores/learning-with-errors.js', demo_js, demo_html, 'lwInit(); lwSum(100);', further)
