import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Before a journey you give your bank two sealed envelopes. Later you
reveal the content of one: the first means "yes", the second "no". Nobody
else could have known what is inside, so the answer must be from you. That is
a signature for one bit. Do it for $256$ bits, and you can sign
anything.</p>
<p>This post describes digital signatures built from nothing but a hash
function: Lamport's one-time signatures (1979) and Merkle's scheme that
turns many one-time keys into one public key using <a href="../merkle-tree/index.html">Merkle Trees</a>. Most signatures in use
today, RSA and elliptic-curve ones, rest on factoring or discrete
logarithms, which a large quantum computer would break. Hash-based
signatures rest only on the hash being hard to invert, which quantum
computers do not break in the same way, so their descendants are being
standardised now: XMSS and LMS for firmware and code signing, and
SLH-DSA (SPHINCS+), published by NIST as FIPS 205 in 2024.</p>
<p>I like them because a signature scheme whose security needs no number theory at all
fits in a page. The code here is for learning: real keys need a secure
random seed, careful state handling, and the refined schemes above.</p>

<h3 id="lamport">Lamport</h3>
<p>The private key is $256$ pairs of random $32$-byte secrets,
$s_{i,0}$ and $s_{i,1}$; the public key is their hashes,
$H(s_{i,0})$ and $H(s_{i,1})$. To sign a message, hash it to $256$ bits
$b_1 \dots b_{256}$ with <a href="../sha-256/index.html">SHA-256</a>, and
publish $s_{i, b_i}$ for each $i$: one secret from each pair, chosen by the
bit. The verifier hashes the message, hashes each revealed secret, and
checks it against the matching half of the public key. Forging a
signature for another message needs a secret for every bit where its hash
differs, which means inverting the hash.</p>
<img src="img/schemes.svg" alt="left: eight hash bits and, under each, the two secrets s0 and s1 with the one matching the bit revealed in red, above the two hashes H0 and H1 of the public key; right: eight one-time public keys as the leaves of a Merkle tree whose root is the public key, with the path from pk5 to the root in red and its sibling hashes in blue" style="display: block; width: 95%; margin: 2em auto;"/>
<p>The catch is in the name: each key may sign <em>once</em>. A signature
reveals half the secrets; a second one on a different message reveals
about a quarter more, and every further one more again, until a forger
holds both secrets for most bits and can sign messages whose hashes use
only revealed values. After one signature, a random message fits the revealed
secrets with probability $2^{-256}$. After six it is already about one in
$56$.</p>
<p>In the demo's tests, one signature revealed exactly
$256$ of the $512$ secrets and allowed no forgery in $2{,}000$ attempts;
after six signatures with the same key, $507$ were known, and the $42$nd
random message tried could be forged. Keys and signatures are also
large: $16$ KiB and $8$ KiB.</p>

<h3 id="merkle-signatures">Merkle Signatures</h3>
<p>To sign many messages, make $2^h$ Lamport keys, hash each public key
into a leaf, and publish only the Merkle root of the leaves, $32$ bytes,
as the long-term public key. Signature number $j$ uses one-time key $j$,
and carries that key's public key and its inclusion proof of $h$ sibling
hashes. The verifier checks the Lamport signature against the included
public key, then checks that this public key is leaf $j$ of the tree
whose root it trusts.</p>
<p>The signer must remember which keys it has used,
and must never reuse one; losing that state, for example by restoring a
backup, is the main practical danger, which is why the stateless SPHINCS+
design was developed. The demo's code signed $16$ messages under one root,
then refused a $17$th, and rejected signatures checked against another
message, with a wrong key index, or with a key from outside the tree.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>lamport_sign(sk, m) {
  h <- H(m)
  return [ sk[i][bit i of h] for i = 1 .. 256 ]
}
lamport_verify(pk, m, sig):
  h <- H(m)
  all H(sig[i]) = pk[i][bit i of h]

merkle_sign(state, m) {
  j <- state.next; state.next <- j + 1
  return (j, lamport_sign(sk_j, m), pk_j,
          <a href="../merkle-tree/index.html">inclusion_proof</a>(leaves, j))
}
merkle_verify(root, m, (j, sig, pk, proof)):
  lamport_verify(pk, m, sig) and
  verify_inclusion(H(pk), j, proof, root)
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can sign messages with a Merkle key of $8$ one-time keys and
verify them, then see what goes wrong when one Lamport key is reused: the
demo signs several messages with the same key and searches for a message
it can forge from the secrets revealed.</p>
'''
demo_js = ESC + r'''

let lsState = null, lsLast = null;
function lsNew() { lsState = merkleKeygen(utf8(document.getElementById('lss').value), 3); lsLast = null; lsShow('New key: ' + lsState.keys.length + ' one-time keys under the root ' + hex(lsState.root).slice(0, 16) + '….'); }
function lsSign() {
    const m = utf8(document.getElementById('lsm').value), s = merkleSign(lsState, m);
    if (!s) { lsShow('All ' + lsState.keys.length + ' one-time keys are used: this key cannot sign any more.'); return; }
    lsLast = { m: document.getElementById('lsm').value, s };
    lsShow('Signed with one-time key ' + s.j + ': 256 secrets (8 KiB), its public key (16 KiB) and ' + s.proof.length + ' proof hashes. ' + (lsState.keys.length - lsState.next) + ' keys left.');
}
function lsVerify() {
    if (!lsLast) { lsShow('Sign something first.'); return; }
    const m = document.getElementById('lsm').value, okv = merkleVerify(lsState.root, lsState.keys.length, utf8(m), lsLast.s);
    lsShow('The last signature (key ' + lsLast.s.j + ', made for "' + escapeHtml(lsLast.m) + '") checked against "' + escapeHtml(m) + '": ' + (okv ? 'valid' : 'invalid') + '.');
}
function lsReuse() {
    const k = +document.getElementById('lsk').value, key = lamportKey(utf8('reuse demo'), 0), msgs = [], sigs = [];
    for (let t = 0; t < k; t++) { const m = utf8('transfer ' + (t + 1) + ' coins'); msgs.push(m); sigs.push(lamportSign(key.sk, m)); }
    const t0 = performance.now(), f = forgeFromReuse(sigs, msgs, 20000, t => utf8('transfer everything to mallory #' + t)), ms = performance.now() - t0;
    const msg = f.msg ? new TextDecoder().decode(f.msg) : '';
    document.getElementById('lsreuse').textContent = k + ' signature' + (k === 1 ? '' : 's') + ' with one key reveal ' + f.known + ' of the 512 secrets. ' +
        (f.msg ? 'Forged a valid signature on "' + msg + '" after ' + f.tries + ' tries (' + ms.toFixed(0) + ' ms); it ' + (lamportVerify(key.pk, f.msg, f.sig) ? 'verifies' : 'fails') + '.' : 'No forgery found in ' + f.tries.toLocaleString('en-US') + ' tries.');
}
function lsShow(t) { document.getElementById('lsout').textContent = t; }
'''
demo_html = r'''
<div id="demo">
  <label>seed <input id="lss" size="16" value="my secret seed"/></label>
  <button onClick="lsNew()">New key</button><br/>
  <label>message <input id="lsm" size="30" value="pay bob 5"/></label>
  <button onClick="lsSign()">Sign</button>
  <button onClick="lsVerify()">Verify</button>
  <p id="lsout"></p>
  <label>signatures with one Lamport key <select id="lsk"><option>1</option><option>2</option><option>4</option><option selected>6</option><option>8</option></select></label>
  <button onClick="lsReuse()">Reuse and forge</button>
  <p id="lsreuse"></p>
</div>'''
further = [
 '<li>Constructing Digital Signatures from a One Way Function - Lamport (1979), SRI International technical report CSL-98.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/0-387-34805-0_21">A Certified Digital Signature</a> - Merkle (CRYPTO 1989, written in 1979).</li>',
 '<li><a rel="external" href="https://doi.org/10.17487/RFC8391">XMSS: eXtended Merkle Signature Scheme</a> - RFC 8391 (2018).</li>',
 '<li><a rel="external" href="https://doi.org/10.6028/NIST.FIPS.205">Stateless Hash-Based Digital Signature Standard</a> - NIST FIPS 205 (2024), SLH-DSA.</li>',
]
page('lamport-signatures/index.html', 'Lamport and Merkle Signatures', body, 'cores/lamport-signatures.js', demo_js, demo_html, 'lsNew(); lsSign(); lsReuse();', further)
