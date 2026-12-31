import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>For a computer game you need a city with ten million people, and each is to have a height. Most are about 170 centimetres tall. Two out of three are between 160 and 180, and somebody with 200 is very rare. <b>How do you make up such numbers?</b></p>
<p>A computer can easily make up numbers that are all equally likely. But here those in the middle should come much more often than those at the edge. If you draw how often each height occurs, you get a curve like a bell.</p>
<p>There is a formula for it, with a logarithm, a root and a cosine. That is right, but slow, and here it has to be done ten million times. With the steps from this page a computer nearly always gets by with <b>one multiplication and one comparison</b>.</p>
<p>It is used wherever a lot of chance is needed: for the weather of tomorrow, for prices on the stock exchange, and for teaching a computer to paint.</p>
<p>I like it because the difficult curve is there all the time, and hardly anybody ever looks at it.</p>

<h3 id="rejection-sampling">Throwing Darts</h3>
<p>Begin quite simply. Hang the picture of the curve on the wall and throw darts at it with your eyes closed. If a dart lands <em>under</em> the curve, read off below which height it is. If it lands above, throw again.</p>
<p>In the middle the curve is high, so many darts land there. At the edge it is low, and hardly any do. So the heights come out just as often as they should.</p>
<p>But there are two things that annoy you. Many darts miss. And for each one you have to work out how high the curve is at this place. That is the slow part.</p>

<h3 id="layers">Eight Steps</h3>
<p>So put a flight of steps over the curve. It is the same on the left and on the right, so I draw only the right half. <b>All steps have the same area.</b> So each is hit equally often:</p>
<img src="img/steps.svg" alt="the right half of a bell curve with eight steps one above the other, the lowest the longest; most of each step is light blue and lies under the curve; four darts, two of them in the blue part, one just under the curve and one above it"/>
<p>Now you don't throw any more. Roll which of the eight steps it is, and then how far along it. Then compare with the step above. As far as that one reaches, you are surely under the curve. That is the blue part:</p>
<table class="steps words">
<thead><tr><th>step, length</th><th>how far along</th><th>the step above</th><th>so</th></tr></thead>
<tbody>
<tr><td>5th, 14.9 cm</td><td>40 of 100, that is 5.9</td><td>12.6</td><td class="result">done, 175.9 cm</td></tr>
<tr><td>2nd, 23.4 cm</td><td>70 of 100, that is 16.4</td><td>19.8</td><td class="result">done, 186.4 cm</td></tr>
<tr><td>7th, 10.3 cm</td><td>90 of 100, that is 9.2</td><td>7.4</td><td>look at the curve, just under it: 179.2</td></tr>
<tr><td>3rd, 19.8 cm</td><td>95 of 100, that is 18.8</td><td>17.2</td><td>look at the curve, above it: throw again</td></tr>
</tbody>
</table>
<p>A coin decides whether it goes to the right or to the left. With tails, 175.9 becomes 164.1.</p>
<p>With eight steps you are done at once in 73 of 100 cases. In reality you take 128. Then the corners are tiny, and it is <b>97 of 100</b>. The lengths of the steps are worked out once, and then they stand in a table.</p>

<h3 id="how-much">How Quick Is It?</h3>
<p>I made up ten million heights. With the steps it took an eighth of a second, and with the formula more than twice as long.</p>
<p>And is it right? Out of 200,000 of them I counted how many are smaller than each height, and compared with the exact curve. The largest difference was about one in a thousand. As much as that you get from pure chance.</p>

<h3 id="a-subtle-flaw">A Mistake That Nobody Noticed</h3>
<p>For each number you need two rolls: which step, and how far along. The inventors wanted to save one. They took <em>one</em> random number and cut the step out of its last digits.</p>
<p>But then the two have something to do with each other. On a certain step only certain places can come up. It took five years until somebody noticed, because each single number looked quite all right. It only showed when a great many were compared.</p>
<p>So roll twice. That is what the program on this page does too.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>The question is how many you need, and of what kind:</p>
<ul>
<li><b>Many millions along a bell curve.</b> Take this. In NumPy and Julia it is built in.</li>
<li><b>A few thousand.</b> Then the formula of Box and Muller is better, for it is only two lines long.</li>
<li><b>A fixed list with chances,</b> such as a die with a heavy side. Then take <a href="../alias-method/index.html">columns with two colours</a>.</li>
<li><b>Another curve that only falls.</b> The steps work there too, only with another table.</li>
<li><b>A crooked curve with several humps.</b> Then stay with the darts.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>The curve never ends.</b> Behind the lowest step it goes on, very low, for ever. With 128 steps, one person in 1,700 belongs out there. You need a small method of its own for them. If you leave it out, there are no giants.</p>
<p><b>If you have to look at the curve, roll for the height as well.</b> The dart lies somewhere between the lower and the upper edge of the step.</p>
<p><b>If it is above the curve, begin again from the start,</b> with a new step. Don't just roll a new place on the same one.</p>
<p>George Marsaglia and Wai Wan Tsang published it in this form in 2000, and Jurgen Doornik found the mistake in 2005. A ziggurat is a temple in steps, as they were built in Mesopotamia.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>length[1 .. 128]                   # worked out once
length[129] <- 0

make_up_one() {
  repeat {
    i <- roll one of the 128 steps
    x <- length[i] times a random share, + or -
    if |x| &lt; length[i+1]: return x         # 97 of 100
    if i is the lowest step
      return somebody from far outside
    y <- a random height inside step i
    if y is under the curve at x: return x
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>A million people are made up here. The blue bars show how many there are of each height, and the black line is the curve as it should be. Make up ten million. Does it get any smoother? And then only a thousand.</p>
'''
demo_js = ESC + r'''

function zgRun() {
    const n = Math.max(1000, Math.min(20000000, parseInt(document.getElementById('zgn').value, 10) || 1000000));
    const st = { fast: 0, slow: 0 }, bins = new Float64Array(80), lo = -4, hi = 4, bw = (hi - lo) / bins.length;
    let low = 0, high = 0;
    let t = performance.now();
    for (let i = 0; i < n; i++) { const x = zigguratNormal(st); if (x < low) low = x; if (x > high) high = x; const b = Math.floor((x - lo) / bw); if (b >= 0 && b < bins.length) bins[b]++; }
    const tz = performance.now() - t;
    t = performance.now(); let s = 0; for (let i = 0; i < n; i++) s += boxMuller(); const tb = performance.now() - t;
    const W = 640, H = 220, px = x => 20 + (x - lo) / (hi - lo) * (W - 40), dens = x => Math.exp(-x * x / 2) / Math.sqrt(2 * Math.PI), ymax = 0.42, py = y => H - 20 - y / ymax * (H - 40);
    let svg = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="how many people there are of each height">';
    for (let b = 0; b < bins.length; b++) { const y = bins[b] / n / bw; svg += '<rect x="' + px(lo + b * bw) + '" y="' + py(y) + '" width="' + (px(lo + bw) - px(lo) - 0.5) + '" height="' + (py(0) - py(y)) + '" fill="#b8c6ff"/>'; }
    let d = ''; for (let x = lo; x <= hi + 1e-9; x += 0.05) d += (d ? 'L' : 'M') + px(x).toFixed(1) + ',' + py(dens(x)).toFixed(1);
    svg += '<path d="' + d + '" fill="none" stroke="black" stroke-width="1.5"/><line x1="20" y1="' + py(0) + '" x2="' + (W - 20) + '" y2="' + py(0) + '" stroke="gray"/>';
    for (let x = -4; x <= 4; x++) svg += '<text x="' + px(x) + '" y="' + (H - 4) + '" text-anchor="middle" font-size="13" fill="gray">' + (170 + 10 * x) + '</text>';
    svg += '</svg>';
    document.getElementById('zgout').innerHTML = svg + '<p>' + n.toLocaleString() + ' people, from ' + (170 + 10 * low).toFixed(0) + ' to ' + (170 + 10 * high).toFixed(0) + ' centimetres. In ' + (100 * st.fast / (st.fast + st.slow)).toFixed(1) + ' of 100 cases nobody had to look at the curve. It took ' + tz.toFixed(0) + ' thousandths of a second, with counting. With the formula it takes ' + tb.toFixed(0) + ', without counting.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <label>people <input type="number" id="zgn" value="1000000" min="1000" max="20000000" style="width: 9em;" /></label>
  <button onClick="zgRun()">Make them up</button>
  <div id="zgout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.18637/jss.v005.i08">The Ziggurat Method for Generating Random Variables</a> - Marsaglia and Tsang (2000), with the C code the demo follows.</li>',
 '<li><a rel="external" href="https://www.doornik.com/research/ziggurat.pdf">An Improved Ziggurat Method to Generate Normal Random Samples</a> - Doornik (2005), the independence flaw and its fix.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Ziggurat_algorithm">Ziggurat algorithm</a> - Wikipedia, including the exponential distribution.</li>',
]
page('ziggurat/index.html', 'Ziggurat Algorithm', body, 'cores/ziggurat.js', demo_js, demo_html, 'zgRun();', further)
