import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A small shop earns money on some days and loses money on others. When was its best time? You look for the first and the last day of the stretch in which it earned the most.</p>
<p>You could try every first day with every last day. In a thousand days that is half a million pairs. Or you read through the book once, with a pencil and two numbers. This takes a minute.</p>
<p>The same question comes up for a share. When should you have bought it, and when sold? It comes up for a gene, where you look for the piece that fits best, and for the brightest spot in a photo.</p>
<p>In 1977 Ulf Grenander asked it about pictures, and he couldn't do it fast enough. Jay Kadane heard about it in a talk and found this method within a minute.</p>
<p>I like it because one sensible thought replaces half a million comparisons.</p>

<h3 id="kadanes-scan">Eight Days</h3>
<p>Keep one number, what you have earned since you began. As long as it is above zero, it helps you, and you go on. As soon as it is zero or less, forget the past and begin again today:</p>
<table class="steps">
<thead><tr><th>day</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th><th>7</th><th>8</th></tr></thead>
<tbody>
<tr><td>earned</td><td>2</td><td>&minus;3</td><td>4</td><td>&minus;1</td><td>2</td><td>1</td><td>&minus;5</td><td>3</td></tr>
<tr><td>since the start</td><td>2</td><td>&minus;1</td><td class="result">4</td><td>3</td><td>5</td><td class="result">6</td><td>1</td><td>4</td></tr>
<tr><td>best so far</td><td>2</td><td>2</td><td>4</td><td>4</td><td>5</td><td class="result">6</td><td>6</td><td>6</td></tr>
</tbody>
</table>
<p>After day $2$ you are at $-1$. If you took that along, day $3$ would give you only $3$. If you begin again, it gives you $4$. So begin again.</p>
<p>On day $4$ the shop loses $1$. But you still have $3$, and that is better than nothing. So go on.</p>
<p>The best is $6$, from day $3$ to day $6$. If you also note the day on which you began, you know the whole stretch.</p>
<img src="img/scan.svg" alt="twelve days as bars above and below zero, with an orange line for what was earned since the start; the line begins again whenever it would start below zero; the best stretch, from day 3 to day 6 with 6, is green"/>

<h3 id="alternative-intuition">The Same as a Share Price</h3>
<p>Add up all the days, one after the other, and draw the result as a line. Now it looks like the price of a share. What a stretch has earned is the price at its end minus the price at its beginning.</p>
<p>So the question is when to buy and when to sell. Walk through the days, remember the lowest price so far, and ask what you would earn if you sold today:</p>
<img src="img/price.svg" alt="the sum of the days as a price; the lowest point before the top is minus 1 after day 2, marked buy, and the price 5 four days later is marked sell, a rise of 6"/>
<p>It is the same method. To begin again is to find a new lowest price.</p>

<h3 id="variants">Four More Questions</h3>
<p><b>The days go round in a ring</b>, like the hours of a day. Then the best stretch may go over midnight. Look for the <em>worst</em> stretch and take it away from the total. What is left goes round the ring and is the best of that kind.</p>
<p><b>At least a week.</b> Take the share price again. Only remember the lowest price that is at least seven days old.</p>
<p><b>At most a week.</b> Then you need the lowest price of the last seven days. A <a href="../monotonic-queue/index.html">monotonic queue</a> gives you that at once.</p>
<p><b>The brightest rectangle in a photo.</b> Choose a top row and a bottom row, and add up each column between them. That makes one long row, and you know what to do with it. Then try all pairs of rows.</p>

<h3 id="when-the-numbers-change">When the Numbers Change</h3>
<p>Suppose that somebody corrects day $500$, and you want the new answer at once. Then cut the list in halves. The best stretch lies in the left half, or in the right half, or it goes across the middle.</p>
<p>One that goes across is made of the best end of the left half and the best beginning of the right half. So keep four numbers for each half: the total, the best beginning, the best end, and the best stretch. From two halves you get the four numbers of the whole.</p>
<p>Put that into a <a href="../segment-tree/index.html">segment tree</a>. A correction then costs about twenty steps, even for a million days. You can also ask for the best stretch between any two days.</p>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>What if all days are bad?</b> Then the best stretch is the least bad day. Or you say that you don't open at all, and that is $0$. Ask which one is meant. Many programs get this wrong because they begin with "best so far is $0$".</p>
<p><b>Must it hang together?</b> If you may choose any days, just take all the good ones. The question is only interesting because the days must follow each other.</p>
<p><b>Multiplying and not adding?</b> Then two losses can make a gain. Keep the largest and the smallest product at the same time.</p>
<p><b>Chance finds stretches too.</b> In a thousand tosses of a coin there is always a best time. So a good week in the past says little about the next one.</p>
<p>In books this is called the maximum subarray, and the method is Kadane's algorithm.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>best_stretch(days) {
  best <- the first day
  now <- 0
  for each day i {
    if now &lt;= 0 {
      now <- days[i]          # forget the past
      start <- i
    } else {
      now <- now + days[i]
    }
    if now > best {
      best <- now
      from <- start
      to <- i
    }
  }
  return best, from, to
}

in_a_ring(days) {
  a <- best_stretch(days)
  b <- total - the worst stretch
  return the larger of a and b
}          # if all days are bad: a
</code></pre>

<h3 id="demo">Demo</h3>
<p>Enter what the shop earned each day, or take random numbers. Go through the days step by step. Before each step, say whether you would go on or begin again.</p>
'''
demo_js = ESC + r'''

let kdPlayer = null;
const KD_CODE = ['for each position i', '  the run so far is not positive: restart at a[i]', '  otherwise add a[i] to the run', '  a new best run', 'done'];
function kdDraw(f) {
    const a = f.a, n = a.length, m = Math.max(1, ...a.map(Math.abs), ...f.runs.map(Math.abs)), W = 480, w = Math.min(40, (W - 20) / n), H = 220, y0 = H / 2, u = (H / 2 - 20) / m;
    let svg = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the array and the running sum">';
    if (f.best) svg += '<rect x="' + (10 + f.best[0] * w) + '" y="0" width="' + ((f.best[1] - f.best[0]) * w) + '" height="' + H + '" fill="#2e7d32" fill-opacity="0.12"/>';
    if (f.i !== undefined) svg += '<rect x="' + (10 + f.start * w) + '" y="0" width="' + ((f.i + 1 - f.start) * w) + '" height="' + H + '" fill="darkorange" fill-opacity="0.1"/>';
    svg += '<line x1="5" y1="' + y0 + '" x2="' + (W - 5) + '" y2="' + y0 + '" stroke="gray"/>';
    a.forEach((x, i) => svg += '<rect x="' + (10 + i * w + 2) + '" y="' + (x > 0 ? y0 - x * u : y0) + '" width="' + (w - 4) + '" height="' + Math.abs(x) * u + '" fill="' + (x > 0 ? '#2962ff' : '#d63031') + '" fill-opacity="0.35"/>');
    if (f.runs.length) svg += '<polyline points="' + f.runs.map((r, i) => (10 + i * w + w / 2) + ',' + (y0 - r * u)).join(' ') + '" fill="none" stroke="darkorange" stroke-width="2.5"/>';
    return svg + '</svg>';
}
// the question before a step (player.js)
function kdAsk(f, g) {
    if ((g.line !== 1 && g.line !== 2) || !f.runs.length) return null;
    return { q: 'The run so far has the sum ' + f.runs[f.runs.length - 1] + '. The next number is ' + g.a[g.i] + '. Add it to the run, or start a new run with it?', a: ['add it', 'start a new run'], right: g.line === 2 ? 0 : 1,
        why: 'Only the run so far matters. If its sum is positive, it helps whatever comes next, and otherwise it doesn’t.' };
}

function kdLoad(a) {
    const frames = [{ line: 0, a, runs: [], note: a.length + ' numbers' }];
    let run = 0, best = -Infinity, bestR = null, start = 0; const runs = [];
    a.forEach((x, i) => {
        const restart = run <= 0;
        if (restart) { run = x; start = i; } else run += x;
        runs.push(run);
        frames.push({ line: restart ? 1 : 2, a, runs: runs.slice(), i, start, best: bestR, note: 'i = ' + i + ': ' + (restart ? 'restart, run = ' + x : 'run = ' + run) });
        if (run > best) { best = run; bestR = [start, i + 1]; frames.push({ line: 3, a, runs: runs.slice(), i, start, best: bestR, note: 'new best ' + best + ' from day ' + (start + 1) + ' to day ' + (i + 1) }); }
    });
    const c = maxCircular(a);
    frames.push({ line: 4, a, runs, best: bestR, note: 'the best is ' + best + ', from day ' + (bestR[0] + 1) + ' to day ' + bestR[1] + '; if the days went round in a ring it would be ' + c });
    if (!kdPlayer) kdPlayer = new Player(document.getElementById('kdplayer'), { code: KD_CODE, frames: [], draw: kdDraw, ask: kdAsk });
    kdPlayer.load(frames);
}
function kdRun() {
    const txt = document.getElementById('kdin').value.trim(), a = txt.split(/[\s,]+/).filter(Boolean).map(Number);
    if (!a.length || a.length > 60 || a.some(x => !Number.isFinite(x) || Math.abs(x) > 1e6)) { document.getElementById('kdplayer').textContent = 'Enter 1 to 60 numbers between -1,000,000 and 1,000,000.'; kdPlayer = null; return; }
    kdLoad(a);
}
function kdRandom() { document.getElementById('kdin').value = Array.from({ length: 16 }, () => Math.floor(Math.random() * 19) - 9).join(' '); kdRun(); }
'''
demo_html = r'''
<script src="../player.js"></script>
<div id="demo">
  days <input id="kdin" value="2 -3 4 -1 2 1 -5 3 -2 4 -6 1" size="40"/> <button onClick="kdRun()">Go</button> <button onClick="kdRandom()">Random</button>
  <div id="kdplayer"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/358234.381162">Programming Pearls: Algorithm Design Techniques</a> - Bentley (1984), Communications of the ACM: the problem\'s history from cubic to linear.</li>',
 '<li><a rel="external" href="https://naverniouk.com/tools/">Igor Naverniouk\'s code archive</a> - maximumSum() in library.cpp.</li>',
]
page('maximum-subarray/index.html', 'Maximum Subarray Sum', body, 'cores/maximum-subarray.js', demo_js, demo_html, 'kdRun();', further)
