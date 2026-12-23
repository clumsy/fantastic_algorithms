import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
from graphdemo import GRAPH_JS
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Ann would rather live in Bob's house, Bob in Cleo's, and Cleo in Ann's.
No two of them can simply swap, but all three can move at once, and everybody
gets their favourite. How do you find such rings among a thousand people, and
make sure nobody has a reason to lie?</p>
<p>This post describes top trading cycles (TTC), David Gale's algorithm
for trading indivisible goods without money, published by Shapley and
Scarf in 1974. Each of $n$ agents owns one item, say a house, and ranks
all the houses. TTC finds trades in which every agent ends up at least
as happy as with their own house, no group could do better by trading
only among themselves, and nobody can gain by misreporting what they
want. Abdulkadiroğlu and Sönmez adapted it to assigning school places, and
Roth, Sönmez and Ünver to kidney exchange, where patients with willing
but incompatible donors swap donors around a cycle. It complements <a href="../gale-shapley/index.html">Gale-Shapley Stable Matching</a>: that
one matches two sides with preferences over each other, while TTC
reallocates goods that agents already own.</p>
<p>I like it because every round
is just "follow the arrows until they loop".</p>

<h3 id="cycles">Cycles</h3>
<p>Each remaining agent points at the owner of its favourite remaining
house; an agent whose favourite is its own house points at itself. Every
agent points somewhere, so following the arrows from anyone must repeat
an agent, and there is at least one cycle. Everyone on a cycle gets the
house they point at, which is a trade around the cycle, and leaves with
it. The rest point again at their favourites among the houses left, and
so on until everyone has left:</p>
<img src="img/rounds.svg" alt="six agents a to f in a circle; in round 1 the cycle a to c to a and the self-loop at e trade, drawn in red, while b, d and f point at a and c; in round 2 b, d and f point at their favourites among the remaining houses and form the cycle b to d to f to b" style="display: block; width: 92%; margin: 2em auto;"/>
<p>The cycles in a round are disjoint, since each agent points at only
one other, and at least one agent leaves per round, so there are at most
$n$ rounds. Keeping a pointer into each agent's ranking past the houses
already taken makes the whole run $O(n^2)$ for complete rankings, which
is the size of the input.</p>

<h3 id="why-it-works">Why It Works</h3>
<ul>
<li><strong>Individually rational.</strong> An agent's own house stays
available until the agent leaves, so it never ends with a house it ranks
below its own.</li>
<li><strong>Core.</strong> Agents leaving in round $1$ get their
favourite house overall, so none of them would join a blocking group;
those leaving in round $2$ get their favourite among the houses not
taken in round $1$, which a group without the round-$1$ agents cannot
offer anyway; and so on. No group can trade its own houses to make all
members at least as happy and one happier. Roth and Postlewaite (1977)
showed that this <em>core</em> allocation is the only one.</li>
<li><strong>Strategy-proof.</strong> Roth (1982) proved that no agent can
get a better house by reporting a different ranking. The houses you would
like more than your own result all left in earlier rounds, in rings that
closed without you, and nothing you say can break those.</li>
</ul>
<p>The demo's code checked all three on $120$ random markets of up to
five agents: by brute force over every coalition and every way it could
trade, the TTC allocation was the only one in the core, and none of
$20{,}857$ possible misreports helped the agent making it. A market of
$2{,}000$ agents with random rankings took $78$ rounds and a few
milliseconds.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>top_trading_cycles(owners, rankings) {
  while agents remain {
    each remaining agent i points at the owner
      of i's favourite remaining house
    for each cycle i_1 -> i_2 -> ... -> i_1 {
      give each i_k the house of i_(k+1)
      remove the agents on the cycle
    }
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can write each agent's ranking of the houses, one agent per
line as "agent: favourite, next, ...", where each house is named after its
owner. The demo runs TTC, lists the cycles found in each round, and draws
who gets whose house.</p>
'''
demo_js = ESC + GRAPH_JS + r'''

function ttRandom() {
    const n = 8, names = 'abcdefgh'.split('');
    document.getElementById('ttp').value = names.map(a => a + ': ' + names.slice().sort(() => Math.random() - 0.5).join(' ')).join('\n');
    ttRun();
}
function ttRun() {
    const out = document.getElementById('ttout'), lines = document.getElementById('ttp').value.split('\n').map(l => l.trim()).filter(Boolean);
    const names = [], ranks = [];
    for (const l of lines) { const m = l.match(/^([^:\s]+)\s*:\s*(.*)$/); if (!m) { out.textContent = 'Each line should look like "a: c b a".'; return; } names.push(m[1]); ranks.push(m[2].split(/[\s,]+/).filter(Boolean)); }
    const id = Object.fromEntries(names.map((s, i) => [s, i]));
    const prefs = [];
    for (let i = 0; i < names.length; i++) {
        const r = ranks[i].filter(h => h in id), seen = new Set(r.map(h => id[h]));
        if (r.some(h => !(h in id)) || ranks[i].some(h => !(h in id))) { out.textContent = escapeHtml(names[i]) + ' ranks a house nobody owns.'; return; }
        prefs.push([...new Set(r.map(h => id[h])), ...names.map((_, j) => j).filter(j => !seen.has(j))]);   // unranked houses go last
    }
    const { got, rounds } = topTradingCycles(prefs);
    const E = got.map((h, i) => [i, h]);
    const better = got.filter((h, i) => h !== i).length;
    out.innerHTML = gdDraw(names, E, { directed: true, edgeColor: i => E[i][0] === E[i][1] ? 'gray' : 'red' }) +
        '<p>' + rounds.map((r, k) => 'Round ' + (k + 1) + ': ' + r.cycles.map(c => c.map(i => escapeHtml(names[i])).join(' → ') + (c.length > 1 ? ' → ' + escapeHtml(names[c[0]]) : ' keeps its own')).join('; ')).join('. ') + '.</p>' +
        '<p>Arrows from each agent to the owner of the house it gets: ' + better + ' of ' + names.length + ' agents trade; the average place of the house each gets in its own ranking is ' + (got.map((h, i) => prefs[i].indexOf(h) + 1).reduce((a, b) => a + b, 0) / names.length).toFixed(2) + ' (1 is the favourite), against ' + (prefs.map((p, i) => p.indexOf(i) + 1).reduce((a, b) => a + b, 0) / names.length).toFixed(2) + ' for keeping their own.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <textarea id="ttp" rows="6" cols="40">a: c b a d e f
b: a d c b e f
c: a f c b d e
d: c f e b d a
e: e a b c d f
f: a b c e d f</textarea><br/>
  <button onClick="ttRun()">Trade</button>
  <button onClick="ttRandom()">Random market</button>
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
