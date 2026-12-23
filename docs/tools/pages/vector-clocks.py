import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Ann's message is stamped $10$:$02$ and Bob's $10$:$01$. Had Ann read Bob's
when she wrote hers? The times don't tell you. Perhaps her clock is fast, or
perhaps his message was still on its way. It would be better if she wrote below
it which messages she had already seen. That is a vector clock.</p>
<p>This post describes logical clocks: Lamport clocks and vector clocks, the ways a distributed system orders events
without a shared clock. Machines' clocks drift and messages take unpredictable time, so wall-clock timestamps cannot
say whether one update caused another or whether two happened independently.</p>
<p>Leslie Lamport's 1978 paper defined the
order that matters, <em>happened before</em>, and a counter that respects it; Colin Fidge and Friedemann Mattern
showed in 1988 that one counter per process captures it exactly. Amazon's Dynamo and the Riak database use version vectors,
a form of vector clocks, to find conflicting writes, and chat systems use them to
show a reply only after the message it answers.</p>
<p>I like them because "when did this happen?" turns out to have no good
answer, and "what could this have known about?" has an exact one.</p>

<h3 id="happened-before">Happened Before</h3>
<p>Event $a$ happened before event $b$, written $a \to b$, if they are on the same process and $a$ came first, or $a$ sends a
message and $b$ receives it, or a chain of such steps leads from $a$ to $b$. Otherwise neither could have influenced the
other, and they are <em>concurrent</em>. In a diagram with one line per process and arrows for messages, $a \to b$
exactly when a path runs forward in time from $a$ to $b$:</p>
<img src="img/spacetime.svg" alt="three processes as horizontal lines with events labelled by their vector clocks; a message from P1 at [2,0,0] reaches P2 at [2,1,0], and one from P3 at [0,0,2] reaches P2 at [2,2,2]; the events [2,1,0] on P2 and [0,0,1] on P3 are red: concurrent" style="display: block; width: 85%; margin: 2em auto;"/>

<h3 id="lamport-clocks">Lamport Clocks</h3>
<p>Every process keeps a counter. It adds one before each event, attaches the counter to every message it sends, and on
receiving a message first sets its counter to the larger of its own and the message's. Then $a \to b$ implies
$L(a) < L(b)$, because every step along a path increases the counter.</p>
<p>The converse fails: concurrent events get different
numbers too, so a smaller Lamport time does not mean an event could have influenced another. In the demo's tests, $87\%$ of
concurrent pairs had different Lamport times. Lamport clocks are still useful, because ordering events by $(L, \text{process})$
gives a total order that agrees with causality, which is what mutual exclusion and replicated state machines need.</p>

<h3 id="vector-clocks">Vector Clocks</h3>
<p>Every process keeps a vector with one counter per process. It increments its own entry before each event, sends its whole
vector with each message, and on receiving takes the entrywise maximum before incrementing. Entry $j$ of an event's vector
is then the number of events on process $j$ that happened before it or are it: the event's entire causal past, summarised.</p>
<p>In the diagram, $[2, 1, 0]$ and $[2, 2, 2]$ are in order, since the second is at least as large everywhere. But
$[2, 1, 0]$ and $[0, 0, 1]$ are each ahead in some entry, so neither knew of the other.</p>
<p>
Comparing entrywise, $V(a) \le V(b)$ in every entry and $V(a) \ne V(b)$ holds exactly when $a \to b$, and two events are
concurrent exactly when each vector is larger in some entry. The demo's code checked this against reachability in the
diagram for $213{,}620$ pairs of events in random runs.</p>
<p>The cost is $n$ counters per message for $n$ processes. Systems with many clients use version vectors indexed by replica
instead, with dotted version vectors to tell a client's overwritten value from a concurrent one, and prune entries for
replicas that have left. Causal delivery uses vectors that count sends only: a message is delivered when its sender's entry
is one more than what has been delivered from that sender and every other entry is already covered.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>on local event at p:   V[p] <- V[p] + 1
on send at p:          V[p] <- V[p] + 1; attach V to the message
on receive of W at p:  V <- max(V, W) entrywise; V[p] <- V[p] + 1

compare(A, B):
  if A <= B entrywise and A != B: A happened before B
  if B <= A entrywise and A != B: B happened before A
  otherwise:                      concurrent
</code></pre>

<h3 id="demo">Demo</h3>
<p>Generate a random run of three or four processes. Click an event: its past is coloured blue, its future orange, and the
events concurrent with it stay grey. Each label is the event's vector clock, with its Lamport time after the slash.</p>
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
        document.getElementById('vcnote').textContent = 'Event [' + e.vec.join(', ') + '] on P' + (e.p + 1) + ': ' + past + ' events in its past, ' + fut + ' in its future, ' + conc + ' concurrent, of which ' + lam + ' have a smaller Lamport time.';
    } else document.getElementById('vcnote').textContent = events.length + ' events. Click one.';
}
'''
demo_html = r'''
<div id="demo">
  <button onClick="vcNew(3)">3 processes</button> <button onClick="vcNew(4)">4 processes</button>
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
