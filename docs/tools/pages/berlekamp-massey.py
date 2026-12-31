import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>In how many ways can you cover a board with dominoes, if it is three squares wide? For a board two squares long there are $3$ ways, for four squares $11$, for six $41$ and for eight $153$. What comes next?</p>
<p>You could draw them all. But look at the numbers, $1, 3, 11, 41, 153$. Take the last one four times and take away the one before it. $4 \cdot 41 - 11 = 153$. It fits. So the next is $4 \cdot 153 - 41 = 571$, and you haven't drawn a single domino.</p>
<p>A short rule like this can be seen with some luck. But what if it uses the last ten numbers? There is a method that finds it for certain. It doesn't even have to know how long the rule is.</p>
<p>The same method repairs the data on a scratched disc. And it shows that some "random" numbers aren't random at all.</p>
<p>I like it because it does what you would do too. It guesses, sees that it is wrong, and improves the guess.</p>

<h3 id="discrepancies">Guess, Miss, Repair</h3>
<p>Read the numbers one by one. Keep the shortest rule that fits everything you have seen so far. When the next number comes, look if the rule would have said the same:</p>
<table class="steps">
<thead><tr><th>rule so far</th><th>says</th><th>comes</th><th>misses by</th></tr></thead>
<tbody>
<tr><td>everything is 0</td><td>0</td><td>1</td><td>1</td></tr>
<tr><td>3 · last</td><td>9</td><td>11</td><td>2</td></tr>
<tr><td>3 · last + 2 · before</td><td>39</td><td>41</td><td>2</td></tr>
<tr><td>4 · last − before</td><td>153</td><td>153</td><td class="result">0</td></tr>
<tr><td>4 · last − before</td><td>571</td><td>571</td><td class="result">0</td></tr>
</tbody>
</table>
<p>How do you get from one rule to the next? At the $11$ the rule missed by $2$. The number before the last one is $1$. Add it twice, and you have the missing $2$. So the new rule is three times the last and twice the one before.</p>
<p>At the $41$ it misses by $2$ again. Now comes the trick. <b>Take an old rule that has missed as well.</b> The rule "three times the last" was right at first and then missed by $2$ at the $11$. So $11 - 3 \cdot 3$ is $2$. That is exactly what is missing now. Add the last number once, and take away the one before three times:</p>
<p>$$3 + 1 = 4 \text{ times the last}, \qquad 2 - 3 = -1 \text{ times the one before}$$</p>
<p>And why doesn't that spoil the earlier numbers? Because the old rule was right there. It adds nothing in those places. So the repair works only where it is needed.</p>

<h3 id="how-many-terms">How Many Numbers Do You Need?</h3>
<p>If the rule uses the last two numbers, four are enough to find it. For a rule with ten you need twenty. <b>Twice the length is always enough,</b> and with fewer you can't be sure.</p>
<p>But every row of numbers has <em>some</em> rule. How do you know if it means anything? Look at how long it gets:</p>
<img src="img/profile.svg" alt="how long the rule is after each of thirty numbers; the blue line climbs to 4 and stays there, the red line for random numbers keeps climbing to about 15"/>
<p>The blue row really has a rule, with four numbers. After eight numbers it has been found, and it never changes again. The red row is random. There the rule gets longer and longer, and it is always about half as long as the row.</p>
<p>So a rule is worth something if it is much shorter than half. This is how random numbers are tested. If a short rule comes out, somebody can predict them.</p>

<h3 id="the-nth-term">Jumping Ahead</h3>
<p>What is the number for a board with two thousand million million squares? With the rule you could go on step by step, but that would take years.</p>
<p>Jump instead. From the rule for one step you can work out a rule for two steps, from that one for four, and then for eight. After fifty doublings you are there. It is the same trick as in <a href="../binary-exponentiation/index.html">fast powers</a>. Since the numbers get enormous, one usually calculates on a <a href="../modular-inverse/index.html">clock</a> with a large prime number of hours.</p>

<h3 id="what-it-is-good-for">What It Is Good For</h3>
<p>It helps whenever each number is a mixture of the ones before it:</p>
<ul>
<li><b>Counting problems.</b> Write a slow program for the first thirty cases. Find the rule. Then jump to the case that you really want.</li>
<li><b>Scratched discs and QR codes.</b> The places of the errors are hidden in such a rule. See <a href="../reed-solomon/index.html">Reed-Solomon codes</a>.</li>
<li><b>Testing random numbers.</b> A short rule means that they are easy to predict.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>A rule isn't a proof.</b> It fits the numbers you have put in. Calculate a few more with the slow program and compare.</p>
<p><b>Too few numbers.</b> If you put in ten and get a rule of length five, it says nothing. Any ten numbers do that.</p>
<p><b>Not every row has one.</b> The primes have none, and neither have the factorials $1, 2, 6, 24$. There the rule gets longer and longer.</p>
<p><b>You have to divide.</b> To repair a miss of $3$ with an old one of $2$, you take the old rule one and a half times. With whole numbers that gives fractions, and they become long. On a clock with a prime number of hours dividing always works.</p>
<p>Elwyn Berlekamp found it in 1968 for repairing messages, and James Massey saw a year later that it finds the shortest rule. In books such a rule is a linear recurrence, and the miss is the discrepancy.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>find_rule(s) {
  rule <- everything is 0,  length <- 0
  old <- "the number itself", missed by 1
  for each number s[i] {
    d <- s[i] - what rule says
    if d = 0: go on
    before <- rule
    rule <- rule + (d / old miss) times old,
              moved along to this place
    if length &lt;= i / 2 {       # it must get longer
      old <- before, its miss <- d
      length <- i + 1 - length
    }
  }
  return rule
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>These are the numbers of the domino boards. The page finds the rule, goes on with the row, and jumps far ahead. The table shows where the rule missed. Leave out the last four numbers. Is the rule still the same? Then type your telephone number.</p>
'''
demo_js = ESC + r'''

function bmRun() {
    const out = document.getElementById('bmout'), terms = document.getElementById('bms').value.split(/[\s,]+/).filter(x => x !== '');
    if (!terms.length || terms.some(x => !/^-?\d+$/.test(x))) { out.textContent = 'Write whole numbers with commas or spaces between them.'; return; }
    const s = terms.map(x => Number(BigInt(x) % BigInt(P))), steps = [], c = berlekampMassey(s, steps), L = c.length;
    const nStr = document.getElementById('bmn').value.trim();
    let html = '<p>The shortest rule uses ' + (L === 1 ? 'the last number: ' : 'the last ' + L + ' numbers: ') + (L ? 's<sub>i</sub> = ' + c.map((x, j) => { const v = x > P / 2 ? P - x : x; return (x > P / 2 ? '−' : '') + (v === 1 ? '' : v + ' ') + 's<sub>i−' + (j + 1) + '</sub>'; }).join(' + ').replace(/\+ −/g, '− ') : 'everything is 0') + '.' +
        (2 * L > s.length ? ' But don\'t trust it. For a rule of this length you need at least ' + 2 * L + ' numbers, and there are only ' + s.length + '.' : '') + '</p>';
    const more = []; for (let k = s.length; k < s.length + 8; k++) more.push(nthTerm(c, s, k));
    html += '<p>Then come ' + more.join(', ') + '.</p>';
    if (/^\d+$/.test(nStr)) { const n = Number(BigInt(nStr) > 9007199254740991n ? 9007199254740991n : BigInt(nStr)); html += '<p>Number ' + n + ', counted from 0, is ' + nthTerm(c, s, n) + ' on a clock with ' + P + ' hours. All numbers here are on that clock.</p>'; }
    html += '<table style="font-size: 0.85em; border-collapse: collapse;"><tr><th style="text-align: left; padding-right: 1em;">number</th><th style="text-align: left; padding-right: 1em;">misses by</th><th style="text-align: left;">length of the rule</th></tr>' +
        steps.map(st => '<tr><td>' + st.i + '</td><td>' + (st.d ? st.d : '0') + '</td><td>' + st.L + '</td></tr>').join('') + '</table>';
    out.innerHTML = html;
}
'''
demo_html = r'''
<div id="demo">
  <label>numbers <input id="bms" size="50" value="1, 3, 11, 41, 153, 571, 2131, 7953"/></label><br/>
  <label>jump to <input id="bmn" size="22" value="1000000000000000"/></label>
  <button onClick="bmRun()">Find the rule</button>
  <div id="bmout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1109/TIT.1969.1054260">Shift-Register Synthesis and BCH Decoding</a> - Massey (1969).</li>',
 '<li>Algebraic Coding Theory - Berlekamp (1968), the original decoding algorithm.</li>',
 '<li><a rel="external" href="https://doi.org/10.1109/TIT.1986.1057137">Solving Sparse Linear Equations over Finite Fields</a> - Wiedemann (1986), which uses it to solve large sparse linear systems.</li>',
]
page('berlekamp-massey/index.html', 'Berlekamp-Massey', body, 'cores/berlekamp-massey.js', demo_js, demo_html, 'bmRun();', further)
