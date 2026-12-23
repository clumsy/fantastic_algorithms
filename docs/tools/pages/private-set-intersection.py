import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Two shops want to know how many customers they share. Neither may show its
list to the other. A third person they both trust would be a solution, but there
is none. It works without: with two padlocks, and the fact that it makes no
difference which one is put on first.</p>
<p>This post describes private set intersection: two parties each hold a set, such as contact lists, customer
lists or lists of compromised passwords, and want to find the items they have in common without showing each
other anything else. The protocol here, from Catherine Meadows (1986) and later Huberman, Franklin and Hogg (1999),
is built from the same commutative exponentiation as <a href="../diffie-hellman/index.html">Diffie-Hellman Key Exchange</a>.
Google's Password Checkup and Apple's password monitoring use protocols like it to check passwords against
breach lists, and Google's Private Join and Compute uses it to measure how many people who saw an ad bought
something, without either side handing over its list.</p>
<p>I like it because the obvious shortcut, comparing hashes, fails completely,
and one extra exponent fixes it.</p>

<h3 id="why-hashes-are-not-enough">Why Hashes Are Not Enough</h3>
<p>Exchanging $\text{SHA-256}(x)$ for every item seems private, since a hash cannot be inverted. But items like
phone numbers or email addresses come from a space small enough to enumerate. Hashing every phone number in an area
code takes seconds, and then every hash the other side sent can be looked up. The demo's tests recover five
phone numbers from their hashes with a dictionary of $10{,}000$. Hashing hides an item only when it cannot be
guessed; for real lists, a secret has to go into the computation.</p>

<h3 id="commutative-blinding">Commutative Blinding</h3>
<p>Map each item to an element $H(x)$ of a group where discrete logarithms are hard. Alice picks a secret exponent
$a$ and Bob a secret $b$. Alice sends $H(x)^a$ for each of her items. Bob raises each of those to $b$ and sends
back $H(x)^{ab}$, in the same order, together with $H(y)^b$ for each of his own items, shuffled. Alice raises
Bob's values to $a$, getting $H(y)^{ba}$, and since $H(x)^{ab} = H(y)^{ba}$ exactly when $x = y$, the matches are the
common items:</p>
<img src="img/flow.svg" alt="Alice blinds her items carol, dave and erin with her exponent a, Bob blinds dave, frank, erin and gus with b; after both exponents are applied, dave and erin meet as the same value, and the others match nothing" style="display: block; width: 85%; margin: 2em auto;"/>
<p>Bob sees only $H(x)^a$, which without $a$ cannot be compared with hashes of guesses: checking whether
$H(x)^a$ comes from a guessed $x$ is the decisional Diffie-Hellman problem. Alice sees $H(y)^b$ for Bob's items,
which she can raise to $a$ but not compare with anything except her own items. So Alice learns the intersection, Bob
learns only the size of Alice's set, and neither learns the other's other items.</p>
<p>If Bob also shuffles the doubly
blinded values, Alice learns only how many items match, the <em>cardinality</em>, which is what an advertiser
measuring a campaign wants.</p>

<h3 id="cost-and-alternatives">Cost and Alternatives</h3>
<p>Each item costs two exponentiations on each side, about a millisecond each with the short $256$-bit exponents
the code uses, and the messages are one group element per item. On elliptic curves the elements are $32$ bytes
and the protocol handles millions of items. Faster protocols replace most exponentiations by symmetric
cryptography, using <a href="../garbled-circuits/index.html">Garbled Circuits and Oblivious Transfer</a> extension to give one side a
pseudorandom function of its items keyed by the other side; and when one set is large and public-ish, as with a
breach list, the server can publish <a href="../bloom-filter/index.html">Bloom Filters</a> of its blinded items once.
All of these assume parties who follow the protocol. A party that lies about its set, putting in every phone number,
can only be stopped by limits outside the cryptography, such as rate limits or signed inputs.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>psi(X held by Alice, Y held by Bob) {
  a, b <- secret exponents
  Alice -> Bob:  U = [H(x)^a for x in X]
  Bob -> Alice:  V = [u^b for u in U]                 # same order as X
                 W = shuffle([H(y)^b for y in Y])
  Alice:         S = {w^a for w in W}
                 return [X[i] for i where V[i] in S]
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Type two contact lists, one item per line. The demo runs the protocol in a 2048-bit group, shows the blinded values
that cross the network, and the intersection Alice computes from them.</p>
'''
demo_js = ESC + r'''

function piRun() {
    const read = id => [...new Set(document.getElementById(id).value.split('\n').map(s => s.trim()).filter(Boolean))], A = read('pia'), B = read('pib'), out = document.getElementById('piout');
    if (!A.length || !B.length || A.length > 200 || B.length > 200) { out.textContent = 'Give each side 1 to 200 items.'; return; }
    const t0 = performance.now(), run = psiRun(A, B), ms = performance.now() - t0, sh = v => v.toString(16).slice(0, 14) + '…';
    out.innerHTML = [
        'Alice sends ' + A.length + ' values such as ' + run.messages.m1.slice(0, 2).map(sh).join(', ') + '; Bob cannot test them against guesses.',
        'Bob returns them raised to his exponent, and sends ' + B.length + (B.length === 1 ? ' blinded value' : ' blinded values') + ' of his own, shuffled: ' + run.messages.m3.slice(0, 2).map(sh).join(', ') + ', …',
        'Alice finds ' + run.common.length + ' common item' + (run.common.length === 1 ? '' : 's') + ': ' + (run.common.join(', ') || 'none') + '. (' + run.exponentiations + ' exponentiations, ' + ms.toFixed(0) + ' ms)',
        'Exchanging plain SHA-256 hashes instead would have shown Bob ' + naiveHashes(A).slice(0, 1).map(h => h.slice(0, 14) + '…') + ', which a dictionary of likely contacts reverses.'
    ].map(escapeHtml).join('<br/>');
}
'''
demo_html = r'''
<div id="demo">
  <div style="display: flex; gap: 1em; flex-wrap: wrap;">
    <label>Alice<br/><textarea id="pia" rows="6" cols="24">carol@example.com
dave@example.com
erin@example.com
+1 555 0134</textarea></label>
    <label>Bob<br/><textarea id="pib" rows="6" cols="24">dave@example.com
frank@example.com
+1 555 0134
gus@example.com
erin@example.com</textarea></label>
  </div>
  <button onClick="piRun()">Intersect privately</button>
  <p id="piout" style="overflow-wrap: anywhere;"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1109/SP.1986.10022">A More Efficient Cryptographic Matchmaking Protocol for Use in the Absence of a Continuously Available Third Party</a> - Meadows (1986), IEEE Symposium on Security and Privacy.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/336992.337012">Enhancing Privacy and Trust in Electronic Communities</a> - Huberman, Franklin and Hogg (1999), ACM Conference on Electronic Commerce.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/2976749.2978381">Efficient Batched Oblivious PRF with Applications to Private Set Intersection</a> - Kolesnikov, Kumaresan, Rosulek and Trieu (2016), CCS.</li>',
]
page('private-set-intersection/index.html', 'Private Set Intersection', body, 'cores/private-set-intersection.js', demo_js, demo_html, 'piRun();', further)
