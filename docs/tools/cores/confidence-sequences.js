// BEGIN core
// Confidence sequences: intervals for the mean of values in [0, 1] that are valid at every time at once, so the data
// may be watched as they arrive and the experiment stopped whenever one likes. Betting version (Waudby-Smith and
// Ramdas): for each candidate mean m, a gambler bets that the data run above or below m; their wealth
// K_t(m) = prod (1 + lambda_i (x_i - m)) is a fair-game martingale if m is the true mean, so by Ville's inequality it
// ever reaches 1/alpha with probability at most alpha. The confidence sequence keeps the m whose wealth is below 1/alpha.
class BettingCS {
    constructor(alpha = 0.05, grid = 201) {
        this.alpha = alpha; this.m = Array.from({ length: grid }, (_, i) => i / (grid - 1));
        this.up = new Float64Array(grid).fill(0); this.down = new Float64Array(grid).fill(0);   // log wealth of the two bettors
        this.t = 0; this.sum = 0; this.sq = 0.25; this.mean = 0.5;
    }
    push(x) {
        // a predictable bet size: chosen before seeing x, from the past variance (the "hedged" plug-in)
        const t = this.t + 1, v = this.sq / t;
        const lam = Math.sqrt(2 * Math.log(2 / this.alpha) / (v * t * Math.log(t + 1)));
        for (let i = 0; i < this.m.length; i++) {
            const m = this.m[i];
            const lu = Math.min(lam, 0.5 / Math.max(m, 1e-12)), ld = Math.min(lam, 0.5 / Math.max(1 - m, 1e-12));
            this.up[i] += Math.log(1 + lu * (x - m)); this.down[i] += Math.log(1 - ld * (x - m));
        }
        this.t = t; this.sum += x; this.sq += (x - this.mean) ** 2; this.mean = (0.5 + this.sum) / (t + 1);
    }
    interval() {                                   // the m that half-up, half-down wealth has not ruled out
        let lo = 1, hi = 0, la = Math.log(1 / this.alpha);
        for (let i = 0; i < this.m.length; i++) {
            const w = Math.log(0.5 * Math.exp(this.up[i]) + 0.5 * Math.exp(this.down[i]));
            if (w < la) { lo = Math.min(lo, this.m[i]); hi = Math.max(hi, this.m[i]); }
        }
        const step = 1 / (this.m.length - 1);
        return lo > hi ? [this.sum / this.t, this.sum / this.t] : [Math.max(0, lo - step), Math.min(1, hi + step)];   // widen by the grid step
    }
}
function cltInterval(sum, sumSq, t, z = 1.96) {   // the fixed-sample interval, valid only at one planned time
    const m = sum / t, v = Math.max(sumSq / t - m * m, 1e-12), h = z * Math.sqrt(v / t);
    return [m - h, m + h];
}
// END core
