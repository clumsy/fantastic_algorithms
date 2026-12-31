import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A committee of five has one rule. A decision counts as soon as three of them have written it down. Later two of them fall ill, and it could be any two. Is the decision lost?</p>
<p>No. At least one of the three is still there. This is the whole secret of five computers that must never forget anything.</p>
<p>Your bank needs that, and so does every large website. One computer alone isn't safe, because it can fail at any moment. So you take five and keep the same list on all of them. But then a new question comes up. What if they don't agree?</p>
<p>Diego Ongaro and John Ousterhout published Raft in 2014. There was a method before, called Paxos, but hardly anybody understood it. They wanted one that students could explain to each other. Today it runs inside Kubernetes and many databases.</p>
<p>I like it because everything hangs on something that you can count on your fingers.</p>

<h3 id="five-notebooks">Five Notebooks</h3>
<p>Ann, Bob, Cem, Dora and Emil each have a notebook. Ann is in charge. Somebody proposes to paint the door green.</p>
<p>Ann writes it down and tells the others. Bob and Cem write it down as well. Now it is in three notebooks, so it counts. Dora and Emil haven't heard of it yet.</p>
<p>At this moment Ann and Bob fall ill. The other three need somebody new in charge. For that you need three votes out of five, and there is one more rule. <b>Never vote for somebody who knows less than you.</b></p>
<table class="steps words">
<thead><tr><th></th><th>notebook</th><th>vote for Emil?</th><th>vote for Cem?</th></tr></thead>
<tbody>
<tr><td>Cem</td><td>green door</td><td class="result">no</td><td>yes, himself</td></tr>
<tr><td>Dora</td><td>empty</td><td>yes</td><td>yes</td></tr>
<tr><td>Emil</td><td>empty</td><td>yes, himself</td><td>yes</td></tr>
<tr><td>votes</td><td></td><td>2, not enough</td><td class="result">3</td></tr>
</tbody>
</table>
<p>Emil can't win, because Cem refuses. Cem can. He has the green door in his notebook and tells Dora and Emil about it. Nothing is lost.</p>

<h3 id="why-committed-entries-survive">Why It Always Works</h3>
<p>Three people wrote it down, and three people voted. There are only five in all. So at least one of them did both. <b>That one person makes sure</b> that nobody wins who doesn't know about the decision.</p>
<p>So whoever is in charge next knows everything that counted. And the one in charge never crosses out anything in his own notebook. That is the whole proof.</p>
<p>With seven you need four, and three may be ill. With four you also need three, so only one may be ill. That is why people take an odd number.</p>

<h3 id="terms-and-elections">Who Is in Charge?</h3>
<p>Every $50$ thousandths of a second the leader says "I am still here". If somebody doesn't hear that for a while, he stands for election. He takes a new number for this period, votes for himself, and asks the others.</p>
<p><b>Each one votes only once in each period.</b> So there can't be two winners with the same number.</p>
<p><b>What if all stand at once?</b> Then each votes for himself, and nobody wins. So everybody waits for a random time, between $150$ and $300$ thousandths of a second. Usually one is clearly the first. If not, they try again with a new number.</p>
<p><b>What if the old leader comes back?</b> He still believes that he is in charge. But as soon as he hears a higher number, he knows better and steps down. And without three votes he can't decide anything in the meantime.</p>

<h3 id="replicating-the-log">Putting the Notebooks in Order</h3>
<p>After a few crashes the notebooks may look like this. Each box is an entry, and the number says in which period it was written:</p>
<img src="img/logs.svg" alt="the notebooks of five people, each entry with the number of its period; Ann, who leads, has six entries, Bob and Cem have the first five, so entry 5 is in three notebooks and counts; Dora has a wrong fourth entry, and Emil has only two"/>
<p>Ann leads. When she sends a new entry, she always adds what should stand just before it. If that isn't in Dora's notebook, Dora says so. Then Ann goes one step back and tries again. Once they agree on a place, Dora crosses out everything after it and copies from Ann.</p>
<p>Dora's red entry never counted, because it was in only one notebook. So it may go.</p>
<p><b>One small trap.</b> A new leader finds an old entry that is in only two notebooks and sends it to a third. Does it count now? Not yet. In rare cases it could still be crossed out later. So he first writes a new entry of his own. When that is in three notebooks, everything before it counts as well.</p>

<h3 id="which-one-to-take">When to Take It</h3>
<p>It is made for a few computers that must agree:</p>
<ul>
<li><b>Something small that must never be wrong.</b> Who has the key? Which server is the main one? How are the settings? This is what it is for.</li>
<li><b>Very much data.</b> Cut it into pieces, and let each piece have its own five.</li>
<li><b>It should go on even without a majority</b>, as in a notes app on a train. Then take <a href="../crdts/index.html">data that merge by themselves</a>.</li>
<li><b>Somebody may lie.</b> Raft trusts everybody. Against liars you need more computers and more messages.</li>
</ul>
<p><b>It takes one round trip.</b> Each decision must go to the others and back. If they stand on different continents, that is a tenth of a second.</p>
<p><b>Write before you answer.</b> A computer that says "I have written it down" and then loses power before it is on the disk breaks everything.</p>
<p><b>Don't write your own.</b> Take one that has been tested for years, such as etcd. We let ours crash, cut its lines and lose messages in $120$ random runs with $529$ periods, and it never broke a rule. But real computers have more ways to fail.</p>
<p>In books a period is a term, the notebook is a log, and an entry that counts is committed.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>heard nothing from a leader for a while:
  period <- period + 1
  vote for myself, ask the others

asked for my vote:
  yes if I haven't voted in this period,
  and the other notebook is at least
  as far as mine

three votes out of five:
  I lead, and write an entry of my own

I lead, and somebody has a wish:
  write it down, send it to all, together
  with the entry just before it
  if one says no: go one entry back, try again
  if three have it, and it is from my period:
    it counts, and all before it

I get an entry from the leader:
  if the one before it fits: cross out what
    disagrees after it, and copy
  else: say no

I hear of a higher period:
  take that number, and stop leading
</code></pre>

<h3 id="demo">Demo</h3>
<p>Here are five computers. Submit a command, and see it go to the others. Then crash the leader and wait. Split them into two and three, and only the three go on. When you heal the split, the other two catch up.</p>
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
    document.getElementById('rfnote').textContent = 't = ' + K.t + ' ms. ' + (L ? 'S' + (L.id + 1) + ' leads in term ' + L.term : 'Nobody leads') + '. ' + K.committed.size + (K.committed.size === 1 ? ' entry counts, ' : ' entries count, ') + 'after ' + K.msgs.toLocaleString('en-US') + ' messages. Rules broken: ' + (K.violations.length ? K.violations[0] : 'none') + '.';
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
