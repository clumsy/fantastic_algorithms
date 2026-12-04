// BEGIN core
// Divide and conquer optimisation: a layered DP
//   dp[g][i] = min over j < i of dp[g - 1][j] + cost(j, i)
// where the best j, opt[g][i], never decreases as i grows. Compute the middle i of a
// range first, by scanning only [optLo, optHi]; then the left half needs j <= opt(mid)
// and the right half j >= opt(mid). Each layer costs O(n log n) instead of O(n^2).
// The example: exact k-means on sorted points on a line, where cost(j, i) is the sum of
// squared distances of points j..i-1 from their mean, O(1) from prefix sums.
function clusterCost(x) {                         // cost(j, i) for x sorted
    const n = x.length, S = [0], Q = [0];
    for (let i = 0; i < n; i++) { S.push(S[i] + x[i]); Q.push(Q[i] + x[i] * x[i]); }
    return (j, i) => { const s = S[i] - S[j]; return i > j ? Math.max(0, Q[i] - Q[j] - s * s / (i - j)) : 0; };
}

function kmeansQuadratic(x, k) {                  // O(k n^2): every j for every i
    const n = x.length, cost = clusterCost(x);
    let prev = Array.from({ length: n + 1 }, (_, i) => cost(0, i));
    const cut = [new Array(n + 1).fill(0)];
    for (let g = 2; g <= k; g++) {
        const cur = new Array(n + 1).fill(Infinity), arg = new Array(n + 1).fill(0);
        for (let i = 0; i <= n; i++) for (let j = 0; j <= i; j++) { const v = prev[j] + cost(j, i); if (v < cur[i]) { cur[i] = v; arg[i] = j; } }
        prev = cur; cut.push(arg);
    }
    return { cost: prev[n], groups: groupsFrom(cut, n, k) };
}

function kmeansDC(x, k, onRange = null) {         // O(k n log n)
    const n = x.length, cost = clusterCost(x);
    let prev = Array.from({ length: n + 1 }, (_, i) => cost(0, i)), work = 0;
    const cut = [new Array(n + 1).fill(0)];
    for (let g = 2; g <= k; g++) {
        const cur = new Array(n + 1).fill(Infinity), arg = new Array(n + 1).fill(0);
        const solve = (lo, hi, optLo, optHi, depth) => {
            if (lo > hi) return;
            const mid = (lo + hi) >> 1;
            for (let j = optLo; j <= Math.min(mid, optHi); j++) { work++; const v = prev[j] + cost(j, mid); if (v < cur[mid]) { cur[mid] = v; arg[mid] = j; } }
            if (onRange) onRange({ g, lo, hi, mid, optLo, optHi: Math.min(mid, optHi), opt: arg[mid], depth });
            solve(lo, mid - 1, optLo, arg[mid], depth + 1);
            solve(mid + 1, hi, arg[mid], optHi, depth + 1);
        };
        solve(0, n, 0, n, 0);
        prev = cur; cut.push(arg);
    }
    return { cost: prev[n], groups: groupsFrom(cut, n, k), work };
}

function groupsFrom(cut, n, k) {                  // the start of each group, walking back from n
    const starts = [];
    for (let g = k, i = n; g >= 1; g--) { const j = g > 1 ? cut[g - 1][i] : 0; starts.push(j); i = j; }
    return starts.reverse();
}
// END core
