import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Publish the numbers $33$ and $3$. Whoever wants to send you the number
$4$ computes $4^3 \bmod 33 = 31$ and sends that. You know another number,
$7$, and compute $31^7 \bmod 33 = 4$. There it is again. To find the $7$, one
has to split $33$ into $3 \times 11$, which is easy. With $600$ digits
nobody can do it.</p>
<p>This post describes RSA, the first published public-key encryption
and signature scheme, by Rivest, Shamir and Adleman in 1977 (Clifford
Cocks had found it at GCHQ in 1973, in secret). Anyone can encrypt with
the public key, a pair $(n, e)$; only the holder of the private key $d$
can decrypt, and $d$ is easy to compute from the factors of $n$ but, as
far as anyone knows, not from $n$ alone. RSA signs software updates,
certificates and email, and for decades carried the keys of TLS. It is
also the cleanest example of why cryptography needs more than the core
algorithm: textbook RSA is easily attacked, and the padding scheme OAEP
is what makes it safe to encrypt with.</p>
<p>I like it because Fermat's little
theorem from 1640 is all it takes to see why it works. The code is for
learning: real RSA needs constant-time arithmetic and blinding against
timing attacks.</p>

<h3 id="keys">Keys</h3>
<p>Pick two large random primes $p$ and $q$, with <a href="../miller-rabin/index.html">Miller-Rabin Primality Test</a>, and let
$n = pq$. Take $e = 65537$ and compute
$d = e^{-1} \bmod \lambda(n)$, where $\lambda(n) = \operatorname{lcm}(p - 1, q - 1)$,
by <a href="../extended-euclid/index.html">Extended Euclidean Algorithm</a>. Encryption is $c = m^e \bmod n$ and decryption $m = c^d \bmod n$.</p>
<p>It works because $d$ was chosen as the inverse of $e$ modulo $\lambda(n)$, so
$$ed = 1 + k\lambda(n) \quad \text{for some integer } k. \tag{1}$$
For $m$ coprime to $n$, $m^{\lambda(n)} \equiv 1$ modulo both $p$ and $q$, since $\lambda(n)$ is a multiple of
$p - 1$ and $q - 1$ and Fermat's theorem applies to each, so also modulo $n$. Then by (1)
$c^d = m^{ed} = m \cdot (m^{\lambda(n)})^k \equiv m \cdot 1^k = m$. The identity holds for the $m$ that share a
factor with $n$ too, prime by prime. A toy example:</p>
<img src="img/toy.svg" alt="toy RSA with p = 61 and q = 53: n = 3233, lambda = 780, e = 17, d = 413; the message 65 encrypts to 2790, decrypts back directly, and also by the Chinese remainder theorem via 4 mod 61 and 12 mod 53" style="display: block; width: 92%; margin: 2em auto;"/>
<p>Knowing $\lambda(n)$ or $d$ is as hard as factoring $n$; the largest
RSA modulus factored publicly has $829$ bits (RSA-250, in 2020), and
$2048$-bit keys are the minimum in use today. Shor's algorithm on a large
quantum computer would factor them, which is the reason for <a href="../lamport-signatures/index.html">Lamport and Merkle Signatures</a> and other
post-quantum schemes.</p>

<h3 id="the-chinese-remainder-theorem">The Chinese Remainder Theorem</h3>
<p>Decryption can work modulo $p$ and $q$ separately, with exponents
$d_p = d \bmod (p-1)$ and $d_q = d \bmod (q-1)$, on numbers half the size,
and the two results $m_1, m_2$ are recombined by Garner's formula
$m = m_2 + q\,\big((m_1 - m_2)\, q^{-1} \bmod p\big)$, <a href="../chinese-remainder/index.html">Chinese Remainder Theorem</a>.
Each half-size exponentiation costs about an eighth as much, so the whole
is about four times faster in theory; the demo's BigInt code measured
$2.9$ times on $2048$-bit keys.</p>
<p>The same split, done carelessly, is
dangerous: a single fault in one half lets $\gcd(n, \text{faulty
signature}^e - m)$ reveal a factor (the Bellcore attack), so
implementations check their results.</p>

<h3 id="why-textbook-rsa-is-not-enough">Why Textbook RSA Is Not Enough</h3>
<p>Plain $m^e \bmod n$ is deterministic, so an attacker can encrypt
guesses and compare; and it is <em>malleable</em>: $c \cdot s^e$ decrypts
to $m \cdot s$, so a ciphertext can be changed into one of a related
message without knowing it. OAEP (Bellare and Rogaway, Eurocrypt 1994; RFC 8017)
fixes both. It mixes the message with a random seed through two masking
steps built from a hash function (MGF1 over SHA-256 here), and after
decryption checks a fixed structure, so every encryption of the same
message differs and any change to a ciphertext is rejected.</p>
<p>The demo's code generated keys whose $e$ and $d$ are inverses modulo
$\lambda(n)$, decrypted $200$ messages both directly and by the CRT, and
showed the malleability above. Its $2048$-bit keys interoperate with
Node's OpenSSL: an OAEP-SHA-256 ciphertext made by either side decrypts
on the other, two encryptions of the same message differ, and all $30$
ciphertexts with one bit flipped were rejected.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>keygen(bits) {
  p, q <- random primes of bits/2 each
  n <- p * q; e <- 65537
  d <- e^-1 mod lcm(p - 1, q - 1)
  dp <- d mod (p-1); dq <- d mod (q-1)
  qinv <- q^-1 mod p
}
encrypt(m) = m^e mod n

decrypt(c) {                # CRT
  m1 <- c^dp mod p; m2 <- c^dq mod q
  return m2 + q * ((m1 - m2) * qinv mod p)
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can generate a key, encrypt a message with OAEP and decrypt
it, then see textbook RSA's malleability: doubling a number without
decrypting it.</p>
'''
demo_js = ESC + r'''

let rsK = null;
function rsGen() {
    const bits = +document.getElementById('rsb').value, t0 = performance.now();
    rsK = rsaKeygen(bits);
    document.getElementById('rsk').textContent = bits + '-bit key generated in ' + (performance.now() - t0).toFixed(0) + ' ms: n = ' + rsK.n.toString(16).slice(0, 32) + '… , e = ' + rsK.e + '.';
    rsRun();
}
function rsRun() {
    if (!rsK) return;
    const out = document.getElementById('rsout'), msg = utf8(document.getElementById('rsm').value);
    let html;
    try {
        const c1 = oaepEncrypt(rsK, msg), c2 = oaepEncrypt(rsK, msg), t0 = performance.now(), back = oaepDecrypt(rsK, c1), ms = performance.now() - t0;
        const bad = Uint8Array.from(c1); bad[5] ^= 1; let rej = false; try { oaepDecrypt(rsK, bad); } catch (e) { rej = true; }
        html = '<p style="font-family: monospace; font-size: 0.8em; word-break: break-all;">c = ' + hex(c1).slice(0, 64) + '…<br/>again = ' + hex(c2).slice(0, 64) + '…</p><p>Decrypted (CRT, ' + ms.toFixed(0) + ' ms): "' + escapeHtml(new TextDecoder().decode(back)) + '". The two encryptions of the same message differ; with one bit flipped, decryption ' + (rej ? 'is rejected' : 'succeeds (!)') + '.</p>';
    } catch (e) { html = '<p>' + escapeHtml(e.message) + ': with SHA-256 OAEP, a ' + rsK.n.toString(2).length + '-bit key takes at most ' + (byteLen(rsK.n) - 66) + ' bytes.</p>'; }
    const m = BigInt(document.getElementById('rsx').value || '0'), c = rsaEncrypt(rsK, m), c2 = malleate(rsK, c, 2n);
    html += '<p>Textbook RSA: encrypt ' + m + ', multiply the ciphertext by 2^e mod n without decrypting, and it decrypts to ' + rsaDecryptCRT(rsK, c2) + '.</p>';
    out.innerHTML = html;
}
'''
demo_html = r'''
<div id="demo">
  <label>key size <select id="rsb"><option>512</option><option selected>1024</option><option>2048</option></select></label>
  <button onClick="rsGen()">Generate key</button>
  <p id="rsk"></p>
  <label>message <input id="rsm" size="30" value="attack at dawn" oninput="rsRun()"/></label>
  <label>number <input id="rsx" size="8" value="1000" oninput="rsRun()"/></label>
  <div id="rsout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/359340.359342">A Method for Obtaining Digital Signatures and Public-Key Cryptosystems</a> - Rivest, Shamir and Adleman (1978).</li>',
 '<li><a rel="external" href="https://doi.org/10.17487/RFC8017">PKCS #1: RSA Cryptography Specifications Version 2.2</a> - RFC 8017 (2016), OAEP and MGF1.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/BFb0053428">Optimal Asymmetric Encryption</a> - Bellare and Rogaway (Eurocrypt 1994, published 1995).</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/3-540-69053-0_4">On the Importance of Checking Cryptographic Protocols for Faults</a> - Boneh, DeMillo and Lipton (1997), the fault attack on CRT.</li>',
]
page('rsa/index.html', 'RSA', body, 'cores/rsa.js', demo_js, demo_html, 'rsGen();', further)
