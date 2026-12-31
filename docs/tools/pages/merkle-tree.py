import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You download a film in a million pieces from strangers. One of them sends you rubbish. How do you notice it, piece by piece, before you have the whole film? You could get a list with a million fingerprints first. But that is $32$ megabytes, and who tells you
that the list is right?</p>
<p>With a Merkle tree you need to trust only one fingerprint. With each piece come $20$ more numbers, and they prove that it belongs to the film.</p>
<p>Git finds with it which files have changed. Bitcoin packs its payments into it. Your browser uses it to check that a certificate has been shown to everybody. Ralph Merkle invented it in 1979.</p>
<p>I like it because a single small number can vouch for any piece of something huge.</p>

<h3 id="four-pieces">Four Pieces</h3>
<p>Take four pieces with the fingerprints $12, 47, 33$ and $80$. To join two fingerprints, multiply the first by $31$, add the second and keep the last two digits. Real ones are much longer, but it works in the same way.</p>
<p>Join them in pairs, and then the results:</p>
<table class="steps">
<thead><tr><th>left</th><th>right</th><th></th><th>joined</th></tr></thead>
<tbody>
<tr><td>12</td><td>47</td><td>419</td><td>19</td></tr>
<tr><td>33</td><td>80</td><td>1103</td><td>03</td></tr>
<tr><td>19</td><td>03</td><td>592</td><td class="result">92</td></tr>
</tbody>
</table>
<p>The $92$ stands for all four pieces. It is called the root. This is the one number that you get from somebody you trust.</p>
<p><b>Now a stranger sends you the third piece.</b> With it he sends $80$ and $19$. You compute the fingerprint of the piece yourself and get $33$. You join it with the $80$ and get $03$. You join the $19$ with that and get $92$. That is the root, so the piece is right.</p>
<p><b>And if it is a wrong one?</b> Its fingerprint is $34$, say. Then you get $34$ and in the end $23$. That isn't the root, so throw it away. You didn't need any of the other pieces for that.</p>

<h3 id="the-tree">The Tree</h3>
<p>With more pieces it goes on in the same way. In the picture there are seven. To check $d_4$ you need the three blue numbers, one from each level on the way up. The red ones you compute yourself:</p>
<img src="img/tree.svg" alt="a Merkle tree of seven leaves d0 to d6, split into the first four and the last three, the last three into two and one; the path from d4 to the root is red, and the three sibling hashes d5, d6 and the root of the first four leaves, which form the proof, are blue" style="display: block; width: 90%; margin: 2em auto;"/>
<p><b>How many do you need?</b> Each level has half as many as the one below. So for a thousand pieces it is $10$, and for a million $20$. In practice a fingerprint has $32$ bytes, so the proof for one piece of a million takes $640$ bytes.</p>
<p><b>What if the number isn't a power of two?</b> Split at the largest power of two that is smaller. Of seven pieces four go to the left and three to the right.</p>

<h3 id="inclusion-proofs">Why Can't Anybody Cheat?</h3>
<p>With our tiny fingerprints it would be easy. There are only a hundred of them, so you soon find another piece with $33$. Take <a href="../sha-256/index.html">SHA-256</a>, and nobody can do that. Whoever wants to pass off a wrong piece needs two different things with the
same fingerprint at some place in the tree. Nobody has ever found such a pair.</p>
<p>So the root fixes everything below it. If you change one letter in one piece, its fingerprint changes, then the one above it, and so on up to the root.</p>

<h3 id="what-you-can-do-with-it">What You Can Do with It</h3>
<p><b>Find what is different.</b> Two computers have the same million files, or nearly. They compare their roots. If these are equal, they are done. If not, they compare the two numbers below, and go on only where they differ. For one changed file that takes $20$ steps. Databases repair their
copies like this, and Git compares folders.</p>
<p><b>Prove that nothing was deleted.</b> A log grows by a line now and then, and each time it publishes its root. Can it secretly change an old line? It has to show you a few numbers from which you can build the old root and the new one. That works only if all the old lines are still
there. So your browser knows that no certificate is made in secret.</p>
<p><b>Sign many things at once.</b> Sign only the root. <a href="../lamport-signatures/index.html">Lamport and Merkle Signatures</a> do that.</p>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Mark what is a piece and what is a join.</b> Otherwise somebody can write two joined fingerprints into a file and claim that this is a piece. So put a $0$ in front of each piece and a $1$ in front of each pair before you take the fingerprint.</p>
<p><b>Don't fill up by copying.</b> If the number is odd, some programs use the last one twice. Then the lists $a, b, c$ and $a, b, c, c$ have the same root. Bitcoin once had this mistake.</p>
<p><b>Say how many pieces there are.</b> You need the number to know on which side to join.</p>
<p><b>Where does the root come from?</b> If the stranger also gives you the root, it proves nothing. Get it from somebody you trust.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># F is the fingerprint, SHA-256 for example
root(d) {                    # d: a list of pieces
  if d has one piece: return F(0, d[0])
  k <- largest power of 2 below its length
  return F(1, root(d[..k]), root(d[k..]))
}

# what goes with piece i, from the bottom up
proof(d, i) {
  if d has one piece: return nothing
  k <- largest power of 2 below its length
  if i &lt; k: return proof(d[..k], i), root(d[k..])
  else:     return proof(d[k..], i - k), root(d[..k])
}

check(piece, proof, root) {
  h <- F(0, piece)
  for p in proof {
    h <- F(1, h, p) or F(1, p, h)   # which side?
  }
  return h = root
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Change a line, and see which numbers change with it. Then choose a piece. The blue numbers are its proof, and the red ones you compute yourself.</p>
'''
demo_js = ESC + r'''

function mkRun() {
    const out = document.getElementById('mkout'), lines = document.getElementById('mkl').value.split('\n'), L = lines.map(utf8), n = L.length;
    const sel = document.getElementById('mki'), prev = +sel.value || 0;
    sel.innerHTML = lines.map((l, i) => '<option value="' + i + '">' + i + ': ' + escapeHtml(l.slice(0, 20)) + '</option>').join('');
    const i = Math.min(prev, n - 1); sel.value = i;
    if (n > 64) { out.textContent = 'At most 64 pieces, so that the tree fits.'; return; }
    const root = merkleRoot(L), p = inclusionProof(L, i), okp = verifyInclusion(L[i], i, n, p, root), bad = utf8(lines[i] + '!'), okb = verifyInclusion(bad, i, n, p, root);
    // layout: leaves by index along the bottom, inner nodes above the middle of their children, depth from the root
    const nodes = [], edges = [], inPath = new Set(), inProof = new Set();
    const build = (lo, hi, d) => { const id = lo + ',' + hi; if (hi - lo === 1) { nodes.push({ id, x: lo, d, leaf: true }); return lo; } const k = split(hi - lo), a = build(lo, lo + k, d + 1), b = build(lo + k, hi, d + 1), x = (a + b) / 2; nodes.push({ id, x, d, leaf: false }); edges.push([id, lo + ',' + (lo + k)], [id, (lo + k) + ',' + hi]); return x; };
    build(0, n, 0);
    const walk = (lo, hi) => { inPath.add(lo + ',' + hi); if (hi - lo === 1) return; const k = split(hi - lo); if (i < lo + k) { inProof.add((lo + k) + ',' + hi); walk(lo, lo + k); } else { inProof.add(lo + ',' + (lo + k)); walk(lo + k, hi); } };
    walk(0, n);
    const maxd = Math.max(...nodes.map(v => v.d)), W = 460, X = x => 20 + (n === 1 ? W / 2 : x * (W - 40) / (n - 1)), Y = (v) => v.leaf ? 40 + maxd * 50 : 20 + v.d * 50, pos = {};
    nodes.forEach(v => pos[v.id] = [X(v.x), Y(v)]);
    let svg = '<svg viewBox="0 0 ' + (W + 20) + ' ' + (70 + maxd * 50) + '" width="' + (W + 20) + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    edges.forEach(([a, b]) => { const on = inPath.has(a) && inPath.has(b); svg += '<line x1="' + pos[a][0] + '" y1="' + pos[a][1] + '" x2="' + pos[b][0] + '" y2="' + pos[b][1] + '" stroke="' + (on ? 'red' : 'gray') + '" stroke-width="' + (on ? 2 : 1) + '"/>'; });
    nodes.forEach(v => { const c = inPath.has(v.id) ? 'red' : inProof.has(v.id) ? 'blue' : 'gray'; svg += '<circle cx="' + pos[v.id][0] + '" cy="' + pos[v.id][1] + '" r="' + (v.leaf ? 5 : 4) + '" fill="' + (c === 'gray' ? 'none' : c) + '" stroke="' + c + '" stroke-width="1.5"/>'; });
    svg += '</svg>';
    out.innerHTML = svg + '<p style="font-family: monospace; font-size: 0.85em; word-break: break-all;">root ' + hex(root) + '</p>' +
        '<p>' + 'There ' + (n === 1 ? 'is 1 piece' : 'are ' + n + ' pieces') + '. The proof for piece ' + i + ' has ' + p.length + (p.length === 1 ? ' number' : ' numbers') + ' (blue), and with it you compute the red ones. The top number ' + (okp ? 'is right' : 'is wrong') + '. If the piece were "' + escapeHtml(lines[i]) + '!" it would ' + (okb ? 'still be right (!)' : 'be wrong') + '.</p>' +
        '<p style="font-family: monospace; font-size: 0.75em; word-break: break-all;">' + p.map(h => hex(h).slice(0, 16) + '…').join('<br/>') + '</p>';
}
'''
demo_html = r'''
<div id="demo">
  <textarea id="mkl" rows="7" cols="40" oninput="mkRun()">alice pays bob 5
bob pays carol 2
carol pays dave 1
dave pays alice 3
erin pays frank 7
frank pays erin 1
grace pays heidi 4</textarea><br/>
  <label>piece <select id="mki" onchange="mkRun()"><option value="4">4</option></select></label>
  <div id="mkout"></div>
</div>'''
further = [
 '<li>Secrecy, Authentication, and Public Key Systems - Merkle (1979), Stanford PhD thesis, with the hash tree.</li>',
 '<li><a rel="external" href="https://doi.org/10.17487/RFC6962">Certificate Transparency</a> - RFC 6962 (2013), the tree, its proofs and test data.</li>',
 '<li><a rel="external" href="https://doi.org/10.17487/RFC9162">Certificate Transparency Version 2.0</a> - RFC 9162 (2021), with the verification algorithms used here.</li>',
]
page('merkle-tree/index.html', 'Merkle Trees', body, 'cores/merkle-tree.js', demo_js, demo_html, 'mkRun();', further)
