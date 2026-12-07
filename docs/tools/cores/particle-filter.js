// BEGIN core
// The bootstrap particle filter (Gordon, Salmond and Smith, 1993): track a hidden state x_t from noisy
// observations y_t when the model is known but not linear or not Gaussian. Keep N samples ("particles") of
// x_t; move each through the model, weight it by how likely it makes y_t, and resample so that heavy particles
// are copied and light ones dropped. The weighted particles approximate the distribution of x_t given y_1..y_t.
function gauss() { let u = 0; while (u === 0) u = Math.random(); return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * Math.random()); }
// systematic resampling: one uniform offset, N evenly spaced pointers into the cumulative weights. Each particle
// is copied floor(N w) or ceil(N w) times, with less added noise than independent draws.
function systematicResample(w, N) {
    const out = new Array(N), u0 = Math.random() / N;
    let c = w[0], i = 0;
    for (let k = 0; k < N; k++) {
        const u = u0 + k / N;
        while (u > c && i < w.length - 1) c += w[++i];
        out[k] = i;
    }
    return out;
}
// model: { init(), move(x, t), logLik(y, x, t) }; ys: observations from t = 1. Returns per step the weighted
// mean, the effective sample size before resampling, and the particles (after moving, before resampling)
// with their weights, for drawing.
function particleFilter(model, ys, N, keep = 0) {
    let xs = Array.from({ length: N }, () => model.init());
    const steps = [];
    ys.forEach((y, j) => {
        const t = j + 1;
        xs = xs.map(x => model.move(x, t));
        const lw = xs.map(x => model.logLik(y, x, t)), top = Math.max(...lw);
        let w = lw.map(l => Math.exp(l - top));      // subtract the largest log weight against underflow
        const S = w.reduce((a, b) => a + b, 0);
        w = w.map(v => v / S);
        const mean = xs.reduce((m, x, i) => m + w[i] * x, 0), ess = 1 / w.reduce((a, b) => a + b * b, 0);
        steps.push({ mean, ess, sample: keep ? xs.slice(0, keep) : null, weights: keep ? w.slice(0, keep) : null });
        xs = systematicResample(w, N).map(i => xs[i]);
    });
    return steps;
}
// the Kalman filter for the linear-Gaussian random walk x_t = x_(t-1) + N(0, q), y_t = x_t + N(0, r), x_0 ~ N(m0, p0):
// the exact answer the particle filter approximates on that model
function kalman1d(ys, q, r, m0, p0) {
    let m = m0, p = p0;
    return ys.map(y => { p += q; const k = p / (p + r); m += k * (y - m); p *= 1 - k; return { mean: m, variance: p }; });
}
// the classic test model of Gordon et al.: x_t = x/2 + 25x/(1 + x^2) + 8 cos(1.2 t) + N(0, 10), y_t = x^2 / 20 + N(0, 1);
// y only sees x^2, so the sign of x is ambiguous and the distribution is often bimodal
const growthModel = {
    init: () => Math.sqrt(10) * gauss(),
    move: (x, t) => x / 2 + 25 * x / (1 + x * x) + 8 * Math.cos(1.2 * t) + Math.sqrt(10) * gauss(),
    logLik: (y, x) => -0.5 * (y - x * x / 20) ** 2,
};
function simulateGrowth(T) {                    // the hidden states and their observations
    let x = growthModel.init();
    const xs = [], ys = [];
    for (let t = 1; t <= T; t++) { x = growthModel.move(x, t); xs.push(x); ys.push(x * x / 20 + gauss()); }
    return { xs, ys };
}
// END core
