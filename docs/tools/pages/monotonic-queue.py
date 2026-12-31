import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Every evening somebody asks you how warm it was at most in the last three days. You could look at the last three numbers each time. For three days that is no work at all. But what if it is about the last ten thousand measurements, and a new one comes every second?</p>
<p>Then you would have to look at ten thousand numbers again and again. And yet hardly anything has changed. One has come, and one has gone.</p>
<p>It can be done with a short queue. When a new number comes, some of the old ones become useless for ever, and you throw them out. <b>The largest is then always at the front.</b></p>
<p>It is used for prices at the stock exchange, for the pulse on a watch, for smoothing pictures, and in games where you may only jump a few steps.</p>
<p>I like it because all it does is throw away what nobody will need again.</p>

<h3 id="useless-values">A Week in Spring</h3>
<p>These are the temperatures of seven days: 18, 21, 19, 17, 16, 23 and 20 degrees. We want the warmest of the last three days each time.</p>
<p>On the second day 21 degrees come. From now on the 18 is useless. The 21 is higher, and it also stays for longer. So the 18 will never be the warmest again. Throw it out.</p>
<p>That is the whole rule. <b>When a number comes, everything behind which it lines up and that isn't larger has to go.</b> And in front you take out whoever is too old:</p>
<table class="steps words">
<thead><tr><th>day</th><th>comes</th><th>has to go</th><th>queue</th><th>warmest</th></tr></thead>
<tbody>
<tr><td>1</td><td>18</td><td></td><td>18</td><td></td></tr>
<tr><td>2</td><td>21</td><td>18</td><td>21</td><td></td></tr>
<tr><td>3</td><td>19</td><td></td><td>21, 19</td><td class="result">21</td></tr>
<tr><td>4</td><td>17</td><td></td><td>21, 19, 17</td><td class="result">21</td></tr>
<tr><td>5</td><td>16</td><td>21, too old</td><td>19, 17, 16</td><td class="result">19</td></tr>
<tr><td>6</td><td>23</td><td>16, 17, 19</td><td>23</td><td class="result">23</td></tr>
<tr><td>7</td><td>20</td><td></td><td>23, 20</td><td class="result">23</td></tr>
</tbody>
</table>
<p>On the fifth day the 21 leaves. It was four days ago. But the 19 is already standing behind it and takes over. Nobody has to look for it.</p>
<p>In the queue the numbers always get smaller towards the back. It can't be otherwise, because everything smaller in front of a newcomer is thrown out.</p>
<img src="img/window.svg" alt="seven bars for the temperatures; a frame around days 3 to 5; the bars 19, 17 and 16 are blue and stand in the queue, 21 is grey because it is too old"/>

<h3 id="why-it-is-quick">But Sometimes Many Have to Go</h3>
<p>That's true. On the sixth day three had to go at once. With large queues it can be thousands. Isn't that slow after all?</p>
<p>Not in the end. Everybody lines up exactly once and is thrown out at most once. So for a million numbers there are at most two million such steps, no matter how long the queue is and how they are spread. If a thousand go at once, a thousand must have come in before.</p>

<h3 id="in-a-dynamic-program">Across the River</h3>
<p>Here is a use that you don't see at first. A river has stones in it, and each has a number. You jump from stone to stone, at most three further each time, and collect the numbers. Some are negative. How much can you get?</p>
<p>For each stone you write down the most you can have when you are standing on it. For that you need the best of the last three stones, and add the number of this one. "The best of the last three" is exactly our question. So the queue tells you, and instead of looking at three, or at three hundred, you look only at the front.</p>

<h3 id="any-associative-operation">What If It Isn't About the Largest?</h3>
<p>With the smallest it works in the same way, only the other way round. With the sum it doesn't work, because every number matters until the end. But there it is easy. Add the new number and take the old one away.</p>
<p>It gets harder for something like the greatest number that divides all of the last three. Nobody is useless there, and you can't take anything away again. For this there is a trick with <b>two piles</b>. New numbers go on the back pile, and old ones are taken from the front pile. On each number you write the result for it and everything below it. If the front pile is empty, you turn the back pile over onto it. Then you only ever have to put two results together, those on top of the two piles.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on what you want to know and how long back:</p>
<ul>
<li><b>The largest or smallest of the last so many.</b> Take this.</li>
<li><b>The sum or the average of the last so many.</b> Add the new one and take the old one away.</li>
<li><b>Something else that can be put together.</b> Take two piles.</li>
<li><b>The largest between any two days.</b> Then a queue isn't enough. See the <a href="../segment-tree/index.html">segment tree</a>.</li>
<li><b>The next one that is higher, for each number.</b> That is the same idea without a limit. See <a href="../largest-rectangle/index.html">a banner across a row of houses</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Write down the day, not only the number.</b> Otherwise you can't tell who is too old.</p>
<p><b>Equal numbers.</b> If a 19 comes and a 19 is there already, the old one can go. The new one is just as good and stays longer.</p>
<p><b>Both ends have to be quick.</b> You take out at the front and at the back. In some languages taking out at the front of a list moves all the others up. Then it gets slow without your noticing.</p>
<p><b>On the first days there aren't three yet.</b> Decide whether you want an answer then or not.</p>
<p>In books this is the maximum of a sliding window, and the queue is called monotonic, because its numbers only ever go in one direction. It is also a common question in job interviews.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>warmest_of_last(k, temp[1..n]) {
  queue <- empty                   # of days
  for each day i in 1 .. n {
    while the queue isn't empty and
          temp[its last] &lt;= temp[i]
      throw out its last
    line up i at the back
    if the first is from day i - k or before
      take it out at the front
    if i >= k: say temp[the first]
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>This is the week from above. Step through it. Blue bars are in the queue, and orange ones have to go. You can also let the player ask you who has to leave next. Then take sixteen other days. Below, looking at everything again each time races against the queue.</p>
'''
demo_js = ESC + r'''

const MQ_CODE = ['whoever isn’t larger goes, and the new one lines up', 'whoever is too old leaves at the front', 'the first in the queue is the warmest'];
let mqPlayer = null, mqA = [], mqK = 3;
function mqDraw(f) {
    const a = mqA, n = a.length, BW = Math.min(40, Math.floor(440 / n) - 4), step = BW + 4, B = 170, SC = 140 / Math.max(...a);
    const x = i => 20 + i * step;
    let svg = '<svg viewBox="0 0 480 250" width="480" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the array, the window and the queue">';
    if (f.i >= 0) svg += '<rect x="' + (x(Math.max(0, f.i - mqK + 1)) - 3) + '" y="15" width="' + ((Math.min(f.i, mqK - 1)) * step + BW + 6) + '" height="' + (B - 10) + '" fill="none" stroke="#999999" stroke-dasharray="5,2"/>';
    a.forEach((v, i) => {
        const inq = f.live.includes(i), gone = f.popped.includes(i) || f.expired.includes(i), seen = i <= f.i;
        const stroke = inq ? 'blue' : gone ? 'darkorange' : '#999999';
        svg += '<rect x="' + x(i) + '" y="' + (B - v * SC) + '" width="' + BW + '" height="' + v * SC + '" fill="' + (inq ? '#dde6ff' : 'none') + '" stroke="' + stroke + '" stroke-opacity="' + (seen ? 1 : 0.35) + '" stroke-width="' + (inq || gone ? 2 : 1) + '"' + (gone ? ' stroke-dasharray="4,2"' : '') + '/>';
        svg += '<text x="' + (x(i) + BW / 2) + '" y="' + (B - v * SC - 4) + '" text-anchor="middle" font-size="11"' + (seen ? '' : ' fill="gray"') + '>' + v + '</text>';
        if (i === f.front) svg += '<text x="' + (x(i) + BW / 2) + '" y="' + (B + 16) + '" text-anchor="middle" font-size="10" fill="blue">warmest</text>';
    });
    svg += '<line x1="10" y1="' + B + '" x2="470" y2="' + B + '" stroke="#999999"/>';
    svg += '<text x="10" y="' + (B + 40) + '" font-size="13" fill="gray">warmest: ' + f.out.join(', ') + '</text>';
    svg += '<text x="10" y="' + (B + 60) + '" font-size="13" fill="gray">queue: ' + f.live.map(i => mqA[i]).join(', ') + '</text>';
    return svg + '</svg>';
}
// the question before a step (player.js)
function mqAsk(f, g) {
    const n = f.live.length;
    if (g.line !== 0 || !n) return null;
    const c = Player.choices(g.popped.length, [0, 1, n], k => k ? f.live.slice(n - k).reverse().map(j => mqA[j]).join(', ') : 'nobody');
    return c && { ...c, q: 'Next comes ' + mqA[g.i] + '. In the queue are ' + f.live.map(j => mqA[j]).join(', ') + '. Who has to go?',
        why: 'Whoever is not larger than ' + mqA[g.i] + ' and came before it can’t be the warmest any more.' };
}

function mqRun() {
    mqK = +document.getElementById('mqk').value;
    const a = mqA, frames = [{ line: 0, i: -1, live: [], popped: [], expired: [], out: [], front: -1, note: 'Nobody is in the queue yet. We want the warmest of the last ' + mqK + ' days.' }];
    let q = [], out = [];
    for (let i = 0; i < a.length; i++) {
        const popped = [];
        while (q.length && a[q[q.length - 1]] <= a[i]) popped.push(q.pop());
        q.push(i);
        frames.push({ line: 0, i, live: q.slice(), popped, expired: [], out: out.slice(), front: -1, note: 'Day ' + (i + 1) + ' has ' + a[i] + ' degrees. ' + (popped.length ? popped.map(j => a[j]).join(', ') + (popped.length > 1 ? ' have' : ' has') + ' to go.' : 'Nobody has to go.') });
        const expired = [];
        if (q[0] <= i - mqK) expired.push(q.shift());
        if (expired.length) frames.push({ line: 1, i, live: q.slice(), popped: [], expired, out: out.slice(), front: -1, note: 'The ' + a[expired[0]] + ' from day ' + (expired[0] + 1) + ' is too old and leaves at the front.' });
        if (i >= mqK - 1) { out.push(a[q[0]]); frames.push({ line: 2, i, live: q.slice(), popped: [], expired: [], out: out.slice(), front: q[0], note: 'From day ' + (i - mqK + 2) + ' to ' + (i + 1) + ' the warmest was ' + a[q[0]] + '. It stands at the front.' }); }
    }
    const check = windowMax(a, mqK);
    frames[frames.length - 1].note += JSON.stringify(check) === JSON.stringify(out) ? '' : ' THE PROGRAM SAYS SOMETHING ELSE.';
    if (!mqPlayer) mqPlayer = new Player(document.getElementById('mqplayer'), { code: MQ_CODE, frames: [], draw: mqDraw, ask: mqAsk });
    mqPlayer.load(frames);
    mqPlayer.go(1e9);
}
function mqRandom() { mqA = Array.from({ length: 16 }, () => 10 + Math.floor(Math.random() * 20)); mqRun(); }
function mqWeek() { mqA = [18, 21, 19, 17, 16, 23, 20]; mqRun(); }
function mqGrowth() {
    growthChart(document.getElementById('mqgrowth'), { sizes: [2000, 8000, 32000],
        make: n => Array.from({ length: n }, () => Math.floor(Math.random() * 1e6)),
        methods: [{ name: 'with the queue', run: a => windowMax(a, a.length >> 2).reduce((s, v) => s + v, 0), order: n => n },
                  { name: 'look at everything again', run: a => { const k = a.length >> 2; let s = 0; for (let i = k - 1; i < a.length; i++) { let m = -Infinity; for (let j = i - k + 1; j <= i; j++) if (a[j] > m) m = a[j]; s += m; } return s; }, order: n => n * n }],
        same: (a, b) => a === b });
}
'''
demo_html = r'''
<script src="../player.js"></script>
<script src="../growth.js"></script>
<div id="demo">
  <label>last days <select id="mqk" onchange="mqRun()"><option>2</option><option selected>3</option><option>4</option><option>6</option></select></label>
  <button onClick="mqWeek()">The week from above</button>
  <button onClick="mqRandom()">Sixteen other days</button>
  <div id="mqplayer"></div>
  <div id="mqgrowth"></div>
</div>'''
further = [
 '<li><a href="../sliding-window/index.html">Sliding Windows with k Distinct Values</a> - two pointers over a window, the setting this structure works in.</li>',
 '<li><a href="../largest-rectangle/index.html">Largest Rectangle in a Histogram</a> - the monotonic stack, the same idea without the front end.</li>',
 '<li><a href="../dynamic-programming/index.html">Dynamic Programming, Pattern by Pattern</a> - the transitions it speeds up.</li>',
]
page('monotonic-queue/index.html', 'Monotonic Queue', body, 'cores/monotonic-queue.js', demo_js, demo_html, 'mqWeek(); mqGrowth();', further)
