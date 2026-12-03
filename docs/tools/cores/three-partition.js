// BEGIN core
// Partition numbers into three groups of equal sum. Each group must sum to
// S = total / 3. Dynamic programming over pairs: reach[a][b] says some
// assignment of the numbers seen so far puts sum a in group 1 and b in group 2
// (the rest in group 3). O(n S^2) time, pseudo-polynomial: fine for small sums.
function threePartition(xs) {
    const total = xs.reduce((s, x) => s + x, 0);
    if (total % 3 !== 0 || xs.some(x => x < 0)) return null;
    const S = total / 3, W = S + 1;
    // from[k][a * W + b]: how number k was placed to reach (a, b) after k + 1 numbers (1, 2 or 3), 0 = unreachable
    let reach = new Uint8Array(W * W); reach[0] = 1;
    const from = [];
    for (let k = 0; k < xs.length; k++) {
        const x = xs[k], next = new Uint8Array(W * W), how = new Uint8Array(W * W);
        for (let a = 0; a <= S; a++) for (let b = 0; b <= S; b++) {
            if (!reach[a * W + b]) continue;
            if (!how[a * W + b]) { next[a * W + b] = 1; how[a * W + b] = 3; }                   // into group 3
            if (a + x <= S && !how[(a + x) * W + b]) { next[(a + x) * W + b] = 1; how[(a + x) * W + b] = 1; }
            if (b + x <= S && !how[a * W + b + x]) { next[a * W + b + x] = 1; how[a * W + b + x] = 2; }
        }
        from.push(how); reach = next;
    }
    if (!reach[S * W + S]) return null;           // group 3 then also sums to S
    const group = new Array(xs.length);
    for (let k = xs.length - 1, a = S, b = S; k >= 0; k--) {
        const g = from[k][a * W + b]; group[k] = g;
        if (g === 1) a -= xs[k]; else if (g === 2) b -= xs[k];
    }
    return group;                                 // group number 1, 2 or 3 for each number
}
// END core
