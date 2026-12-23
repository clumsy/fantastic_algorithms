import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Imagine a phone book that gives you anybody's number and doesn't
contain a single name. A Bloomier filter is such a book. It stores a
value for each key of a fixed set, but not the keys.</p>
<p>A Bloom filter answers
"is $x$ in the set?". A Bloomier filter answers "what is $x$'s
value?", in about $1.23$ cells per key, where a hash table needs room
for the keys too. Asking about a key outside the set returns either
"absent" or, with a small tunable probability, an arbitrary value.
I'm fond of it because the lookup is three reads and two XORs, and
the construction is a puzzle that solves itself in linear time.</p>

<h3 id="three-cells">Three Cells per Key</h3>
<p>Hash each key to three cells of an array $C$, one in each third.
The value of key $k$ is defined as the XOR of its three cells:
$$\text{get}(k) = C[h_0(k)] \oplus C[h_1(k)] \oplus C[h_2(k)].$$
Here are four names mapped to small numbers in $9$ cells. Key "cy"
hashes to cells $1$, $3$ and $7$ (blue):</p>
<img src="img/cells.svg" alt="nine cells; the three cells of cy XOR to its value 7" style="display: block; width: 80%; margin: 2em auto;"/>
<p>Nothing in the array says which cells belong to which key. Any
array where all four XOR equations hold works, and the job of the
construction is to find one.</p>

<h3 id="construction">Construction</h3>
<p>The construction is the <em>peeling</em> process from <a href="../xor-filter/index.html">Xor Filters</a>. Find a cell that
only one key uses, set that key aside together with the cell, and
repeat with the remaining keys. In the figure, cell $1$ belongs only to
"cy", then cell $2$ only to "di", then cell $3$ to "ann" (now that "cy"
is gone), and finally cell $0$ to "bob".</p>
<p>Then assign in reverse order. Each key's cell was free of every key
assigned before it, so setting that cell fixes the key's equation
without breaking any earlier one:</p>
<ul>
<li>"bob" owns cell $0$: $C[0] = 42 \oplus C[4] \oplus C[7] = 42$.</li>
<li>"ann" owns cell $3$: $C[3] = 31 \oplus C[0] \oplus C[6] = 53$.</li>
<li>"di" owns cell $2$: $C[2] = 99 \oplus C[4] \oplus C[6] = 99$.</li>
<li>"cy" owns cell $1$: $C[1] = 7 \oplus C[3] \oplus C[7] = 50$.</li>
</ul>
<p>With about $1.23n$ cells, random three-cell choices can be peeled
completely with high probability; if peeling gets stuck, rehash with a
new seed and try again.</p>

<h3 id="keys-outside">Keys Outside the Set</h3>
<p>A key that was never inserted still hashes to three cells and gets
their XOR, which is garbage. To tell garbage apart, store an $r$-bit
hash of each key next to its value, in the same XOR. On lookup,
compare the recovered check bits with the key's own: a member always
matches, a non-member matches with probability $2^{-r}$. The demo uses
$32$-bit cells, $24$ bits of value and $8$ check bits. On $100{,}000$
non-members of a $20{,}000$-key filter, $0.40\%$ got a value,
against $1/256 = 0.39\%$ expected, at $39.4$ bits per key.</p>
<p>With $r$ check bits and no value, a Bloomier filter is exactly an
XOR filter. With values and no check bits, it is a <em>static
function</em> (also called a retrieval structure), used for example to
map keys to indexes in minimal perfect hashing.</p>

<h3 id="updating-values">Updating Values</h3>
<p>The XOR layout above cannot change a value later, because every
cell can be shared by several keys. The original paper by Chazelle,
Kilian, Rubinfeld and Tal adds one indirection. The cells encode, for
each key, <em>which</em> of its three cells it owns (a number from $0$
to $2$, which needs only $2$ bits per cell), and the values live in a
separate array indexed by that cell. Each key then has a private
value slot, and its value can be changed in $O(1)$ for as long as the
key set stays the same.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>build(map) {
  repeat with new hash seeds {
    let order = peel(keys)                # list of (key, owned cell)
    if order is incomplete then continue
    for (k, s) in reverse(order) {
      C[s] <- 0
      C[s] <- (check(k) | map[k]) ^ C[h0(k)] ^ C[h1(k)] ^ C[h2(k)]
    }
    return C
  }
}

get(k) {
  let x = C[h0(k)] ^ C[h1(k)] ^ C[h2(k)]
  if top bits of x = check(k) then return low bits of x
  return absent
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can edit the key-value pairs, build the filter and query
any key. Values are integers below $2^{24}$.</p>
'''
demo_js = ESC + r'''

let bf = null, bfMap = null;
function bfBuild() {
    bfMap = new Map();
    const bad = [];
    document.getElementById('bfpairs').value.split(/[\n,]+/).map(s => s.trim()).filter(Boolean).forEach(line => {
        const m = line.match(/^(.+?)\s*[=:]\s*(\d+)$/);
        if (m && +m[2] < (1 << 24)) bfMap.set(m[1], +m[2]); else bad.push(line);
    });
    if (!bfMap.size) { document.getElementById('bfinfo').innerHTML = '<p>no valid key=value pairs</p>'; bf = null; return; }
    bf = Bloomier.build(bfMap);
    let wrong = 0; for (let i = 0; i < 10000; i++) if (bf.get('\u0001probe' + i) !== null) wrong++;
    document.getElementById('bfinfo').innerHTML = '<p>' + bfMap.size + ' keys in ' + bf.cells.length + ' cells of 32 bits (' + (32 * bf.cells.length / bfMap.size).toFixed(1) +
        ' bits per key; the cell count includes a constant 32 that dominates for small sets), seed ' + bf.seed + '. ' + wrong + ' of 10,000 random non-members got a value.' +
        (bad.length ? ' Skipped: ' + escapeHtml(bad.join(', ')) + '.' : '') + '</p>';
    bfQuery();
}
function bfQuery() {
    if (!bf) return;
    const k = document.getElementById('bfkey').value, v = bf.get(k), [a, b, c] = bf.slots(k);
    document.getElementById('bfout').innerHTML = '<p>get(' + escapeHtml(k) + ') reads cells ' + a + ', ' + b + ', ' + c + ' → <b>' + (v === null ? 'absent' : v) + '</b>' +
        (bfMap.has(k) ? ' (stored value ' + bfMap.get(k) + ')' : ' (not in the set' + (v === null ? '' : '; this is a false positive') + ')') + '.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <textarea id="bfpairs" rows="4" cols="60">ann=31, bob=42, cy=7, di=99
eve=1000, fay=65535, gus=16777215, hal=0</textarea><br/>
  <button onClick="bfBuild()">Build</button>
  <div id="bfinfo"></div>
  <label>key <input type="text" id="bfkey" value="cy" size="12" oninput="bfQuery()" /></label>
  <div id="bfout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://www.cs.princeton.edu/~chazelle/pubs/soda-rev04.pdf">The Bloomier Filter: An Efficient Data Structure for Static Support Lookup Tables</a> - Chazelle, Kilian, Rubinfeld and Tal (SODA 2004), the original paper.</li>',
 '<li><a rel="external" href="https://arxiv.org/abs/0807.0928">Bloomier Filters: A Second Look</a> - Charles and Chellapilla (ESA 2008), a simpler construction with the peeling approach used here.</li>',
 '<li><a rel="external" href="https://arxiv.org/abs/1912.08258">Xor Filters: Faster and Smaller Than Bloom and Cuckoo Filters</a> - Graf and Lemire (2020), the same structure as a membership filter.</li>',
]
page('bloomier-filter/index.html', 'Bloomier Filters', body, 'cores/bloomier-filter.js', demo_js, demo_html, 'bfBuild();', further)
