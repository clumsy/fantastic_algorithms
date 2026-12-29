import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>The code of a safe is $5$. Draw a line that starts at height $5$ and rises by $3$ with
every step. Then tell Ann that it is at $8$ after one step, Bob that it is at $11$ after
two, and Carol that it is at $14$ after three.</p>
<p>Any two of them can open the safe. Two points fix a line, so they draw it and look where
it starts. One alone can't. Through a single point there is a line from every possible
start.</p>
<p>This is secret sharing. A company keeps its main key in this way, so that no employee can
use it alone, and so that nothing is lost when one of them is ill. Wallets for digital money
are backed up like this, in pieces at different places.</p>
<p>Adi Shamir published the method in 1979. George Blakley found another one in the same
year.</p>
<p>I like it because nobody has to believe that some problem is hard. One share too few says
nothing at all, however fast the computer is, and you can check that by counting.</p>

<h3 id="any-two-of-three">Any Two of Three</h3>
<p>Ann and Carol meet. Between their places there are two steps, and the line rises from $8$ to
$14$. That is $6$ in two steps, so $3$ in one. Ann goes one step back from her $8$, and there
is the secret: $8 - 3 = 5$.</p>
<p>Ann and Bob, or Bob and Carol, find the same line and the same $5$.</p>
<p><b>But Ann knows too much already.</b> Suppose that heights are never negative and lines never
fall. Then Ann's $8$ tells her that the secret isn't $9$ or more. Such a hint must not exist.
It comes from ordinary numbers, where a large share means a large secret.</p>

<h3 id="on-a-clock">On a Clock</h3>
<p>So put all the numbers on a clock with $11$ hours. When the line gets to $11$, it is at $0$ again.
Now the shares are $8$, $0$ and $3$:</p>
<table class="steps">
<thead><tr><th></th><th>steps</th><th>height</th><th>share</th></tr></thead>
<tbody>
<tr><td>secret</td><td>0</td><td>5</td><td>5</td></tr>
<tr><td>Ann</td><td>1</td><td>8</td><td class="result">8</td></tr>
<tr><td>Bob</td><td>2</td><td>11</td><td class="result">0</td></tr>
<tr><td>Carol</td><td>3</td><td>14</td><td class="result">3</td></tr>
</tbody>
</table>
<p><b>One share says nothing.</b> Ann has an $8$, and she knows that it is the secret plus one step of
the line. If the secret were $0$, the step would be $8$. If it were $1$, the step would be $7$. If it
were $10$, the step would be $9$, because $10 + 9 = 19$ is $8$ on the clock. For each of the $11$
possible secrets there is exactly one step that fits.</p>
<p>The step was drawn at random, and all $11$ are equally likely. So for Ann all secrets are still
equally likely too. She knows as much as somebody who has never seen a share.</p>
<p><b>Two shares still say everything.</b> Ann and Carol do the same as before. From $8$ to $3$ it is
$3 - 8 = -5$, which is $6$ on the clock. Half of that is $3$, and one step back from $8$ is $5$.</p>
<p>What if the difference is odd? Then you divide as you do on a clock: you multiply by the inverse of
$2$, which is $6$. <a href="../modular-inverse/index.html">Modular Inverses and Montgomery’s Trick</a>
explains this. It works for every number of steps because $11$ is a prime.</p>

<h3 id="three-of-five">Three of Five</h3>
<p>If three people should be needed, draw a parabola. Two points don't fix it, but three do. Take
$5 + x + x^2$, which starts at the secret $5$ again. For five people the heights are $7$, $11$, $17$,
$25$ and $35$:</p>
<img src="img/shares.svg" alt="left: the parabola 5 + x + x squared starts at the secret 5 and passes through the shares 7, 11, 17, 25 and 35. Right: with only the shares 7 and 11, a parabola fits for every secret; those from 1, 5, 9 and 13 are drawn" style="display: block; width: 78%; margin: 2em auto;"/>
<p>With only two shares, there is again one parabola for every possible secret. On the clock you can
count them: the two numbers in front of $x$ and $x^2$ can be chosen in $121$ ways, and for each secret
exactly one of these fits both shares.</p>
<h3 id="finding-the-start">Finding the Start</h3>
<p>Three people meet and want the secret, without drawing anything. On the clock the first three shares are $7$, $0$ and $6$. There
is a rule for the places $1$, $2$ and $3$: take the first share three times, subtract the second three
times, and add the third.
$$3 \cdot 7 - 3 \cdot 0 + 1 \cdot 6 = 27$$
On the clock $27$ is $5$. The numbers $3$, $-3$ and $1$ work for every parabola.</p>
<p><b>Where do they come from?</b> Look for a parabola that is $1$ at place $1$, and $0$ at the places $2$ and
$3$. It is
$$\frac{(x - 2)(x - 3)}{(1 - 2)(1 - 3)}.$$
At $x = 2$ and at $x = 3$ one of the factors is $0$, and at $x = 1$ the top and the bottom are equal. At
the start, where $x$ is $0$, it is $6 / 2 = 3$. That is the first number. In the same way, the one that is
$1$ only at place $2$ starts at $-3$, and the one for place $3$ starts at $1$.</p>
<p>Take $7$ of the first, $0$ of the second and $6$ of the third, and add them up. The sum has the right
height at all three places, so it is the parabola you are looking for. Its start is the sum
above.</p>

<h3 id="any-numbers">Any Number of People</h3>
<p>Now the names. There are $n$ shares, and any $k$ of them are enough. The secret is $s$. Draw $k - 1$
random numbers $a_1, \dots, a_{k-1}$, and give person $i$ the value at place $i$ of
$$f(x) = s + a_1 x + a_2 x^2 + \dots + a_{k-1} x^{k-1}.$$
With $k = 2$ this is a line, and with $k = 3$ a parabola. In general it is a polynomial of degree
$k - 1$, and $k$ points fix it.</p>
<p>When people with the places $x_i$ and the shares $y_i$ meet, each share gets its number as before. This is
called Lagrange interpolation:
$$s = f(0) = \sum_{i} y_i \prod_{j \ne i} \frac{x_j}{x_j - x_i}.$$
For the places $1, 2, 3$ the product for the first share is
$\frac{2}{2 - 1} \cdot \frac{3}{3 - 1} = 3$, as above.</p>
<p>Fewer than $k$ shares fit every secret equally often, so they say nothing.</p>

<h3 id="real-secrets">Real Secrets</h3>
<p>A real clock has more hours. For numbers, the code here uses the prime $2^{127} - 1$, which has $39$
digits.</p>
<p>For a text or a key it shares every byte on its own. A byte has $256$ values, and $256$ is not a prime,
so an ordinary clock won't do. But there is another way to add and multiply $256$ values so that you can
divide by everything except $0$. It is called $\text{GF}(2^8)$, and the encryption standard AES uses it
too. Adding is XOR, and multiplying takes a look into two small tables. So a share is exactly as long as
the secret.</p>

<h3 id="adding-and-cheating">Adding and Cheating</h3>
<p><b>Shares can be added.</b> Share a second secret, $4$, with a line that rises by $9$. On the clock Ann gets
$2$ and Bob gets $0$. Now each of them adds the two shares they have: Ann has $8 + 2 = 10$, and Bob has
$0$. Together they find $2 \cdot 10 - 0 = 20$, which is $9$. That is $5 + 4$, and nobody has seen the $5$ or
the $4$. Servers can compute with numbers in this way that none of them knows.</p>
<p><b>Shares can be wrong.</b> If Carol hands in a $4$ instead of her $3$, she and Ann find $10$ and not $5$. Nothing
tells Ann that this is wrong. So real systems also have to check the shares. Feldman and Pedersen showed how
to do that without giving anything away. The code here is for learning only.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># n shares of the secret s, any k are enough
# all numbers modulo a prime
split(s, n, k) {
  a[1..k-1] <- random numbers
  for i in 1 .. n {
    y[i] <- s + a[1] * i + ... + a[k-1] * i^(k-1)
  }
  return the pairs (i, y[i])
}

# the secret from k shares (x[i], y[i])
combine(x[1..k], y[1..k]) {
  s <- 0
  for i in 1 .. k {
    w <- 1
    for j != i: w <- w * x[j] / (x[j] - x[i])
    s <- s + y[i] * w
  }
  return s
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Split a text into shares and tick the people who meet. With enough of them the text comes back. With
one too few you only get noise. Every text of the same length would fit those shares just as well.</p>
'''
demo_js = ESC + r'''

let smShares = null;
function smSplit() {
    const n = +document.getElementById('smn').value, k = +document.getElementById('smk').value, text = document.getElementById('sms').value;
    if (k > n) { document.getElementById('smout').textContent = 'More people are needed than there are shares.'; return; }
    smShares = splitBytes(utf8(text), n, k);
    document.getElementById('smlist').innerHTML = smShares.map((s, i) => '<label style="display: block; font-family: monospace; font-size: 0.85em;"><input type="checkbox" onchange="smCombine()" ' + (i < k ? 'checked' : '') + ' data-i="' + i + '"/> share ' + s.x + ': ' + hex(s.y).slice(0, 16) + (s.y.length > 8 ? '…' : '') + '</label>').join('');
    smCombine();
}
function smCombine() {
    const chosen = [...document.querySelectorAll('#smlist input')].filter(b => b.checked).map(b => smShares[+b.dataset.i]), k = +document.getElementById('smk').value;
    const out = document.getElementById('smout');
    if (!chosen.length) { out.textContent = 'Tick some shares.'; return; }
    const back = combineBytes(chosen), text = new TextDecoder('utf-8', { fatal: false }).decode(back);
    out.textContent = chosen.length + ' of ' + smShares.length + ' people, ' + k + ' needed: ' + (chosen.length >= k ? '"' + text + '", the secret.' : hex(back).slice(0, 40) + '…, only noise. Every text of this length fits these shares.');
}
'''
demo_html = r'''
<div id="demo">
  <label>secret <input id="sms" size="34" value="the vault code is 4-8-15-16"/></label><br/>
  <label>people <select id="smn"><option>3</option><option selected>5</option><option>7</option></select></label>
  <label>needed <select id="smk"><option>2</option><option selected>3</option><option>4</option><option>5</option></select></label>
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
