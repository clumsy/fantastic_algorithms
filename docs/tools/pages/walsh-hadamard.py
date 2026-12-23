import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>I am thinking of two numbers. Their sum is $10$ and their difference is
$4$. You know them at once: $7$ and $3$. Sum and difference contain everything,
just arranged in another way. Do the same with many numbers, pair by pair and
round after round, and you have this transform.</p>
<p>This is the Walsh-Hadamard transform, the Fourier transform of functions on bit vectors. For a
vector $f$ of length $N = 2^n$, indexed by $n$-bit numbers, it computes
$$\hat f(S) = \sum_{T} (-1)^{|S \,\&\, T|} f(T),$$
where $|S \,\&\, T|$ counts the bits that $S$ and $T$ share, with $n N$ additions and subtractions and no
multiplications.</p>
<p>As <a href="../fft/index.html">Fast Fourier Transform</a> does for ordinary convolution, it turns the
<em>XOR convolution</em> $h(S) = \sum_{A \oplus B = S} f(A)\, g(B)$ into a pointwise product, which counts
pairs, sequences and game positions by their XOR. Cryptographers use it to measure how close a Boolean
function, such as one output bit of a block cipher's S-box, is to a linear one. It also spreads a vector's
energy evenly over all coordinates, which <a href="../johnson-lindenstrauss/index.html">Johnson-Lindenstrauss Random Projections</a> relies on, and it
decodes the Reed-Muller codes that carried the Mariner 9 pictures of Mars.</p>
<p>I like it because it is the FFT with every
complex root of unity replaced by $\pm 1$, and so it has nothing left that could round.</p>

<h3 id="one-butterfly-per-bit">One Butterfly per Bit</h3>
<p>The sign $(-1)^{|S \& T|}$ is a product over the bits: $-1$ for each bit set in both. So the transform factors
into $n$ rounds, one per bit, and round $i$ only mixes entries whose indices differ in bit $i$. Each pair
$(a, b)$, with the bit clear in $a$'s index and set in $b$'s, becomes $(a + b,\ a - b)$. As a matrix, the
transform is the $n$-fold Kronecker power of $\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$, Sylvester's
Hadamard matrix of order $2^n$:</p>
<img src="img/matrix.svg" alt="the 16 by 16 Hadamard matrix with plus one as white cells and minus one as dark cells; red lines split it into quarters, three of which repeat the 8 by 8 matrix and the bottom right one is its negative" style="display: block; width: 40%; margin: 2em auto;"/>
<p>Its rows are orthogonal and have length $\sqrt N$, so applying the transform twice multiplies every entry by
$N$: the inverse is the same butterfly followed by a division by $N$. And sums of squares grow by exactly $N$,
Parseval's identity for this transform. For integer input every step is exact. With two entries,
$(7, 3)$ becomes $(10, 4)$, and that becomes $(14, 6)$, which is twice $(7, 3)$.</p>
<img src="img/butterfly.svg" alt="the transform of eight values 1, 0, 1, 0, 0, 1, 1, 0 in three rounds, for bits 0, 1 and 2; in each round blue and red lines join the pairs of entries whose indices differ in that bit, giving the sum and the difference; the result is 4, 2, 0, minus 2, 0, 2, 0, 2" style="display: block; width: 85%; margin: 2em auto;"/>

<h3 id="xor-convolution">XOR Convolution</h3>
<p>The transform of a single entry at $A$ is the row $(-1)^{|S \& A|}$ over $S$, and multiplying the rows of $A$
and $B$ gives the row of $A \oplus B$, because a bit shared with $S$ by both $A$ and $B$ contributes two minus signs.
So $\widehat{f * g} = \hat f \cdot \hat g$ for the XOR convolution, just as for the cyclic convolution and the
FFT. Transform both, multiply pointwise, transform back: $O(N \log N)$ instead of $N^2$ for the double
loop.</p>
<p>Powers come almost free. The number of ways to choose $k$ values from a multiset, in order, so that their
XOR is $S$, is entry $S$ of the $k$-fold XOR power of the multiset's count vector. Raising each transformed entry
to the $k$-th power, modulo a prime for large counts, gives all of them at once, in $O(N \log N + N \log k)$.
By <a href="../sprague-grundy/index.html">Nim and the Sprague-Grundy Theorem</a>, a game of $k$ Nim heaps is lost for the
player to move exactly when the heaps' XOR is $0$, so entry $0$ counts the losing positions.</p>
<p>The same butterfly with other $2 \times 2$ matrices gives the other bitwise convolutions. $(a, b) \mapsto
(a,\ a + b)$ sums over subsets, the zeta transform of <a href="../subset-convolution/index.html">Subset Transforms and Fast Subset Convolution</a>, and diagonalises the OR convolution.
$(a, b) \mapsto (a + b,\ b)$ sums over supersets and diagonalises the AND convolution.</p>

<h3 id="the-walsh-spectrum">The Walsh Spectrum</h3>
<p>Write a Boolean function $f$ on $n$ bits as the vector of $(-1)^{f(x)}$. Its transform, the <em>Walsh
spectrum</em>, has $W(a) = \sum_x (-1)^{f(x) \oplus a \cdot x}$: the number of inputs where $f$ agrees with the
linear function $a \cdot x$ minus the number where it disagrees. A linear function has a single spike of
height $2^n$. The <em>nonlinearity</em> of $f$, its distance to the nearest affine function, is
$2^{n-1} - \max_a |W(a)| / 2$. Parseval says the squares of the spectrum always add up to $4^n$, so no
function can keep every $|W(a)|$ small. The flattest functions, with $|W(a)| = 2^{n/2}$ everywhere, are
called <em>bent</em>.</p>
<p>Matsui's linear cryptanalysis of DES (presented in 1993) exploits an S-box output bit that agrees with a linear function of
its input bits noticeably more often than half the time. AES was designed against it: every output bit of its
S-box, and every XOR of output bits, has nonlinearity $112$ out of a possible $120$, the largest
known for a permutation of bytes. The demo's code computes the S-box from its definition, inversion in
GF$(2^8)$ and an affine map, and checks the $112$ with the transform.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>fwht(f[0..N-1]) {                  # N = 2^n, in place
  for len in 1, 2, 4, ..., N/2 {
    for each block i of 2 len entries {
      for j in i .. i + len - 1 {
        a <- f[j]; b <- f[j + len]
        f[j] <- a + b; f[j + len] <- a - b
      }
    }
  }
}

xor_convolution(f, g) {
  F <- fwht(f); G <- fwht(g)
  return fwht(F * G) / N           # pointwise product, then the inverse
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Type a Boolean function as the hexadecimal digits of its truth table, with the value for input $0$ in the
lowest bit, or pick one. The bars show its Walsh spectrum, and the line below gives its nonlinearity.</p>
'''
demo_js = ESC + r'''

const WH_FN = { majority: 'e8', bent: '7888', parity: '6996', random: null, aes: 'aes' };
function whAesBit() {
    const s = []; let p = 1, q = 1;
    do { p = p ^ ((p << 1) & 0xff) ^ (p & 0x80 ? 0x1b : 0); q ^= q << 1; q ^= q << 2; q ^= q << 4; q &= 0xff; if (q & 0x80) q ^= 0x09; s[p] = (q ^ ((q << 1) | (q >> 7)) & 0xff ^ ((q << 2) | (q >> 6)) & 0xff ^ ((q << 3) | (q >> 5)) & 0xff ^ ((q << 4) | (q >> 4)) & 0xff ^ 0x63) & 0xff; } while (p !== 1);
    s[0] = 0x63; return s;
}
function whRun() {
    const txt = document.getElementById('whin').value.trim().toLowerCase(), out = document.getElementById('whout');
    let n, f;
    if (txt === 'aes') { const S = whAesBit(); n = 8; f = x => S[x] & 1; }
    else {
        if (!/^[0-9a-f]+$/.test(txt) || txt.length > 64 || (txt.length & (txt.length - 1))) { out.textContent = 'Use 1, 2, 4, 8, 16, 32 or 64 hexadecimal digits (a function of 2 to 8 bits), or "aes".'; return; }
        const bits = []; for (let i = txt.length - 1; i >= 0; i--) { const d = parseInt(txt[i], 16); for (let b = 0; b < 4; b++) bits.push(d >> b & 1); }
        n = Math.log2(bits.length); f = x => bits[x];
    }
    const W = walshSpectrum(f, n), N = W.length, top = N, H = 150, bw = Math.min(30, 460 / N);
    let svg = '<svg viewBox="0 0 ' + (N * bw + 20) + ' ' + (2 * H + 20) + '" width="' + (N * bw + 20) + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the Walsh spectrum">';
    svg += '<line x1="10" y1="' + (H + 10) + '" x2="' + (N * bw + 10) + '" y2="' + (H + 10) + '" stroke="gray"/>';
    W.forEach((v, a) => { const h = Math.abs(v) / top * H; svg += '<rect x="' + (10 + a * bw + 0.5) + '" y="' + (v >= 0 ? H + 10 - h : H + 10) + '" width="' + Math.max(0.5, bw - 1) + '" height="' + h + '" fill="' + (v >= 0 ? '#2962ff' : '#d63031') + '"/>'; });
    svg += '</svg>';
    const m = Math.max(...W.map(Math.abs)), best = W.findIndex(v => Math.abs(v) === m), sq = W.reduce((s, v) => s + v * v, 0);
    out.innerHTML = svg + '<p>' + escapeHtml(n + ' input bits. Largest |W(a)| = ' + m + ' at a = ' + best.toString(2).padStart(n, '0') + ', so the function agrees with that linear function on ' + (N + (W[best] > 0 ? m : -m)) / 2 + ' of ' + N + ' inputs. Nonlinearity ' + nonlinearity(f, n) + ' of at most ' + (N / 2 - Math.sqrt(N) / 2) + '. Sum of squares ' + sq + ' = 4^' + n + '.') + '</p>';
}
function whPick(k) { const v = WH_FN[k]; document.getElementById('whin').value = v === null ? Array.from({ length: 16 }, () => Math.floor(Math.random() * 16).toString(16)).join('') : v; whRun(); }
'''
demo_html = r'''
<div id="demo">
  truth table <input id="whin" value="7888" size="20"/> <button onClick="whRun()">Transform</button>
  <button onClick="whPick('majority')">Majority of 3</button> <button onClick="whPick('parity')">Parity</button>
  <button onClick="whPick('bent')">Bent</button> <button onClick="whPick('random')">Random 6-bit</button> <button onClick="whPick('aes')">AES S-box bit</button>
  <div id="whout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://cp-algorithms.com/algebra/fft.html">Fast Fourier Transform</a> - cp-algorithms; the Walsh-Hadamard transform and the bitwise convolutions are a standard section of contest notebooks such as <a rel="external" href="https://github.com/kth-competitive-programming/kactl/blob/main/content/numerical/FastSubsetTransform.h">KACTL\'s FastSubsetTransform</a>.</li>',
 '<li><a rel="external" href="https://doi.org/10.2307/2387224">A Closed Set of Normal Orthogonal Functions</a> - Walsh (1923), American Journal of Mathematics.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/3-540-48285-7_33">Linear Cryptanalysis Method for DES Cipher</a> - Matsui (1994), EUROCRYPT 1993.</li>',
 '<li><a rel="external" href="https://doi.org/10.1016/0097-3165(76)90024-8">On "Bent" Functions</a> - Rothaus (1976), Journal of Combinatorial Theory A.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/978-3-662-04722-4">The Design of Rijndael</a> - Daemen and Rijmen (2002), on choosing the S-box against linear and differential cryptanalysis.</li>',
]
page('walsh-hadamard/index.html', 'Walsh-Hadamard Transform', body, 'cores/walsh-hadamard.js', demo_js, demo_html, 'whRun();', further)
