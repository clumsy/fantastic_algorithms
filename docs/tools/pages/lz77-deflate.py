import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A song book prints the chorus once. After the second verse it says only
"chorus", and everybody knows where to look. LZ77 does this with any data:
whatever has occurred before is replaced by a note that says how far back it is
and how long.</p>
<p>This post describes LZ77 and DEFLATE, the compression inside zip,
gzip, PNG and HTTP's <code>Content-Encoding: gzip</code>. LZ77 replaces
each repeated stretch of bytes with a short instruction, "copy $L$ bytes
from $D$ bytes back". DEFLATE then codes the remaining literals and the copy instructions.</p>
<p>Jacob Ziv
and Abraham Lempel published the sliding-window method in 1977. Phil Katz
designed DEFLATE for PKZIP 2, released in 1993, and Peter Deutsch wrote it
down as RFC 1951 in 1996. Where <a href="../arithmetic-coding/index.html">Arithmetic Coding</a> or Huffman coding needs a model of symbol frequencies, LZ77 needs none: the data
it has already seen is the model.</p>
<p>I like it because a decoder that only
knows "append this byte" and "copy from earlier" is enough to undo a
compressor that runs everywhere.</p>

<h3 id="copies-from-the-past">Copies from the Past</h3>
<p>Walk through the input. At each position, look for the longest match
with something that started within the last $32$ KiB. If it is at least
$3$ bytes long, output the pair (length, distance) and skip ahead by the
length; otherwise output the byte itself as a literal. Decoding is simpler
still: literals are appended, and a pair copies bytes from distance
$D$ back, one at a time. The copy may overlap the bytes it is writing,
so a distance of $1$ with length $7$ repeats the last byte seven times:
run-length coding falls out for free:</p>
<img src="img/tokens.svg" alt="greedy LZ77 on two strings, one box per byte. abracadabra, abracadabra! becomes seven literals a b r a c a d, a copy (4, 7) of abra, two literals, and a copy (11, 13) of the whole abracadabra, then !. baaaaaaaa! becomes b, a, a copy (7, 1) that overlaps its own source, and !" style="display: block; width: 95%; margin: 2em auto;"/>
<p>Finding matches fast is the real work. The compressor hashes every
position's next three bytes and keeps, for each hash, a chain of earlier
positions with the same hash, newest first. A search follows the chain,
compares bytes, and gives up after a fixed number of candidates: $128$
here, between $4$ and $4{,}096$ in zlib's levels.</p>
<p><em>Lazy matching</em>
then checks whether starting one byte later would give a longer match.
If so, it emits one literal and takes the later match. Both choices trade
speed for size, which is all that a compressor's "level" sets.</p>

<h3 id="the-deflate-format">The DEFLATE Format</h3>
<p>A DEFLATE stream is a sequence of blocks. Each block is <em>stored</em>
(raw bytes, for data that does not compress), uses a <em>fixed</em> Huffman
code from the standard, or carries a <em>dynamic</em> code of its own.
Literals, the end-of-block marker and lengths share one alphabet of $286$
symbols. A length is a symbol for its range, such as $17$ to $18$, plus a
few extra bits for the exact value. Distances have a second alphabet of
$30$ symbols with extra bits in the same way, so frequent short lengths
and distances cost few bits and rare ones stay possible.</p>
<p>A dynamic block sends its two Huffman codes compactly. It sends only
the code <em>length</em> of each symbol, because a canonical code, with
shorter codewords first and equal lengths in symbol order, is fixed by its
lengths. The lengths themselves are run-length coded and Huffman coded
with a third, tiny code. Code lengths are limited to $15$ bits, which plain
Huffman does not guarantee, so the code lengths come from the
<em>package-merge</em> algorithm: the optimal prefix code under a length
limit.</p>
<p>The demo's code writes one dynamic block (or stored blocks when that is
smaller) and reads stored, fixed and dynamic blocks. Node's zlib read
everything it wrote, and it read everything zlib wrote at levels $1$, $6$
and $9$, on $120$ random, low-entropy, text-like and patterned inputs of
up to $20{,}000$ bytes. On text it comes within a fraction of a percent
of zlib's default level, which uses the same hash chains and lazy
matching: $20{,}000$ random common English words, $77{,}639$ bytes, shrank
to $20{,}443$.</p>

<h3 id="where-it-sits">Where It Sits</h3>
<p>LZ77 removes long-range repetition, and Huffman coding the tokens
removes the skew in what is left. Each has limits. The $32$ KiB window
forgets anything older, and whole-byte Huffman codes waste up to a bit on
very likely symbols. Newer formats change both parts. LZMA, in 7-Zip and
xz, keeps a window of megabytes and replaces Huffman by arithmetic coding
with context models. Zstandard uses large windows and asymmetric numeral
systems, a faster relative of arithmetic coding. Brotli adds a built-in
dictionary of common web text. For very large repetitions, such as
versions of the same file, <a href="../suffix-array/index.html">Suffix Arrays and LCP</a> or <a href="../burrows-wheeler/index.html">Burrows-Wheeler Transform</a> finds matches that a window never sees.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>lz77(data) {
  i <- 0
  while i < n {
    (len, dist) <- longest match at i among the hash chain of data[i..i+2]
    if len >= 3 and no longer match starts at i + 1 {
      emit (len, dist); insert positions i .. i+len-1 into the chains; i <- i + len
    } else { emit literal data[i]; insert i; i <- i + 1 }
  }
}
expand(tokens) {                    # the whole decoder, before Huffman
  for t in tokens:
    if t is a literal: append t
    else: repeat len times: append out[len(out) - dist]    # may overlap itself
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can compress a text with LZ77 and DEFLATE, see the tokens
that LZ77 found and the compressed size, and check that inflating the
stream gives back the original.</p>
'''
demo_js = ESC + r'''

function lzRun() {
    const s = document.getElementById('lztext').value, out = document.getElementById('lzout'), tokOut = document.getElementById('lztok');
    const data = bytesOf(s), t0 = performance.now(), r = deflate(data), back = inflate(r.bytes), ms = performance.now() - t0;
    const lits = r.tokens.filter(t => typeof t === 'number').length, copies = r.tokens.length - lits, copied = data.length - lits;
    out.innerHTML = data.length + ' bytes → ' + r.tokens.length + ' tokens (' + lits + ' literals, ' + copies + ' copies covering ' + copied + ' bytes) → <b>' + r.bytes.length + ' bytes</b> of DEFLATE' + (r.stored ? ' (stored: it did not compress)' : '') + ', ' + (data.length ? (100 * r.bytes.length / data.length).toFixed(1) : '0') + '% of the original. Inflating gives back the text ' + (new TextDecoder().decode(new Uint8Array(back)) === s ? 'exactly' : 'WRONGLY') + ' (' + ms.toFixed(1) + ' ms for both).';
    let html = '', shown = 0;
    for (const t of r.tokens) {
        if (shown++ > 400) { html += '…'; break; }
        if (typeof t === 'number') html += escapeHtml(t === 10 ? '↵' : String.fromCharCode(t));
        else html += '<span style="color: var(--link); font-size: 0.8em;">(' + t[0] + ',' + t[1] + ')</span>';
    }
    tokOut.innerHTML = html;
}
'''
demo_html = r'''
<div id="demo">
  <textarea id="lztext" rows="5" cols="60">Peter Piper picked a peck of pickled peppers. A peck of pickled peppers Peter Piper picked. If Peter Piper picked a peck of pickled peppers, where's the peck of pickled peppers Peter Piper picked?</textarea><br/>
  <button onClick="lzRun()">Deflate and inflate</button>
  <p id="lzout"></p>
  <p id="lztok" style="font-family: 'Source Code Pro', Menlo, monospace; font-size: 0.8em; word-break: break-all;"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1109/TIT.1977.1055714">A Universal Algorithm for Sequential Data Compression</a> - Ziv and Lempel (1977), LZ77.</li>',
 '<li><a rel="external" href="https://www.rfc-editor.org/rfc/rfc1951">RFC 1951: DEFLATE Compressed Data Format Specification version 1.3</a> - Deutsch (1996).</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/79147.79150">A Fast Algorithm for Optimal Length-Limited Huffman Codes</a> - Larmore and Hirschberg (1990), package-merge.</li>',
]
page('lz77-deflate/index.html', 'LZ77 and DEFLATE', body, 'cores/lz77-deflate.js', demo_js, demo_html, 'lzRun();', further)
