import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You receive $0110011$ over a bad line. Number the places from $1$ to $7$
and XOR the numbers of the places with a one: $2, 3, 6$ and $7$. The result is
$0$, so all is well. If place $5$ had been flipped on the way, the result would
have been $5$. The message itself tells you which bit is wrong.</p>
<p>This post describes Hamming codes, which add a few parity bits to a
block of data so that any single flipped bit can be found and fixed.
Hamming$(7, 4)$ sends $4$ data bits in $7$, and $r$ parity bits protect
$2^r - 1 - r$ data bits, so the overhead falls as blocks grow: $7$ bits
protect $120$.</p>
<p>Richard Hamming invented them at Bell Labs in 1947 and
published them in 1950, after weekend runs of a relay computer kept
stopping on single errors. With one more parity bit they become the
SECDED codes in ECC memory, which correct one error per word and detect
two.</p>
<p>I like them because the decoder does almost nothing: the XOR of the
positions of the $1$ bits is the position of the error.</p>

<h3 id="distance">Distance</h3>
<p>The <em>Hamming distance</em> between two bit strings is the number of
positions where they differ. If every two codewords differ in at least $d$
places, a received word with at most $\lfloor (d-1)/2 \rfloor$ errors is
still closer to the codeword that was sent than to any other, so decoding
to the nearest codeword corrects those errors. And up to $d - 1$ errors
can at least be detected.</p>
<p>Sending each bit three times has distance $3$
and corrects one error, but uses $3$ bits per bit. Hamming codes reach
distance $3$ with only $r$ extra bits per block.</p>

<h3 id="parity-by-position">Parity by Position</h3>
<p>Number the positions of a codeword from $1$ to $n = 2^r - 1$. The
positions that are powers of two, $1, 2, 4, \ldots$, hold parity bits and
the others hold data. Parity bit $2^j$ is chosen so that the positions
whose numbers have bit $j$ set contain an even number of $1$s. Together,
these conditions say that the XOR of the position numbers of all the $1$
bits, the <em>syndrome</em>, is $0$. If one bit flips, the XOR changes by
exactly that bit's position number, so the syndrome is the position of the
error:</p>
<img src="img/positions.svg" alt="Hamming(7,4) for the data 1 0 1 1: positions 1 to 7 with their binary numbers, parity at positions 1, 2 and 4, data at 3, 5, 6 and 7; the codeword 0 1 1 0 0 1 1 is sent, position 5 flips, and the XOR of the positions of the received 1 bits, 2, 3, 5, 6, 7, is 101 in binary, which is 5" style="display: block; width: 90%; margin: 2em auto;"/>
<p>Every nonzero syndrome names a position, so Hamming codes waste none of
their $2^r$ syndromes. They are <em>perfect</em>: the spheres of radius $1$
around the codewords exactly fill the space of $n$-bit words, which the
sphere-packing bound $2^n / (n + 1)$ shows no code correcting one error can
beat. The price is that two errors are miscorrected: the syndrome then
names some third position, and decoding makes things worse.</p>

<h3 id="alternative-intuition">Alternative Intuition</h3>
<p>Hamming$(7, 4)$ fits in three overlapping circles. Each circle is one
parity check: circle $1$ holds positions $1, 3, 5, 7$, circle $2$ holds
$2, 3, 6, 7$ and circle $4$ holds $4, 5, 6, 7$. The seven regions of the
diagram are the seven positions. The four data bits go in the overlaps, and
each parity bit is chosen so that its circle holds an even number of $1$s. A
single flipped bit spoils the circles it lies in and no others, and each
region lies in a different set of circles. So the failing circles point to
one region. Here circles $1$ and $4$ fail and circle $2$ passes, and the
only region inside $1$ and $4$ but outside $2$ is position $5$. That is the
syndrome $101$, read off a picture:</p>
<img src="img/circles.svg" alt="three overlapping circles for checks 1, 2 and 4 with the received bits in their seven regions; position 5 holds the flipped bit; checks 1 and 4 count 3 ones and fail, check 2 counts 4 ones and passes, and the only region inside circles 1 and 4 but outside 2 is position 5" style="display: block; width: 75%; margin: 2em auto;"/>

<h3 id="one-more-parity-bit">One More Parity Bit</h3>
<p>Adding an overall parity bit over the whole codeword raises the minimum
distance to $4$ and gives <em>single error correction, double error
detection</em>. One error makes the overall parity odd, and the syndrome
locates it (a zero syndrome means the parity bit itself flipped). Two
errors leave the overall parity even but the syndrome nonzero, so the
decoder reports them instead of guessing. ECC memory uses exactly this:
$8$ check bits on each $64$-bit word, a $(72, 64)$ code.</p>
<p>When errors come in bursts, or whole bytes are lost, one error per block
is not enough. <a href="../reed-solomon/index.html">Reed-Solomon Codes</a>
work on bytes instead of bits and correct as many as half their check
symbols, and modern links use LDPC codes, whose decoding graphs work well only when their
<a href="../shortest-cycle/index.html">Shortest Cycle</a> is long.</p>
<p>The demo's code corrected every single-bit error in Hamming codes of
$3$ to $63$ bits, $23{,}800$ cases, with the syndrome naming the position
each time. The extended code corrected every single error and detected
every one of the $53{,}320$ double errors tried. Brute force over all
codewords found minimum distance $3$ for the $(7, 4)$ and $(15, 11)$ codes and
$4$ for the extended $(8, 4)$.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>encode(data, r) {                   # n = 2^r - 1 positions
  put the data bits in the positions that are not powers of two
  s <- XOR of the positions of the 1 bits
  for each j: set the parity bit at position 2^j to bit j of s   # now XOR = 0
}
decode(c) {
  s <- XOR of the positions of the 1 bits
  if s != 0: flip the bit at position s          # a single error
  return the bits at the non-power-of-two positions
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can enter data bits, see the codeword, and click any bits of
the received word to flip them. The decoder shows the syndrome and what it
does, with the plain code and with the extra parity bit.</p>
'''
demo_js = ESC + r'''

let hmRx = [], hmCw = [], hmData = [], hmR = 3;
function hmEncode() {
    const bits = document.getElementById('hmdata').value.replace(/[^01]/g, '').split('').map(Number), out = document.getElementById('hmout');
    hmR = 2; while (hammingParams(hmR).k < bits.length) hmR++;
    if (!bits.length || hmR > 6) { out.textContent = 'Enter 1 to 57 bits of 0s and 1s.'; return; }
    const k = hammingParams(hmR).k;
    hmData = bits.concat(new Array(k - bits.length).fill(0));
    hmCw = secdedEncode(hmData, hmR); hmRx = hmCw.slice(); hmDraw();
}
function hmFlip(i) { hmRx[i] ^= 1; hmDraw(); }
function hmDraw() {
    const n = hmCw.length - 1, cell = (b, i, row) => {
        const par = i === n ? 'overall' : ((i + 1) & i) === 0 ? 'parity' : 'data', changed = row === 'rx' && b !== hmCw[i];
        return '<span ' + (row === 'rx' ? 'onclick="hmFlip(' + i + ')" ' : '') + 'title="position ' + (i === n ? 'overall parity' : i + 1) + ', ' + par + '" style="display: inline-block; width: 1.4em; text-align: center; margin: 1px; border: 1px solid ' + (changed ? 'red' : par === 'data' ? 'var(--input-border)' : 'var(--blue)') + '; cursor: ' + (row === 'rx' ? 'pointer' : 'default') + '; color: ' + (changed ? 'red' : 'inherit') + '">' + b + '</span>';
    };
    const plain = hammingDecode(hmRx.slice(0, n)), ext = secdedDecode(hmRx), flips = hmRx.reduce((s, b, i) => s + (b !== hmCw[i]), 0);
    const okPlain = plain.data.join() === hmData.join();
    document.getElementById('hmfig').innerHTML = 'sent: ' + hmCw.map((b, i) => cell(b, i, 'cw')).join('') + '<br/>received (click to flip): ' + hmRx.map((b, i) => cell(b, i, 'rx')).join('');
    document.getElementById('hmout').innerHTML = 'Hamming(' + n + ', ' + hammingParams(hmR).k + ') plus an overall parity bit; blue boxes are check bits. ' + flips + ' bit' + (flips === 1 ? '' : 's') + ' flipped.<br/>' +
        'Plain decoder: syndrome ' + plain.syndrome.toString(2).padStart(hmR, '0') + ' = ' + plain.syndrome + (plain.syndrome ? ', so it flips position ' + plain.syndrome : ', so it changes nothing') + '; the data comes out ' + (okPlain ? '<b>right</b>' : '<b>wrong</b>') + '.<br/>' +
        'With the extra parity bit: ' + (ext.status === 'ok' ? 'no error seen' : ext.status === 'corrected' ? 'one error, corrected' : 'two errors detected; it refuses to guess') + (ext.data ? ', data ' + (ext.data.join() === hmData.join() ? 'right' : 'wrong') : '') + '.';
}
'''
demo_html = r'''
<div id="demo">
  <label>data bits <input id="hmdata" size="20" value="1011"/></label>
  <button onClick="hmEncode()">Encode</button>
  <p id="hmfig" style="font-family: 'Source Code Pro', Menlo, monospace;"></p>
  <p id="hmout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1002/j.1538-7305.1950.tb00463.x">Error Detecting and Error Correcting Codes</a> - Hamming (1950).</li>',
 '<li>The Theory of Error-Correcting Codes - MacWilliams and Sloane (1977), chapter 1, Hamming codes and the sphere-packing bound.</li>',
]
page('hamming-codes/index.html', 'Hamming Codes', body, 'cores/hamming-codes.js', demo_js, demo_html, 'hmEncode(); hmFlip(4);', further)
