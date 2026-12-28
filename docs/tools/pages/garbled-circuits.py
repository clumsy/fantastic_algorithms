import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Alice and Bob would like to know whether they like each other. If Alice says yes and Bob says no,
Bob should learn that the answer is no, and nothing else. What they need is the answer to
"you <em>and</em> I?", and not a word more.</p>
<p>Who could they ask? Nobody. They can work it out between them, with a few passwords and four
locked boxes.</p>
<p>The same works for any question about two secrets. Two millionaires can find out who is richer
without saying how rich they are. Two hospitals can compute statistics without showing each other
their patients.</p>
<p>Andrew Yao asked the question about the millionaires in 1982, and the method with the boxes is
his too. It is called a garbled circuit.</p>
<p>I like it because no third person has to be trusted. A hash function is enough, and a trick for
handing over a password.</p>

<h3 id="one-question-four-boxes">One Question, Four Boxes</h3>
<p>Three things can be yes or no here: what Alice says, what Bob says, and the answer. For each of
them Alice makes up two passwords:</p>
<table class="steps">
<thead><tr><th></th><th>no</th><th>yes</th></tr></thead>
<tbody>
<tr><td>Alice says</td><td>owl1</td><td>fox0</td></tr>
<tr><td>Bob says</td><td>ink0</td><td>tea1</td></tr>
<tr><td>the answer</td><td>sand</td><td>moon</td></tr>
</tbody>
</table>
<p>She picks them at random, so nobody else can tell what a password means. Then she takes four
boxes, one for each pair of answers. A box is locked with two passwords, and in it lies the password
for the answer:</p>
<img src="img/gate.svg" alt="four locked boxes: box 00 is locked with fox0 and ink0 and holds sand, box 01 with fox0 and tea1 and holds moon, box 10 with owl1 and ink0 and holds sand, box 11 with owl1 and tea1 and holds sand; Bob opens box 00" style="display: block; width: 80%; margin: 2em auto;"/>
<p><b>Alice likes Bob.</b> She gives him the four boxes and her password for yes, fox0. He doesn't
know whether fox0 means yes or no.</p>
<p><b>Bob doesn't like Alice.</b> He needs the password for his no, ink0. The next section shows how
he gets it without telling her. With fox0 and ink0 he can open one box and no other, and he finds
sand.</p>
<p>Now Alice says that moon means yes and sand means no. So the answer is no.</p>
<p><b>What does Bob know?</b> With owl1 he would have found sand as well. So he still can't tell what
Alice said. Alice said yes herself, so the no tells her what Bob said. No method can avoid that,
because it follows from the answer.</p>
<p><b>Which box is his?</b> The digits at the end tell him. The two passwords of a pair always end in
different digits, and chance decides which one gets the $0$. The boxes are sorted by these digits.
Bob's passwords end in $0$ and $0$, so he opens box $00$. That says nothing about yes and no.</p>

<h3 id="oblivious-transfer">Oblivious Transfer</h3>
<p>How does Bob get ink0? If he asks for it, Alice knows what he says. If she gives him both
passwords, he can open a second box. With tea1 he finds moon, and then he knows that she said yes.</p>
<p>So he must get exactly one of the two, and she must not learn which. This is called oblivious
transfer. It sounds impossible, but a few messages are enough. Calculate on a clock with $23$ hours,
as in <a href="../diffie-hellman/index.html">Diffie-Hellman Key Exchange</a>, and take powers of $5$:</p>
<ul>
<li>Alice picks a secret number, $6$. On the clock $5^6$ is $8$, and she sends the $8$.</li>
<li>Bob picks a secret number too, $3$. On the clock $5^3$ is $10$. He wants the first password, so he
sends the $10$ as it is. For the second one he would multiply it by Alice's $8$ and send $11$.</li>
<li>Alice makes two keys from the $10$. The first is $10^6$, which is $6$. For the second she divides by
her $8$ before. On the clock $10 / 8$ is $7$, and $7^6$ is $4$. She locks ink0 with the key $6$ and tea1
with the key $4$, and sends both.</li>
<li>Bob computes $8^3$, with Alice's $8$ and his own $3$. That is $6$, and it opens the first.</li>
</ul>
<p>If Bob sends $11$, Alice's keys are $9$ and $6$. Bob's key is still $6$, and now it opens the second. So it
always fits the one he wants.</p>
<p><b>What does Alice see?</b> One number from $1$ to $22$. Each of them comes up equally often, whichever
password Bob wants. So it tells her nothing.</p>
<p><b>Why can't Bob open both?</b> For the other key he would need Alice's secret $6$, and he has only seen
the $8$. With $23$ hours he could try all the powers. With a prime of $617$ digits nobody can.</p>
<p>Tung Chou and Claudio Orlandi published this version in 2015. In letters, Alice sends $A = g^a$, and
Bob sends $B = g^k$ or $B = A g^k$. The keys are made from $B^a$ and $(B/A)^a$, and Bob knows $A^k$.</p>

<h3 id="who-is-richer">Who Is Richer?</h3>
<p>Now for the millionaires. Alice has $2$ million and Bob has $1$. In binary these are $10$ and $01$.
Go through the digits from the right, and keep track of whether Alice is ahead:</p>
<table class="steps">
<thead><tr><th>digit</th><th>Alice</th><th>Bob</th><th>Alice ahead?</th></tr></thead>
<tbody>
<tr><td>ones</td><td>0</td><td>1</td><td>no</td></tr>
<tr><td>twos</td><td>1</td><td>0</td><td class="result">yes</td></tr>
</tbody>
</table>
<p>She is ahead if her digit is $1$ and his is $0$. She is also ahead if the digits are equal and she
was ahead before. All of these are small questions with yes or no, and each one gets four boxes of its
own. For two digits there are five such questions.</p>
<p><b>From box to box.</b> What Bob finds in one box is a password that he needs for a later one. So he goes
from question to question, and always has one password for each thing. Nobody tells him what those in the
middle mean. Only for the last one does Alice say which is the yes.</p>
<p>A small question is called a gate, and all of them together are a circuit. Whatever a computer can work
out from inputs of a fixed size, you can write as a circuit.</p>

<h3 id="how-to-lock-a-box">How to Lock a Box</h3>
<p>A real password is $128$ random bits. To lock a box, put its two passwords and the number of the gate
into a hash function. What comes out looks random. Wherever it has a $1$, flip the bit of the message. This
is called XOR. With only four bits:</p>
<table class="steps">
<thead><tr><th></th><th>locking</th><th>opening</th></tr></thead>
<tbody>
<tr><td>start with</td><td>1010</td><td>1100</td></tr>
<tr><td>hash</td><td>0110</td><td>0110</td></tr>
<tr><td>result</td><td class="result">1100</td><td class="result">1010</td></tr>
</tbody>
</table>
<p>Doing the same thing twice brings the message back. If you don't have both passwords, you don't know the
hash, and the box looks like random bits.</p>

<h3 id="what-it-costs">What It Costs</h3>
<p>The demo compares two numbers of $16$ bits. That takes $61$ gates with four boxes each, which is
$3{,}904$ bytes. Bob opens $61$ boxes, and he fetches $16$ passwords in secret, one for each of his bits. To add
the numbers you need $77$ gates. In general, $G$ gates need $4G$ boxes, and Bob opens $G$ of them.</p>
<p><b>Real systems send much less.</b> With a trick called Free-XOR, gates that compute XOR need no boxes at all.
Another one, half-gates, gets by with two boxes for an AND. And from about $128$ secret transfers you can make
millions of others with nothing but hashing. So two parties can compare genomes in seconds.</p>
<p><b>What if someone cheats?</b> The version here is only safe if both follow the rules, however closely they
look at what they get. Alice could put something else into the boxes and ask a different question. Against that,
Bob can have her make many copies, and open some of them completely to check.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># a wire is anything that can be yes or no
# last(x) is the last bit of the password x
garble(circuit) {
  for each wire w:
    P[w][0], P[w][1] <- random passwords
                        with different last bits
  for each gate g with inputs a, b and output o:
    for x, y in {0, 1} {
      box <- last(P[a][x]), last(P[b][y])
      key <- H(P[a][x], P[b][y], g)
      T[g][box] <- P[o][g(x, y)] XOR key
    }
  send T, and last(P[w][0]) for every output w
}

# Bob has one password Q[w] for every input w
evaluate(T, Q) {
  for each gate g with inputs a, b and output o {
    box <- last(Q[a]), last(Q[b])
    Q[o] <- T[g][box] XOR H(Q[a], Q[b], g)
  }
  for every output w:
    print last(Q[w]) XOR last(P[w][0])
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>First the question from the beginning, with real passwords. Tick who says yes, and see which box Bob
can open. The passwords are new each time, and only their last digits are shown.</p>
<p>Below it, Alice and Bob compare or add two numbers.</p>
'''
demo_js = ESC + r'''
function yaLike() {
    const says = ['yala', 'yalb'].map(id => document.getElementById(id).checked ? 1 : 0);
    const gate = { wires: 3, inputs: 2, gates: [{ a: 0, b: 1, out: 2, table: G2.AND }], outputs: [2] }, run = yao(gate, [says[0]], [says[1]]);
    const end = l => l[LABEL - 1] & 1, hx = l => [...l].map(v => v.toString(16).padStart(2, '0')).join('').slice(-8);
    const [La, Lb] = run.inputLabels, mine = 2 * end(La) + end(Lb);
    const found = xorBytes(run.garbled.tables[0][mine], sha256(concatBytes(La, Lb, Uint8Array.of(0, 0))).slice(0, LABEL));
    let html = '<p>Alice gives Bob the password ' + hx(La) + '. In secret he fetches ' + hx(Lb) + '. As bits they end in ' + end(La) + ' and ' + end(Lb) + '.</p>' +
        '<table class="steps"><thead><tr><th>box</th><th>locked</th><th>Bob finds</th></tr></thead><tbody>';
    run.garbled.tables[0].forEach((row, r) => { html += '<tr><td>' + (r >> 1) + (r & 1) + '</td><td>' + hx(row) + '</td><td' + (r === mine ? ' class="result">' + hx(found) : '>') + '</td></tr>'; });
    document.getElementById('yalout').innerHTML = html + '</tbody></table><p>Alice says that ' + hx(found) + ' means ' + (run.out[0] ? 'yes' : 'no') + '.</p>';
}

function yaRun() {
    const a = Number(document.getElementById('yaa').value), b = Number(document.getElementById('yab').value), kind = document.getElementById('yak').value, out = document.getElementById('yaout');
    if (![a, b].every(x => Number.isInteger(x) && x >= 0 && x < 65536)) { out.textContent = 'Use whole numbers from 0 to 65,535.'; return; }
    const c = kind === 'gt' ? greaterThan(16) : adder(16), t0 = performance.now(), run = yao(c, toBits(a, 16), toBits(b, 16)), ms = performance.now() - t0;
    const hx = l => [...l].map(v => v.toString(16).padStart(2, '0')).join('').slice(0, 12) + '…';
    out.innerHTML = [
        'Alice locks the boxes for ' + c.gates.length + ' gates, ' + run.tableBytes.toLocaleString('en-US') + ' bytes in all. With them she sends 16 passwords, such as ' + hx(run.inputLabels[0]) + ' and ' + hx(run.inputLabels[1]) + ', for her own bits.',
        'Bob fetches 16 passwords for his bits in secret, with ' + run.otMessages + ' messages.',
        'Bob opens one box per gate, ' + run.rowsOpened + ' in all, and reads ' + (kind === 'gt' ? (run.out[0] ? 'Alice\'s number is larger' : 'Alice\'s number is not larger') : 'the sum ' + fromBits(run.out)) + '. (' + ms.toFixed(0) + ' ms)'
    ].map(escapeHtml).join('<br/>');
}
'''
demo_html = r'''
<div id="demo">
  <label><input type="checkbox" id="yala" checked onchange="yaLike()"/> Alice says yes</label>
  <label><input type="checkbox" id="yalb" onchange="yaLike()"/> Bob says yes</label>
  <div id="yalout"></div>
  Alice <input id="yaa" value="52000" size="8"/> Bob <input id="yab" value="48500" size="8"/>
  <select id="yak" onchange="yaRun()"><option value="gt">is Alice's larger?</option><option value="add">their sum</option></select>
  <button onClick="yaRun()">Run the protocol</button>
  <p id="yaout" style="overflow-wrap: anywhere;"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1109/SFCS.1982.38">Protocols for Secure Computations</a> - Yao (1982), FOCS: the millionaires\' problem.</li>',
 '<li><a rel="external" href="https://doi.org/10.1109/SFCS.1986.25">How to Generate and Exchange Secrets</a> - Yao (1986), FOCS: garbled circuits.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/978-3-319-22174-8_3">The Simplest Protocol for Oblivious Transfer</a> - Chou and Orlandi (2015), LATINCRYPT.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/978-3-662-46803-6_8">Two Halves Make a Whole: Reducing Data Transfer in Garbled Circuits Using Half Gates</a> - Zahur, Rosulek and Evans (2015), EUROCRYPT.</li>',
]
page('garbled-circuits/index.html', 'Garbled Circuits and Oblivious Transfer', body, 'cores/garbled-circuits.js', demo_js, demo_html, 'yaLike(); yaRun();', further)
