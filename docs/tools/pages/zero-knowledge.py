import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You want to log in somewhere. The usual way is to send your password. But then the other side knows it too, and so does everybody who breaks in there.</p>
<p>Can you prove that you know the password without saying it? Not even a small hint? It sounds impossible, and yet your computer does it many times a day.</p>
<p>In the same way you could prove that you are over eighteen without showing your birthday, or that you have enough money without saying how much. And a signature on a computer is such a proof too. It says "I know the secret key", and the key stays with you.</p>
<p>I like it because at the end the other side is completely sure and has learned nothing at all.</p>

<h3 id="two-balls">Two Balls</h3>
<p>You have a red ball and a green ball. Your friend is colour-blind and thinks they are the same. You want to convince him that they are different, but you don't want to tell him which one is red.</p>
<p>Give him both. He holds them behind his back, swaps them or doesn't, and shows them again. You say whether he swapped. You see it at once. Somebody who only pretends to see a difference has to guess:</p>
<table class="steps">
<thead><tr><th>round</th><th>he swapped</th><th>you say</th><th>chance to get here by luck</th></tr></thead>
<tbody>
<tr><td>1</td><td>yes</td><td>yes</td><td>1 in 2</td></tr>
<tr><td>2</td><td>no</td><td>no</td><td>1 in 4</td></tr>
<tr><td>3</td><td>no</td><td>no</td><td>1 in 8</td></tr>
<tr><td>10</td><td>…</td><td>…</td><td>1 in 1,024</td></tr>
<tr><td>20</td><td>…</td><td>…</td><td class="result">1 in 1,048,576</td></tr>
</tbody>
</table>
<p>After twenty rounds he believes you. And what does he know about the colours? Nothing. He only heard you say what he knew already, namely whether he had swapped.</p>

<h3 id="alternative-intuition">The Cave</h3>
<p>Here is the same with a secret word. A cave goes round in a ring. At the back there is a locked door that opens only if you know the word. Peggy knows it and wants to prove it to Victor.</p>
<p>She goes in by one of the two paths, and he doesn't see which. Then he comes to the mouth of the cave and shouts from which side she must come out. If she knows the word, she can always do it, through the door if necessary. If she doesn't, she is right only half the time.</p>
<img src="img/cave.svg" alt="a ring-shaped cave around a rock with one entrance at the bottom and a locked door at the top; Peggy has gone in by path A, and Victor, at the mouth, shouts come out of B; without the password she can obey only if she went in by B, a one-in-two chance per round" style="display: block; width: 70%; margin: 2em auto;"/>
<p>Every such proof goes like this, in three moves. <b>First you commit yourself, then comes a question, then you answer.</b> The order matters. If Peggy heard the shout before she went in, she wouldn't need the word.</p>

<h3 id="three-moves">With Numbers</h3>
<p>On a computer the cave is a <a href="../modular-inverse/index.html">clock</a>. Take one with $23$ hours, begin with $4$, and multiply by $4$ again and again:</p>
<p>$$4,\ 16,\ 18,\ 3,\ 12,\ 2,\ 8,\ 9,\ 13,\ 6,\ 1$$</p>
<p>After eleven numbers it begins anew. Peggy's secret is $7$. Everybody may know the seventh number of the list, which is $8$. With such a short list you can look it up. But if the numbers have six hundred digits, nobody finds the place any more.</p>
<p>Now she proves that she knows the $7$:</p>
<img src="img/protocol.svg" alt="Peggy, whose secret is 7, thinks of 5 and sends the fifth number, 12; Victor, who knows 8, asks 3; she answers 4, because 5 plus 3 times 7 is 26, and that is 4 on a clock with 11 hours; Victor checks that the fourth number of the list is 3, and 12 times 8 times 8 times 8 is 3 too"/>
<p>She thinks of a random number, $5$, and sends the fifth of the list, $12$. Victor asks a random question, $3$. She answers $5 + 3 \cdot 7 = 26$. The list repeats after eleven, so that is $4$.</p>
<p>Victor doesn't know the $5$ and the $7$, but he can check it. The fourth number of the list is $3$. And $12 \cdot 8 \cdot 8 \cdot 8$ is also $3$ on the clock. Multiplying takes you further down the list, so both ways must meet.</p>

<h3 id="why-it-convinces">Why Is He Sure?</h3>
<p>Suppose that Victor had asked $4$ and not $3$, after the same first message. Then her answer would have been $5 + 4 \cdot 7 = 33$, which is $0$. From $4$ to $0$ it is seven steps on a clock with eleven hours. That is her secret!</p>
<p>So whoever can answer two different questions can also calculate the secret. In other words, they know it. Somebody who doesn't know it can prepare for one question at most, and has to hope that it is the one that comes. With numbers of real size there are more questions than atoms on earth.</p>

<h3 id="why-it-reveals-nothing">Why Does He Learn Nothing?</h3>
<p>Imagine that Victor writes down the whole conversation, $12$, $3$, $4$, and shows it to a friend. Does that prove anything?</p>
<p>No. He could have made it up. He chooses the question $3$ and the answer $4$ first, and then calculates which first message fits. That is easy, and the result looks exactly like a real one. In the cave it would be a film in which both agreed on the shouts before.</p>
<p>So the conversation can't contain anything about the secret. Otherwise Victor could have found it out all alone. He is only convinced because he chose the question himself, <em>after</em> her first message.</p>

<h3 id="signatures-by-fiat-shamir">Signing Without Victor</h3>
<p>Victor does only one thing. He asks something that Peggy couldn't foresee. A <a href="../sha-256/index.html">hash</a> can do that too. She puts her first message and the text of a letter into the hash, and what comes out is the question.</p>
<p>She answers it and attaches both to the letter. Now everybody can check it, at any time, without asking her. If somebody changes one word of the letter, the question changes, and the answer no longer fits. That is a signature.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>Proofs like this come in different sizes:</p>
<ul>
<li><b>You want to sign something.</b> Take Ed25519. It is this proof on <a href="../x25519/index.html">a curve</a>, and every system has it.</li>
<li><b>You want to log in without a password.</b> Passkeys do it with such signatures.</li>
<li><b>You want to prove something complicated,</b> such as that a whole calculation is right. There are large toolkits for that, called SNARKs and STARKs.</li>
<li><b>You only trust hashes.</b> Then look at <a href="../lamport-signatures/index.html">Lamport's signatures</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>A new random number every time.</b> If Peggy uses her $5$ twice, she has answered two questions after the same first message, and everybody can calculate the $7$. That is how the key of the PlayStation 3 was found in 2010.</p>
<p><b>Put everything into the hash.</b> The first message, the public number and the text. If you leave one out, somebody can choose it afterwards to fit.</p>
<p><b>Don't write it yourself.</b> The code here is for learning. A stopwatch could tell something about the secret.</p>
<p>In books this is a zero-knowledge proof. Shafi Goldwasser, Silvio Micali and Charles Rackoff introduced the idea in the 1980s. The proof with numbers is from Claus Schnorr, 1989. The hash in place of Victor is the trick of Amos Fiat and Adi Shamir. The cave comes from a paper of 1989 with the title "How to Explain Zero-Knowledge Protocols to Your Children".</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># g to the power x is number x of the list
# q is how long the list is, y the public number

prove(secret) {
  r <- a random number below q
  send g^r                    # commit yourself
  receive the question c
  send r + c * secret, mod q
}

check(first, c, answer) {
  accept if g^answer = first * y^c
}

made_up() {                   # without the secret
  c, answer <- random
  first <- g^answer / y^c
}

sign(letter, secret) {
  r <- random; first <- g^r
  c <- hash(first, y, letter)
  return first, r + c * secret, mod q
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>You are Victor. Peggy has sent her first message, and you ask $0$ or $1$. She always has the right answer. Then play against somebody who doesn't know the secret and only guesses what you will ask. How long does it take until you catch them? Below that you can sign a letter with numbers of real size.</p>
'''
demo_js = ESC + r'''

const ZK_S = { p: 2039n, q: 1019n, g: 4n };
let zkKey = null, zkHonest = { x: 777n, y: modPow(4n, 777n, 2039n) }, zkPending = null, zkLog = [];
function zkNew(kind) {
    zkPending = kind === 'honest' ? Object.assign({ kind }, zkCommit(ZK_S)) : Object.assign({ kind }, zkSimulate(ZK_S, zkHonest.y, 2n));
    document.getElementById('zkstate').textContent = (kind === 'honest' ? 'Peggy' : 'The swindler') + ' has sent ' + zkPending.t + '. What do you ask?';
}
function zkChallengeBit(c) {
    if (!zkPending) zkNew('honest');
    const P = zkPending, cc = BigInt(c), s = P.kind === 'honest' ? zkRespond(ZK_S, zkHonest.x, P.r, cc) : P.s, pass = zkVerify(ZK_S, zkHonest.y, P.t, cc, s);
    zkLog.push((P.kind === 'honest' ? 'Peggy' : 'swindler') + ': question ' + c + ', answer ' + s + (pass ? ', right' : ', wrong'));
    const cheats = zkLog.filter(l => l.startsWith('swindler')), caught = cheats.filter(l => l.endsWith('wrong')).length;
    document.getElementById('zklog').textContent = zkLog.slice(-8).join('\n') + '\n' + (cheats.length ? 'You caught the swindler in ' + caught + ' of ' + cheats.length + (cheats.length === 1 ? ' round.' : ' rounds.') : '');
    zkNew(P.kind);
}
function zkSign() {
    if (!zkKey) zkKey = zkKeygen();
    const m = document.getElementById('zkmsg').value, sig = schnorrSign(ZK, zkKey.x, m), short = v => v.toString(16).slice(0, 16) + '…';
    document.getElementById('zksig').textContent = 'public number: ' + short(zkKey.y) + '\nsignature: ' + short(sig.t) + ', ' + short(sig.s) +
        '\n"' + m + '": ' + (schnorrVerify(ZK, zkKey.y, m, sig) ? 'the signature fits' : 'it does not fit') + '\n"' + m + '!": ' + (schnorrVerify(ZK, zkKey.y, m + '!', sig) ? 'the signature fits' : 'it does not fit, one sign has changed');
}
'''
demo_html = r'''
<div id="demo">
  <button onClick="zkNew('honest')">Peggy</button> <button onClick="zkNew('cheat')">A swindler</button>
  <span id="zkstate"></span> <button onClick="zkChallengeBit(0)">Ask 0</button> <button onClick="zkChallengeBit(1)">Ask 1</button>
  <pre id="zklog"></pre>
  letter <input id="zkmsg" value="pay 10 to Bob" size="24"/> <button onClick="zkSign()">Sign and check</button>
  <pre id="zksig" style="overflow-wrap: anywhere; white-space: pre-wrap;"></pre>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/BF00196725">Efficient Signature Generation by Smart Cards</a> - Schnorr (1991), Journal of Cryptology.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/3-540-47721-7_12">How to Prove Yourself: Practical Solutions to Identification and Signature Problems</a> - Fiat and Shamir (1987), CRYPTO \'86.</li>',
 '<li><a rel="external" href="https://doi.org/10.1137/0218012">The Knowledge Complexity of Interactive Proof Systems</a> - Goldwasser, Micali and Rackoff (1989), SIAM Journal on Computing.</li>',
 '<li><a rel="external" href="https://github.com/bitcoin/bips/blob/master/bip-0340.mediawiki">BIP 340: Schnorr Signatures for secp256k1</a> - Wuille, Nick and Ruffing (2020).</li>',
]
page('zero-knowledge/index.html', 'Zero-Knowledge Proofs and Schnorr Signatures', body, 'cores/zero-knowledge.js', demo_js, demo_html, 'zkNew("honest"); zkSign();', further)
