import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You play rock, the other plays paper, and you lose a point. Scissors would have won one. So you wish you had played scissors, and you wish it by $2$ points.</p>
<p>Write that down. Next time, play each move as often as you wish you had played it. That is a rule that a child can follow with a pencil and a sheet of paper. And yet it ends at perfect play.</p>
<p>Programs that beat the best poker players in the world learned with this rule. Nobody told them how to bluff. They played against themselves, billions of times, and wrote down what they regretted.</p>
<p>Sergiu Hart and Andreu Mas-Colell described the rule in 2000. In 2007 a group in Canada made it work for games with hidden cards.</p>
<p>I like it because it learns to play perfectly from nothing but its own mistakes.</p>

<h3 id="regret-matching">Three Rounds With a Notebook</h3>
<p>A win is $1$ point, a loss is $-1$, and a draw is $0$. After each round, ask what each move would have given you, and subtract what you got. Add that to your notes:</p>
<table class="steps">
<thead><tr><th>you</th><th>other</th><th>points</th><th>rock</th><th>paper</th><th>scissors</th></tr></thead>
<tbody>
<tr><td>rock</td><td>paper</td><td>&minus;1</td><td>0</td><td>1</td><td>2</td></tr>
<tr><td>scissors</td><td>rock</td><td>&minus;1</td><td>1</td><td>3</td><td>2</td></tr>
<tr><td>paper</td><td>paper</td><td>0</td><td class="result">0</td><td class="result">3</td><td class="result">3</td></tr>
</tbody>
</table>
<p>Look at the first round. Rock is what you played, so there is nothing to regret. Paper would have been a draw, that is $1$ better. Scissors would have won, that is $2$ better.</p>
<p><b>Now turn the notes into a plan.</b> After the first round they say $0$, $1$ and $2$. So play paper once in three times and scissors twice in three times. After the third they say $0$, $3$ and $3$. So toss a coin between paper and scissors.</p>
<p><b>A negative number counts as zero.</b> It says that you are glad you didn't do it.</p>

<h3 id="why-the-average">Look at the Average</h3>
<p>Let two players do this against each other. What you see is a chase. One plays a lot of paper, so the other learns scissors. Then the first learns rock, and so on. It never settles down.</p>
<p><b>But take the average of all rounds.</b> It gets closer and closer to a third for each move. And that is the best plan there is. If you play all three equally often and at random, nobody can gain anything against you.</p>
<p><b>Why does this always work?</b> The rule makes sure that your regret per round becomes small, whatever the other does. After $10{,}000$ rounds it is about a hundredth of what it was. So there is no single move that would have been much better against everything that came. If that is true for both of you, neither can do much better against the other's average. That is what people call an equilibrium.</p>

<h3 id="kuhn-poker">Poker With Three Cards</h3>
<p>Now a game where you don't see everything. There are only a jack, a queen and a king. You and I each put one coin on the table and get one card. You may bet one more coin or not. If you bet, I pay as well and we compare the cards, or I give up and you take the coins.</p>
<p>What would you do with the jack? It can never win when we compare cards. So a bet looks foolish. Here is what the program does after $10{,}000$ rounds with itself:</p>
<table class="steps">
<thead><tr><th>your card</th><th>jack</th><th>queen</th><th>king</th></tr></thead>
<tbody>
<tr><td>you bet at once</td><td class="result">22%</td><td>0%</td><td class="result">67%</td></tr>
<tr><td>I pay after your bet</td><td>0%</td><td>34%</td><td>100%</td></tr>
</tbody>
</table>
<p><b>It bluffs.</b> With the jack it bets about once in five times, and nobody told it to.</p>
<p><b>And it bluffs exactly the right amount.</b> It bets the king three times as often as the jack. Say I hold the queen and you bet. In three cases out of four you have the king, and paying costs me $2$ coins. In the fourth you have the jack, and I win $2$. On average that is $-1$. If I give up, I lose my first coin, and that is $-1$ too. So whatever I do, it makes no difference.</p>
<p>If you bluffed less, I would always give up. If you bluffed more, I would always pay. In this game the first player still loses, one coin in $18$ rounds. But it can't be done better.</p>

<h3 id="counterfactual-regret">One Page for Each Situation</h3>
<p>You can't keep a single list of regrets for poker. What is right with a king is wrong with a jack. So take one page for each situation that you can tell apart, here your card and what was bet so far. There are $12$ such pages in the small game.</p>
<p><b>You can't make a page for my card</b>, because you don't see it. All deals that look the same to you share a page and a plan.</p>
<p><b>Not every note counts the same.</b> Some situations hardly ever happen. So multiply each regret by how likely it is that the cards and I lead there. Leave yourself out of it. Otherwise you would never learn anything about places that you avoid at the moment.</p>
<p>This is called counterfactual regret minimisation, or CFR. If the regret on every page gets small, it is also small for the whole game.</p>

<h3 id="how-long-it-takes">How Long It Takes</h3>
<p>How much could someone win against the average plan if he knew it by heart? For the game with three cards it is this many coins per round:</p>
<table class="steps">
<thead><tr><th>rounds with itself</th><th>others can win</th></tr></thead>
<tbody>
<tr><td>10</td><td>0.091</td></tr>
<tr><td>100</td><td>0.023</td></tr>
<tr><td>1,000</td><td>0.0065</td></tr>
<tr><td>10,000</td><td class="result">0.0015</td></tr>
</tbody>
</table>
<p>So a hundred times as many rounds make it about ten times better or a little more. In the drawing that is a straight line downwards:</p>
<img src="img/convergence.svg" alt="how much others can win against the average plan, falling from about 0.1 after 10 rounds to about 0.001 after 10,000, a little lower for CFR+ than for CFR"/>
<p>The red line is CFR+. It never lets a note fall below zero. A move that was bad for a long time can then come back at once. In 2015 CFR+ solved a real kind of poker, hold'em for two with fixed bets. That took $900$ years of computing time, spread over $4{,}800$ processors.</p>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p>There are some small traps:</p>
<ul>
<li><b>Use the average, not the last plan.</b> The last one may be anywhere in the chase.</li>
<li><b>Two players, and what one wins the other loses.</b> Only then is there a promise. With six players it has worked well at the poker table, but nobody can prove that it must.</li>
<li><b>It plays safe.</b> The plan can't be beaten, but it doesn't make the most of a weak player either.</li>
<li><b>Small games don't need it.</b> If you can write down the whole table of points, <a href="../simplex/index.html">linear programming</a> gives the exact answer.</li>
</ul>
<p>In general, the regret of a move $a$ after $T$ rounds is $R^T(a) = \sum_t (u_t(a) - u_t)$. Here $u_t(a)$ is what $a$ would have given in round $t$, and $u_t$ is what you got. The next plan plays $a$ in proportion to $\max(R^T(a), 0)$. The regret per round then shrinks like $1 / \sqrt{T}$. A close relative is <a href="../multiplicative-weights/index.html">multiplicative weights</a>.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>plan(notes) {
  for each move a: p[a] <- max(notes[a], 0)
  if all are 0: play every move equally often
  else: divide p by its sum
}

# what the game is worth to the one who moves
play(situation, mine, theirs) {
  if the game is over: return the points
  page <- my card and the bets so far
  p <- plan(notes[page])
  for each move a:
    u[a] <- play(after a, mine * p[a], theirs)
  v <- sum of p[a] * u[a]
  for each move a {
    notes[page][a] += theirs * (u[a] - v)
    total[page][a] += mine * p[a]
  }
  return v
}
# mine, theirs: how likely each side leads here
# (the two swap places at every move)

repeat many times: play every deal
answer: total, divided by its sum, for each page
</code></pre>

<h3 id="demo">Demo</h3>
<p>Let the program play the game with three cards against itself. The table says how often it bets or pays, for each card and situation. Start with $10$ rounds, then take more, and watch the bluff with the jack find its place.</p>
'''
demo_js = ESC + r'''

function rmRun() {
    const T = +document.getElementById('rmt').value, plus = document.getElementById('rmp').checked, t0 = performance.now(), s = kuhnCFR(T, plus), ms = performance.now() - t0;
    const card = ['J', 'Q', 'K'], hist = { '': 'first to act', 'p': 'after a check', 'b': 'facing a bet', 'pb': 'facing a bet after checking' };
    const row = (who, h) => '<tr><td style="padding-right: 1em;">' + who + ', ' + hist[h] + (h === 'b' || h === 'pb' ? ': call' : ': bet') + '</td>' + [0, 1, 2].map(c => '<td style="padding: 0 0.6em; text-align: right;">' + (s[c + h] * 100).toFixed(1) + '%</td>').join('') + '</tr>';
    document.getElementById('rmout').innerHTML = '<table style="font-size: 0.9em; border-collapse: collapse;"><tr><th></th><th>J</th><th>Q</th><th>K</th></tr>' +
        row('Player 1', '') + row('Player 2', 'p') + row('Player 2', 'b') + row('Player 1', 'pb') + '</table>' +
        '<p>' + T.toLocaleString('en-US') + ' rounds of ' + (plus ? 'CFR+' : 'CFR') + ' in ' + ms.toFixed(0) + ' ms. Player 1 gets ' + kuhnValue(s).toFixed(4) + ' coins per round (perfect play: −1/18 = −0.0556). Someone who knows the plan can win ' + kuhnExploitability(s).toFixed(4) + ' more' +
        '. Player 1 bluffs the jack ' + (s['0'] * 100).toFixed(1) + '% and bets the king ' + (s['2'] * 100).toFixed(1) + '%, ' + (s['0'] > 0.001 ? (s['2'] / s['0']).toFixed(2) + ' times as often (perfect play: 3 times).' : 'and in perfect play the second is three times the first.') + '</p>';
}
'''
demo_html = r'''
<div id="demo">
  <label>rounds <select id="rmt"><option>10</option><option>100</option><option>1000</option><option selected>10000</option><option>50000</option></select></label>
  <label><input type="checkbox" id="rmp"/> CFR+</label>
  <button onClick="rmRun()">Play</button>
  <div id="rmout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1111/1468-0262.00153">A Simple Adaptive Procedure Leading to Correlated Equilibrium</a> - Hart and Mas-Colell (2000), regret matching.</li>',
 '<li>Regret Minimization in Games with Incomplete Information - Zinkevich, Johanson, Bowling and Piccione (2007), NeurIPS, CFR.</li>',
 '<li><a rel="external" href="https://doi.org/10.1126/science.1259433">Heads-up Limit Hold\'em Poker Is Solved</a> - Bowling, Burch, Johanson and Tammelin (2015), with CFR+.</li>',
 '<li><a rel="external" href="https://arxiv.org/abs/1407.5042">Solving Large Imperfect Information Games Using CFR+</a> - Tammelin (2014).</li>',
 '<li>A Simplified Two-Person Poker - Kuhn (1950), in Contributions to the Theory of Games I.</li>',
]
page('regret-matching/index.html', 'Regret Matching and CFR', body, 'cores/regret-matching.js', demo_js, demo_html, 'rmRun();', further)
