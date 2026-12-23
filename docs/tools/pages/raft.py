import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A committee of five has one rule: a decision counts as soon as three have
written it down. Later two of them fall ill, and it might be any two. Is the
decision lost? No. At least one of the three is still there. This is the whole
secret of five servers that must never forget anything.</p>
<p>This post describes Raft, the consensus algorithm of Diego Ongaro and John Ousterhout (2014), which keeps a log of
commands identical on a group of servers so that they behave as one reliable machine, as long as a majority of them is
up and can talk. etcd and therefore Kubernetes, Consul, CockroachDB, TiKV and many other systems store their critical state
this way.</p>
<p>Raft does the same job as Lamport's Paxos, but it was designed to be understood: one leader at a time, elected for
a numbered term, decides the order of everything, and two rules about votes and commits make every server agree on the past
even when leaders crash and the network splits.</p>
<p>I like it because the safety argument rests on one counting fact: any two
majorities share a server.</p>

<h3 id="terms-and-elections">Terms and Elections</h3>
<p>Time is divided into numbered <em>terms</em>, each with at most one leader. A follower that hears nothing from a leader for
a random <em>election timeout</em>, $150$ to $300$ ms here, increments the term, votes for itself and asks the others for votes.
A server grants at most one vote per term, so a candidate that collects a majority is the only leader of its term; the random
timeouts make it likely that one candidate starts well before the others.</p>
<p>Any server that sees a larger term in any message
adopts it and becomes a follower, so a deposed leader steps down as soon as it hears from the new term.</p>
<p>The leader sends heartbeats, empty append messages, every $50$ ms to keep its followers from starting elections.</p>

<h3 id="replicating-the-log">Replicating the Log</h3>
<p>Clients send commands to the leader, which appends them to its log, each entry tagged with the current term, and sends them
to the followers together with the index and term of the entry just before them. A follower accepts only if it has that previous
entry; otherwise the leader steps back and retries with earlier entries, and once they match, the follower deletes anything
after that point that disagrees and takes the leader's entries.</p>
<p>This keeps the <em>log matching</em> property: if two logs have
an entry with the same index and term, they are identical up to it. An entry is <em>committed</em> once the leader has stored it
on a majority, and then every server applies it to its state machine:</p>
<img src="img/logs.svg" alt="the logs of five servers, entries labelled by term; the leader S1 has six entries, S2 and S3 have the first five, so entry 5 is on a majority and committed; S4 holds a stale entry of term 2 at index 4, and S5 has only two entries" style="display: block; width: 70%; margin: 2em auto;"/>

<h3 id="why-committed-entries-survive">Why Committed Entries Survive</h3>
<p>A server votes only for a candidate whose log is at least as up to date as its own: a later last term, or the same last term and
at least as long. A committed entry is on a majority, and a winning candidate got votes from a majority; the two majorities share a
server, which holds the entry and would only have voted for a candidate that holds it too. So every future leader has every
committed entry, and since leaders never delete their own entries, nothing committed is ever lost.</p>
<p>One more rule closes a gap. A new leader must not count replicas of an entry from an <em>earlier</em> term to commit it,
because a server with a different entry at that index could still win a later election and overwrite it; Figure 8 of the Raft
paper shows such a run. A leader commits only entries of its own term, which commits all earlier ones with them, and so it
appends a no-op entry when it takes over.</p>
<p>The demo's code checks four of the paper's five safety properties (one leader per term, log matching, leader completeness and
identical applied commands) at every tick of $120$ random
runs with crashes, restarts, partitions and lost messages, through $529$ elected terms.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>on election timeout: term += 1; vote for self; send RequestVote(term, last index, last term)
on RequestVote: grant if no vote yet this term and the candidate's log is at least as up to date
on votes from a majority: become leader; append a no-op; send AppendEntries to all
on any message with a larger term: adopt it and become a follower

leader -> follower f: AppendEntries(term, prev = next[f] - 1, term at prev, entries from next[f], commit)
follower: reject unless log[prev].term matches; else drop conflicting entries, append, advance commit
leader on success: match[f] <- prev + len; commit the largest N with log[N].term = term on a majority
leader on failure: next[f] <- next[f] - 1 (or the follower's hint), and retry
</code></pre>

<h3 id="demo">Demo</h3>
<p>Five servers run Raft in simulated time. Crash the leader, cut the cluster in two, and submit commands: the circles show each
server's role and term, and the rows below show their logs, with committed entries filled in.</p>
'''
demo_js = ESC + r'''

let rfK = null, rfTimer = null, rfCmd = 0;
function rfInit() { rfK = raftCluster(5); rfCmd = 0; rfDraw(); }
function rfStep(k) { for (let i = 0; i < k; i++) tick(rfK); rfDraw(); }
function rfPlay() { if (rfTimer) { clearInterval(rfTimer); rfTimer = null; document.getElementById('rfplay').textContent = 'Run'; } else { rfTimer = setInterval(() => rfStep(8), 40); document.getElementById('rfplay').textContent = 'Pause'; } }
function rfAct(what) {
    const L = leaderOf(rfK);
    if (what === 'submit') submit(rfK, 'x' + (++rfCmd));
    if (what === 'crash' && L) crash(rfK, L.id);
    if (what === 'restart') rfK.nodes.forEach(x => { if (!x.alive) restart(rfK, x.id); });
    if (what === 'split') { const a = L ? L.id : 0; partition(rfK, [[a, (a + 1) % 5], [(a + 2) % 5, (a + 3) % 5, (a + 4) % 5]]); }
    if (what === 'heal') heal(rfK);
    rfDraw();
}
function rfDraw() {
    const K = rfK, W = 560, H = 200 + 22 * 5, cx = 120, cy = 100, R = 70, pos = K.nodes.map((_, i) => [cx + R * Math.cos(2 * Math.PI * i / 5 - Math.PI / 2), cy + R * Math.sin(2 * Math.PI * i / 5 - Math.PI / 2)]);
    let svg = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="five Raft servers and their logs">';
    for (let a = 0; a < 5; a++) for (let b = a + 1; b < 5; b++) if (!linkUp(K, a, b)) svg += '<line x1="' + pos[a][0] + '" y1="' + pos[a][1] + '" x2="' + pos[b][0] + '" y2="' + pos[b][1] + '" stroke="red" stroke-opacity="0.25" stroke-dasharray="3,3"/>';
    K.queue.forEach(q => { const f = pos[q.from], t = pos[q.to], u = Math.max(0, Math.min(1, 1 - (q.at - K.t) / 12)); svg += '<circle cx="' + (f[0] + (t[0] - f[0]) * u).toFixed(1) + '" cy="' + (f[1] + (t[1] - f[1]) * u).toFixed(1) + '" r="2.5" fill="' + (q.m.type === 'append' || q.m.type === 'appended' ? '#2962ff' : 'darkorange') + '"/>'; });
    K.nodes.forEach((x, i) => {
        const col = !x.alive ? '#bbbbbb' : x.role === 'leader' ? 'darkgreen' : x.role === 'candidate' ? 'darkorange' : '#2962ff';
        svg += '<circle cx="' + pos[i][0] + '" cy="' + pos[i][1] + '" r="18" fill="white" stroke="' + col + '" stroke-width="' + (x.role === 'leader' ? 4 : 2) + '"/><text x="' + pos[i][0] + '" y="' + (pos[i][1] + 5) + '" text-anchor="middle" font-size="13" fill="' + col + '">S' + (i + 1) + '</text>';
        svg += '<text x="' + pos[i][0] + '" y="' + (pos[i][1] + 32) + '" text-anchor="middle" font-size="10" fill="gray">term ' + x.term + '</text>';
        const y = 200 + i * 22; svg += '<text x="10" y="' + (y + 13) + '" font-size="12" fill="' + col + '">S' + (i + 1) + '</text>';
        x.log.slice(1).slice(-28).forEach((e, k) => { const idx = x.log.length - 1 - Math.min(28, x.log.length - 1) + k + 1, done = idx <= x.commit; svg += '<rect x="' + (36 + k * 18) + '" y="' + y + '" width="16" height="18" fill="' + (done ? 'hsl(' + (e.term * 67) % 360 + ',60%,80%)' : 'white') + '" stroke="hsl(' + (e.term * 67) % 360 + ',60%,40%)"/><text x="' + (44 + k * 18) + '" y="' + (y + 13) + '" text-anchor="middle" font-size="9" fill="black">' + e.term + '</text>'; });
    });
    document.getElementById('rffig').innerHTML = svg + '</svg>';
    const L = leaderOf(K);
    document.getElementById('rfnote').textContent = 't = ' + K.t + ' ms. ' + (L ? 'Leader S' + (L.id + 1) + ' in term ' + L.term : 'No leader') + '; ' + K.committed.size + (K.committed.size === 1 ? ' entry' : ' entries') + ' committed; ' + K.msgs.toLocaleString('en-US') + ' messages sent. Safety violations: ' + (K.violations.length ? K.violations[0] : 'none') + '.';
}
'''
demo_html = r'''
<div id="demo">
  <button id="rfplay" onClick="rfPlay()">Run</button> <button onClick="rfStep(50)">+50 ms</button>
  <button onClick="rfAct('submit')">Submit a command</button> <button onClick="rfAct('crash')">Crash the leader</button> <button onClick="rfAct('restart')">Restart crashed</button>
  <button onClick="rfAct('split')">Split 2 / 3</button> <button onClick="rfAct('heal')">Heal</button> <button onClick="rfInit()">Reset</button>
  <div id="rffig"></div>
  <p id="rfnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://www.usenix.org/conference/atc14/technical-sessions/presentation/ongaro">In Search of an Understandable Consensus Algorithm</a> - Ongaro and Ousterhout (2014), USENIX ATC.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/279227.279229">The Part-Time Parliament</a> - Lamport (1998), ACM Transactions on Computer Systems: Paxos.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/3149.214121">Impossibility of Distributed Consensus with One Faulty Process</a> - Fischer, Lynch and Paterson (1985), Journal of the ACM: why consensus needs timing assumptions such as timeouts.</li>',
 '<li><a rel="external" href="https://raft.github.io/">The Raft Consensus Algorithm</a> - the authors\' site, with the paper, a visualisation and the TLA+ specification.</li>',
]
page('raft/index.html', 'Raft Consensus', body, 'cores/raft.js', demo_js, demo_html, 'rfInit(); rfStep(400);', further)
