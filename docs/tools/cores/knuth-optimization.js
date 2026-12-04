// BEGIN core
// Knuth's optimisation for interval DPs  dp[i][j] = min over i < k < j of dp[i][k] + dp[k][j] + C(i, j).
// When C satisfies the quadrangle inequality and is monotone on nested intervals, the best split
// opt[i][j] lies between opt[i][j - 1] and opt[i + 1][j], so each interval only tries the splits in
// that window. Along a diagonal the windows telescope, O(n) per diagonal: O(n^2) instead of O(n^3).
// The example: merge a row of piles into one, two neighbours at a time, paying their combined size.
// Intervals are of boundary points 0..n: dp[i][j] merges piles i .. j - 1.
function mergeCostNaive(w, stats = null) {
    const n = w.length, S = [0]; w.forEach(x => S.push(S[S.length - 1] + x));
    const dp = Array.from({ length: n + 1 }, () => new Array(n + 1).fill(0));
    let tries = 0;
    for (let len = 2; len <= n; len++) for (let i = 0; i + len <= n; i++) {
        const j = i + len; let best = Infinity;
        for (let k = i + 1; k < j; k++) { tries++; best = Math.min(best, dp[i][k] + dp[k][j]); }
        dp[i][j] = best + S[j] - S[i];
    }
    if (stats) stats.tries = tries;
    return dp[0][n];
}

function mergeCostKnuth(w, stats = null, onCell = null) {
    const n = w.length, S = [0]; w.forEach(x => S.push(S[S.length - 1] + x));
    const dp = Array.from({ length: n + 1 }, () => new Array(n + 1).fill(0)), opt = Array.from({ length: n + 1 }, () => new Array(n + 1).fill(0));
    for (let i = 0; i < n; i++) opt[i][i + 1] = i + 1;
    let tries = 0;
    for (let len = 2; len <= n; len++) for (let i = 0; i + len <= n; i++) {
        const j = i + len, lo = Math.max(i + 1, opt[i][j - 1]), hi = Math.min(j - 1, opt[i + 1][j]);
        let best = Infinity, arg = lo;
        for (let k = lo; k <= hi; k++) { tries++; const v = dp[i][k] + dp[k][j]; if (v < best) { best = v; arg = k; } }
        dp[i][j] = best + S[j] - S[i]; opt[i][j] = arg;
        if (onCell) onCell({ i, j, lo, hi, opt: arg, cost: dp[i][j] });
    }
    if (stats) stats.tries = tries;
    return { cost: dp[0][n], opt };
}

// the merges in order, from the table of best splits
function mergePlan(opt, i, j, out = []) {
    if (j - i < 2) return out;
    const k = opt[i][j];
    mergePlan(opt, i, k, out); mergePlan(opt, k, j, out);
    out.push([i, k, j]);
    return out;
}

// the quadrangle inequality C(a, c) + C(b, d) <= C(a, d) + C(b, c) for a <= b <= c <= d, checked directly
function quadrangle(C, n) {
    for (let a = 0; a <= n; a++) for (let b = a; b <= n; b++) for (let c = b; c <= n; c++) for (let d = c; d <= n; d++)
        if (C(a, c) + C(b, d) > C(a, d) + C(b, c) + 1e-9) return false;
    return true;
}
// END core
