import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Five colleagues want to know their average salary, but nobody wants to tell the others their own.
Each of them locks the number in a box. Somebody melts the five boxes into one, without opening any,
and only this last box is opened. It holds the sum.</p>
<p>Such boxes exist for numbers. With Paillier encryption anyone can lock a number, and anyone can
add two locked numbers. Only the person with the key can open a box.</p>
<p>In this way you can count votes without reading a single one, or add up electricity meters without
knowing who used how much. Pascal Paillier published it in 1999.</p>
<p>I like it because the arithmetic that hides the numbers is the same arithmetic that adds them.</p>

<h3 id="three-plus-four">Three Plus Four</h3>
<p>Ann has $3$ and Bob has $4$. Carol should learn the sum and nothing else. A server does the adding,
and it should learn nothing at all.</p>
<p>Carol picks two primes, $3$ and $5$. She tells everybody their product, $15$, and keeps the primes to
herself. From now on all of them calculate on a clock with $15 \cdot 15 = 225$ hours.</p>
<p><b>Write the number down.</b> Multiply it by $15$ and add $1$. So Ann's $3$ becomes $46$, and Bob's $4$
becomes $61$. Anybody could read that, but look what happens when you multiply them. $46 \cdot 61$ is
$2806$, and on the clock that is $106$. This is $15 \cdot 7 + 1$, so it says $7$. Multiplying has added the
$3$ and the $4$.</p>
<p>You see why when you multiply it out:
$$\begin{aligned}
&amp; (1 + 15 \cdot 3)(1 + 15 \cdot 4) \\
&amp; = 1 + 15 \cdot 7 + 225 \cdot 12
\end{aligned}$$
The last part is twelve full turns of the clock, so it is gone.</p>
<p><b>Hide it.</b> Now each of them multiplies by a mask. Ann picks a random number, $2$, and takes it to the
power of $15$. On the clock that is $143$. Bob picks $7$, and his mask is $118$. They send the products to the
server, which multiplies what it gets:</p>
<table class="steps">
<thead><tr><th></th><th>says</th><th>written</th><th>mask</th><th>sent</th></tr></thead>
<tbody>
<tr><td>Ann</td><td>3</td><td>46</td><td>143</td><td class="result">53</td></tr>
<tr><td>Bob</td><td>4</td><td>61</td><td>118</td><td class="result">223</td></tr>
<tr><td>both</td><td>7</td><td>106</td><td>224</td><td class="result">119</td></tr>
</tbody>
</table>
<p>The server only sees the last column. It multiplies $53$ by $223$ and gets $119$. Without knowing it, it has
also multiplied the two masks, and it has added the $3$ and the $4$.</p>
<img src="img/flow.svg" alt="Ann has 3 and sends 53, Bob has 4 and sends 223; the server multiplies them on the clock with 225 hours and gets 119; Carol opens 119 and finds 7" style="display: block; width: 85%; margin: 2em auto;"/>

<h3 id="opening-the-box">Opening the Box</h3>
<p>Carol gets the $119$. She has to get rid of the masks, and for that she has a secret number, $4$. It comes from
her primes: take one off each, which gives $2$ and $4$, and find the smallest number that both of them
divide.</p>
<p><b>Take it to the power of 4.</b> Every mask then turns into $1$. You can try it: $143^4$ and $118^4$ are both $1$ on the
clock. So the masks are gone from $119^4$, which is $196$. The sum is still there, but now it counts four times,
because multiplying adds.</p>
<p>Now she reads it. Subtract $1$ and divide by $15$, and you get $13$. This is four times the sum, on a clock with
$15$ hours. Which number gives $13$ when you multiply it by $4$? It is $7$, because $28$ is $13$ on that clock. How to
find such a number for large values is the topic of
<a href="../modular-inverse/index.html">Modular Inverses and Montgomery’s Trick</a>.</p>
<p><b>Why does every mask turn into 1?</b> On the clock with $225$ hours, take any number that has no factor in common
with $15$, and multiply it by itself again and again. After $60$ steps you are always at $1$. And $60$ is
$15 \cdot 4$. The power of $15$ is already in the mask, and Carol adds the $4$.</p>

<h3 id="why-it-stays-secret">Why It Stays Secret</h3>
<p><b>Only Carol knows the 4.</b> You need the primes $3$ and $5$ to find it, and the others only know the $15$. Of course
you can split $15$ yourself. A real key has $617$ digits, and nobody knows how to split it.</p>
<p><b>The same number never looks the same.</b> With other masks Ann's $3$ could also be $46$, $154$, $28$, $197$, $71$,
$172$ or $179$. That matters. Suppose everyone votes $0$ or $1$, and there is no mask. Then the server could
lock a $0$ and a $1$ itself, and compare.</p>
<p>So the server would have to find out which part is the mask. A mask is a number to the power of $15$, and
nobody knows how to tell such powers from other numbers without the primes. If the key is large enough,
that is all the safety there is, and all that is needed.</p>

<h3 id="the-general-scheme">The General Scheme</h3>
<p>Take two large primes $p$ and $q$ of the same length. Everybody knows $n = pq$. The secret is $\lambda$, the
smallest number that $p - 1$ and $q - 1$ both divide. To lock $m$, pick a random $r$ that has no factor in
common with $n$, and compute
$$c = (1 + mn) \cdot r^n \bmod n^2.$$
To open it, compute $c^\lambda$ on the clock with $n^2$ hours. The mask becomes $1$, and this is left:
$$c^\lambda = 1 + m \lambda n$$
Subtract $1$, divide by $n$, and divide by $\lambda$ on the clock with $n$ hours.</p>
<p>In books you find $(1 + n)^m$ instead of $1 + mn$. On this clock they are the same, because every other term
contains $n^2$. So the number sits in an exponent, and that is another way to see why multiplying adds.</p>

<h3 id="what-the-server-can-do">What the Server Can Do</h3>
<p><b>Multiply by a number it knows.</b> Multiply Ann's $53$ by itself, and you get $109$ on the clock. Carol would
open it and find $6$, twice Ann's number. In general $c^k$ holds $k$ times the number. So a server can compute a
weighted sum of numbers that it can't read.</p>
<p><b>Make a box look new.</b> Multiply it by a fresh mask. It still holds the same number, but nobody can tell which
box it was.</p>
<p><b>Sums that get too large.</b> With $15$ as the key, $9 + 8$ gives $2$, because the numbers go round as well. With
a real key they have $617$ digits, and no sum gets that far. The upper half can stand for negative
numbers.</p>
<p><b>What it can't do.</b> It can't multiply two hidden numbers by each other. For that you need fully homomorphic
encryption, which is built in another way and has much larger boxes.</p>

<h3 id="other-ways-to-add">Other Ways to Add</h3>
<p>With plain <a href="../rsa/index.html">RSA</a> you can multiply hidden numbers, because
$a^e \cdot b^e = (ab)^e$. But the same number always looks the same. Real RSA therefore pads the message with random
bits, and then the multiplying no longer works.</p>
<p>ElGamal encryption, a relative of
<a href="../diffie-hellman/index.html">Diffie-Hellman Key Exchange</a>, has masks and multiplies too. If you put the
number in an exponent, it adds. But then you have to try out the possible sums to read the result. For counting
votes that is good enough.</p>
<p>You can also do without a key. Ann splits her number into random parts that add up to it, and gives one
part to each of the others. Everybody does the same, adds up the parts they hold, and says the total. All the totals
together are the sum. This is a simple relative of
<a href="../shamir-secret-sharing/index.html">Shamir Secret Sharing</a>. It is safe as long as the others don't put
their parts together. With Paillier, it is Carol and the server who must not work together.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>keygen(bits) {
  p, q <- random primes of bits/2 bits each
  n <- p * q
  lambda <- lcm(p - 1, q - 1)
  mu <- lambda^-1 mod n
  return public n, private (lambda, mu)
}
encrypt(n, m) {
  r <- random in [1, n) with gcd(r, n) = 1
  return (1 + m * n) * r^n mod n^2
}
decrypt(c) {
  x <- c^lambda mod n^2
  # dividing by n leaves no remainder here
  return (x - 1) / n * mu mod n
}
# holds the sum of the two numbers
add(c1, c2) = c1 * c2 mod n^2
# holds k times the number
scale(c, k) = c^k mod n^2
</code></pre>

<h3 id="demo">Demo</h3>
<p>Choose the numbers of Ann and Bob. With the tiny key you can follow every step with the numbers from above.
The masks are new each time. Then take a real key and see what a locked number looks like.</p>
<p>The last button locks some random votes, and only the total is opened.</p>
'''
demo_js = ESC + r'''

let paK = null;
const paShort = x => { if (x < 1000000n) return x.toString(); const s = x.toString(16); return s.length > 40 ? s.slice(0, 18) + '…' + s.slice(-18) + ' (' + x.toString(2).length + ' bits)' : s; };
function paKey() {
    const bits = Number(document.getElementById('pabits').value), t0 = performance.now();
    paK = bits ? paillierKeygen(bits) : { pub: { n: 15n, n2: 225n }, priv: { lambda: 4n, mu: 4n, p: 3n, q: 5n } };
    document.getElementById('pakey').textContent = 'n = ' + paShort(paK.pub.n) + (bits ? ', made in ' + (performance.now() - t0).toFixed(0) + ' ms' : '');
    paRun();
}
function paRun() {
    if (!paK) return paKey();
    const out = document.getElementById('paout'), txt = [document.getElementById('paa').value, document.getElementById('pab').value, document.getElementById('pak').value];
    if (!txt.every(t => /^-?[0-9]{1,30}$/.test(t.trim()))) { out.textContent = 'Use whole numbers of up to 30 digits.'; return; }
    const [a, b, k] = txt.map(t => BigInt(t.trim())), { pub, priv } = paK, open = c => (a < 0n || b < 0n || k < 0n ? decryptSigned : decrypt)(pub, priv, c);
    const ca = encrypt(pub, a), cb = encrypt(pub, b), sum = addCipher(pub, ca, cb), lin = addCipher(pub, mulPlain(pub, ca, k), cb);
    const lines = [
        'Ann sends ' + paShort(ca) + '.', 'Bob sends ' + paShort(cb) + '.',
        'The server multiplies them and gets ' + paShort(sum) + '.', 'Carol opens it and finds ' + open(sum) + '.',
        'If the server takes Ann\'s to the power of ' + k + ' before, Carol finds ' + open(lin) + '.'];
    if (open(sum) !== a + b || open(lin) !== k * a + b) lines.push('A result was too large for this key and went round the clock.');
    out.innerHTML = lines.map(escapeHtml).join('<br/>');
}
function paVote() {
    if (!paK) paKey();
    const { pub, priv } = paK, v = Array.from({ length: pub.n < 100n ? 12 : 25 }, () => Math.random() < 0.5 ? 1n : 0n), enc = v.map(x => encrypt(pub, x));
    const look = c => c < 1000000n ? c.toString() : c.toString(16).slice(0, 10) + '…';
    document.getElementById('paout').innerHTML = escapeHtml(v.length + ' locked votes: ' + enc.slice(0, 3).map(look).join(', ') + ' and so on. The server multiplies them all, and Carol opens only the total: ' + decrypt(pub, priv, tally(pub, enc)) + ' said yes. (Counted openly: ' + v.filter(x => x === 1n).length + '.)');
}
'''
demo_html = r'''
<div id="demo">
  key <select id="pabits" onchange="paKey()"><option value="0" selected>tiny, 15</option><option value="512">512 bits</option><option value="1024">1024 bits</option><option value="2048">2048 bits</option></select>
  <span id="pakey" style="overflow-wrap: anywhere;"></span><br/>
  Ann <input id="paa" value="3" size="6"/> Bob <input id="pab" value="4" size="6"/> power <input id="pak" value="2" size="4"/>
  <button onClick="paRun()">Lock and add</button> <button onClick="paVote()">Count votes</button>
  <p id="paout" style="overflow-wrap: anywhere;"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/3-540-48910-X_16">Public-Key Cryptosystems Based on Composite Degree Residuosity Classes</a> - Paillier (1999), EUROCRYPT.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/3-540-44586-2_9">A Generalisation, a Simplification and Some Applications of Paillier\'s Probabilistic Public-Key System</a> - Damgård and Jurik (2001), PKC: the g = n + 1 simplification and larger plaintexts.</li>',
 '<li><a rel="external" href="https://doi.org/10.1109/TIT.1985.1057074">A Public Key Cryptosystem and a Signature Scheme Based on Discrete Logarithms</a> - ElGamal (1985), IEEE Transactions on Information Theory.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/3133956.3133982">Practical Secure Aggregation for Privacy-Preserving Machine Learning</a> - Bonawitz et al. (2017), CCS: summing model updates no one sees, with masks and secret sharing.</li>',
]
page('paillier/index.html', 'Paillier: Adding Encrypted Numbers', body, 'cores/paillier.js', demo_js, demo_html, 'paKey();', further)
