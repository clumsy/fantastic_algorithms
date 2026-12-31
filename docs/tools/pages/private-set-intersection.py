import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Two shops want to know which customers they share. Neither may show its list to the other. A third person whom both trust could compare the lists, but there is no such person.</p>
<p>It works without. You need two padlocks, and the fact that it makes no difference which one is put on first.</p>
<p>Your phone does something like this. It tells you when one of your passwords has turned up in a stolen list. But it doesn't tell the server your password, and the server doesn't give you the stolen list. A messenger finds out which of your friends use it, too. The good ones do it without reading your address book.</p>
<p>Catherine Meadows described the idea in 1986.</p>
<p>I like it because it sounds impossible until you see the two locks.</p>

<h3 id="commutative-blinding">Two Padlocks</h3>
<p>Alice knows Carol, Dave and Erin. Bob knows Dave, Frank and Erin. First give every name a number, by a rule that everybody knows. Say Carol is $2$, Dave is $4$, Erin is $9$ and Frank is $13$.</p>
<p>All calculations are done on a clock with $23$ hours. A lock is a power. Alice's secret is $3$, so she locks by taking the third power. Bob's secret is $5$.</p>
<p><b>First</b> Alice locks her numbers and sends them to Bob. He puts his lock on top and sends them back in the same order:</p>
<table class="steps">
<thead><tr><th></th><th>number</th><th>Alice's lock</th><th>and Bob's</th></tr></thead>
<tbody>
<tr><td>Carol</td><td>2</td><td>8</td><td>16</td></tr>
<tr><td>Dave</td><td>4</td><td>18</td><td class="result">3</td></tr>
<tr><td>Erin</td><td>9</td><td>16</td><td class="result">6</td></tr>
</tbody>
</table>
<p><b>Then</b> Bob locks his own numbers, mixes them, and sends them to Alice. She puts her lock on top:</p>
<table class="steps">
<thead><tr><th></th><th>number</th><th>Bob's lock</th><th>and Alice's</th></tr></thead>
<tbody>
<tr><td>Dave</td><td>4</td><td>12</td><td class="result">3</td></tr>
<tr><td>Frank</td><td>13</td><td>4</td><td>18</td></tr>
<tr><td>Erin</td><td>9</td><td>8</td><td class="result">6</td></tr>
</tbody>
</table>
<p>Alice compares the last columns. $3$ and $6$ are in both. In her own list they stand for Dave and Erin. <b>So these two are the common friends.</b> The $18$ fits nobody. She sees that Bob knows somebody else, but not whom.</p>
<img src="img/flow.svg" alt="Alice locks carol, dave and erin with her key, Bob locks dave, frank, erin and gus with his; with both locks on, dave and erin meet as the same value, and the others match nothing"/>

<h3 id="why-it-works">Why the Order Doesn't Matter</h3>
<p>First the third power and then the fifth, or first the fifth and then the third. Both make the fifteenth power. $4^{15}$ is $3$ on this clock, whoever began.</p>
<p><b>What does Bob see?</b> Only numbers with Alice's lock, such as $18$. He would like to know whether that is Dave. To test it he would have to lock Dave's number in the same way, and he doesn't know her secret. With a small clock he could try all secrets. With one of $600$ digits he can't. This is the same hard problem as in <a href="../diffie-hellman/index.html">Diffie-Hellman</a>.</p>
<p><b>What does Alice see?</b> Bob's numbers with his lock. She can add her own, but she can't take his away.</p>

<h3 id="why-hashes-are-not-enough">Why a Hash Isn't Enough</h3>
<p>There seems to be an easier way. Both <a href="../sha-256/index.html">hash</a> their names, and then compare the hashes. Nobody can turn a hash back into a name, can he?</p>
<p>He needn't. There are only so many phone numbers. He hashes all of them, which takes a few seconds, and makes a list. Then he looks up yours. In our test, five phone numbers were found at once among $10{,}000$.</p>
<p>So a hash protects only what nobody can guess. Names, numbers and e-mail addresses can be guessed. That is why a secret must be part of the calculation.</p>

<h3 id="only-the-number">Only How Many</h3>
<p>Sometimes even that is too much. A shop wants to know how many people saw its advertisement and then bought something. It mustn't learn who they are.</p>
<p>Then Bob does one more thing. He mixes Alice's numbers, too, before he sends them back. Now she still sees that two of them match. But she no longer knows which of her friends they are.</p>

<h3 id="cost-and-alternatives">What It Costs</h3>
<p>Every name is locked twice, and each lock takes about a thousandth of a second. For a thousand friends that is nothing. For a hundred million customers it takes a while, and you send a short message for each name. Two cases come up most often:</p>
<ul>
<li><b>Two lists of about the same size.</b> There are newer methods that use the slow locks only for the first hundred or so and then something much faster.</li>
<li><b>One very long list and a single name</b>, as with stolen passwords. Lock the long list once and hand it out. Often you send the first few letters of the hash as well, so that the other side needs to answer only with a small part.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Somebody can lie about his list.</b> If Bob puts all phone numbers of the country into it, he finds out whom Alice knows. The locks can't stop that. So limit how many names somebody may ask about, or let a third party sign the lists.</p>
<p><b>The answer itself says something.</b> If you compare with a list that has a single name, you know everything about that person.</p>
<p><b>Take new secrets every time.</b> Otherwise the other side can recognise the same names again.</p>
<p><b>Write names in the same way.</b> "Dave@example.com" and "dave@example.com" get different numbers. Agree on small letters first.</p>
<p>In books this is called private set intersection, or PSI, and to lock is to blind. The code here is for learning.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>common(A of Alice, B of Bob) {
  a <- Alice's secret, new each time
  b <- Bob's secret, new each time

  Alice sends: U <- number(x)^a for x in A
  Bob sends:   V <- u^b for u in U,
                    in the same order
               W <- number(y)^b for y in B,
                    mixed
  Alice:       S <- w^a for w in W
               for each i:
                 if V[i] is in S: output A[i]
}

number(x): hash x onto the clock

# only how many: Bob mixes V as well
</code></pre>

<h3 id="demo">Demo</h3>
<p>Write two address books. The page puts on both locks and shows what goes over the line. Below that you see what Alice finds out. Take a name out on one side and look again.</p>
'''
demo_js = ESC + r'''

function piRun() {
    const read = id => [...new Set(document.getElementById(id).value.split('\n').map(s => s.trim()).filter(Boolean))], A = read('pia'), B = read('pib'), out = document.getElementById('piout');
    if (!A.length || !B.length || A.length > 200 || B.length > 200) { out.textContent = 'Give each side 1 to 200 names.'; return; }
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
  <button onClick="piRun()">Compare without showing</button>
  <p id="piout" style="overflow-wrap: anywhere;"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1109/SP.1986.10022">A More Efficient Cryptographic Matchmaking Protocol for Use in the Absence of a Continuously Available Third Party</a> - Meadows (1986), IEEE Symposium on Security and Privacy.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/336992.337012">Enhancing Privacy and Trust in Electronic Communities</a> - Huberman, Franklin and Hogg (1999), ACM Conference on Electronic Commerce.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/2976749.2978381">Efficient Batched Oblivious PRF with Applications to Private Set Intersection</a> - Kolesnikov, Kumaresan, Rosulek and Trieu (2016), CCS.</li>',
]
page('private-set-intersection/index.html', 'Private Set Intersection', body, 'cores/private-set-intersection.js', demo_js, demo_html, 'piRun();', further)
