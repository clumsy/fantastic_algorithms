import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You download a file in a million pieces from strangers. How do you check
each piece as it arrives? A list of a million hashes would be $32$ MB. With a
Merkle tree you need to trust just one hash of $32$ bytes, and each piece
comes with $20$ more to prove that it belongs.</p>
<p>This post describes Merkle trees: hash the items of a list, hash the
hashes in pairs, and so on up to a single root hash that commits to the
whole list. Anyone holding the root can then check that an item is in
the list from about $\log_2 n$ hashes, a proof a few hundred bytes long
even for millions of items, and can check that a later list only
appended to an earlier one. Ralph Merkle invented them in 1979 to sign
many messages with one public key. They are how Git and Mercurial
identify trees of files, how Bitcoin blocks commit to their
transactions, how BitTorrent and IPFS check downloaded pieces, how
databases such as Cassandra and Amazon's Dynamo find differences
between replicas, and, in Certificate Transparency, how every browser can verify
that a certificate was publicly logged.</p>
<p>I like them because a single
hash, $32$ bytes, ends up vouching for any one item of an unbounded list
at a cost of only $\log n$.</p>

<h3 id="the-tree">The Tree</h3>
<p>The code follows Certificate Transparency (RFC 6962, updated by RFC
9162), which pins down the details that ad hoc trees get wrong. Leaves
and inner nodes are hashed with different prefixes,
$\text{leaf}(d) = H(\texttt{0x00} \,\|\, d)$ and
$\text{node}(l, r) = H(\texttt{0x01} \,\|\, l \,\|\, r)$, with $H$ the
<a href="../sha-256/index.html">SHA-256</a> hash; without the prefixes, an
inner node's two child hashes could be presented as a $64$-byte leaf,
giving a second list with the same root.</p>
<p>A list of $n$ items is split at
$k$, the largest power of $2$ below $n$, rather than padded to a power of
$2$, so every size has exactly one tree and no item is duplicated:</p>
<img src="img/tree.svg" alt="a Merkle tree of seven leaves d0 to d6, split into the first four and the last three, the last three into two and one; the path from d4 to the root is red, and the three sibling hashes d5, d6 and the root of the first four leaves, which form the proof, are blue" style="display: block; width: 92%; margin: 2em auto;"/>

<h3 id="inclusion-proofs">Inclusion Proofs</h3>
<p>To prove that $d_4$ is in the list, send the hashes of the siblings
along its path to the root, here $d_5$, $d_6$ and the root of
$d_0, \dots, d_3$. The verifier hashes $d_4$, combines it with each
sibling in turn, on the left or the right as the index and tree size
dictate, and compares the result with the root it trusts.</p>
<p>Forging a
proof for a different item would mean finding a SHA-256 collision. The
proof has at most $\lceil \log_2 n \rceil$ hashes: $17$ for $100{,}000$
leaves, $544$ bytes.</p>

<h3 id="consistency-proofs">Consistency Proofs</h3>
<p>An append-only log publishes its root at each size. Given the old
root for $m$ leaves and the new root for $n$, a <em>consistency proof</em>
of $O(\log n)$ hashes shows that the first $m$ leaves are
unchanged: the verifier rebuilds both roots from the same set of
subtree hashes. Certificate Transparency monitors use this to catch a log
that rewrites history, and in the demo's tests every proof against a
rewritten prefix failed.</p>
<p>The tests also built the reference trees from RFC 6962's test inputs,
matched their published roots, checked the recursive construction
against an independent bottom-up one for every size up to $40$, verified
$1{,}640$ inclusion and consistency proofs, and rejected $4{,}026$ altered
ones: a changed leaf, a wrong index, a changed or a missing proof hash, and
rewritten history.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>root(d[0..n)) {
  if n = 1: return H(0x00 || d[0])
  k <- largest power of 2 below n
  return H(0x01 || root(d[0..k)) || root(d[k..n)))
}

proof(d[0..n), i) {        # leaf up
  if n = 1: return []
  k <- largest power of 2 below n
  if i < k: return proof(d[0..k), i) + [root(d[k..n))]
  else: return proof(d[k..n), i - k) + [root(d[0..k))]
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can edit the leaves, one per line, and pick one: the demo
draws the tree with the root, the proof for that leaf and the path it
recomputes, then checks the proof, and checks it again with a tampered
copy of the leaf.</p>
'''
demo_js = ESC + r'''

function mkRun() {
    const out = document.getElementById('mkout'), lines = document.getElementById('mkl').value.split('\n'), L = lines.map(utf8), n = L.length;
    const sel = document.getElementById('mki'), prev = +sel.value || 0;
    sel.innerHTML = lines.map((l, i) => '<option value="' + i + '">' + i + ': ' + escapeHtml(l.slice(0, 20)) + '</option>').join('');
    const i = Math.min(prev, n - 1); sel.value = i;
    if (n > 64) { out.textContent = 'At most 64 leaves for the drawing.'; return; }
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
        '<p>' + n + (n === 1 ? ' leaf' : ' leaves') + '; the proof for leaf ' + i + ' has ' + p.length + ' hash' + (p.length === 1 ? '' : 'es') + ' (blue) and recomputes the red path. It ' + (okp ? 'verifies' : 'does not verify') + '; with the leaf changed to "' + escapeHtml(lines[i]) + '!" it ' + (okb ? 'still verifies (!)' : 'fails') + '.</p>' +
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
  <label>leaf <select id="mki" onchange="mkRun()"><option value="4">4</option></select></label>
  <div id="mkout"></div>
</div>'''
further = [
 '<li>Secrecy, Authentication, and Public Key Systems - Merkle (1979), Stanford PhD thesis, with the hash tree.</li>',
 '<li><a rel="external" href="https://doi.org/10.17487/RFC6962">Certificate Transparency</a> - RFC 6962 (2013), the tree, its proofs and test data.</li>',
 '<li><a rel="external" href="https://doi.org/10.17487/RFC9162">Certificate Transparency Version 2.0</a> - RFC 9162 (2021), with the verification algorithms used here.</li>',
]
page('merkle-tree/index.html', 'Merkle Trees', body, 'cores/merkle-tree.js', demo_js, demo_html, 'mkRun();', further)
