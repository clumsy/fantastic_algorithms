import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>In Morse code an E is a single dot, and a Q takes four signs. Whoever thought of that knew that you save time if the common letters are short.</p>
<p>A computer usually gives every letter the same space, eight bits, whether it is an E or a Q. So a text could be much shorter. But how long should each letter be, exactly? And how do you know where one ends and the next begins, if they all have different lengths?</p>
<p>There is a simple answer, and it is the best one possible. You need slips of paper and glue.</p>
<p>It works in every zip file, in pictures on the web and in music. In most of them it is the last step before the file is written.</p>
<p>I like it because the rule sounds too simple to be right. Glue the two rarest things together, and go on.</p>

<h3 id="merge-the-two-lightest">Slips and Glue</h3>
<p>Take the word "abracadabra". There are five a, two b, two r, one c and one d. Write each letter on a slip, with the number of times it comes up. Then always glue the two smallest together and write their sum on them:</p>
<table class="steps words">
<thead><tr><th>slips</th><th>glue together</th><th>sum</th></tr></thead>
<tbody>
<tr><td>a 5, b 2, r 2, c 1, d 1</td><td>c and d</td><td>2</td></tr>
<tr><td>a 5, b 2, r 2, cd 2</td><td>b and r</td><td>4</td></tr>
<tr><td>a 5, cd 2, br 4</td><td>cd and br</td><td>6</td></tr>
<tr><td>a 5, cdbr 6</td><td>a and the rest</td><td>11</td></tr>
</tbody>
</table>
<p>Now everything hangs together. Turn it upside down, and you have a tree. At every fork write $0$ on the left branch and $1$ on the right one:</p>
<img src="img/tree.svg" alt="the tree for abracadabra: a hangs directly on the first fork with the code 0; c, d, b and r hang two forks further down with the codes 100, 101, 110 and 111"/>
<p>The way from the top to a letter is its code. The a gets $0$, a single bit. The c gets $100$. So the whole word is</p>
<p style="font-family: monospace;">0 110 111 0 100 0 101 0 110 111 0</p>
<p>Count the bits, and you get $23$. With eight bits for each letter it would be $88$.</p>

<h3 id="prefix-codes-are-trees">Where Does a Letter End?</h3>
<p>In the computer there are no gaps. It only sees $01101110100\ldots$ How can it read that?</p>
<p>It begins at the top of the tree and follows the bits. After $0$ it has arrived at a letter, the a. So it writes down a and begins at the top again. Then come $1$, $1$ and $0$, and it is at the b.</p>
<p>It always works, because the letters are only at the <em>ends</em> of the branches. <b>So no code is the beginning of another.</b> In Morse code that isn't so. An E is a dot, and an I is two dots. That's why you need a pause between the letters there.</p>

<h3 id="why-the-rarest-first">Why the Rarest First?</h3>
<p>Each time you glue, everything inside gets one bit longer. If you glue c and d, that costs two bits, one for the c and one for the d. If you glued a and b, it would cost seven.</p>
<p>Add up the sums in the table, $2 + 4 + 6 + 11$. That is $23$, exactly the length of the word. So the smaller the sums, the shorter the text.</p>
<p>What is glued first ends up deepest, and gets the longest code. So it should be what you need least often. And if in some tree a common letter were deeper than a rare one, you could swap the two and the text would get shorter. So the two rarest always belong at the very bottom.</p>

<h3 id="how-close-to-the-entropy">Can It Be Shorter Still?</h3>
<p>As long as each letter gets its own code of whole bits, no. That has been proved.</p>
<p>But whole bits are sometimes too coarse. If a letter makes up half of the text, one bit is just right for it. If it makes up ninety-nine of a hundred, one bit is far too much, yet there is nothing shorter. The <a href="../entropy/index.html">entropy</a> tells you what would be possible at all. For our word it is $22.4$ bits, and we have $23$. You never lose more than one bit for each letter.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>Shortening texts has two parts, and this is the second one:</p>
<ul>
<li><b>Whole words and sentences come up again.</b> First find those with <a href="../lz77-deflate/index.html">the song book method</a>. Then shorten what is left with this one. That is what zip does.</li>
<li><b>One letter is much more common than all others.</b> Then <a href="../arithmetic-coding/index.html">arithmetic coding</a> is better, because it can also give a letter a tenth of a bit.</li>
<li><b>You want both, short and fast.</b> Newer programs use <a href="../asymmetric-numeral-systems/index.html">coloured numbers</a>.</li>
<li><b>All letters come up equally often.</b> Then nothing helps, and all codes are the same length.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>You have to send the tree along.</b> Otherwise nobody can read the text. For a short word the tree is larger than what you save. In practice only the <em>lengths</em> of the codes are sent, and both sides give them out in the same order. That is enough.</p>
<p><b>Only one kind of letter.</b> With "aaaa" there is nothing to glue, and the code would be empty. Give the letter one bit anyway.</p>
<p><b>Two slips are equal.</b> Then you may take either. The tree looks different, but the text is just as long.</p>
<p><b>If one bit is wrong,</b> the reader takes a wrong turn, and what follows may be nonsense for a while. So larger files are checked piece by piece.</p>
<p>David Huffman found it in 1951 as a student. He could choose between an exam and a paper about the best code. He didn't know that his professor, Robert Fano, had been looking for it in vain. In books it is a prefix code.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>build(counts) {
  one slip for each letter, with its count
  while there is more than one slip {
    a <- the smallest slip, take it away
    b <- the smallest of the rest, take it away
    put back: a and b glued together,
      with the sum of their counts
  }
  return the last slip        # it is the tree
}

code of a letter = the way from the top to it,
    0 for left, 1 for right

read(bits, tree) {
  at <- the top of the tree
  for each bit {
    at <- left or right branch of at
    if at is a letter: write it; at <- the top
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Type a text and glue the slips step by step. The two that come next are blue, and the new one is red. Then type a word with ten times the same letter in it, and see what becomes of the others.</p>
'''
demo_js = ESC + r'''

const HF_CODE = ['one slip for each letter, with its count', 'while there is more than one: take the two smallest', '  glue them together and write their sum on them', 'the last one is the tree: 0 left, 1 right'];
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
    let svg = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the slips, glued together into trees">';
    const draw = (t, colour) => {
        const c = hl.has(t) ? (picked.length === 1 ? 'red' : 'blue') : colour;
        if ('sym' in t) {
            svg += '<rect x="' + (X(t) - 14) + '" y="' + (Y(t) - 13) + '" width="28" height="26" fill="white" stroke="' + c + '" stroke-width="' + (c === 'black' ? 1 : 2.5) + '"/>';
            svg += '<text x="' + X(t) + '" y="' + (Y(t) + 1) + '" text-anchor="middle" font-size="14">' + escapeHtml(t.sym === ' ' ? '␣' : t.sym) + '</text><text x="' + X(t) + '" y="' + (Y(t) + 11.5) + '" text-anchor="middle" font-size="10" fill="gray">' + t.w + '</text>';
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
    return { q: 'Which two are glued together next?', a, right: a.indexOf(right), why: 'It is always the two smallest. They end up deepest and get the longest codes.' };
}

function hfRun() {
    const text = document.getElementById('hftext').value;
    const out = document.getElementById('hfout');
    if (!text) { out.innerHTML = '<p>Type some text.</p>'; return; }
    const f = hfTop(frequencies(text)), { codes } = huffman(f);
    const bits = encodedBits(f, codes), H = entropyBits(f), n = [...f.values()].reduce((a, b) => a + b, 0);
    const rows = [...f].sort((a, b) => b[1] - a[1]).map(([c, w]) => '<tr><td>' + escapeHtml(c === ' ' ? '␣' : c) + '</td><td>' + w + '</td><td style="font-family: monospace;">' + codes.get(c) + '</td></tr>').join('');
    const enc = [...text].slice(0, 40).map(c => f.has(c) ? codes.get(c) : '').join(' ');
    out.innerHTML = '<p>' + n.toLocaleString() + (n === 1 ? ' letter' : ' letters') + ', and ' + f.size + (f.size === 1 ? ' kind' : ' different ones') + (f.size < frequencies(text).size ? ' (the rarest are taken together as ¤, so that the drawing stays small)' : '') + '. With these codes it takes <b>' + bits.toLocaleString() + ' bits</b> instead of ' + 8 * n + '. Less than ' + H.toFixed(1) + ' is impossible.</p>' +
        '<table class="trace"><tr><th>letter</th><th>how often</th><th>code</th></tr>' + rows + '</table><p style="font-family: monospace; font-size: 0.75em; word-break: break-all;">' + enc + (text.length > 40 ? ' …' : '') + '</p>';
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
