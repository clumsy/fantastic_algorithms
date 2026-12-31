import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Before a journey you give your bank two sealed envelopes. A different secret number is in each. One is for "yes", the other for "no".</p>
<p>A month later the bank asks whether it should sell your shares. You send the number from the "yes" envelope. The clerk opens that envelope and compares. Nobody but you could have known the number, so the answer is from you.</p>
<p>That is a signature for a single yes or no. If you do it for $256$ of them, you can sign any letter, any contract and any program.</p>
<p>Leslie Lamport thought of it in 1979. For a long time it was only a curiosity, because other signatures are much shorter. But those would fall to a large quantum computer, and this one wouldn't. So its descendants became a standard in 2024.</p>
<p>I like it because there is no mathematics in it at all. You only need something that is easy to lock and hard to unlock.</p>

<h3 id="lamport">Signing Three Bits</h3>
<p>On a computer the envelope is a <a href="../sha-256/index.html">hash function</a>. It turns a number into another one, and nobody can find the way back. For this example our lock is much simpler: multiply the number by itself, and keep the last three digits. So $42$ becomes $1764$, and the lock shows $764$.</p>
<p>You want to sign three bits. For each bit choose two secret numbers, one for $0$ and one for $1$. Lock all six, and show the locked ones to everybody:</p>
<table class="steps">
<thead><tr><th></th><th>bit 1</th><th>bit 2</th><th>bit 3</th></tr></thead>
<tbody>
<tr><td>secret for 0</td><td>17</td><td>58</td><td>91</td></tr>
<tr><td>secret for 1</td><td>42</td><td>23</td><td>36</td></tr>
<tr><td>public for 0</td><td>289</td><td>364</td><td>281</td></tr>
<tr><td>public for 1</td><td>764</td><td>529</td><td>296</td></tr>
</tbody>
</table>
<p><b>Sign $101$.</b> For the first bit show the secret for $1$, for the second the one for $0$, for the third the one for $1$. So your signature is $42, 58, 36$.</p>
<p><b>Anyone can check it.</b> $42 \cdot 42 = 1764$, and $764$ is in the public row for $1$. $58 \cdot 58 = 3364$, and $364$ is in the row for $0$. $36 \cdot 36 = 1296$, and that fits too.</p>
<p><b>Nobody can change it.</b> To turn it into $111$, somebody would need the secret that belongs to $529$. You never showed that.</p>
<p><b>And for a long letter?</b> Hash the letter first. That gives $256$ bits, whatever its length, and you sign those. If a single comma changes, about half of the bits change.</p>

<h3 id="only-once">Only Once</h3>
<p>There is one rule that you must never break. Use every key only once.</p>
<p>Suppose that you also sign $110$ with the same key. Then you show $42, 23, 91$. Now everybody knows both secrets for bit $2$ and for bit $3$. So a thief can sign $100$ and $111$ in your name.</p>
<p>With $256$ bits it goes the same way, only more slowly. How likely is it that a thief can sign a random letter?</p>
<table class="steps">
<thead><tr><th>letters signed with one key</th><th>random letter can be forged</th></tr></thead>
<tbody>
<tr><td>1</td><td>never, in practice</td></tr>
<tr><td>2</td><td>1 in 10<sup>32</sup></td></tr>
<tr><td>4</td><td>1 in 15 million</td></tr>
<tr><td>6</td><td class="result">1 in 56</td></tr>
<tr><td>8</td><td class="result">1 in 3</td></tr>
</tbody>
</table>
<p>After six letters the thief changes the wording a little, again and again, and after about $56$ tries he has one that fits. The demo does that in front of your eyes.</p>

<h3 id="merkle-signatures">One Key for Many Letters</h3>
<p>If each key works only once, do you have to hand out a new one for each letter? No. Ralph Merkle found the answer.</p>
<p>Make a thousand keys in advance. Hash each public key, then hash the results in pairs, and those in pairs again, until a single number is left. This is a <a href="../merkle-tree/index.html">Merkle tree</a>. You publish only the number at the top. It has $32$ bytes.</p>
<img src="img/schemes.svg" alt="left: eight bits of a hash and under each the two secrets, with the one that is shown in red; right: eight keys at the bottom of a tree whose top is the public key; the way from key 5 to the top is red, and the hashes next to it are blue"/>
<p>For letter number $5$ you take key number $5$. You send the signature, this public key, and the blue hashes next to its way up. With them anyone can work out the top and compare. For a thousand keys that is ten hashes more.</p>
<p>When all keys are used up, it is over. So make enough of them.</p>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Never forget which keys are used.</b> That sounds easy. But restore your computer from a backup, and it believes that key $5$ is still new. This is the main danger in practice. The newest method, SPHINCS+, has so many keys that it can simply choose one by chance and needs no memory.</p>
<p><b>It takes room.</b> A signature has $8{,}192$ bytes, and the public key that goes with it another $16{,}384$. The usual signatures have $64$. Better versions show one secret for several bits at once and get down to a few thousand.</p>
<p><b>The secrets must be truly random.</b> If somebody can guess how you made them, he has them all.</p>
<p><b>Our small lock is only a toy.</b> With three digits a thief tries all numbers in a second. SHA-256 has $256$ bits, and trying them all would take longer than the universe exists.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on how long the signature has to last:</p>
<ul>
<li><b>Today, for nearly everything.</b> Ed25519. It is short and fast, and it rests on the same curve as <a href="../x25519/index.html">X25519</a>.</li>
<li><b>Software for a car or a satellite</b>, which must still be safe in twenty years. Take XMSS or LMS. They work like this post, and the few letters are easy to count.</li>
<li><b>Everything else that has to survive a quantum computer.</b> Take ML-DSA, which is shorter, or SLH-DSA, which trusts nothing but a hash function.</li>
</ul>
<p>Take a library in every case. The code here is for learning.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>make_key() {
  for each bit i of 256, for b in 0, 1:
    secret[i][b] <- a random number
    public[i][b] <- hash(secret[i][b])
}

sign(letter) {                  # only once!
  h <- hash(letter)
  return secret[i][bit i of h] for every i
}

check(letter, s) {
  h <- hash(letter)
  return hash(s[i]) = public[i][bit i of h]
         for every i
}

sign_many(letter) {             # with a tree
  j <- the next key that was never used
  return j, sign(letter) with key j,
         public key j, its way up the tree
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Sign a letter and check it. Then change one character and check again. You have eight keys, so the ninth letter gets no signature. Below that, sign several letters with the same key and watch the thief succeed.</p>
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
    document.getElementById('lsreuse').textContent = k + ' letter' + (k === 1 ? '' : 's') + ' signed with one key show ' + f.known + ' of the 512 secrets. ' +
        (f.msg ? 'The thief signed "' + msg + '" after ' + f.tries + ' tries (' + ms.toFixed(0) + ' ms), and the check says ' + (lamportVerify(key.pk, f.msg, f.sig) ? 'that it is from you' : 'no') + '.' : 'The thief found nothing in ' + f.tries.toLocaleString('en-US') + ' tries.');
}
function lsShow(t) { document.getElementById('lsout').textContent = t; }
'''
demo_html = r'''
<div id="demo">
  <label>seed <input id="lss" size="16" value="my secret seed"/></label>
  <button onClick="lsNew()">New key</button><br/>
  <label>letter <input id="lsm" size="30" value="pay bob 5"/></label>
  <button onClick="lsSign()">Sign</button>
  <button onClick="lsVerify()">Check</button>
  <p id="lsout"></p>
  <label>letters signed with one key <select id="lsk"><option>1</option><option>2</option><option>4</option><option selected>6</option><option>8</option></select></label>
  <button onClick="lsReuse()">Let the thief try</button>
  <p id="lsreuse"></p>
</div>'''
further = [
 '<li>Constructing Digital Signatures from a One Way Function - Lamport (1979), SRI International technical report CSL-98.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/0-387-34805-0_21">A Certified Digital Signature</a> - Merkle (CRYPTO 1989, written in 1979).</li>',
 '<li><a rel="external" href="https://doi.org/10.17487/RFC8391">XMSS: eXtended Merkle Signature Scheme</a> - RFC 8391 (2018).</li>',
 '<li><a rel="external" href="https://doi.org/10.6028/NIST.FIPS.205">Stateless Hash-Based Digital Signature Standard</a> - NIST FIPS 205 (2024), SLH-DSA.</li>',
]
page('lamport-signatures/index.html', 'Lamport and Merkle Signatures', body, 'cores/lamport-signatures.js', demo_js, demo_html, 'lsNew(); lsSign(); lsReuse();', further)
