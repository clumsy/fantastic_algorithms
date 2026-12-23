import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Five colleagues want to know their average salary, but nobody wants to
tell anyone their own. Each of them locks the number in a box. Somebody melts
the five boxes into one, without opening any, and only this last box is
opened. It holds the sum.</p>
<p>This post describes Paillier encryption, a public-key scheme in which anyone can add encrypted numbers
without being able to read them. Multiply two ciphertexts and the result decrypts to the sum of the two
plaintexts; raise a ciphertext to the power $k$ and it decrypts to $k$ times its plaintext.</p>
<p>A server can total
encrypted votes, sum encrypted salaries or meter readings, or compute a weighted score from encrypted
features, and hand back one ciphertext that only the key holder can open. Electronic voting schemes, private
statistics and federated learning's secure aggregation build on this. Pascal Paillier published it in 1999, and
it is as secure as the
assumption that one cannot tell $n$-th powers modulo $n^2$ from random numbers, closely tied to factoring
$n$.</p>
<p>I like it because the arithmetic that hides the numbers is the same arithmetic that adds them.</p>

<h3 id="the-scheme">The Scheme</h3>
<p>Choose two large primes $p$ and $q$ of the same length and let $n = p q$; the public key is $n$. Plaintexts
are numbers modulo $n$ and ciphertexts are numbers modulo $n^2$. To encrypt $m$, pick a random $r$ coprime to
$n$ and compute
$$c = (1 + n)^m \, r^n \bmod n^2. \tag{1}$$
The factor $r^n$ is the mask. It makes encryption random, so encrypting the same vote twice gives unrelated
ciphertexts, and telling $r^n$ apart from a random number modulo $n^2$ is the problem the security rests on. The
other factor carries the message, and it is simple: by the binomial theorem every term after the second has a
factor $n^2$, so
$$(1 + n)^m = 1 + m n + \tbinom m2 n^2 + \dots \equiv 1 + m n \pmod{n^2}, \tag{2}$$
and it costs one multiplication.</p>
<p>To decrypt, the key holder uses $\lambda = \operatorname{lcm}(p - 1, q - 1)$. Every unit modulo $n^2$ raised to
the power $n \lambda$ is $1$, because $n\lambda$ is a multiple of the order of every unit modulo $n^2$ (this is
Carmichael's function of $n^2$). Raising (1) to the power $\lambda$, the mask becomes $r^{n\lambda} \equiv 1$, and
(2) with $m\lambda$ in place of $m$ handles the other factor:
$$c^\lambda \equiv (1 + n)^{m\lambda} \equiv 1 + m \lambda n \pmod{n^2}.$$
Subtract $1$, divide by $n$, and multiply by $\lambda^{-1} \bmod n$ to get $m$. Without $p$ and $q$
nobody knows $\lambda$. The demo's code checked on small keys that every pair $(m, r)$ gives a different
ciphertext and that every ciphertext decrypts to its own $m$.</p>

<h3 id="adding-without-reading">Adding Without Reading</h3>
<p>Multiply two ciphertexts:
$$(1 + n)^a r_1^n \cdot (1 + n)^b r_2^n = (1 + n)^{a + b} (r_1 r_2)^n,$$
which is an encryption of $a + b$ with mask $r_1 r_2$.</p>
<p>Take the tiny key $n = 15$. With masks $2$ and $2$, the numbers $3$ and $4$
become $53$ and $173$. Multiply them modulo $225$ and you get $169$, which
decrypts to $7$.</p>
<p>Raising a ciphertext to the $k$-th power gives
$(1 + n)^{k a} (r^k)^n$, an encryption of $k a$. So with the public key alone, anyone can add ciphertexts, add or
subtract known constants, and multiply by known constants. They can compute any linear function of encrypted
inputs and known weights without learning the inputs:</p>
<img src="img/flow.svg" alt="Alice encrypts 17 and Bob encrypts 25 under the same public key; a server multiplies the two ciphertexts modulo n squared without reading them; the key holder decrypts the product and gets 42" style="display: block; width: 85%; margin: 2em auto;"/>
<p>Sums wrap around modulo $n$, a number of about $600$ digits for a $2048$-bit key, which no realistic total
reaches; residues above $n/2$ can stand for negative numbers. A ciphertext that has gone through additions
still carries the masks of its inputs, and the server can multiply it by a fresh encryption of $0$ to make it
unlinkable to them. What Paillier cannot do is multiply two encrypted numbers by each other. That needs a fully
homomorphic scheme, built on lattices instead of factoring, which pays for it with much larger ciphertexts.</p>

<h3 id="other-homomorphisms">Other Homomorphisms</h3>
<p>Textbook <a href="../rsa/index.html">RSA</a> is homomorphic too, for multiplication:
$m_1^e \cdot m_2^e = (m_1 m_2)^e$. But it is deterministic, and that same property makes it malleable, which is
why real RSA encryption pads the message with OAEP and loses the homomorphism. ElGamal encryption in a group
where <a href="../diffie-hellman/index.html">Diffie-Hellman Key Exchange</a> is hard is randomized and multiplicatively
homomorphic. Putting the message in the exponent, $g^m$, turns that into addition, but decryption then needs a
discrete logarithm and only works for small sums, which is enough for counting votes. Paillier adds in full
size and decrypts directly.</p>
<p>Homomorphic encryption is not the only way to add numbers no one sees.
Secret sharing also adds. In additive sharing, the simplest relative of
<a href="../shamir-secret-sharing/index.html">Shamir Secret Sharing</a>, every party splits its number into random
shares that sum to it and hands one to each of the others; the parties add up the shares they hold,
and the totals add up to the sum of all the numbers. That needs no keys but several parties who do not collude.
Paillier needs one key holder who does not collude with the server.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>keygen(bits) {
  p, q <- random primes of bits/2 bits each
  n <- p * q; lambda <- lcm(p - 1, q - 1); mu <- lambda^-1 mod n
  return public n, private (lambda, mu)
}
encrypt(n, m) {
  r <- random in [1, n) with gcd(r, n) = 1
  return (1 + m * n) * r^n mod n^2
}
decrypt(c) {
  x <- c^lambda mod n^2
  return (x - 1) / n * mu mod n          # (x - 1) / n is exact
}
add(c1, c2)     = c1 * c2 mod n^2          # E(a + b)
scale(c, k)     = c^k mod n^2            # E(k a)
</code></pre>

<h3 id="demo">Demo</h3>
<p>Generate a key, type two numbers, and encrypt them. The server's line multiplies the ciphertexts, which it
cannot read, and the key holder decrypts the result. The vote button encrypts 25 random yes-or-no votes and
decrypts only their total.</p>
'''
demo_js = ESC + r'''

let paK = null;
const paShort = x => { const s = x.toString(16); return s.length > 40 ? s.slice(0, 18) + '…' + s.slice(-18) + ' (' + x.toString(2).length + ' bits)' : s; };
function paKey() {
    const bits = Number(document.getElementById('pabits').value), t0 = performance.now();
    paK = paillierKeygen(bits);
    document.getElementById('pakey').textContent = 'n = ' + paShort(paK.pub.n) + ', made in ' + (performance.now() - t0).toFixed(0) + ' ms.';
    paRun();
}
function paRun() {
    if (!paK) return paKey();
    const out = document.getElementById('paout'), txt = [document.getElementById('paa').value, document.getElementById('pab').value, document.getElementById('pak').value];
    if (!txt.every(t => /^-?[0-9]{1,30}$/.test(t.trim()))) { out.textContent = 'Use whole numbers of up to 30 digits.'; return; }
    const [a, b, k] = txt.map(t => BigInt(t.trim())), { pub, priv } = paK;
    const ca = encrypt(pub, a), cb = encrypt(pub, b), sum = addCipher(pub, ca, cb), lin = addCipher(pub, mulPlain(pub, ca, k), cb);
    out.innerHTML = [
        'E(a) = ' + paShort(ca), 'E(b) = ' + paShort(cb), 'E(a) again = ' + paShort(encrypt(pub, a)) + ' (a different ciphertext)',
        'server: E(a) · E(b) mod n² = ' + paShort(sum), 'key holder: decrypts to ' + decryptSigned(pub, priv, sum) + ' = a + b',
        'server: E(a)^k · E(b) decrypts to ' + decryptSigned(pub, priv, lin) + ' = k a + b'
    ].map(escapeHtml).join('<br/>');
}
function paVote() {
    if (!paK) paKey();
    const { pub, priv } = paK, v = Array.from({ length: 25 }, () => Math.random() < 0.5 ? 1n : 0n), enc = v.map(x => encrypt(pub, x));
    document.getElementById('paout').innerHTML = escapeHtml('25 encrypted votes, each a different-looking ciphertext: ' + enc.slice(0, 3).map(c => c.toString(16).slice(0, 10) + '…').join(', ') + ', … The server multiplies all 25; the key holder decrypts only the total: ' + decrypt(pub, priv, tally(pub, enc)) + ' yes votes (actual count ' + v.filter(x => x === 1n).length + ').');
}
'''
demo_html = r'''
<div id="demo">
  key <select id="pabits" onchange="paKey()"><option value="512">512 bits</option><option value="1024" selected>1024 bits</option><option value="2048">2048 bits</option></select>
  <button onClick="paKey()">New key</button> <span id="pakey"></span><br/>
  a <input id="paa" value="17" size="12"/> b <input id="pab" value="25" size="12"/> k <input id="pak" value="-3" size="6"/>
  <button onClick="paRun()">Encrypt and add</button> <button onClick="paVote()">Tally 25 votes</button>
  <p id="paout" style="overflow-wrap: anywhere;"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/3-540-48910-X_16">Public-Key Cryptosystems Based on Composite Degree Residuosity Classes</a> - Paillier (1999), EUROCRYPT.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/3-540-44586-2_9">A Generalisation, a Simplification and Some Applications of Paillier\'s Probabilistic Public-Key System</a> - Damgård and Jurik (2001), PKC: the g = n + 1 simplification and larger plaintexts.</li>',
 '<li><a rel="external" href="https://doi.org/10.1109/TIT.1985.1057074">A Public Key Cryptosystem and a Signature Scheme Based on Discrete Logarithms</a> - ElGamal (1985), IEEE Transactions on Information Theory.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/3133956.3133982">Practical Secure Aggregation for Privacy-Preserving Machine Learning</a> - Bonawitz et al. (2017), CCS: summing model updates no one sees, with masks and secret sharing.</li>',
]
page('paillier/index.html', 'Paillier: Adding Encrypted Numbers', body, 'cores/paillier.js', demo_js, demo_html, 'paKey();', further)
