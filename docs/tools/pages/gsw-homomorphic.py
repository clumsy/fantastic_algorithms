import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A jeweller doesn't trust her workers. So she locks the gold in a glass box
with a pair of gloves built into it. They can bend it and polish it, but they
can't take it out. When they have finished, she unlocks the box. Can one do this
with numbers? You hand them over locked, somebody calculates with them, and only
you can read the result.</p>
<p>This post describes the GSW scheme of Gentry, Sahai and Waters (2013), which multiplies encrypted bits as well
as adding them. <a href="../learning-with-errors/index.html">Learning with Errors and Homomorphic Encryption</a> could only add, and
<a href="../paillier/index.html">Paillier: Adding Encrypted Numbers</a> likewise: with both operations a ciphertext can go through any Boolean
circuit, so a server can run any program on data it cannot read.</p>
<p>GSW is the simplest scheme in which that works, and
its descendants, FHEW and TFHE, evaluate a single encrypted gate in milliseconds and are used to sort, search and
run small neural networks on encrypted inputs.</p>
<p>I like it because the multiplication is nothing more than writing
one ciphertext in binary and multiplying matrices, and the reason it works fits in two lines.</p>

<h3 id="ciphertexts-are-matrices">Ciphertexts Are Matrices</h3>
<p>Let the secret be a vector $v = (1, -s)$ of length $n + 1$, and let $G$ be the <em>gadget</em> matrix: its rows
are $1, 2, 4, \dots, 2^{\ell - 1}$ times each unit vector, $N = (n + 1)\ell$ rows for a modulus $q = 2^\ell$. A ciphertext of a
bit $\mu$ is an $N \times (n + 1)$ matrix $C$ with
$$C v = \mu\, G v + e \pmod q$$
for a small error vector $e$. To encrypt, add up random subsets of the public key's samples from <a href="../learning-with-errors/index.html">Learning with Errors and Homomorphic Encryption</a>, whose rows satisfy $A v \approx 0$, and add $\mu G$. To decrypt,
look at the row where $G v$ is $2^{\ell - 2} = q/4$: it holds about $q/4$ for a $1$ and about $0$ for a $0$.</p>
<p>The gadget has an inverse of sorts. For any matrix $C$, let $G^{-1}(C)$ be the $N \times N$ matrix of the binary digits of
$C$'s entries. Then $G^{-1}(C)\, G = C$, and $G^{-1}(C)$ has entries $0$ and $1$ only, which is what keeps errors small.</p>

<h3 id="multiplying">Multiplying</h3>
<p>Here $G^{-1}(C)$ writes every entry of $C$ in binary, a matrix of $0$s and $1$s with $G^{-1}(C)\, G = C$:
multiplying the bits back by the powers of two in $G$ rebuilds the entries.</p>
<p>Why in binary? Multiply a noisy number by $13$, and its error grows $13$ times. But if you also have noisy
copies of its double, its fourfold and its eightfold, you add three of them, because $13 = 8 + 4 + 1$. The error
is then only that of three numbers.</p>
<p>Define
$C_1 \boxtimes C_2 = G^{-1}(C_1)\, C_2$. Using the definition of a ciphertext for $C_2$, then
$G^{-1}(C_1) G = C_1$, then the definition for $C_1$:
$$G^{-1}(C_1) C_2 v = G^{-1}(C_1)(\mu_2 G v + e_2) = \mu_2 C_1 v + G^{-1}(C_1) e_2 = \mu_1 \mu_2\, G v + \mu_2 e_1 + G^{-1}(C_1) e_2,$$
an encryption of $\mu_1 \mu_2$ with error $\mu_2 e_1 + G^{-1}(C_1)\, e_2$. Addition is $C_1 + C_2$, and with them
$\text{NAND}(a, b) = G - C_a \boxtimes C_b$, from which every circuit can be built. The demo's code checks every gate on
every input and evaluates a 2-bit comparator on encrypted bits.</p>
<p>The error formula is lopsided. The new error is the left operand's error, plus the right operand's error times a
matrix of up to $N$ ones per row. Multiplying two ciphertexts that are both the results of earlier products multiplies
their errors, and a balanced tree of ANDs grew the error by a factor of $28$, then $187$, then $157$ per level. But a chain that always
puts a fresh ciphertext on the right only adds a fresh-sized amount each time:</p>
<img src="img/noise.svg" alt="on a log scale, the error of a balanced tree of AND gates grows from about 170 to over 10 to the 8 in three levels, reaching the limit where decryption fails, while a chain of 24 ANDs with fresh right operands stays below about 50,000" style="display: block; width: 80%; margin: 2em auto;"/>
<p>With the demo's toy parameters, three levels of a tree use up the whole budget, while $24$ chained multiplications use
less than a thousandth of it. That asymmetry is what made GSW useful: decryption itself can be written as such a chain, so
evaluating it homomorphically on an encryption of the secret key, Gentry's <em>bootstrapping</em>, resets the error of
any ciphertext and lets computations continue forever. FHEW and TFHE bootstrap after every gate.</p>

<h3 id="the-price">The Price</h3>
<p>A ciphertext of one bit is $N(n + 1)$ numbers: with the demo's $n = 24$ and $q = 2^{30}$, $750 \times 25$ entries for
one bit, and a multiplication is a product of an $N \times N$ and an $N \times (n+1)$ matrix. These parameters are not
secure; real ones need $n$ around $600$ to $1{,}000$, and with them a GSW ciphertext of one bit runs to megabytes. Practical
schemes pack many bits into one ciphertext using polynomial rings, and choose parameters that make a known
circuit fit the noise budget; the gap between computing on plaintexts and on ciphertexts is still a factor of thousands
to millions.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>keygen()      : s small; A = m LWE samples (b_j, a_j) with b_j = &lt;a_j, s&gt; + e_j; v = (1, -s)
encrypt(mu)   : R <- random 0/1 matrix (N x m); return R * A + mu * G mod q
decrypt(C)    : x <- (C * v)[l - 2] mod q; return 1 if x is nearer q/4 than 0, else 0
add(C1, C2)   : C1 + C2 mod q
mul(C1, C2)   : bits(C1) * C2 mod q            # bits(C1) G = C1, entries 0/1
nand(C1, C2)  : G - mul(C1, C2)
</code></pre>

<h3 id="demo">Demo</h3>
<p>Pick two 2-bit numbers. The demo encrypts their four bits under a fresh key, evaluates the comparator $a > b$ on the
ciphertexts, decrypts only the answer, and shows how much of the noise budget each part used. The other buttons multiply
eight encryptions of $1$ in a balanced tree and in a chain.</p>
'''
demo_js = ESC + r'''

let gsP = null, gsK = null, gsR = null;
function gsInit() { gsP = gswParams(); gsR = seeded(Math.floor(Math.random() * 4294967296)); gsK = gswKeygen(gsP, gsR); }
const gsEnc = mu => gswEncrypt(gsP, gsK.A, mu, gsR), gsNeg = X => X.map(r => r.map(x => mod(-x, gsP.q))), gsPct = e => (100 * e / (gsP.q / 8)).toFixed(e < gsP.q / 800 ? 4 : 1) + '%';
function gsCompare() {
    if (!gsK) gsInit();
    const a = Number(document.getElementById('gsa').value), b = Number(document.getElementById('gsb').value), t0 = performance.now();
    const [a1, a0, b1, b0] = [a >> 1, a & 1, b >> 1, b & 1].map(gsEnc), P = gsP;
    const xnor = gswNot(P, gswAdd(P, gswAdd(P, a1, b1), gsNeg(gswMul(P, gswAdd(P, a1, a1), b1))));
    const out = gswAdd(P, gswMul(P, a1, gswNot(P, b1)), gswMul(P, gswMul(P, xnor, a0), gswNot(P, b0))), want = a > b ? 1 : 0, got = gswDecrypt(P, out, gsK.v);
    document.getElementById('gsout').textContent = 'Encrypted 4 bits as ' + P.N + ' x ' + (P.n + 1) + ' matrices; evaluated a > b with 4 multiplications in ' + (performance.now() - t0).toFixed(0) + ' ms. Decrypts to ' + got + ' (' + (got ? 'a > b' : 'a ≤ b') + (got === want ? ', correct' : ', wrong') + '). Error ' + gswNoise(P, out, gsK.v, want).toLocaleString('en-US') + ', ' + gsPct(gswNoise(P, out, gsK.v, want)) + ' of the budget.';
}
function gsDepth(kind) {
    if (!gsK) gsInit();
    const P = gsP, lines = [];
    if (kind === 'tree') {
        let level = Array.from({ length: 8 }, () => gsEnc(1)), d = 0;
        while (level.length > 1) { const nx = []; for (let i = 0; i < level.length; i += 2) nx.push(gswMul(P, level[i], level[i + 1])); level = nx; d++; const e = gswNoise(P, level[0], gsK.v, 1); lines.push('depth ' + d + ': decrypts to ' + gswDecrypt(P, level[0], gsK.v) + ', error ' + e.toLocaleString('en-US') + ' (' + gsPct(e) + ')'); }
    } else {
        let acc = gsEnc(1);
        for (let i = 1; i <= 7; i++) { acc = gswMul(P, acc, gsEnc(1)); const e = gswNoise(P, acc, gsK.v, 1); lines.push('product of ' + (i + 1) + ': decrypts to ' + gswDecrypt(P, acc, gsK.v) + ', error ' + e.toLocaleString('en-US') + ' (' + gsPct(e) + ')'); }
    }
    document.getElementById('gsout').textContent = (kind === 'tree' ? 'A balanced tree of 7 ANDs: ' : 'A chain of 7 ANDs, fresh on the right: ') + lines.join('; ') + '.';
}
'''
demo_html = r'''
<div id="demo">
  a <select id="gsa"><option>0</option><option>1</option><option selected>2</option><option>3</option></select>
  b <select id="gsb"><option>0</option><option selected>1</option><option>2</option><option>3</option></select>
  <button onClick="gsCompare()">Compare encrypted</button> <button onClick="gsDepth('tree')">Tree of ANDs</button> <button onClick="gsDepth('chain')">Chain of ANDs</button>
  <p id="gsout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/978-3-642-40041-4_5">Homomorphic Encryption from Learning with Errors: Conceptually-Simpler, Asymptotically-Faster, Attribute-Based</a> - Gentry, Sahai and Waters (2013), CRYPTO.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/978-3-662-46800-5_24">FHEW: Bootstrapping Homomorphic Encryption in Less Than a Second</a> - Ducas and Micciancio (2015), EUROCRYPT.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/s00145-019-09319-x">TFHE: Fast Fully Homomorphic Encryption over the Torus</a> - Chillotti, Gama, Georgieva and Izabachène (2020), Journal of Cryptology.</li>',
]
page('gsw-homomorphic/index.html', 'Multiplying Encrypted Bits: the GSW Scheme', body, 'cores/gsw-homomorphic.js', demo_js, demo_html, 'gsInit(); gsCompare();', further)
