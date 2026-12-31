import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
from graphdemo import GRAPH_JS
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Six friends share a house, and everyone has a room. Ann would love to have Cleo's, and Cleo would love to have Ann's. They swap, and both are happy.</p>
<p>But Bob wants Dan's room, Dan wants Finn's and Finn wants Bob's. No two of them can swap. All three together can. They only have to move on the same day.</p>
<p>How do you find such rings when a thousand people want to exchange something? How do you do it without money, and so that nobody ends up worse off? And will people tell you honestly what they want?</p>
<p>It is a serious question. A woman wants to give her husband a kidney, but hers doesn't fit him. Another couple has the same trouble. If they exchange, both patients can be helped.</p>
<p>I like it because all you have to do is follow the arrows.</p>

<h3 id="six-rooms">Six Rooms</h3>
<p>Everybody writes down which rooms they would like, the best one first. Only the beginning of each list matters here:</p>
<table class="steps words">
<thead><tr><th>who</th><th>wants</th><th>round 1</th><th>round 2</th></tr></thead>
<tbody>
<tr><td>Ann</td><td>Cleo's</td><td class="result">gets it</td><td></td></tr>
<tr><td>Bob</td><td>Ann's, then Dan's</td><td>waits</td><td class="result">gets Dan's</td></tr>
<tr><td>Cleo</td><td>Ann's</td><td class="result">gets it</td><td></td></tr>
<tr><td>Dan</td><td>Cleo's, then Finn's</td><td>waits</td><td class="result">gets Finn's</td></tr>
<tr><td>Eve</td><td>her own</td><td class="result">keeps it</td><td></td></tr>
<tr><td>Finn</td><td>Ann's, then Bob's</td><td>waits</td><td class="result">gets Bob's</td></tr>
</tbody>
</table>
<p>In round 1 everybody points at the person who has the room they want most. Ann points at Cleo and Cleo points back, so these two swap. Eve points at herself, because she already has the best one. All three are done and leave.</p>
<p>In round 2 the others look again. Ann's room and Cleo's are gone. So Bob points at Dan, Dan at Finn, and Finn at Bob. That is a ring, and they swap too.</p>
<img src="img/rounds.svg" alt="six friends in a circle; in round 1 Ann and Cleo point at each other and Eve at herself, drawn in red, while Bob, Dan and Finn point at Ann and Cleo; in round 2 those three point at each other in a ring from Bob to Dan to Finn and back to Bob"/>
<p>Those who swap in a ring are always happy with it. Each one gets exactly the room they were pointing at.</p>

<h3 id="always-a-ring">There Is Always a Ring</h3>
<p>What if nobody can swap? That can't happen. Start with anybody and follow the arrows. Everybody points at somebody, so you can always go on. But there are only so many people. Sooner or later you come to somebody you have already seen, and there is your ring.</p>
<p>In each round at least one person leaves. So with a thousand people there are at most a thousand rounds. Usually there are far fewer. I tried it with two thousand people and random wishes, and it took $78$ rounds.</p>

<h3 id="nobody-loses">Nobody Loses</h3>
<p>Can you end up with a room that is worse than yours? No. Your own room stays there as long as you do. If nothing better is left, you point at yourself and keep it. So there is no risk in taking part.</p>
<p>Could a few of them do better if they swapped in secret? No again. Those who left in round 1 have their first choice and want nothing else. Those who left in round 2 have the best of what remained. They could only do better with a room from round 1, and its new owner won't give it away.</p>

<h3 id="no-use-lying">No Use Lying</h3>
<p>Finn wanted Ann's room and got only his second choice. Could he have got it with a trick?</p>
<p>He could say that he wants Bob's room most, or Eve's. It wouldn't change anything, because Ann and Cleo were pointing at each other. His own arrow has no influence on that. <b>The rooms you miss were taken by people who formed a ring without you.</b> The only thing you can achieve by lying is to get a room you like less.</p>
<p>So everybody can simply write down what they want. The code behind the demo tried it with $120$ small groups and all $20{,}857$ possible lies. None of them helped.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on who owns what:</p>
<ul>
<li><b>Everybody has something already.</b> Then take this one. It works for rooms, holiday weeks, shifts and parking spaces.</li>
<li><b>Nobody has anything yet.</b> Draw lots, and let everybody choose in that order. It is simple, and lying doesn't help there either.</li>
<li><b>Both sides have wishes.</b> A pupil wants a school, and the school also has a list. That is <a href="../gale-shapley/index.html">stable matching</a>.</li>
<li><b>Money may change hands.</b> Then hold an <a href="../auction-algorithm/index.html">auction</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Nobody may like two things equally.</b> If somebody doesn't care, let the dice decide. Then nobody loses either. But now and then a better swap is missed.</p>
<p><b>Rings can be long.</b> With rooms that doesn't matter. With kidneys it does. All operations must begin at the same time, or somebody could change their mind after their partner has received one. So hospitals prefer rings of two or three. Then you have to search differently.</p>
<p><b>It isn't fair to everybody.</b> Whoever begins with a room that many want has the better cards. If you don't want that, put all the rooms in one pot and draw lots.</p>
<p>In books these are top trading cycles. The idea is David Gale's, and Lloyd Shapley and Herbert Scarf wrote it down in 1974. Alvin Roth showed in 1982 that lying doesn't help. Later he used it for kidneys, and in 2012 he and Shapley got the Nobel Prize in economics. That no group can do better on its own is called the core.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>swap(people, lists) {
  while somebody is left {
    everybody left points at the owner of the
      best thing on their list that is still there
    for each ring a -> b -> ... -> a {
      each one in it gets what they point at
      all of them leave
    }
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Each line is one person and the rooms they would like, the best one first. A room is named after the person who has it now. Let Bob want Finn's room most and see what happens to the ring.</p>
'''
demo_js = ESC + GRAPH_JS + r'''

function ttRandom() {
    const n = 8, names = 'Ann Bob Cleo Dan Eve Finn Gus Hal'.split(' ');
    document.getElementById('ttp').value = names.map(a => a + ': ' + names.slice().sort(() => Math.random() - 0.5).join(' ')).join('\n');
    ttRun();
}
function ttRun() {
    const out = document.getElementById('ttout'), lines = document.getElementById('ttp').value.split('\n').map(l => l.trim()).filter(Boolean);
    const names = [], ranks = [];
    for (const l of lines) { const m = l.match(/^([^:\s]+)\s*:\s*(.*)$/); if (!m) { out.textContent = 'Write each line like "Ann: Cleo Bob Ann".'; return; } names.push(m[1]); ranks.push(m[2].split(/[\s,]+/).filter(Boolean)); }
    const id = Object.fromEntries(names.map((s, i) => [s, i]));
    const prefs = [];
    for (let i = 0; i < names.length; i++) {
        const r = ranks[i].filter(h => h in id), seen = new Set(r.map(h => id[h]));
        if (r.some(h => !(h in id)) || ranks[i].some(h => !(h in id))) { out.textContent = escapeHtml(names[i]) + ' wants a room that nobody has.'; return; }
        prefs.push([...new Set(r.map(h => id[h])), ...names.map((_, j) => j).filter(j => !seen.has(j))]);   // rooms that aren't on the list go last
    }
    const { got, rounds } = topTradingCycles(prefs);
    const E = got.map((h, i) => [i, h]);
    const better = got.filter((h, i) => h !== i).length;
    out.innerHTML = gdDraw(names, E, { directed: true, edgeColor: i => E[i][0] === E[i][1] ? 'gray' : 'red' }) +
        '<p>' + rounds.map((r, k) => 'Round ' + (k + 1) + ': ' + r.cycles.map(c => c.map(i => escapeHtml(names[i])).join(' → ') + (c.length > 1 ? ' → ' + escapeHtml(names[c[0]]) : ' stays')).join('; ')).join('. ') + '.</p>' +
        '<p>The arrows show whose room each one gets. ' + better + ' of ' + names.length + ' move. On their own lists the new rooms are at place ' + (got.map((h, i) => prefs[i].indexOf(h) + 1).reduce((a, b) => a + b, 0) / names.length).toFixed(1) + ' on average, and the old ones were at place ' + (prefs.map((p, i) => p.indexOf(i) + 1).reduce((a, b) => a + b, 0) / names.length).toFixed(1) + '.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <textarea id="ttp" rows="6" cols="34">Ann: Cleo Bob Ann Dan Eve Finn
Bob: Ann Dan Cleo Bob Eve Finn
Cleo: Ann Finn Cleo Bob Dan Eve
Dan: Cleo Finn Eve Bob Dan Ann
Eve: Eve Ann Bob Cleo Dan Finn
Finn: Ann Bob Cleo Eve Dan Finn</textarea><br/>
  <button onClick="ttRun()">Swap</button>
  <button onClick="ttRandom()">Other wishes</button>
  <div id="ttout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1016/0304-4068(74)90033-0">On Cores and Indivisibility</a> - Shapley and Scarf (1974), with Gale\'s algorithm.</li>',
 '<li><a rel="external" href="https://doi.org/10.1016/0304-4068(77)90004-0">Weak versus Strong Domination in a Market with Indivisible Goods</a> - Roth and Postlewaite (1977), uniqueness of the core.</li>',
 '<li><a rel="external" href="https://doi.org/10.1016/0165-1765(82)90003-9">Incentive Compatibility in a Market with Indivisible Goods</a> - Roth (1982), strategy-proofness.</li>',
 '<li><a rel="external" href="https://doi.org/10.1257/000282803322157061">School Choice: A Mechanism Design Approach</a> - Abdulkadiroğlu and Sönmez (2003).</li>',
 '<li><a rel="external" href="https://doi.org/10.1162/0033553041382157">Kidney Exchange</a> - Roth, Sönmez and Ünver (2004).</li>',
]
page('top-trading-cycles/index.html', 'Top Trading Cycles', body, 'cores/top-trading-cycles.js', demo_js, demo_html, 'ttRun();', further)
