import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You want to send two numbers. Draw a line from them and send four points
on it, say the heights $3, 5, 7, 9$. The other side receives $3, 5, 1, 9$.
Three of the points lie on one line and the fourth doesn't, so it is clear
which one is wrong and what it should be.</p>
<p>This post describes Reed-Solomon codes, which add $2t$ check bytes to a
block and then correct any $t$ wrong bytes in it, wherever they are, or
fill in $2t$ bytes known to be lost. A scratch that wipes out a run of
bits on a CD damages only a few bytes, so a byte-level code shrugs it
off where a bit-level <a href="../hamming-codes/index.html">Hamming Codes</a> would give up.</p>
<p>Irving Reed and Gustave Solomon published the
codes in 1960. Elwyn Berlekamp's 1968 decoder, which Massey recast as
<a href="../berlekamp-massey/index.html">Berlekamp-Massey</a>, made them practical. They are in QR codes, CDs and DVDs,
RAID 6, DSL and the Voyager probes' downlink.</p>
<p>I like them because they
correct errors by the same polynomial facts that make
<a href="../shamir-secret-sharing/index.html">Shamir Secret Sharing</a> work.</p>

<h3 id="bytes-as-a-field">Bytes as a Field</h3>
<p>The arithmetic is in GF$(256)$, the field with $256$ elements, one per
byte. Addition is XOR. Multiplication is multiplication of the bytes as
polynomials over GF$(2)$, reduced modulo the fixed polynomial
$x^8 + x^4 + x^3 + x^2 + 1$. Every nonzero byte is a power of the element
$\alpha = 2$, so a table of $255$ powers and their logarithms turns
multiplication into adding logarithms, and division into subtracting
them. Linear algebra and polynomials work exactly as with real numbers,
but nothing overflows and nothing rounds.</p>

<h3 id="evaluating-a-polynomial">Evaluating a Polynomial</h3>
<p>Treat the $k$ message bytes as the coefficients of a polynomial. A
nonzero polynomial of degree below $n$ has fewer than $n$ roots, so the
natural code is: send the polynomial's values at $n$ points. Two different
messages then agree in fewer than $k$ of them, and any $k$ values recover
the polynomial by interpolation. That is Shamir's secret sharing with the
roles changed. Changing $t$ values and erasing $e$ more leaves a unique
answer as long as $2t + e \le n - k$.</p>
<p>The form used in practice is <em>systematic</em>: the message bytes are
sent as they are, followed by $n - k$ check bytes. Multiply the message
polynomial by $x^{n-k}$ and append the remainder of dividing it by the
generator $g(x) = (x - \alpha^0)(x - \alpha^1) \cdots (x - \alpha^{n-k-1})$.
The result is divisible by $g$, so every codeword is $0$ at those $n - k$
powers of $\alpha$. Encoding is a polynomial division, the same shift
register as a CRC.</p>

<h3 id="decoding">Decoding</h3>
<p>Evaluate the received block at $\alpha^0, \ldots, \alpha^{n-k-1}$. For a
codeword these <em>syndromes</em> are all zero. Otherwise they are sums over
the error positions $X_j = \alpha^{i_j}$ and values $Y_j$:
$S_i = \sum_j Y_j X_j^{\,i}$. That makes them a sequence produced by a
linear recurrence whose characteristic roots are the $X_j$. Three steps
recover the errors:</p>
<ul>
<li><em>Berlekamp-Massey</em> finds the shortest recurrence that produces
the syndromes, the <em>error locator</em>
$\Lambda(x) = \prod_j (1 - X_j x)$. Its degree is the number of errors.</li>
<li><em>Chien search</em> tries every position: position $i$ is wrong exactly
when $\Lambda(\alpha^{-i}) = 0$.</li>
<li><em>Forney's formula</em> gives each error's value from the error
evaluator $\Omega(x) = S(x)\Lambda(x) \bmod x^{n-k}$ and the derivative of
$\Lambda$. The decoder XORs the values in, and the syndromes of the result
must be zero.</li>
</ul>
<img src="img/block.svg" alt="the 12 bytes Reed-Solomon followed by 10 check bytes in hex; five bytes are changed in transit; the ten syndromes are nonzero, Berlekamp-Massey finds an error locator of degree 5, its roots give positions 0, 5, 11, 18 and 21, and correcting them gives back the sent block" style="display: block; width: 95%; margin: 2em auto;"/>
<p>With more than $t$ errors the decoder usually notices: the locator has
the wrong number of roots, or the corrected block still has nonzero
syndromes. Sometimes the errors happen to land closer to another codeword,
and the block is "corrected" into the wrong message. That is why QR codes
and storage systems also check a CRC or a hash on top.</p>

<h3 id="erasures">Erasures</h3>
<p>When the bad positions are already known, a lost disk in RAID 6, a
torn QR code, a packet that never arrived, each one costs only one check
byte, because only its value is unknown. The syndromes then give a linear
system in the erased values, solved here by Gauss-Jordan elimination over
GF$(256)$. With $n - k$ check bytes, any $n - k$ erasures are filled in. RAID 6
uses two check blocks, so any two failed disks can be rebuilt.</p>
<p>The demo's code corrected every pattern of up to $t$ byte errors, at the
right positions, on $1{,}500$ random blocks with $2$ to $32$ check bytes. With
too many errors it reported failure $1{,}405$ times and returned a wrong
message $95$ times out of $1{,}500$. It filled in up to $n - k$ random erasures
every time.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>encode(msg, nsym) = msg followed by (msg * x^nsym mod g(x)),  g(x) = prod (x - a^i) for i < nsym
decode(r, nsym) {
  S_i <- r(a^i) for i < nsym;  if all zero: return r
  Lambda <- <a href="../berlekamp-massey/index.html">berlekamp_massey</a>(S)                  # degree = number of errors
  positions <- { i : Lambda(a^-i) = 0 }          # Chien search
  Omega <- S(x) * Lambda(x) mod x^nsym
  for X = a^i at each position: r[i] ^= X * Omega(1/X) / Lambda'(1/X)   # Forney
  check that the syndromes are now zero
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can encode a short text with a chosen number of check bytes,
corrupt or erase bytes by clicking them, and decode.</p>
'''
demo_js = ESC + r'''

let rsCw = [], rsRx = [], rsNsym = 8, rsK = 0, rsErased = new Set(), rsMode = 'corrupt';
function rsEncodeText() {
    const msg = Array.from(new TextEncoder().encode(document.getElementById('rstext').value)), out = document.getElementById('rsout');
    rsNsym = 2 * Math.max(1, Math.min(32, Math.floor(+document.getElementById('rsn').value / 2) || 1));
    if (!msg.length || msg.length + rsNsym > 255) { out.textContent = 'Use 1 to ' + (255 - rsNsym) + ' bytes of text.'; return; }
    rsK = msg.length; rsCw = rsEncode(msg, rsNsym); rsRx = rsCw.slice(); rsErased = new Set(); rsDraw();
}
function rsSetMode(m) { rsMode = m; document.getElementById('rsmode').textContent = m === 'corrupt' ? 'clicking a byte changes it' : 'clicking a byte erases it'; }
function rsClick(i) {
    if (rsMode === 'corrupt') { rsRx[i] = (rsRx[i] + 1 + Math.floor(Math.random() * 255)) & 255; rsErased.delete(i); }
    else { if (rsErased.has(i)) rsErased.delete(i); else rsErased.add(i); }
    rsDraw();
}
function rsRandom() { const t = rsNsym / 2; const where = new Set(); while (where.size < t) where.add(Math.floor(Math.random() * rsCw.length)); rsRx = rsCw.slice(); rsErased = new Set(); where.forEach(p => { rsRx[p] ^= 1 + Math.floor(Math.random() * 255); }); rsDraw(); }
function rsDraw() {
    const box = (v, i) => {
        const wrong = rsRx[i] !== rsCw[i] && !rsErased.has(i), er = rsErased.has(i), chk = i >= rsK;
        return '<span onclick="rsClick(' + i + ')" title="byte ' + i + (chk ? ', check byte' : '') + '" style="display: inline-block; width: 1.6em; text-align: center; margin: 1px; cursor: pointer; border: 1px solid ' + (wrong ? 'red' : er ? 'orange' : chk ? 'var(--blue)' : 'var(--input-border)') + '; color: ' + (wrong ? 'red' : er ? 'orange' : 'inherit') + '">' + (er ? '??' : v.toString(16).padStart(2, '0')) + '</span>';
    };
    document.getElementById('rsfig').innerHTML = rsRx.map(box).join('');
    const nErr = rsRx.reduce((s, v, i) => s + (v !== rsCw[i] && !rsErased.has(i) ? 1 : 0), 0), nEr = rsErased.size, out = document.getElementById('rsout');
    let res;
    if (nEr && !nErr) {
        const f = rsFillErasures(rsRx, rsNsym, [...rsErased]);
        res = f ? 'Filled in ' + nEr + ' erasure' + (nEr === 1 ? '' : 's') + ' from the syndromes: <b>' + escapeHtml(new TextDecoder().decode(new Uint8Array(f.slice(0, rsK)))) + '</b>' + (f.join() === rsCw.join() ? ', exactly the block that was sent.' : '.') : 'More erasures than check bytes: cannot fill them in.';
    } else if (nEr) res = 'This demo handles either errors or erasures in one block; clear one kind to decode.';
    else {
        const d = rsDecode(rsRx, rsNsym);
        res = d.ok ? (d.errors.length ? 'Found ' + d.errors.length + ' error' + (d.errors.length === 1 ? '' : 's') + ' at byte' + (d.errors.length === 1 ? ' ' : 's ') + d.errors.join(', ') + ' and fixed ' + (d.errors.length === 1 ? 'it' : 'them') + ': ' : 'No errors: ') + '<b>' + escapeHtml(new TextDecoder().decode(new Uint8Array(d.msg))) + '</b>' + (d.msg.join() !== rsCw.slice(0, rsK).join() ? ' (wrong: too many errors were decoded to a different codeword)' : '') : 'Decoding failed (' + d.reason + '): more than ' + rsNsym / 2 + ' errors.';
    }
    out.innerHTML = rsK + ' message bytes + ' + rsNsym + ' check bytes (blue) correct up to ' + rsNsym / 2 + ' errors or fill ' + rsNsym + ' erasures. Now ' + nErr + ' error' + (nErr === 1 ? '' : 's') + ' and ' + nEr + ' erasure' + (nEr === 1 ? '' : 's') + '.<br/>' + res;
}
'''
demo_html = r'''
<div id="demo">
  <label>text <input id="rstext" size="30" value="Hello, Reed-Solomon!"/></label>
  <label>check bytes <input id="rsn" size="3" value="8"/></label>
  <button onClick="rsEncodeText()">Encode</button><br/>
  <button onClick="rsSetMode('corrupt')">Corrupt bytes</button>
  <button onClick="rsSetMode('erase')">Erase bytes</button>
  <button onClick="rsRandom()">Random errors, as many as it can fix</button>
  <span id="rsmode" style="font-size: 0.8em; color: var(--muted);">clicking a byte changes it</span>
  <p id="rsfig" style="font-family: 'Source Code Pro', Menlo, monospace; font-size: 0.85em;"></p>
  <p id="rsout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1137/0108018">Polynomial Codes over Certain Finite Fields</a> - Reed and Solomon (1960).</li>',
 '<li>Algebraic Coding Theory - Berlekamp (1968), the decoding algorithm.</li>',
 '<li><a rel="external" href="https://doi.org/10.1109/TIT.1964.1053699">Cyclic Decoding Procedures for Bose-Chaudhuri-Hocquenghem Codes</a> - Chien (1964), the search for the error positions.</li>',
 '<li><a rel="external" href="https://doi.org/10.1109/TIT.1965.1053825">On Decoding BCH Codes</a> - Forney (1965), the error values.</li>',
]
page('reed-solomon/index.html', 'Reed-Solomon Codes', body, 'cores/reed-solomon.js', demo_js, demo_html, 'rsEncodeText(); rsRandom();', further)
