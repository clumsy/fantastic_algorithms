import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>It rained in the night, and now it is freezing. Can you catch your bus? Nobody has told you. But you know a few rules about roads and buses, and from them you can work it out.</p>
<p>That is a special kind of thinking. You begin with what you know for certain. Then you look which rule applies, and learn something new. With that perhaps the next rule applies. When nothing new comes, you are done.</p>
<p>You never have to guess, and never take anything back. So a computer can do it even with millions of rules. That is how a program finds out which other programs have to be installed too, who is allowed to open a file, or what follows from the facts in a database.</p>
<p>I like it because everything that comes out is certain. What isn't certain is simply left out.</p>

<h3 id="rules-and-facts">Will There Be a Bus?</h3>
<p>We know two facts:</p>
<ul>
<li>It rained.</li>
<li>It is freezing.</li>
</ul>
<p>And there are four rules:</p>
<ul>
<li>If it rained, the road is wet.</li>
<li>If the road is wet and it is freezing, there is ice.</li>
<li>If there is ice, no bus runs.</li>
<li>If no bus runs and the car is broken, I walk.</li>
</ul>
<p>Take what you know one after the other. Each time look at the rules in which it is a condition, and <b>count how many conditions are still missing</b>:</p>
<table class="steps words">
<thead><tr><th>we know</th><th>which rule has waited for it?</th><th>so</th></tr></thead>
<tbody>
<tr><td>it rained</td><td>wet road: nothing missing now</td><td>the road is wet</td></tr>
<tr><td>it is freezing</td><td>ice: one still missing</td><td></td></tr>
<tr><td>the road is wet</td><td>ice: nothing missing now</td><td>there is ice</td></tr>
<tr><td>there is ice</td><td>no bus: nothing missing now</td><td class="result">no bus runs</td></tr>
<tr><td>no bus runs</td><td>walk: one still missing</td><td></td></tr>
</tbody>
</table>
<p>That's all. No bus runs, and this is certain. Do I have to walk? We don't know. Nobody has said that the car is broken. So we don't claim it either.</p>
<img src="img/chain.svg" alt="it rained leads to wet road; wet road and freezing together lead to ice; ice leads to no bus; no bus and car broken would lead to walk, but these two boxes are grey because car broken isn't known"/>

<h3 id="the-least-model">Why You Never Have to Guess</h3>
<p>Everything we wrote down was forced. If the facts and the rules are true, then these things are true as well, whatever else happens in the world. So the list is as short as possible. Nothing in it can be left out.</p>
<p>And is it enough? Can it be that the car works, and I don't walk? Yes. Go through the rules. For each of them either everything is fulfilled, or a condition is missing, and then it asks for nothing. So all rules are happy with our list.</p>

<h3 id="contradictions">What if Something Can't Be?</h3>
<p>Now a neighbour comes and says: "There is no ice!" You write that down as a rule too: <b>if there is ice, something is wrong.</b> This time you come to ice as before, and the rule applies.</p>
<p>So the facts, the rules and the neighbour don't fit together. One of them must be wrong. Which one you don't know, but you can go back from the ice and find everything that has led to it.</p>
<p>With such rules you can also say that two things don't go together. "If the bus runs and no bus runs, something is wrong."</p>

<h3 id="one-counter-for-each-rule">One Number for Each Rule</h3>
<p>You don't have to read all the rules again after each new fact. For each rule you remember one number, how many of its conditions are missing. And for each fact you remember in which rules it occurs.</p>
<p>When a fact comes, you subtract one from these rules. If a number falls to 0, the rule applies. So each condition is looked at only once. A million rules with three conditions each are three million small steps, and that takes less than a second.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on what your rules look like:</p>
<ul>
<li><b>If this and this, then that.</b> Take this. The conclusion is a single thing.</li>
<li><b>Either this or that, always with two things.</b> That can be solved quickly as well, but in <a href="../two-sat/index.html">a different way</a>.</li>
<li><b>If this, then that or that.</b> Now you have to guess, and perhaps take it back. For that there are programs called SAT solvers. They are often quick, but nobody can promise it.</li>
<li><b>Each thing exactly once, as in a puzzle.</b> See <a href="../dancing-links/index.html">dancing links</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Not known doesn't mean false.</b> The result says "no bus runs" is certain. It doesn't say that the car works.</p>
<p><b>The same condition twice.</b> If a rule names it twice, count it only once. Otherwise one stays missing for ever.</p>
<p><b>Rules in a circle.</b> "If Ann comes, Bob comes. If Bob comes, Ann comes." Neither of them is forced, so neither is in the list. That is right.</p>
<p><b>"If it did not rain."</b> Such a condition isn't allowed. You would have to know that something will never come out, and you know that only at the end.</p>
<p>In books a rule of this kind is called a Horn clause, after the logician Alfred Horn, who wrote about them in 1951. The question whether everything fits together is Horn-SAT, and the way we went is forward chaining.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>what_is_certain(facts, rules) {
  for each rule r
    missing[r] <- how many different conditions it has
  known <- the facts
  for each x in known, also those that come later {
    for each rule r with x as a condition {
      missing[r] <- missing[r] - 1
      if missing[r] = 0 {
        if r says "something is wrong": stop
        add what follows from r to known,
            unless it is there already
      }
    }
  }
  return known
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Here are the facts and the rules from above. In front of the arrow stand the conditions, and behind it what follows. A fact has no condition. Now add a line with <code>-> car-broken</code>. Do I have to walk? Then add <code>ice -> false</code>, which is what the neighbour says.</p>
'''
demo_js = ESC + r'''

function hsRun() {
    const vars = [], id = {}, rules = [], bad = [];
    const vid = s => { if (!(s in id)) { id[s] = vars.length; vars.push(s); } return id[s]; };
    document.getElementById('hsin').value.split('\n').map(s => s.trim()).filter(Boolean).forEach(line => {
        const m = line.match(/^(.*?)(?:->|→)\s*(\S+)\s*$/);
        if (!m) { bad.push(line); return; }
        const body = m[1].split(/[\s,&∧]+/).filter(Boolean).map(vid), head = /^(false|⊥)$/i.test(m[2]) ? -1 : vid(m[2]);
        rules.push([body, head]);
    });
    const v = hornSat(vars.length, rules);
    document.getElementById('hsout').innerHTML = '<p>' +
        (v ? '<b>Certain:</b> ' + (vars.filter((_, i) => v[i]).map(escapeHtml).join(', ') || 'nothing') + '.<br/><b>Not known:</b> ' + (vars.filter((_, i) => !v[i]).map(escapeHtml).join(', ') || 'nothing') + '.'
           : '<b>That can’t be.</b> The facts lead to something that one of the rules forbids.') + (bad.length ? '<br/>No arrow in these lines: ' + bad.map(escapeHtml).join('; ') : '') + '</p>';
}
'''
demo_html = r'''
<div id="demo">
  <textarea id="hsin" rows="8" cols="40" style="max-width: 100%;" aria-label="the facts and rules" oninput="hsRun()">-> rained
-> freezing
rained -> wet-road
wet-road freezing -> ice
ice -> no-bus
no-bus car-broken -> walk</textarea>
  <div id="hsout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1016/0743-1066(84)90014-1">Linear-Time Algorithms for Testing the Satisfiability of Propositional Horn Formulae</a> - Dowling and Gallier (1984), the counter-based algorithm.</li>',
 '<li><a href="../two-sat/index.html">2-SAT</a> - the other classic easy case of satisfiability.</li>',
]
page('horn-sat/index.html', 'Horn-SAT', body, 'cores/horn-sat.js', demo_js, demo_html, 'hsRun();', further)
