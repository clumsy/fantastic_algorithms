// BEGIN core
// Sliding windows over a sequence with two pointers [i, j): j moves right to take in
// elements, i moves right to let them go, and a count per value tracks how many
// distinct values the window holds. Each pointer only moves forward: O(n) in all.

// every largest window x[i..j) with exactly k distinct values (Dürr and Vie's version)
function windowsKDistinct(x, k, trace = null) {
    const occ = new Map(), out = [];
    let dist = 0, i = 0, j = 0;
    while (j < x.length) {
        while (dist === k) {                      // too full to grow: let the first element go
            const c = occ.get(x[i]) - 1; occ.set(x[i], c); if (c === 0) dist--;
            i++;
            if (trace) trace.push({ i, j, dist, op: 'shrink' });
        }
        while (j < x.length && (dist < k || occ.get(x[j]) > 0)) {   // grow while it stays at most k
            const c = occ.get(x[j]) || 0; if (c === 0) dist++; occ.set(x[j], c + 1);
            j++;
            if (trace) trace.push({ i, j, dist, op: 'grow' });
        }
        if (dist === k) { out.push([i, j]); if (trace) trace.push({ i, j, dist, op: 'report' }); }
    }
    return out;
}

// the longest window with at most k distinct values (LeetCode 340)
function longestAtMostK(x, k) {
    const occ = new Map(); let dist = 0, i = 0, best = [0, 0];
    for (let j = 0; j < x.length; j++) {
        const c = occ.get(x[j]) || 0; if (c === 0) dist++; occ.set(x[j], c + 1);
        while (dist > k) { const d = occ.get(x[i]) - 1; occ.set(x[i], d); if (d === 0) dist--; i++; }
        if (j + 1 - i > best[1] - best[0]) best = [i, j + 1];
    }
    return best;
}

// how many windows have exactly k distinct values (LeetCode 992):
// those with at most k, minus those with at most k - 1
function countAtMost(x, k) {
    if (k <= 0) return 0;
    const occ = new Map(); let dist = 0, i = 0, total = 0;
    for (let j = 0; j < x.length; j++) {
        const c = occ.get(x[j]) || 0; if (c === 0) dist++; occ.set(x[j], c + 1);
        while (dist > k) { const d = occ.get(x[i]) - 1; occ.set(x[i], d); if (d === 0) dist--; i++; }
        total += j + 1 - i;                       // every window ending at j and starting from i on
    }
    return total;
}
const countExactlyK = (x, k) => countAtMost(x, k) - countAtMost(x, k - 1);
// END core
