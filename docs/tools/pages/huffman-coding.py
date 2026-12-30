import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>In Morse code an E is a single dot, while a Q takes four signs. Its
designers knew that common letters should be short. But how short
exactly, and is there a code that no other can beat?</p>
<p>There is, and Huffman coding finds it. It gives every symbol a string
of bits so that frequent symbols get short strings, no string is the
start of another, and the total length of the encoded text is as small
as any such code can make it. David Huffman found it in 1951 as a term
paper, improving on the method his professor, Robert Fano, had
published. It is still the last stage of DEFLATE, the compression in
zip, gzip and PNG, and of JPEG. I'm fond of it because the optimal code
comes from a greedy rule that looks too simple to be right: merge the
two rarest things.</p>

<h3 id="prefix-codes-are-trees">Prefix Codes Are Trees</h3>
<p>A code in which no codeword is a prefix of another can be decoded
without separators: read bits until they spell a codeword, output its
symbol, start again. Such a code is a binary tree with the symbols at
the leaves, where a left edge means $0$ and a right edge $1$. A symbol's
codeword is its path from the root, so its length is the leaf's depth,
and the encoded text has
$$ \sum_{\text{symbols } s} w_s \cdot \text{depth}(s) $$
bits, where $w_s$ counts how often $s$ occurs. The best code is the tree
that makes this sum smallest. For "abracadabra", $a$ occurs $5$ times,
$b$ and $r$ twice, $c$ and $d$ once:</p>
<img src="img/tree.svg" alt="the Huffman tree of abracadabra: a has code 0, and b, r, c, d have three-bit codes, 23 bits in total" style="display: block; width: 60%; margin: 2em auto;"/>

<h3 id="merge-the-two-lightest">Merge the Two Lightest</h3>
<p>Start with one single-leaf tree per symbol, weighted by its count.
Repeatedly take the two lightest trees and make them the children of a
new root whose weight is their sum. After $n - 1$ merges one tree is
left, and it is optimal. Each merge adds one bit to every symbol below
it, at a cost of the merged weight, so the total cost is the sum of the
weights of all the merges.</p>
<p>In "abracadabra", $c$ and $d$ merge into a tree of weight $2$, then $b$
and $r$ into one of $4$. Those two make $6$, and with the five $a$'s
$11$. The merges add up to $2 + 4 + 6 + 11 = 23$ bits, the length of the
encoded word.</p>
<p>Two facts make the greedy rule safe. Some optimal tree has the two
rarest symbols as sibling leaves at the bottom, since swapping a rarer
symbol deeper can only lower the cost. And merging those two into one
symbol of their combined weight turns the problem into the same problem
with $n - 1$ symbols, whose cost differs by exactly that weight. With a
priority queue the algorithm takes $O(n \log n)$; when the weights come
already sorted, two plain queues suffice, because the merged weights are
produced in increasing order, and it takes $O(n)$.</p>

<h3 id="how-close-to-the-entropy">How Close to the Entropy</h3>
<p>Shannon's entropy $H = \sum_s w_s \log_2(N / w_s)$ bits, for a text of
$N$ symbols, is a lower bound for any code that encodes symbols one at a
time, and Huffman's code is within one bit per symbol of it: $H \le L <
H + N$. "abracadabra" takes $23$ bits against an entropy of $22.4$ and
$88$ bits in ASCII. The extra fraction of a bit per symbol is the price
of whole-bit codewords, which is what arithmetic coding and asymmetric
numeral systems avoid. DEFLATE keeps Huffman's tree but sends only the
codeword lengths: with a <em>canonical</em> code, the lengths alone fix
the codewords.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>huffman(weights) {
  Q <- priority queue of single-leaf trees, by weight
  while Q has more than one tree {
    a <- pop lightest; b <- pop lightest
    push a new tree with children a, b and weight w(a) + w(b)
  }
  return the last tree        # codeword = path from the root, 0 left, 1 right
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Type a text to see its Huffman tree and code, and step through the
merges. The two trees about to be merged are blue and the new tree
red.</p>
'''
demo_js = ESC + r'''

const HF_CODE = ['put one single-leaf tree per symbol in a priority queue', 'while more than one tree: take the two lightest', '  merge them under a new root of their total weight', 'the last tree is the code: 0 left, 1 right'];
let hfPlayer = null;
function hfLayout(t, depth, out, next) {           // leaves left to right; returns the next free column
    if ('sym' in t) { out.set(t, [next, depth]); return next + 1; }
    next = hfLayout(t.left, depth + 1, out, next);
    next = hfLayout(t.right, depth + 1, out, next);
    out.set(t, [(out.get(t.left)[0] + out.get(t.right)[0]) / 2, depth]);
    return next;
}
function hfDrawForest(forest, picked) {
    const pos = new Map(); let col = 0, maxDepth = 0;
    forest.forEach(t => { col = hfLayout(t, 0, pos, col) + 0.4; });
    pos.forEach(([, d]) => { maxDepth = Math.max(maxDepth, d); });
    const DX = Math.min(60, 660 / Math.max(1, col)), DY = 54, X0 = 22, Y0 = 20, X = t => X0 + pos.get(t)[0] * DX, Y = t => Y0 + pos.get(t)[1] * DY;
    const W = X0 * 2 + col * DX, H = Y0 + maxDepth * DY + 40, hl = new Set(picked);
    let svg = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the forest of Huffman trees">';
    const draw = (t, colour) => {
        const c = hl.has(t) ? (picked.length === 1 ? 'red' : 'blue') : colour;
        if ('sym' in t) {
            svg += '<rect x="' + (X(t) - 14) + '" y="' + (Y(t) - 13) + '" width="28" height="26" fill="white" stroke="' + c + '" stroke-width="' + (c === 'black' ? 1 : 2.5) + '"/>';
            svg += '<text x="' + X(t) + '" y="' + (Y(t) + 1) + '" text-anchor="middle" font-size="14">' + escapeHtml(t.sym === ' ' ? '␣' : t.sym) + '</text><text x="' + X(t) + '" y="' + (Y(t) + 11) + '" text-anchor="middle" font-size="8" fill="gray">' + t.w + '</text>';
            return;
        }
        for (const k of [t.left, t.right]) svg += '<line x1="' + X(t) + '" y1="' + Y(t) + '" x2="' + X(k) + '" y2="' + Y(k) + '" stroke="#999999"/>';
        draw(t.left, c); draw(t.right, c);
        svg += '<circle cx="' + X(t) + '" cy="' + Y(t) + '" r="12" fill="white" stroke="' + c + '" stroke-width="' + (c === 'black' ? 1 : 2.5) + '"/><text x="' + X(t) + '" y="' + (Y(t) + 4) + '" text-anchor="middle" font-size="11">' + t.w + '</text>';
    };
    forest.forEach(t => draw(t, 'black'));
    return svg + '</svg>';
}
// the question before a step (player.js)
function hfAsk(f, g) {
    if (g.line !== 1) return null;
    const w = f.forest.map(t => t.w).sort((a, b) => a - b), n = w.length, pair = (i, j) => w[i] + ' and ' + w[j], right = pair(0, 1);
    const a = [...new Set([right, pair(0, Math.min(2, n - 1)), pair(0, n - 1), pair(n - 2, n - 1)])];
    if (a.length < 2) return null;
    a.push(...a.splice(0, n % a.length));        // so that the right one isn't always in the same place
    return { q: 'Which two trees are merged next?', a, right: a.indexOf(right), why: 'It is always the two lightest. They end up deepest, and get the longest codes.' };
}

function hfRun() {
    const text = document.getElementById('hftext').value;
    const out = document.getElementById('hfout');
    if (!text) { out.innerHTML = '<p>Type some text.</p>'; return; }
    const f = hfTop(frequencies(text)), { codes } = huffman(f);
    const bits = encodedBits(f, codes), H = entropyBits(f), n = [...f.values()].reduce((a, b) => a + b, 0);
    const rows = [...f].sort((a, b) => b[1] - a[1]).map(([c, w]) => '<tr><td>' + escapeHtml(c === ' ' ? '␣' : c) + '</td><td>' + w + '</td><td style="font-family: monospace;">' + codes.get(c) + '</td></tr>').join('');
    const enc = [...text].slice(0, 40).map(c => f.has(c) ? codes.get(c) : '').join(' ');
    out.innerHTML = '<p>' + n.toLocaleString() + ' symbols, ' + f.size + ' distinct' + (f.size < frequencies(text).size ? ' (the rarest merged into ¤ to keep the figure small)' : '') + ': <b>' + bits.toLocaleString() + ' bits</b> with this code, ' + (bits / n).toFixed(2) + ' per symbol, against an entropy of ' + (H / n).toFixed(2) + ' and ' + 8 * n + ' bits in ASCII.</p>' +
        '<table class="trace"><tr><th>symbol</th><th>count</th><th>code</th></tr>' + rows + '</table><p style="font-family: monospace; font-size: 0.75em; word-break: break-all;">' + enc + (text.length > 40 ? ' …' : '') + '</p>';
    if (!hfPlayer) hfPlayer = new Player(document.getElementById('hfplayer'), { code: HF_CODE, frames: [], draw: fr => hfDrawForest(fr.forest, fr.picked), ask: hfAsk });
    hfPlayer.load(huffmanSteps(f));
    hfPlayer.go(1e9);
}
function hfTop(f) {                                 // at most 14 symbols: the rest are counted as one
    if (f.size <= 14) return f;
    const sorted = [...f].sort((a, b) => b[1] - a[1]), top = new Map(sorted.slice(0, 13));
    top.set('¤', sorted.slice(13).reduce((s, x) => s + x[1], 0));
    return top;
}
'''
demo_html = r'''
<script src="../player.js"></script>
<div id="demo">
  <label>text <input type="text" id="hftext" value="abracadabra" size="40" oninput="hfRun()" /></label>
  <button onClick="document.getElementById('hftext').value = 'it was the best of times, it was the worst of times'; hfRun()">Dickens</button>
  <div id="hfplayer"></div>
  <div id="hfout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1109/JRPROC.1952.273898">A Method for the Construction of Minimum-Redundancy Codes</a> - Huffman (1952), the original paper.</li>',
 '<li><a rel="external" href="https://www.rfc-editor.org/rfc/rfc1951">RFC 1951: DEFLATE</a> - Huffman codes in zip, gzip and PNG, sent as canonical code lengths.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Canonical_Huffman_code">Canonical Huffman code</a> - Wikipedia, rebuilding the codewords from their lengths.</li>',
]
page('huffman-coding/index.html', 'Huffman Coding', body, 'cores/huffman-coding.js', demo_js, demo_html, 'hfRun();', further)
