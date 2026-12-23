import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A public key for classic Diffie-Hellman takes $768$ hexadecimal digits,
about ten lines. One for X25519 takes $64$, a single line, and is just as hard to
break. The trick is to replace the numbers by points on a curve.</p>
<p>This post describes X25519, Diffie-Hellman key exchange on the
elliptic curve Curve25519, which Daniel J. Bernstein designed in 2006 and
RFC 7748 standardised in 2016. It does the same job as
<a href="../diffie-hellman/index.html">Diffie-Hellman Key Exchange</a>, but in
the group of points of an elliptic curve, where no sub-exponential attack
is known, so $32$-byte keys give about the security of $3072$-bit
classic keys. It is the default key exchange of TLS 1.3, SSH, Signal,
WireGuard and many others.</p>
<p>I like it because the curve was designed so
that the simplest way to implement it is also the safe one: one formula
for every key bit, no special cases, no check of the received point
needed. The code here is for learning only: its BigInt arithmetic takes
time that depends on the secret, which a real implementation must not.</p>

<h3 id="the-curve">The Curve</h3>
<p>Curve25519 is the set of points $(x, y)$ with
$$y^2 = x^3 + 486662\,x^2 + x \pmod{p}, \quad p = 2^{255} - 19,$$
together with a "point at infinity" $O$. Points can be added: the line
through two points meets the curve in a third, and its reflection is the
sum, with $O$ as the identity; formulas turn this geometry into field
arithmetic. Adding a point $P$ to itself $k$ times gives $[k]P$, the
scalar multiple. Starting from a fixed base point $B$, with $x = 9$, the
multiples $B, [2]B, [3]B, \dots$ cycle through a subgroup of prime order
about $2^{252}$, in an order that looks random. A toy curve of the same
shape:</p>
<img src="img/curve.svg" alt="the 91 points of y squared = x cubed + 5 x squared + x over the integers mod 101 scattered in gray, and the first 25 multiples of a point P of order 46 joined in order by red lines that jump all over the plane" style="display: block; width: 90%; margin: 2em auto;"/>
<p>A secret key is a scalar $a$; the public key is $[a]B$. Alice and Bob
exchange $[a]B$ and $[b]B$, and both compute $[ab]B$. Recovering $a$ from
$[a]B$ is the elliptic-curve discrete logarithm problem, for which the best
known attacks take about $\sqrt{2^{252}} = 2^{126}$ steps.</p>

<h3 id="the-montgomery-ladder">The Montgomery Ladder</h3>
<p>Curves of this form, $By^2 = x^3 + Ax^2 + x$, have a remarkable
property found by Peter Montgomery in 1987: the $x$-coordinate of $P + Q$
can be computed from the $x$-coordinates of $P$, $Q$ and $P - Q$ alone,
without any $y$. The ladder keeps two points $R_0 = [m]P$ and
$R_1 = [m + 1]P$, whose difference is always $P$, and reads the scalar
from its top bit down: for a $0$ bit it sets $(R_0, R_1) \to ([2]R_0,\ R_0 + R_1)$,
for a $1$ bit $(R_0 + R_1,\ [2]R_1)$. Each step is one doubling and one
addition whatever the bit, and a conditional swap chooses which is which,
so a careful implementation runs in the same time for every key.</p>
<p>Take the scalar $6$, which is $110$ in binary. The pair starts at
$(O, P)$. The first $1$ makes it $(P, [2]P)$, the second $1$ makes it
$([3]P, [4]P)$, and the $0$ makes it $([6]P, [7]P)$. The left one is the
answer.</p>
<p>Working
in projective coordinates $(X : Z)$ avoids division until a single
inversion at the end, by Fermat's little theorem.</p>
<p>The rest of X25519's design serves the same goal. Clamping the secret,
clearing its lowest three bits and setting bit $254$, makes every scalar
a multiple of the curve's cofactor $8$, so a malicious point in a small
subgroup gives away nothing, and gives every scalar the same length, so the
ladder always runs $255$ steps. Using only $x$ means any $32$ bytes is a
valid public key, on this curve or on its "twist", which was also chosen
to be secure.</p>
<p>The demo's code matched both test vectors of RFC 7748, its iterated
test after $1$ and $1{,}000$ rounds, and its Alice-Bob example, and agreed
with Node's built-in X25519 on $20$ random key pairs.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>x25519(k, u) {              # mod p = 2^255 - 19
  k <- clamp(k)             # clear bits 0, 1, 2 and 255, set bit 254
  (x2, z2) <- (1, 0); (x3, z3) <- (u, 1)
  for t = 254 down to 0 {
    b <- bit t of k
    cswap(b): (x2,z2) <-> (x3,z3)
    A <- x2+z2; B <- x2-z2; C <- x3+z3; D <- x3-z3
    E <- A^2 - B^2
    x3 <- (D * A + C * B)^2;  z3 <- u * (D * A - C * B)^2
    x2 <- A^2 * B^2;      z2 <- E * (A^2 + 121665 * E)
    cswap(b)
  }
  return x2 / z2
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can run an X25519 exchange with fresh random keys, or paste
your own hexadecimal keys, and check the first RFC 7748 test vector.</p>
'''
demo_js = ESC + r'''

const rand32 = () => { const a = new Uint8Array(32); crypto.getRandomValues(a); return a; };
const fromHex32 = h => { h = h.trim().toLowerCase(); if (!/^[0-9a-f]{64}$/.test(h)) return null; return Uint8Array.from(h.match(/../g), x => parseInt(x, 16)); };
function ecNew() { document.getElementById('eca').value = hex(rand32()); document.getElementById('ecb').value = hex(rand32()); ecRun(); }
function ecRun() {
    const a = fromHex32(document.getElementById('eca').value), b = fromHex32(document.getElementById('ecb').value), out = document.getElementById('ecout');
    if (!a || !b) { out.textContent = 'Each secret key should be 64 hexadecimal digits.'; return; }
    const t0 = performance.now(), A = x25519Base(a), B = x25519Base(b), sa = x25519(a, B), sb = x25519(b, A), ms = performance.now() - t0;
    out.innerHTML = '<p style="font-family: monospace; font-size: 0.8em; word-break: break-all;">Alice public: ' + hex(A) + '<br/>Bob public: ' + hex(B) + '<br/>Alice computes: ' + hex(sa) + '<br/>Bob computes: ' + hex(sb) + '</p><p>' +
        (hex(sa) === hex(sb) ? 'Same shared secret' : 'Different (!)') + '; four scalar multiplications in ' + ms.toFixed(0) + ' ms.</p>';
}
function ecVector() {
    const r = x25519(fromHex32('a546e36bf0527c9d3b16154b82465edd62144c0ac1fc5a18506a2244ba449ac4'), fromHex32('e6db6867583030db3594c1a424b15f7c726624ec26b3353b10a903a6d0ab1c4c'));
    document.getElementById('ecvec').textContent = 'RFC 7748 vector 1: ' + hex(r) + (hex(r) === 'c3da55379de9c6908e94ea4df28d084f32eccf03491c71f754b4075577a28552' ? ', as expected.' : ', which is wrong.');
}
'''
demo_html = r'''
<div id="demo">
  <label style="display: block;">Alice's secret <input id="eca" size="66" style="font-family: monospace; font-size: 0.75em;" oninput="ecRun()"/></label>
  <label style="display: block;">Bob's secret <input id="ecb" size="66" style="font-family: monospace; font-size: 0.75em;" oninput="ecRun()"/></label>
  <button onClick="ecNew()">New keys</button>
  <button onClick="ecVector()">Test vector</button>
  <div id="ecout"></div>
  <p id="ecvec" style="font-family: monospace; font-size: 0.8em; word-break: break-all;"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/11745853_14">Curve25519: New Diffie-Hellman Speed Records</a> - Bernstein (2006).</li>',
 '<li><a rel="external" href="https://doi.org/10.17487/RFC7748">Elliptic Curves for Security</a> - RFC 7748 (2016), X25519 and its test vectors.</li>',
 '<li><a rel="external" href="https://doi.org/10.1090/S0025-5718-1987-0866113-7">Speeding the Pollard and Elliptic Curve Methods of Factorization</a> - Montgomery (1987), the curves and the ladder.</li>',
]
page('x25519/index.html', 'X25519: Elliptic-Curve Diffie-Hellman', body, 'cores/x25519.js', demo_js, demo_html, 'ecNew(); ecVector();', further)
