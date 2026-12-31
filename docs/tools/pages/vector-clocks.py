import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Ann's message is stamped $10$:$02$ and Bob's $10$:$01$. Had Ann read Bob's when she wrote hers? The times don't tell you. Perhaps her clock is fast, or perhaps his message was still on its way. It would be better if she wrote below it which messages she
had already seen. That is a vector clock.</p>
<p>Computers that work together have the same trouble. Two of them change the same shopping cart at the same time. Has one seen the change of the other, so that the newer one counts? Or do they know nothing of each other, and somebody has to put the two together?</p>
<p>Leslie Lamport asked this question in 1978. Colin Fidge and Friedemann Mattern found the full answer in 1988.</p>
<p>I like it because "when was that?" has no good answer, and "what did they know?" has an exact one.</p>

<h3 id="three-friends">Three Friends</h3>
<p>Ann, Bob and Cem write to each other. Everybody keeps three numbers, one for each person, and all start at $0$. There are two rules:</p>
<ul>
<li>Whatever you do, add one to your own number. Write all three numbers on every message.</li>
<li>When a message comes, first take the larger number in each place, yours or the one on the message. Then count the reading itself.</li>
</ul>
<table class="steps words">
<thead><tr><th>what happens</th><th>Ann</th><th>Bob</th><th>Cem</th></tr></thead>
<tbody>
<tr><td>Ann: "Pizza tonight?"</td><td>1</td><td>0</td><td>0</td></tr>
<tr><td>Bob reads it</td><td>1</td><td>1</td><td>0</td></tr>
<tr><td>Bob: "Yes!"</td><td class="result">1</td><td class="result">2</td><td class="result">0</td></tr>
<tr><td>Cem: "Who has my bike?"</td><td class="result">0</td><td class="result">0</td><td class="result">1</td></tr>
<tr><td>Cem reads Bob's</td><td>1</td><td>2</td><td>2</td></tr>
</tbody>
</table>
<p><b>Had Bob read Ann's message?</b> His "Yes!" has $1, 2, 0$ and hers has $1, 0, 0$. He is ahead or equal in every place. So he knew it.</p>
<p><b>And had Cem read Bob's when he asked for his bike?</b> He has $0, 0, 1$ and Bob has $1, 2, 0$. In the third place Cem is ahead, and in the others Bob. Each knows something that the other doesn't. So neither had read the other, and it makes no sense to ask who was first:</p>
<img src="img/spacetime.svg" alt="three lines for Ann, Bob and Cem with dots for what they do and the three numbers at each: Ann 1 0 0; Bob 1 1 0 and 1 2 0; Cem 0 0 1 and 1 2 2; arrows for the messages from Ann to Bob and from Bob to Cem; Bob's 1 2 0 and Cem's 0 0 1 are red, because neither knew of the other" style="display: block; width: 90%; margin: 2em auto;"/>

<h3 id="happened-before">What "Before" Means</h3>
<p>Put your finger on a dot in the picture. You may move it to the right along a line, and along an arrow. All the dots that you can reach come after it. They can know of it. All the dots from which you can reach it come before.</p>
<p>And there are dots that you can't reach in either direction. They are called concurrent. That doesn't mean that they happened at the same moment. It means that neither can have had anything to do with the other.</p>
<p>The three numbers say exactly this. The number in Bob's place tells how many things of Bob you can know of. If your three numbers are at least as large everywhere, you know all that the other one knew.</p>

<h3 id="lamport-clocks">Is One Number Enough?</h3>
<p>Lamport first tried it with a single number. Add one for everything that you do. When a message comes, take the larger of the two numbers and add one. Then Ann's question has $1$, Bob's answer $3$, and Cem's bike $1$.</p>
<p><b>It is right in one direction.</b> Whatever comes after something else has a larger number.</p>
<p><b>But you can't turn it round.</b> The bike has $1$ and Bob's answer has $3$, and still Bob's answer has nothing to do with the bike.</p>
<p><b>Often it is all you need.</b> If you only want an order that everybody agrees on, sort by this number, and by name if two are equal. Then every computer does the same things in the same order. It just isn't the order in which they really happened, and nobody can know
that one.</p>

<h3 id="what-you-do-with-it">What You Do with It</h3>
<p><b>Find conflicts.</b> You put milk into the shopping cart on your phone, without a connection, and your wife puts bread into it at home. Later both versions meet. If one of them is ahead in every place, take that one, because it contains the other. If not, put both together. Amazon
built its shopping cart like this. <a href="../crdts/index.html">CRDTs</a> are data that can always be put together.</p>
<p><b>Don't show the answer before the question.</b> Bob's "Yes!" gets to Cem before Ann's "Pizza tonight?". The numbers say that Bob had read one message of Ann that Cem doesn't have. So the program waits for it.</p>
<p><b>Find a bug.</b> Two parts of a program use the same data. If neither access comes before the other, sometimes one will be first and sometimes the other. Tools look for such places with vector clocks.</p>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>The list gets long.</b> With a thousand people every message carries a thousand numbers. So count the few servers and not the many users.</p>
<p><b>People come and go.</b> Somebody who has left still has a place in the list. You have to clear up now and then, and be sure that nobody needs the number any more.</p>
<p><b>It doesn't tell you who is right.</b> It only tells you that there is a conflict. What to do then depends on what you store.</p>
<p><b>Can't you just take the time?</b> Many databases do, and the last one wins. It is simple. But if one clock is a second fast, its changes win against newer ones, and something gets lost without anybody noticing.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># V has one number for each of us, all 0 at first
do something:
  V[me] <- V[me] + 1

send a message:
  V[me] <- V[me] + 1
  write V on it

read a message with W on it:
  V <- the larger of V and W in each place
  V[me] <- V[me] + 1

compare(A, B) {
  if A &lt;= B in every place and A != B: A was before B
  if B &lt;= A in every place and A != B: B was before A
  otherwise neither knew of the other
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Three or four people write to each other at random. Click on a dot. Blue is all that it can know of, and orange all that can know of it. The gray ones have nothing to do
with it. Behind the slash is the single number of Lamport.</p>
'''
demo_js = ESC + r'''

let vcRun = null, vcSel = -1;
function vcNew(n) { const steps = randomRun(n, 26); vcRun = { n, steps, events: runClocks(n, steps) }; vcRun.hb = happenedBefore(vcRun.events); vcSel = -1; vcDraw(); }
function vcDraw() {
    const { n, events, hb } = vcRun, W = 600, H = 70 * n + 20, X = i => 30 + i * (W - 50) / (events.length - 1), Y = p => 40 + p * 70;
    let svg = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="a space-time diagram">';
    for (let p = 0; p < n; p++) svg += '<line x1="20" y1="' + Y(p) + '" x2="' + (W - 10) + '" y2="' + Y(p) + '" stroke="#999999"/><text x="4" y="' + (Y(p) + 5) + '" font-size="13" fill="gray">P' + (p + 1) + '</text>';
    const sendAt = new Map(); events.forEach(e => { if (e.kind === 'send') sendAt.set(e.msg, e); });
    events.forEach(e => { if (e.kind === 'recv') { const s = sendAt.get(e.msg); svg += '<line x1="' + X(s.id) + '" y1="' + Y(s.p) + '" x2="' + X(e.id) + '" y2="' + Y(e.p) + '" stroke="#2962ff" stroke-opacity="0.5"/>'; } });
    events.forEach(e => {
        const col = vcSel < 0 ? 'currentColor' : e.id === vcSel ? 'red' : hb[e.id].has(vcSel) ? '#2962ff' : hb[vcSel].has(e.id) ? 'darkorange' : '#bbbbbb';
        svg += '<circle cx="' + X(e.id) + '" cy="' + Y(e.p) + '" r="6" fill="' + col + '" style="cursor: pointer;" onclick="vcSel = ' + e.id + '; vcDraw();"/>';
        svg += '<text x="' + X(e.id) + '" y="' + (Y(e.p) + (e.id % 2 ? -12 : 22)) + '" text-anchor="middle" font-size="9" fill="' + col + '">' + e.vec.join(',') + '/' + e.lam + '</text>';
    });
    document.getElementById('vcfig').innerHTML = svg + '</svg>';
    if (vcSel >= 0) {
        const e = events[vcSel], past = events.filter(x => hb[x.id].has(vcSel)).length, fut = hb[vcSel].size, conc = events.length - 1 - past - fut, lam = events.filter(x => x.id !== vcSel && !hb[x.id].has(vcSel) && !hb[vcSel].has(x.id) && x.lam < e.lam).length;
        document.getElementById('vcnote').textContent = 'Event [' + e.vec.join(', ') + '] of person ' + (e.p + 1) + ': it can know of ' + past + ' others, and ' + fut + ' can know of it. ' + conc + ' have nothing to do with it, and still ' + lam + ' of these have a smaller Lamport number.';
    } else document.getElementById('vcnote').textContent = events.length + ' dots. Click on one.';
}
'''
demo_html = r'''
<div id="demo">
  <button onClick="vcNew(3)">3 people</button> <button onClick="vcNew(4)">4 people</button>
  <div id="vcfig"></div>
  <p id="vcnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/359545.359563">Time, Clocks, and the Ordering of Events in a Distributed System</a> - Lamport (1978), Communications of the ACM.</li>',
 '<li>Virtual Time and Global States of Distributed Systems - Mattern (1988), Parallel and Distributed Algorithms, North-Holland.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/128738.128742">Lightweight Causal and Atomic Group Multicast</a> - Birman, Schiper and Stephenson (1991), ACM Transactions on Computer Systems.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/1323293.1294281">Dynamo: Amazon\'s Highly Available Key-Value Store</a> - DeCandia et al. (2007), SOSP: version vectors for conflicting writes.</li>',
]
page('vector-clocks/index.html', 'Lamport Clocks and Vector Clocks', body, 'cores/vector-clocks.js', demo_js, demo_html, 'vcNew(3); vcSel = 8; vcDraw();', further)
