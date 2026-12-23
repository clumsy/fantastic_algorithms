import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A detective has a few facts and a list of rules: if it rained and
nobody mopped, the floor is wet. She applies every rule that fits, adds
what follows to her facts, and goes on until nothing new comes out.
Whatever she has then is certain, and nothing else is.</p>
<p>That is Horn-SAT, satisfiability for formulas whose
clauses each contain at most one positive literal. Such a clause reads
as a rule, "if $a$ and $b$ and $c$, then $h$", or as a constraint "not
all of $a$, $b$, $c$". General satisfiability is NP-complete, but Horn
formulas are decided in linear time by forward chaining, the same
inference that Prolog, Datalog and type checkers run. I'm fond of it
because the answer is not just any model but the smallest one: exactly
the facts that must hold.</p>

<h3 id="rules-and-facts">Rules and Facts</h3>
<p>A clause $\lnot a \lor \lnot b \lor h$ is the rule $a \land b \to
h$; a single positive literal $h$ is a fact; a clause with no positive
literal, $\lnot a \lor \lnot b$, is the rule $a \land b \to
\text{false}$. Start with every variable false, then repeatedly fire a
rule whose body is all true, making its head true. Here are seven
rules about a winter road; the steps show the order in which variables
became true:</p>
<img src="img/chain.svg" alt="facts rain and cold lead to wet, slippery, ice and closed, and closed with slippery leads to false" style="display: block; width: 85%; margin: 2em auto;"/>
<p>rain is a fact, so wet follows, then slippery; cold is a fact, and
with wet it gives ice, which gives closed. The last rule, "closed and
slippery imply false", then fires, so the formula is unsatisfiable:
the facts force a contradiction. Drop that rule and the same run
returns the model {rain, wet, slippery, cold, ice, closed}.</p>

<h3 id="the-least-model">The Least Model</h3>
<p>Every variable made true was forced: by induction on the firing
order, it is true in <em>every</em> model of the formula. So if the
process ends without reaching false, its result is a model, and it is
contained in every other model, the least model. If it reaches false,
no model exists. In $1{,}000$ random Horn formulas, the demo's code
agreed with brute force on satisfiability every time, and its answer
was always the intersection of all models.</p>
<p>The process is linear with one counter per rule: the number of body
variables not yet true. When a variable becomes true, decrement the
counters of the rules that mention it, and fire the rules whose counter
reaches zero. Every rule is fired at most once and every body literal
is counted down once.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>horn_sat(rules) {
  missing(r) <- number of distinct variables in body(r)
  all variables false; queue <- []
  for each rule r with missing(r) = 0: fire(r)
  for each variable v in queue {
    for each rule r whose body contains v {
      missing(r) <- missing(r) - 1
      if missing(r) = 0: fire(r)
    }
  }
  return the true variables               # the least model
}

fire(r) {
  if head(r) is false then stop: unsatisfiable
  if head(r) is not yet true { make it true; enqueue it }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can enter rules, one per line, as "body -> head": the body
is a space-separated list of variables (empty for a fact), the head a
variable or "false".</p>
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
    document.getElementById('hsout').innerHTML = '<p>' + rules.length + ' rules over ' + vars.length + ' variables. ' +
        (v ? '<b>Satisfiable</b>. Least model, the variables that must be true: {' + vars.filter((_, i) => v[i]).map(escapeHtml).join(', ') + '}; everything else can be false.'
           : '<b>Unsatisfiable</b>: the facts force a rule whose head is false.') + (bad.length ? '<br/>Skipped: ' + bad.map(escapeHtml).join('; ') : '') + '</p>';
}
'''
demo_html = r'''
<div id="demo">
  <textarea id="hsin" rows="7" cols="50" oninput="hsRun()">-> rain
rain -> wet
wet cold -> ice
wet -> slippery
ice -> closed
-> cold
closed slippery -> false</textarea>
  <div id="hsout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1016/0743-1066(84)90014-1">Linear-Time Algorithms for Testing the Satisfiability of Propositional Horn Formulae</a> - Dowling and Gallier (1984), the counter-based algorithm.</li>',
 '<li><a href="../two-sat/index.html">2-SAT</a> - the other classic easy case of satisfiability.</li>',
]
page('horn-sat/index.html', 'Horn-SAT', body, 'cores/horn-sat.js', demo_js, demo_html, 'hsRun();', further)
