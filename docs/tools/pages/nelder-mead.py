import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Three friends are lost in the hills in thick fog, and they want to go down to the
valley. Each has an altimeter and nothing else. So the highest one walks between the
other two and out on the far side. Then whoever is highest now does the same. The
three tumble down the slope without ever seeing it.</p>
<p>This post describes the Nelder-Mead method (1965), which minimises a function of a few variables using only its values, with no
derivatives. It keeps a simplex, a triangle in two dimensions and in general $n + 1$ points in $n$, and moves it downhill by flipping its
worst corner through the others, stretching when that works and shrinking when it does not.</p>
<p>It is the default of SciPy's
<code>minimize</code> without gradients and of MATLAB's <code>fminsearch</code>, and it is the usual first try for fitting a model to data
when the model is a simulation, for tuning a few parameters of a noisy experiment, or for any function that can be evaluated but not
differentiated.</p>
<p>I like it because it is simple enough to do by hand on graph paper, and because it comes with a famous warning: a clean
example on which it converges to a point that is not a minimum.</p>

<h3 id="the-moves">The Moves</h3>
<p>Sort the corners by value: best $B$, second worst $G$, worst $W$, and let $c$ be the centre of all corners but $W$. Try the
<em>reflection</em> $r = c + (c - W)$. If $r$ beats the best, try the <em>expansion</em> $c + 2(c - W)$ and keep the better of the two. If $r$ is
merely better than the second worst, keep it. Otherwise <em>contract</em>, halfway from $c$ towards $r$ if $r$ beat $W$, or towards $W$ if
not; and if even that fails, <em>shrink</em> the whole simplex halfway towards $B$:</p>
<img src="img/moves.svg" alt="five triangles with best point B, second G and worst W: reflect W through the centre of B and G, expand twice as far, contract outside or inside, or shrink every corner halfway towards B" style="display: block; width: 90%; margin: 2em auto;"/>
<p>A step costs one or two evaluations, or $n$ more for a shrink, so the method is frugal. The simplex lengthens along valleys, narrows across
them, and slides along: on Rosenbrock's curved valley, $100(y - x^2)^2 + (1 - x)^2$, it reaches the minimum at $(1, 1)$ from the classic
start $(-1.2, 1)$ in $232$ evaluations in the demo's tests.</p>

<h3 id="when-it-fails">When It Fails</h3>
<p>Nelder-Mead has no convergence guarantee. Ken McKinnon published in 1998 a strictly convex, continuously differentiable function of two variables,
with its minimum at $(0, -0.5)$, and a starting triangle from which the method makes nothing but inside contractions: the triangle keeps one corner at the
origin and shrinks onto it, and the method stops there, where the gradient is not zero.</p>
<p>The demo's code reproduces it: the triangle shrinks to a
width of $4 \times 10^{-6}$ around the origin, where the function is $0$, while it is $-0.25$ at $(0, -0.5)$. In higher dimensions the method
also slows down sharply; the tests needed $138$ evaluations on a quadratic in $2$ dimensions and $1{,}051$ in $8$.</p>
<p>The practical answers are restarts, from a fresh simplex around the point found, which escape McKinnon's trap; convergent variants that
check the simplex's shape; or, when gradients exist, gradient methods such as BFGS, which converge much faster. For noisy functions in a few
dimensions, Nelder-Mead's tolerance of rough values is still hard to beat.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>nelder_mead(f, simplex of n + 1 points) {
  repeat until the points and their values have come together {
    sort: x0 best ... xn worst; c <- mean of x0 .. x(n-1)
    r <- c + (c - xn)
    if f(r) < f(x0):          e <- c + 2 * (c - xn); replace xn by the better of e and r
    else if f(r) < f(x(n-1)): replace xn by r
    else {
      k <- f(r) < f(xn) ? c + (r - c)/2 : c + (xn - c)/2      # outside or inside
      if f(k) < min(f(r), f(xn)): replace xn by k
      else: move every xi halfway towards x0                    # shrink
    }
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>The background shows Rosenbrock's function, dark where it is low. Step the simplex, or run it, from the classic start or from a random one.</p>
'''
demo_js = ESC + r'''

let nmTrace = [], nmK = 0, nmRes = null;
const NM_X0 = -2, NM_X1 = 2, NM_Y0 = -1, NM_Y1 = 3, NM_W = 480, NM_H = 360;
const nmX = x => (x - NM_X0) / (NM_X1 - NM_X0) * NM_W, nmY = y => NM_H - (y - NM_Y0) / (NM_Y1 - NM_Y0) * NM_H;
let nmBg = '';
function nmBackground() {
    const n = 48, m = 36; let s = '';
    for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) {
        const x = NM_X0 + (i + 0.5) * (NM_X1 - NM_X0) / n, y = NM_Y1 - (j + 0.5) * (NM_Y1 - NM_Y0) / m, v = Math.log10(1 + rosenbrock([x, y])), g = Math.max(0, Math.min(255, Math.round(255 - v * 70)));
        s += '<rect x="' + (i * NM_W / n).toFixed(1) + '" y="' + (j * NM_H / m).toFixed(1) + '" width="' + (NM_W / n + 0.5).toFixed(1) + '" height="' + (NM_H / m + 0.5).toFixed(1) + '" fill="rgb(' + Math.round(255 - (255 - g) * 0.6) + ',' + Math.round(255 - (255 - g) * 0.5) + ',255)"/>';
    }
    nmBg = s + '<circle cx="' + nmX(1) + '" cy="' + nmY(1) + '" r="4" fill="darkgreen"/>';
}
function nmStart(x0) { nmTrace = []; nmRes = nelderMead(rosenbrock, x0, { step: 0.5, tol: 1e-14, trace: nmTrace }); nmK = 0; nmDraw(); }
function nmStep(k) { nmK = Math.min(nmTrace.length - 1, nmK + k); nmDraw(); }
function nmDraw() {
    if (!nmBg) nmBackground();
    const S = nmTrace[nmK];
    let svg = '<svg viewBox="0 0 ' + NM_W + ' ' + NM_H + '" width="' + NM_W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" aria-label="the simplex on the Rosenbrock function">' + nmBg;
    nmTrace.slice(0, nmK + 1).forEach((T, k) => { const b = T[0]; svg += '<circle cx="' + nmX(b[0]).toFixed(1) + '" cy="' + nmY(b[1]).toFixed(1) + '" r="1.5" fill="#d63031"/>'; });
    svg += '<polygon points="' + S.map(p => nmX(p[0]).toFixed(1) + ',' + nmY(p[1]).toFixed(1)).join(' ') + '" fill="#2962ff" fill-opacity="0.25" stroke="#2962ff" stroke-width="2"/>';
    document.getElementById('nmfig').innerHTML = svg + '</svg>';
    const b = S[0];
    document.getElementById('nmnote').textContent = 'Step ' + nmK + ' of ' + (nmTrace.length - 1) + ': best (' + b[0].toFixed(4) + ', ' + b[1].toFixed(4) + '), f = ' + rosenbrock(b).toExponential(2) + '. The whole run took ' + nmRes.evals + ' evaluations.';
}
'''
demo_html = r'''
<div id="demo">
  <button onClick="nmStart([-1.2, 1])">Classic start</button> <button onClick="nmStart([Math.random() * 4 - 2, Math.random() * 4 - 1])">Random start</button>
  <button onClick="nmStep(1)">One step</button> <button onClick="nmStep(10)">10 steps</button> <button onClick="nmStep(1000)">To the end</button>
  <div id="nmfig"></div>
  <p id="nmnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1093/comjnl/7.4.308">A Simplex Method for Function Minimization</a> - Nelder and Mead (1965), The Computer Journal.</li>',
 '<li><a rel="external" href="https://doi.org/10.1137/S1052623496303482">Convergence of the Nelder-Mead Simplex Method to a Nonstationary Point</a> - McKinnon (1998), SIAM Journal on Optimization.</li>',
 '<li><a rel="external" href="https://doi.org/10.1137/S1052623496303470">Convergence Properties of the Nelder-Mead Simplex Method in Low Dimensions</a> - Lagarias, Reeds, Wright and Wright (1998), SIAM Journal on Optimization.</li>',
]
page('nelder-mead/index.html', 'Nelder-Mead Method', body, 'cores/nelder-mead.js', demo_js, demo_html, 'nmStart([-1.2, 1]); nmStep(25);', further)
