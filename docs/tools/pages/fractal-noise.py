import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You want to draw mountains for a game. Nobody should have built them by hand, so take random numbers. Give each point of the land a random height.</p>
<p>What you get looks like an old television without a signal. Real mountains aren't like that. They are random too, but if you go one step to the side, you are at almost the same height.</p>
<p>So don't roll the dice at every step. Put up a post every kilometre, and roll the dice only there. In between everything is blended smoothly.</p>
<p>In this way clouds, wood, marble and fire are made for films and games. Ken Perlin invented it in the 1980s, after he had worked on the film Tron. Later he got an Oscar for it.</p>
<p>I like it because a whole world fits into a single number. If you know the number, you get exactly the same mountains again.</p>

<h3 id="gradient-noise">Two Posts</h3>
<p>Take a road from one post to the next, one kilometre. The dice don't say how <em>high</em> it is at the posts. They say how <em>steep</em>. At the left post the road goes up, one unit for each kilometre. At the right one it goes down just as steeply.</p>
<p>How high is it in between? Each post has its own opinion. The left one says, "go on as at my place". The right one says the same, seen from its side. Close to a post, its opinion counts almost alone:</p>
<table class="steps">
<thead><tr><th>kilometre</th><th>left says</th><th>right says</th><th>right counts</th><th>height</th></tr></thead>
<tbody>
<tr><td>0</td><td>0</td><td>1</td><td>0%</td><td class="result">0</td></tr>
<tr><td>0.25</td><td>0.25</td><td>0.75</td><td>10%</td><td class="result">0.30</td></tr>
<tr><td>0.5</td><td>0.5</td><td>0.5</td><td>50%</td><td class="result">0.5</td></tr>
<tr><td>0.75</td><td>0.75</td><td>0.25</td><td>90%</td><td class="result">0.30</td></tr>
<tr><td>1</td><td>1</td><td>0</td><td>100%</td><td class="result">0</td></tr>
</tbody>
</table>
<p>A hill has come out of it, and you have only rolled the dice twice. At the posts themselves the height is always $0$. The hills and valleys lie between them, now nearer to one, now to the other. <b>That's why you don't see the posts.</b> If you rolled the heights there, all summits would stand in rows, like trees in a park.</p>
<p>Why does the right post count for only $10$ and not for $25$ in $100$ after a quarter of the way? If it grew evenly, the road would have a kink at each post. So it begins very slowly, gets faster and slows down again. Then nobody notices where one piece ends and the next begins.</p>
<p>For land you don't take posts along a road but at the corners of squares. Each has a slope in some direction. Then four posts have a say at each point, and you blend them in the same way, first from left to right and then from front to back.</p>

<h3 id="octaves">Hills on Hills</h3>
<p>Now you have gentle hills, all about the same size. Real mountains also have rocks on them, and stones on the rocks. How do you get those?</p>
<p>Do it again, with posts twice as close and only half as high. Put that on top. Then again, twice as close and half as high:</p>
<img src="img/octaves.svg" alt="four lines one below the other, each twice as wiggly and half as high as the one above, and below them in blue their sum, which has large hills and small bumps"/>
<p>The first one makes the mountains and the last one the stones. With six rounds it looks like land. If you zoom in, it goes on looking like land.</p>
<p>You can play with the "half as high". If you take only a third, the hills become smooth like dunes. With two thirds you get jagged rock. <b>This one number decides if it becomes Holland or the Dolomites.</b></p>

<h3 id="a-whole-world">A Whole World from One Number</h3>
<p>You don't have to store the slopes. Each one is worked out from the place of its post, by a fixed rule that looks random. Take a list with the numbers from $0$ to $255$, shuffle it once, and look things up in it.</p>
<p>So you can ask for the height at any place, in any order, and you always get the same answer. A game doesn't have to calculate the whole world. It calculates what you see. And if you tell a friend the number with which you shuffled, he walks through the same mountains.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>There are several ways to make something that looks natural:</p>
<ul>
<li><b>Land, clouds, fire, and you need any place at any time.</b> Take this.</li>
<li><b>Only one piece of land, and it should be quick.</b> See <a href="../diamond-square/index.html">the string and the coin</a>.</li>
<li><b>A row of numbers in time,</b> for example wind or a voice that trembles. See <a href="../coloured-noise/index.html">coloured noise</a>.</li>
<li><b>Trees that stand at random but not too close.</b> See <a href="../poisson-disk/index.html">Poisson disks</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>It repeats.</b> After $256$ posts the same slopes come again. In a very large world you can see that, if you look from high above.</p>
<p><b>Always zero at whole numbers.</b> If you ask only at the posts, everything is flat. That happens to everybody once. Divide the place by something first, for example by $40$.</p>
<p><b>No rivers.</b> The mountains look right from afar. But water flows into holes that nobody has washed out. For that you have to let it rain afterwards.</p>
<p><b>Six rounds cost six times as much.</b> For what is far away two are enough. Nobody sees the stones from there.</p>
<p>In books the slopes are gradients, a round is an octave, and the sum is fractional Brownian motion. Perlin published the first version in 1985 and the improved one, with the gentler blending, in 2002.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># how much the farther post counts, at t from 0 to 1
ease(t) = t^3 * (t * (6 * t - 15) + 10)

height(x) {                      # along a road
  i <- the post to the left of x
  t <- x - i
  left  <- slope(i) * t
  right <- slope(i + 1) * (t - 1)
  return left + ease(t) * (right - left)
}

slope(i) = looked up in the shuffled list

land(x) {
  sum <- 0, high <- 1, close <- 1
  repeat 6 times {
    sum <- sum + high * height(close * x)
    close <- 2 * close
    high  <- high / 2
  }
  return sum
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>A piece of land from above, with water, sand, grass, rock and snow. Begin with one round and add the others one by one. Then change how high each round is. With the last choice of "show" you see what happens if the dice say how high it is and not how steep.</p>
'''
demo_js = ESC + r'''

let fnPerm = makePerm(1);
function fnRun(newSeed) {
    if (newSeed) fnPerm = makePerm(1 + Math.floor(Math.random() * 1e9));
    const oct = +document.getElementById('fno').value, gain = +document.getElementById('fng').value, freq = +document.getElementById('fnf').value, mode = document.getElementById('fnm').value;
    document.getElementById('fnov').textContent = oct; document.getElementById('fngv').textContent = gain.toFixed(2);
    const W = 256, cv = document.getElementById('fncv'), ctx = cv.getContext('2d'), img = ctx.createImageData(W, W), t0 = performance.now();
    for (let j = 0; j < W; j++) for (let i = 0; i < W; i++) {
        const x = i / W * freq, y = j / W * freq;
        const h = mode === 'value' ? valueNoise2(fnPerm, x, y) : fbm2(fnPerm, x, y, oct, 2, gain);
        let c;
        if (mode === 'terrain') {
            const z = h * 1.6;
            c = z < -0.05 ? [40, 90, 170 + 60 * z] : z < 0 ? [210, 200, 150] : z < 0.3 ? [70, 140 - 80 * z, 60] : z < 0.5 ? [120, 110, 100] : [240, 240, 245];
        } else { const g = Math.max(0, Math.min(255, 128 + 160 * h)); c = [g, g, g]; }
        img.data.set([c[0], c[1], c[2], 255], 4 * (j * W + i));
    }
    ctx.putImageData(img, 0, 0);
    document.getElementById('fnnote').textContent = (mode === 'value' ? 'One round with random heights at the posts. Do you see the rows?' : oct + (oct > 1 ? ' rounds' : ' round') + (oct > 1 ? ', each ' + gain.toFixed(2) + ' times as high as the one before' : '') + '.') + ' There are ' + freq + ' squares from left to right, and ' + (W * W).toLocaleString('en-US') + ' points in ' + (performance.now() - t0).toFixed(0) + ' ms.';
}
'''
demo_html = r'''
<div id="demo">
  <label>rounds <input type="range" id="fno" min="1" max="8" value="6" oninput="fnRun(false)"/> <span id="fnov">6</span></label>
  <label>each so many times as high <input type="range" id="fng" min="0.3" max="0.8" step="0.05" value="0.5" oninput="fnRun(false)"/> <span id="fngv">0.50</span></label><br/>
  <label>squares <select id="fnf" onchange="fnRun(false)"><option>2</option><option selected>4</option><option>8</option></select></label>
  <label>show <select id="fnm" onchange="fnRun(false)"><option value="terrain" selected>land</option><option value="grey">grey</option><option value="value">random heights</option></select></label>
  <button onClick="fnRun(true)">Another world</button>
  <div><canvas id="fncv" width="256" height="256" style="width: 320px; height: 320px; border: 1px solid gray;"></canvas></div>
  <p id="fnnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/325165.325247">An Image Synthesizer</a> - Perlin (1985).</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/566654.566636">Improving Noise</a> - Perlin (2002), the quintic fade curve.</li>',
 '<li>Texturing and Modeling: A Procedural Approach - Ebert, Musgrave, Peachey, Perlin and Worley (2003), with Musgrave on fractal terrains.</li>',
]
page('fractal-noise/index.html', 'Perlin Noise and Fractal Brownian Motion', body, 'cores/fractal-noise.js', demo_js, demo_html, 'fnRun(false);', further)
