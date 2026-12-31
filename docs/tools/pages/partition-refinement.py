import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>People are standing in a hall in groups. Somebody calls, "Everybody with a dog, step forward!" In each group some step forward and some stay behind. So every group with both kinds in it has become two.</p>
<p>That is easy. But imagine a million people, and only three have a dog. Do you have to go through all the groups? It would be nice if only <b>those three had to move</b>, and nobody else even had to be asked.</p>
<p>It can be done. Everybody stands in one long row, and each group is a piece of it. Whoever is called changes places with somebody at the front of the group. That's all.</p>
<p>What is it good for? For finding out what is really different. You keep asking questions, and in the end only those who answer everything alike stand together. That is how programs are made smaller, and how parts of a program that do the same are found.</p>
<p>I like it because only those who are called have any work.</p>

<h3 id="classes-as-slices">Seven People in a Row</h3>
<p>There are two groups. Ann, Bob and Cleo stand together, and next to them Dan, Eve, Finn and Gus. Cleo and Eve have a dog.</p>
<p>Cleo is called. She changes places with the first of her group, and that is Ann. Then Eve. She changes places with the first of hers, and that is Dan. Now those with a dog stand at the front of each group, and you only have to draw a new line behind them:</p>
<table class="steps words">
<thead><tr><th>who is called</th><th>the row</th></tr></thead>
<tbody>
<tr><td></td><td>Ann, Bob, Cleo | Dan, Eve, Finn, Gus</td></tr>
<tr><td>with a dog: Cleo, Eve</td><td><b>Cleo</b> | Bob, Ann | <b>Eve</b> | Dan, Finn, Gus</td></tr>
<tr><td>with glasses: Ann, Bob, Gus</td><td>Cleo | <b>Ann, Bob</b> | Eve | <b>Gus</b> | Finn, Dan</td></tr>
</tbody>
</table>
<p>In the third row everybody in the group of Ann and Bob has glasses. So nobody is left behind, and the group stays as it was. Cleo and Eve weren't called, and nobody has even looked at their groups.</p>
<img src="img/hall.svg" alt="seven people in a row in two groups; Cleo changes places with Ann and Eve with Dan; below, after that, there are four groups, and the two new ones with a dog are orange"/>
<p>For this you need three small lists. Who stands at which place, where each person stands, and to which group each belongs. If three people are called, there are three swaps, however large the groups are.</p>

<h3 id="minimising-an-automaton">Which Fields Are Really Different?</h3>
<p>Here is a small game with five fields and two buttons, left and right. Each button takes you to another field. On field 5 you win:</p>
<table class="steps">
<thead><tr><th>field</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th></tr></thead>
<tbody>
<tr><td>left</td><td>2</td><td>2</td><td>2</td><td>2</td><td>2</td></tr>
<tr><td>right</td><td>3</td><td>4</td><td>3</td><td>5</td><td>3</td></tr>
</tbody>
</table>
<p>Are all five needed? Perhaps two of them do exactly the same, and then one is enough. Put all fields into one group, and ask questions until nothing changes any more:</p>
<table class="steps words">
<thead><tr><th>who steps forward?</th><th>who</th><th>groups</th></tr></thead>
<tbody>
<tr><td>whoever wins</td><td>5</td><td>5 | 1, 2, 3, 4</td></tr>
<tr><td>whoever gets to 5 with "right"</td><td>4</td><td>5 | 4 | 1, 2, 3</td></tr>
<tr><td>whoever gets to 4 with "right"</td><td>2</td><td>5 | 4 | 2 | 1, 3</td></tr>
<tr><td>whoever gets to 2 with "left"</td><td>all</td><td class="result">5 | 4 | 2 | 1, 3</td></tr>
</tbody>
</table>
<p>Fields 1 and 3 stay together. Whatever buttons you press, from both of them you win or lose in just the same way. So you can make one field of them, and the game has only four.</p>
<p>Programs that search in texts are full of such games. There they often have thousands of fields, and afterwards perhaps a tenth of them.</p>

<h3 id="only-the-smaller-half">Only Ask About the Smaller Half</h3>
<p>Whenever a group falls in two, you can ask with both halves, "who gets there?" But one of them is enough. If you know who gets to the whole old group and who gets to the one half, you also know who gets to the other.</p>
<p>So always take the smaller half. Each time a field is part of a question again, its group is at most half as large as before. For a thousand fields that can happen only ten times, and for a million twenty times.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on whether groups fall apart or grow together:</p>
<ul>
<li><b>Large groups fall into smaller and smaller ones.</b> Take this.</li>
<li><b>Small groups become larger ones.</b> Then take <a href="../union-find/index.html">union-find</a>. It is the opposite.</li>
<li><b>Only a few questions and not many people.</b> Then simply make new lists each time.</li>
<li><b>All answers are known beforehand.</b> Then write down for each person all answers one after the other, and sort by that.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Call nobody twice.</b> If Cleo is called again, she swaps with somebody who was already right.</p>
<p><b>If everybody steps forward,</b> the group stays as it is. Otherwise you get an empty group.</p>
<p><b>Write down both places when you swap.</b> The person who has to make room has a new place too.</p>
<p><b>The order in the row gets mixed up.</b> If it matters to you, you need another way.</p>
<p>John Hopcroft found the trick with the smaller half in 1971. In books the method is called partition refinement, and the game with the fields is called an automaton.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>step_forward(called) {
  for each x in called {
    g <- the group of x
    swap x with the one at start[g] + forward[g]
    forward[g] <- forward[g] + 1
  }
  for each group g from which somebody was called
    if not everybody in it was called
      make a new group of the first forward[g]
}

which_are_the_same(fields, buttons) {
  groups <- those that win, all the others
  to_ask <- both groups
  while to_ask isn't empty {
    take a group T from it
    for each button b {
      step_forward(the fields that get to T with b)
      for each group that has fallen in two
        add the smaller half to to_ask
        (or both, if the whole was still in it)
    }
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Ten people have the numbers 0 to 9. Type in who has to step forward, and look at the row below. How many questions do you need until everybody stands alone? Below that is a game with twelve fields, and many of them do just the same.</p>
'''
demo_js = ESC + r'''

let prP = null;
function prReset() { prP = new Partition(10); prShow('All of them stand together'); }
function prShow(msg) {
    const classes = Array.from({ length: prP.count }, (_, c) => '{' + prP.members(c).sort((a, b) => a - b).join(' ') + '}');
    document.getElementById('prout').innerHTML = '<p>' + escapeHtml(msg) + '. The groups are ' + classes.join(' ') + '.</p><p>The row: <span style="font-family: monospace;">' + prP.elems.join(' ') + '</span></p>';
}
function prRefine() {
    const S = [...new Set(document.getElementById('prset').value.split(/[\s,]+/).map(Number).filter(x => Number.isInteger(x) && x >= 0 && x < 10))];
    const splits = prP.refine(S);
    prShow((S.length === 0 ? 'Nobody has' : S.join(', ') + (S.length === 1 ? ' has' : ' have')) + ' stepped forward, and ' + (splits.length === 0 ? 'no group has' : splits.length === 1 ? 'one group has' : splits.length + ' groups have') + ' fallen in two');
}
function prDFA() {
    // a random 4-state automaton, blown up to 12 states by giving each state copies
    // that behave the same: minimisation should find the 4 behaviours again (or fewer)
    const m = 4, n = 12, R = x => Math.floor(Math.random() * x);
    const baseDelta = Array.from({ length: m }, () => [R(m), R(m)]), baseAcc = Array.from({ length: m }, (_, i) => i === 0 || Math.random() < 0.3);
    const base = Array.from({ length: n }, (_, q) => q < m ? q : R(m)), copies = b => base.map((x, q) => x === b ? q : -1).filter(q => q >= 0);
    const delta = base.map(b => baseDelta[b].map(t => { const c = copies(t); return c[R(c.length)]; })), acc = base.map(b => baseAcc[b]);
    const cls = minimizeDFA(n, ['a', 'b'], delta, acc), groups = new Map();
    cls.forEach((c, q) => { if (!groups.has(c)) groups.set(c, []); groups.get(c).push(q); });
    const rows = delta.map((d, q) => '<tr><td>' + q + (acc[q] ? ' *' : '') + '</td><td>' + d[0] + '</td><td>' + d[1] + '</td><td>' + cls[q] + '</td></tr>').join('');
    document.getElementById('prdfa').innerHTML = '<table class="trace"><tr><th>field</th><th>left</th><th>right</th><th>group</th></tr>' + rows + '</table><p>On fields with a * you win. Of the ' + n + ' fields only ' + groups.size + ' are really different: ' + [...groups.values()].map(g => '{' + g.join(' ') + '}').join(' ') + '.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <label>step forward <input type="text" id="prset" value="1 3 5 7 9" size="16" /></label>
  <button onClick="prRefine()">Call them</button>
  <button onClick="prReset()">Start again</button>
  <div id="prout"></div>
  <button onClick="prDFA()">Another game</button>
  <div id="prdfa"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1137/0216062">Three Partition Refinement Algorithms</a> - Paige and Tarjan (1987), with coarsest-partition algorithms built on the same structure.</li>',
 '<li><a rel="external" href="https://doi.org/10.1142/S0129054199000125">Partition Refinement Techniques: An Interesting Algorithmic Tool Kit</a> - Habib, Paul and Viennot (1999), a survey of uses.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/DFA_minimization">DFA minimization</a> - Wikipedia, including Hopcroft\'s 1971 algorithm.</li>',
]
page('partition-refinement/index.html', 'Partition Refinement', body, 'cores/partition-refinement.js', demo_js, demo_html, 'prReset(); prDFA();', further)
