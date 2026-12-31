'use strict';
module.exports = (C) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const erf = x => { const t = 1 / (1 + 0.3275911 * Math.abs(x)), y = 1 - (((((1.061405429 * t - 1.453152027) * t) + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t * Math.exp(-x * x); return x >= 0 ? y : -y; };
    const Phi = x => 0.5 * (1 + erf(x / Math.SQRT2));
    const n = 200000, st = { fast: 0, slow: 0 }, xs = new Float64Array(n);
    for (let i = 0; i < n; i++) xs[i] = C.zigguratNormal(st);
    let m = 0, v = 0, tail = 0;
    for (const x of xs) { m += x; v += x * x; if (Math.abs(x) > C.ZIG.R) tail++; }
    m /= n; v = v / n - m * m;
    ok(Math.abs(m) < 0.01 && Math.abs(v - 1) < 0.015, 'moments ' + m + ' ' + v);
    xs.sort();
    let D = 0; for (let i = 0; i < n; i++) { const F = Phi(xs[i]); D = Math.max(D, Math.abs(F - i / n), Math.abs(F - (i + 1) / n)); }
    ok(D < 1.63 / Math.sqrt(n), 'Kolmogorov-Smirnov D ' + D);
    const expTail = 2 * (1 - Phi(C.ZIG.R));
    ok(Math.abs(tail / n - expTail) < 4 * Math.sqrt(expTail / n), 'tail ' + tail / n + ' vs ' + expTail);
    const fast = st.fast / (st.fast + st.slow);
    ok(Math.abs(fast - 0.9724) < 0.003, 'fast path ' + fast);       // the table predicts 97.24%
    {
    // the post's shares: 97 of 100 at once, two of three within one step of ten centimetres, one in 1,700 far outside
    const rolls = { fast: 0, slow: 0 }; let near = 0, outside = 0; const many = 2000000; for (let i = 0; i < many; i++) { const x = Math.abs(C.zigguratNormal(rolls)); if (x < 1) near++; if (x > C.ZIG.R) outside++; }
    ok(Math.abs(rolls.fast / (rolls.fast + rolls.slow) - 0.9724) < 0.002 && Math.abs(near / many - 0.6827) < 0.003 && Math.abs(many / outside - 1736) < 250, 'shares: ' + [rolls.fast, near, outside]);
    }
    return 'KS distance ' + D.toExponential(2) + ', fast path ' + (100 * fast).toFixed(1) + '% of draws, tail beyond R ' + (tail / n).toExponential(2) + ' (expected ' + expTail.toExponential(2) + ')';
};
