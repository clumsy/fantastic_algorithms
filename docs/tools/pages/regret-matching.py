import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You play rock against paper and lose a point. Scissors would have won
one, so you regret not playing it by $2$. Paper would have drawn, so you
regret that by $1$. Next time, play scissors two times in three and paper one
time in three. Keep adding up your regrets like this, and your average play
ends up close to perfect.</p>
<p>This post describes regret matching and counterfactual regret
minimisation (CFR), the methods behind the programs that solved and then
beat professionals at poker. Regret matching (Hart and Mas-Colell, 2000)
is a rule for playing a repeated game: play each action in proportion to
how much you regret not having always played it. When both players of a
two-player zero-sum game follow it, their <em>average</em> strategies
approach a Nash equilibrium. CFR (Zinkevich, Johanson, Bowling and
Piccione, 2007) applies the same rule separately at every decision point
of a game with hidden cards, and its variant CFR+ solved heads-up limit
Texas hold'em in 2015. It is the standard way to approximate
equilibria of two-player zero-sum games with hidden information that are
too large for linear programming.</p>
<p>I like it because a rule a person could follow
from a notebook of past mistakes ends at optimal play.</p>

<h3 id="regret-matching">Regret Matching</h3>
<p>In round $t$ a player uses a mixed strategy $\sigma^t$ and gets
expected payoff $u(\sigma^t)$ against what the opponent did. The
<em>regret</em> of action $a$ is how much more it would have earned,
summed over the rounds so far:
$$R^T(a) = \sum_{t \le T} \big(u(a) - u(\sigma^t)\big).$$
Regret matching plays each action with probability proportional to its
positive regret, $\sigma^{T+1}(a) \propto \max(R^T(a), 0)$, and uniformly
if no regret is positive. Its average regret per round shrinks like
$1/\sqrt{T}$, whatever the opponent does.</p>
<p>In a zero-sum game that has a
consequence: if both players' average regrets are at most $\epsilon$,
the pair of <em>average</em> strategies is a $2\epsilon$-equilibrium,
because neither player could have gained more than $\epsilon$ per round
by any fixed strategy, best responses to the other's average included.
The strategies played in each round may cycle forever, as they do in
rock-paper-scissors; only their averages converge.</p>

<h3 id="counterfactual-regret">Counterfactual Regret</h3>
<p>A poker player does not know the opponent's cards, so the decision is
taken at an <em>information set</em>: the player's own cards and the
betting so far, grouping all the deals consistent with them. The number
of pure strategies grows exponentially with the number of information
sets, so regret matching over whole strategies is hopeless.</p>
<p>CFR keeps a
separate regret for each action at each information set. In each
iteration it walks the game tree, computes for each action the value of
taking it here and following the current strategy afterwards, and adds
the difference from the current strategy's value, weighted by the
probability that chance and the opponent bring play to this information
set. That weight is the <em>counterfactual</em> part: the player's own
probability of getting here is left out, as if the player had steered
here deliberately.</p>
<p>Zinkevich et al. proved that the overall regret is at
most the sum of these local regrets, so the average strategy again
converges to an equilibrium.</p>
<p>Kuhn poker is the classic test: three cards, jack, queen and king,
one dealt to each player, an ante of $1$ and at most one bet of $1$.
Its equilibria are known exactly. The first player loses $1/18$ per hand
on average; it bluffs with the jack with some probability $\alpha \le 1/3$,
bets the king with probability $3\alpha$ and never bets the queen.
CFR found that family: after $20{,}000$ iterations its value was
$-0.0556$, and no deviation gained either player more than $0.0016$.
<em>CFR+</em> (Tammelin, 2014) resets negative regrets to zero and
weights later iterations more in the average; it was the variant that
solved hold'em. On a game this small it is only somewhat faster:</p>
<img src="img/convergence.svg" alt="exploitability of the average Kuhn poker strategy on log-log axes, falling from about 0.1 after 10 iterations to about 0.001 after 10,000, a little lower for CFR+ than for CFR" style="display: block; width: 85%; margin: 2em auto;"/>
<p>The demo's code also solved rock-paper-scissors (the averages tend to
$1/3$ each) and $30$ random zero-sum matrix games, where the gap between
the two players' best replies to the averages fell below $0.01$ after
$20{,}000$ rounds. Its CFR+ uses simultaneous updates for simplicity;
alternating the players' updates, as Tammelin does, converges faster.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>cfr(h, reach_1, reach_2) {   # value for the mover
  if h is terminal: return payoff
  I <- information set of h; me <- player at h
  s <- regret_matching(R[I])
  for each action a:
    u[a] <- value after a, with my reach * s[a]
  v <- sum_a s[a] u[a]
  for each action a {
    R[I][a] += opponent's reach * (u[a] - v)
    S[I][a] += my reach * s[a]   # for the average
  }
  return v
}
repeat: for each deal, cfr(root, 1, 1)
answer: S normalised at every I
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can run CFR or CFR+ on Kuhn poker and read off the average
strategy at each information set, as the probability of betting (or
calling, when facing a bet), with the game value and exploitability.</p>
'''
demo_js = ESC + r'''

function rmRun() {
    const T = +document.getElementById('rmt').value, plus = document.getElementById('rmp').checked, t0 = performance.now(), s = kuhnCFR(T, plus), ms = performance.now() - t0;
    const card = ['J', 'Q', 'K'], hist = { '': 'first to act', 'p': 'after a check', 'b': 'facing a bet', 'pb': 'facing a bet after checking' };
    const row = (who, h) => '<tr><td style="padding-right: 1em;">' + who + ', ' + hist[h] + (h === 'b' || h === 'pb' ? ': call' : ': bet') + '</td>' + [0, 1, 2].map(c => '<td style="padding: 0 0.6em; text-align: right;">' + (s[c + h] * 100).toFixed(1) + '%</td>').join('') + '</tr>';
    document.getElementById('rmout').innerHTML = '<table style="font-size: 0.9em; border-collapse: collapse;"><tr><th></th><th>J</th><th>Q</th><th>K</th></tr>' +
        row('Player 1', '') + row('Player 2', 'p') + row('Player 2', 'b') + row('Player 1', 'pb') + '</table>' +
        '<p>' + T.toLocaleString('en-US') + ' iterations of ' + (plus ? 'CFR+' : 'CFR') + ' in ' + ms.toFixed(0) + ' ms. Value for player 1: ' + kuhnValue(s).toFixed(4) + ' (equilibrium −1/18 ≈ −0.0556); exploitability ' + kuhnExploitability(s).toFixed(4) +
        '. Player 1 bluffs the jack ' + (s['0'] * 100).toFixed(1) + '% and bets the king ' + (s['2'] * 100).toFixed(1) + '%, ' + (s['0'] > 0.001 ? (s['2'] / s['0']).toFixed(2) + ' times as often (exactly 3 at an equilibrium).' : 'and at an equilibrium the second is three times the first.') + '</p>';
}
'''
demo_html = r'''
<div id="demo">
  <label>iterations <select id="rmt"><option>10</option><option>100</option><option>1000</option><option selected>10000</option><option>50000</option></select></label>
  <label><input type="checkbox" id="rmp"/> CFR+</label>
  <button onClick="rmRun()">Solve Kuhn poker</button>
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
