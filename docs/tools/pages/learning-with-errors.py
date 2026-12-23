import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Three apples and two pears cost $12$, one apple and four pears cost $14$.
What does an apple cost? A bit of school algebra. Now suppose every total is
wrong by a little, and nobody says by how much. With two unknowns you can still
guess. With $256$ unknowns nobody on Earth can, and that makes a good
lock.</p>
<p>This post describes encryption from the <em>learning with errors</em> problem, the lattice-based kind that
fully homomorphic encryption is built on. As with <a href="../paillier/index.html">Paillier: Adding Encrypted Numbers</a>, anyone with
the public key can add ciphertexts and get an encryption of the sum without seeing any of the numbers. Here
every ciphertext carries a small random error, every addition makes it larger, and decryption works while the
error stays below a threshold. That error is what makes the scheme hard to break, for quantum computers too,
and the budget it leaves is what the fully homomorphic schemes spend on additions and multiplications.</p>
<p>Oded
Regev introduced the problem in 2005. ML-KEM, the key exchange NIST standardised in 2024 to replace
Diffie-Hellman against quantum attacks, is a structured version of it, and the BFV, BGV and CKKS schemes that
compute on encrypted data in practice all rest on it.</p>
<p>I like it because the security comes from something every
engineer knows, a little noise in a linear equation, which ruins Gaussian elimination.</p>

<h3 id="noisy-linear-equations">Noisy Linear Equations</h3>
<p>Fix a secret vector $s$ of $n$ small numbers and a modulus $q$. A sample is a uniformly random vector $a$ and
$b = \langle a, s \rangle + e \bmod q$, where $e$ is a small random error, a few units either way. Without the
errors, $n$ samples would be $n$ linear equations in $n$ unknowns and Gaussian elimination would find $s$ at once;
the demo's code does exactly that for a $24$-entry secret. With errors of $\pm 2$, elimination returns garbage,
because every row operation mixes the errors into large ones. The best known attacks, which search for short vectors
in a lattice, take time exponential in $n$, and Regev showed that solving random instances is as hard as the
worst cases of lattice problems believed hard even for quantum algorithms.</p>

<h3 id="hiding-a-message-in-the-high-bits">Hiding a Message in the High Bits</h3>
<p>The public key is a list of $m$ samples $(A_j, b_j)$. To encrypt a message $\mu$ modulo a small $t$, combine
the samples with random coefficients $x_j \in \{-1, 0, 1\}$, which gives another sample
$(a, b) = (\sum x_j A_j, \sum x_j b_j)$ with error $\sum x_j e_j$, and add $\mu \Delta$ to $b$, where
$\Delta = \lfloor q / t \rfloor$. Whoever knows $s$ computes the <em>phase</em> $b - \langle a, s \rangle
= \mu \Delta + \text{error}$ and rounds it to the nearest multiple of $\Delta$.</p>
<p>With $q = 97$ and $t = 4$, a slot is $24$ wide. The message $3$ becomes $72$, and an error of $2$ makes
it $74$. $74 / 24$ is about $3.08$, which rounds to $3$. With an error of $13$ it would be $3.54$, and you
would read $4$.</p>
<p>To everyone else $(a, b)$ looks
like a random sample, so it hides $\mu$. With the demo's parameters, $n = 256$, $q = 2^{26}$ and $t = 256$, a
slot is $\Delta = 262{,}144$ wide and a fresh ciphertext's error has standard deviation about $60$.</p>
<img src="img/phase.svg" alt="the residues modulo q split into eight slots, one per message; a fresh ciphertext's phase is a narrow bell in the middle of its slot, a sum of many is a wider bell, and too much noise spreads across slot boundaries so that rounding decodes the wrong message" style="display: block; width: 85%; margin: 2em auto;"/>

<h3 id="adding-and-the-noise-budget">Adding and the Noise Budget</h3>
<p>Ciphertexts add componentwise: $(a_1 + a_2, b_1 + b_2)$ has phase $(\mu_1 + \mu_2) \Delta + e_1 + e_2$, an
encryption of $\mu_1 + \mu_2 \bmod t$. Multiplying a ciphertext by a small integer $k$ multiplies its message and its
error by $k$. So the scheme computes the same linear functions as Paillier. The difference is the error. Independent
errors add like a random walk, so a sum of $k$ fresh ciphertexts has an error about $\sqrt k$ times larger, and
decryption fails once the error passes half a slot. In the demo's tests, sums of $1$, $16$ and $256$ ciphertexts
had errors of root mean square $62$, $262$ and $914$, against a limit of $131{,}072$: room for a few hundred
thousand additions. Scaling multiplies the error at once: by $1{,}001$, $2\%$ of the test's ciphertexts decrypted wrongly,
and by $5{,}001$, $67\%$.</p>
<p>Multiplying two ciphertexts is possible in the schemes built on this one, at the cost of multiplying their errors
together, so a computation can only go a few multiplications deep. Gentry's 2009 breakthrough, <em>bootstrapping</em>,
evaluates the decryption circuit itself homomorphically, on an encryption of the secret key, which produces a fresh
ciphertext of the same message with a small error again. With it any computation can continue indefinitely, which made
encryption <em>fully</em> homomorphic. It is slow, and practical systems pick parameters for the depth they need
and bootstrap as rarely as possible.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>keygen(n, q, m) {
  s <- n random entries in {-1, 0, 1}
  for j in 1..m: A_j <- uniform in Z_q^n; b_j <- &lt;A_j, s&gt; + small error mod q
  return secret s, public (A, b)
}
encrypt((A, b), mu) {                # mu modulo t, Delta = floor(q / t)
  x_j <- random in {-1, 0, 1} for each j
  return (sum x_j * A_j, sum x_j * b_j + mu * Delta) mod q
}
decrypt(s, (a, b)) = round((b - &lt;a, s&gt; mod q) / Delta) mod t
add((a1, b1), (a2, b2)) = (a1 + a2, b1 + b2) mod q
</code></pre>

<h3 id="demo">Demo</h3>
<p>Each button encrypts numbers modulo $256$ under a fresh key with $n = 256$ and $q = 2^{26}$, adds the
ciphertexts, and decrypts the sum. The bar shows how much of the noise budget, half a slot, the sum's error uses.
Scaling by a large constant uses it up, and the scale buttons count how often that breaks decryption.</p>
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
  Add <button onClick="lwSum(2)">2</button> <button onClick="lwSum(100)">100</button> <button onClick="lwSum(1000)">1,000</button> encrypted numbers;
  scale one by <button onClick="lwScale(3)">3</button> <button onClick="lwScale(1001)">1,001</button> <button onClick="lwScale(5001)">5,001</button> <button onClick="lwScale(20001)">20,001</button>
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
