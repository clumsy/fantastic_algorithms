import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You are planning a party, and everybody has told you something. Ann or Bob has to come, otherwise there is no music. If Ann comes, Cy will come too. Bob and Cy have quarrelled, so not both of them. If Cy comes, he brings Dora. And Dora comes only if Bob is there. <b>Is there a guest list with which all of that is right?</b></p>
<p>With four people you can try all 16 lists. With forty that would be a million million. But each of these rules is about only two people, and for that there is a quick way.</p>
<p>It is quick even with a million rules. But if a single rule may name three people, nobody in the world knows a quick way.</p>
<p>Questions like that come up when names are written on a map, each to the left or to the right of its town, so that none covers another. Or when each class can have its lesson in one of two hours.</p>
<p>I like it because you needn't be clever. You just assume something and see where it leads.</p>

<h3 id="implications">Assume That Ann Comes</h3>
<p>Then see what follows from it, one rule after the other:</p>
<table class="steps words">
<thead><tr><th>because of</th><th>it follows</th></tr></thead>
<tbody>
<tr><td>I assume it</td><td>Ann comes</td></tr>
<tr><td>if Ann, then Cy</td><td>Cy comes</td></tr>
<tr><td>if Cy, then Dora</td><td>Dora comes</td></tr>
<tr><td>if Dora, then Bob</td><td>Bob comes</td></tr>
<tr><td>not both Bob and Cy</td><td class="result">Cy doesn't come</td></tr>
</tbody>
</table>
<p>Cy comes and doesn't come. That can't be. So the assumption was wrong, and <b>Ann doesn't come</b>. That is certain now.</p>
<p>Then Bob has to come, because of the music. So Cy doesn't come. Now all the rules are right, and Dora can do what she likes. The list is Bob, or Bob and Dora.</p>

<h3 id="arrows">Each Rule Is Two Arrows</h3>
<p>"Ann or Bob" means: if Ann doesn't come, then Bob does. And also the other way round: if Bob doesn't come, then Ann does. So <b>each rule gives two arrows</b>. It is the same with "if Ann comes, Cy comes". If Cy doesn't come, then Ann doesn't either.</p>
<p>For each person draw two boxes, one for "comes" and one for "doesn't". Then draw the arrows for all five rules:</p>
<img src="img/arrows.svg" alt="eight boxes; on the left Ann, Cy and no Bob form a ring of arrows, on the right Bob, no Cy and no Ann form another; from the left ring arrows lead over Dora and over no Dora to the right ring, which is blue"/>
<p>Now you see it at a glance. On the left there is a ring: if one of the three is right, all are. On the right there is one too. And all arrows between them go from left to right. If you begin on the left, you always end up on the right. From the right you never get back.</p>
<p>So the right side is the true one: Bob comes, Cy doesn't, and Ann doesn't.</p>

<h3 id="choosing-values">So What Do You Do?</h3>
<p>There are two ways, a simple one and a quick one.</p>
<p><b>The simple way.</b> Take somebody who isn't settled yet. Assume that they come, and follow the arrows. If you never meet both boxes of the same person, keep it all. If you do, assume the opposite. If that goes wrong as well, there is no list.</p>
<p>Can something you have kept become wrong later? No. You have followed all the arrows. So what you have kept doesn't ask for anything new.</p>
<p><b>The quick way.</b> Find the rings, that is all boxes from which you can get to each other. If "Ann" and "no Ann" lie in the same ring, there is no list. Otherwise take of each person the box that lies <em>further along the arrows</em>. A single walk through all the arrows is enough for that.</p>
<p>On 1,000 made-up examples I compared the quick way with trying all lists. Both always said the same.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>Look at how many people a rule names:</p>
<ul>
<li><b>Two at most,</b> of the kind "this or that", "not both", "if this, then that". Take this.</li>
<li><b>"If all of these come, then that one comes too."</b> There may be many in front, but only one behind. That is quick as well, with <a href="../horn-sat/index.html">another method</a>.</li>
<li><b>Each rule names many, but each person is only in a few.</b> Then it helps to <a href="../moser-tardos/index.html">throw the dice again</a> wherever something is wrong.</li>
<li><b>Three people, all mixed up.</b> Then you need a large program that searches cleverly. It can take long.</li>
<li><b>You want as many guests as possible.</b> Then this doesn't help. It finds some list, not the best.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Never forget the second arrow.</b> "If Ann, then Cy" is also "if no Cy, then no Ann". With only one of them the answers are wrong.</p>
<p><b>Ann has to come.</b> That is a rule about one person. Write it as "Ann or Ann", then it fits.</p>
<p><b>"Exactly one of the two" is two rules:</b> one of them at least, and not both.</p>
<p><b>Which end is further along?</b> Some programs number the rings from the front and some from the back. Try it with the four guests, then you know.</p>
<p>In books this is called 2-SAT. The rings are strongly connected components, and Robert Tarjan's <a href="../tarjan-scc/index.html">method</a> finds them in one walk.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>guest_list(rules) {
  for each rule "x or y" {
    arrow from "not x" to y
    arrow from "not y" to x
  }
  ring <- the ring of each box, numbered from the end
                                # one walk, see Tarjan
  for each person p {
    if ring[p] = ring[not p]: return "no list"
    p comes if ring[p] &lt; ring[not p]
  }                               # further along wins
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>These are the five rules. In each there are two names, and one of the two has to be right. A minus sign means "doesn't come". So "-Ann Cy" says: Ann doesn't come, or Cy does. That is the same as "if Ann comes, then Cy". Add "Ann" as a sixth rule. Is there still a list?</p>
'''
demo_js = ESC + r'''

function tsRun() {
    const vars = [], id = {}, clauses = [], bad = [];
    const litOf = s => { const neg_ = s.startsWith('-') || s.startsWith('!') || s.startsWith('¬'), v = neg_ ? s.slice(1) : s; if (!v) return null; if (!(v in id)) { id[v] = vars.length; vars.push(v); } return neg_ ? neg(id[v]) : lit(id[v]); };
    document.getElementById('tsin').value.split(/[\n,]+/).map(s => s.trim()).filter(Boolean).forEach(c => {
        const p = c.split(/[\s∨|]+/).filter(w => w && w !== 'or');
        const ls = p.map(litOf);
        if (ls.length === 1 && ls[0] !== null) clauses.push([ls[0], ls[0]]);
        else if (ls.length === 2 && ls.every(l => l !== null)) clauses.push(ls); else bad.push(c);
    });
    const v = twoSat(vars.length, clauses), name = l => (l & 1 ? 'no ' : '') + vars[l >> 1];
    let msg;
    if (!v) msg = '<b>There is no list.</b> For somebody, coming and not coming each lead to the other.';
    else msg = '<b>There is a list.</b> ' + [['comes', 'come', vars.filter((x, i) => v[i])], ['doesn’t', 'don’t', vars.filter((x, i) => !v[i])]].filter(w => w[2].length).map(([one, more, who]) => escapeHtml(who.join(', ')) + ' ' + (who.length === 1 ? one : more)).join('; ') + '.<br/>The rules: ' +
        clauses.map(([a, b]) => { const ok = (l => (l & 1) ? !v[l >> 1] : v[l >> 1]); return '(' + escapeHtml(name(a)) + (a === b ? '' : ' or ' + escapeHtml(name(b))) + ') ' + (ok(a) || ok(b) ? '✓' : '✗'); }).join(' ');
    document.getElementById('tsout').innerHTML = '<p>' + clauses.length + (clauses.length === 1 ? ' rule for ' : ' rules for ') + vars.length + (vars.length === 1 ? ' person. ' : ' people. ') + msg + (bad.length ? '<br/>Left out, because a rule needs one or two names: ' + bad.map(escapeHtml).join(', ') : '') + '</p>';
}
function tsExample(s) { document.getElementById('tsin').value = s; tsRun(); }
'''
demo_html = r'''
<div id="demo">
  <textarea id="tsin" rows="3" cols="60" oninput="tsRun()">Ann Bob, -Ann Cy, -Bob -Cy, -Cy Dora, -Dora Bob</textarea><br/>
  <button onClick="tsExample('Ann Bob, -Ann Bob, Ann -Bob, -Ann -Bob')">No list</button>
  <button onClick="tsExample('Ann Bob, -Ann Cy, -Bob -Cy, Cy Dora, -Dora -Ann, Bob Dora')">Six rules</button>
  <button onClick="tsExample('Ann Bob, -Ann Cy, -Bob -Cy, -Cy Dora, -Dora Bob')">The party</button>
  <div id="tsout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1016/0020-0190(79)90002-4">A Linear-Time Algorithm for Testing the Truth of Certain Quantified Boolean Formulas</a> - Aspvall, Plass and Tarjan (1979), the algorithm.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/2-satisfiability">2-satisfiability</a> - Wikipedia, with many applications.</li>',
]
page('two-sat/index.html', '2-SAT', body, 'cores/two-sat.js', demo_js, demo_html, 'tsRun();', further)
