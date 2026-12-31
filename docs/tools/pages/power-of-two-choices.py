import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A supermarket has a hundred tills, and there is a queue at each. Which one do you join? To find the shortest, you would have to walk past all of them. If you simply join any one, you may have bad luck.</p>
<p>There is something in between. <b>Look at two of them, and join the shorter one.</b> You would think that helps a little. In fact it helps so much that hardly anything can be gained after that.</p>
<p>In large computer centres thousands of requests come in every second, and each one has to be sent to one of many computers. Asking all of them how busy they are would take too long. So the program asks two.</p>
<p>I like it because such a small effort makes such a great difference, and a third look hardly brings anything more.</p>

<h3 id="eight-customers">Eight Customers, Eight Tills</h3>
<p>Eight customers come one after the other, and each looks at two tills that he happens to pass. I have drawn lots for that. Once everybody goes to the first of the two, without looking. The other time everybody goes to the one where fewer people are standing:</p>
<table class="steps">
<thead><tr><th>customer</th><th>passes tills</th><th>goes to the first</th><th>goes to the shorter</th></tr></thead>
<tbody>
<tr><td>1</td><td>2 and 8</td><td>2</td><td>2</td></tr>
<tr><td>2</td><td>3 and 8</td><td>3</td><td>3</td></tr>
<tr><td>3</td><td>4 and 8</td><td>4</td><td>4</td></tr>
<tr><td>4</td><td>1 and 6</td><td>1</td><td>1</td></tr>
<tr><td>5</td><td>1 and 8</td><td>1</td><td class="result">8</td></tr>
<tr><td>6</td><td>6 and 5</td><td>6</td><td>6</td></tr>
<tr><td>7</td><td>6 and 7</td><td>6</td><td class="result">7</td></tr>
<tr><td>8</td><td>1 and 5</td><td>1</td><td class="result">5</td></tr>
</tbody>
</table>
<p>Without looking three people stand at till 1 in the end, and at three tills there is nobody. With a look at two tills each customer has one alone. It isn't always that perfect. But three of eight decided differently, and that was enough.</p>

<h3 id="balls-into-bins">A Hundred Thousand</h3>
<p>Now the same with a hundred thousand customers and as many tills. How many tills have a queue of which length?</p>
<table class="steps">
<thead><tr><th>people in the queue</th><th>without looking</th><th>shorter of two</th></tr></thead>
<tbody>
<tr><td>0</td><td>36,900</td><td>23,800</td></tr>
<tr><td>1</td><td>36,800</td><td>53,300</td></tr>
<tr><td>2</td><td>18,200</td><td>22,000</td></tr>
<tr><td>3</td><td>6,200</td><td>900</td></tr>
<tr><td>4 and more</td><td>1,900</td><td class="result">0</td></tr>
</tbody>
</table>
<p>Without looking the longest queue has eight people. With a look at two tills there are never more than three:</p>
<img src="img/loads.svg" alt="bars for the number of tills with 0 to 8 people; the grey ones without looking go on to 8, the blue ones for the shorter of two stop at 3"/>

<h3 id="why-two-is-enough">Why Is Two Enough?</h3>
<p>For somebody to become the fourth in a queue, <b>both</b> tills must already have three people. If that is so for one till in a hundred, it happens to both only once in ten thousand times. So the longer the queues, the more rarely they grow, and it gets rarer at great speed. A hundredth, then a ten-thousandth, then a hundred-millionth.</p>
<p>If you don't look, one such till is enough. Then a long queue grows just as easily as a short one.</p>
<p>And what about looking at three? Then all three have to be full, and that is even rarer. But the queues are so short already that you hardly notice it. At best the longest gets one person shorter.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on how much you can find out beforehand:</p>
<ul>
<li><b>Many places, and asking costs something.</b> Ask two at random and take the emptier one.</li>
<li><b>Only a few places.</b> Then ask all of them. Or go round in turn, one after the other.</li>
<li><b>The same customer should always come to the same till,</b> because his things are there. Then see <a href="../rendezvous-hashing/index.html">everybody has a favourite</a>. You can also take the better of his two favourites.</li>
<li><b>Customers may still be moved later.</b> Then it gets even better. That is what <a href="../cuckoo-hashing/index.html">two places for each</a> is about.</li>
<li><b>You know beforehand how long each one will take.</b> Then plan it properly, the long ones first.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>The two must be drawn at random.</b> If everybody looks at the same two, there will be a crowd there.</p>
<p><b>The answer may be old.</b> If a till says "nobody here", and a hundred customers hear it at the same time, all of them come. With two at random that is less bad than with "always the emptiest of all".</p>
<p><b>Short queue, slow till.</b> The number of people isn't everything. If you can, ask how long it will take.</p>
<p><b>If both are equal, take any of them.</b> But always deciding for the one on the left makes it even a little better.</p>
<p>Yossi Azar and others proved it in 1994. Michael Mitzenmacher showed soon after that it also holds if people come and go, as in a real supermarket.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>join(tills) {
  a <- a till at random
  b <- another till at random
  if fewer people stand at b than at a
    go to b
  else
    go to a
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>As many customers as tills. In each row they look at one, two, three or four tills before they decide. How long is the longest queue? Try it with a million. Does it change much?</p>
'''
demo_js = ESC + r'''

function ptRun() {
    const n = Math.max(10, Math.min(5000000, parseInt(document.getElementById('ptn').value, 10) || 100000));
    let rows = '';
    for (let d = 1; d <= 4; d++) {
        const h = loadHistogram(throwBalls(n, n, d)), max = h.length - 1;
        rows += '<tr><td>' + d + '</td><td><b>' + max + '</b></td>' + [0, 1, 2, 3].map(k => '<td>' + (h[k] || 0).toLocaleString() + '</td>').join('') + '<td>' + h.slice(4).reduce((s, c) => s + c, 0).toLocaleString() + '</td></tr>';
    }
    document.getElementById('ptout').innerHTML = '<table class="trace"><tr><th>tills looked at</th><th>longest queue</th><th>tills with 0</th><th>1</th><th>2</th><th>3</th><th>4 or more</th></tr>' + rows + '</table>';
}
'''
demo_html = r'''
<div id="demo">
  <label>customers and tills <input type="number" id="ptn" value="100000" min="10" max="5000000" style="width: 8em;" /></label>
  <button onClick="ptRun()">Let them come</button>
  <div id="ptout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1137/S0097539795288490">Balanced Allocations</a> - Azar, Broder, Karlin and Upfal (1999), the $\\ln \\ln n / \\ln d$ theorem.</li>',
 '<li><a rel="external" href="https://doi.org/10.1109/71.963420">The Power of Two Choices in Randomized Load Balancing</a> - Mitzenmacher (2001), including the supermarket model of arriving and departing jobs.</li>',
]
page('power-of-two-choices/index.html', 'Power of Two Choices', body, 'cores/power-of-two-choices.js', demo_js, demo_html, 'ptRun();', further)
