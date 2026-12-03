// BEGIN core
// Meet in the middle for subset sum: is there a subset of n numbers adding up
// to a target? Split the numbers in two halves, list the 2^(n/2) subset sums of
// each, sort one list, and look up target - s for every sum s of the other.
// O(2^(n/2) n) instead of O(2^n): 40 numbers take a million steps, not a trillion.
function subsetSums(xs) {                         // all 2^k sums, each with its subset as a bit mask
    let sums = [[0, 0]];
    xs.forEach((x, i) => { sums = sums.concat(sums.map(([s, m]) => [s + x, m | (1 << i)])); });
    return sums;
}

function subsetSumMITM(xs, target, stats = null) {
    const h = xs.length >> 1, left = subsetSums(xs.slice(0, h)), right = subsetSums(xs.slice(h));
    right.sort((a, b) => a[0] - b[0]);
    if (stats) stats.listed = left.length + right.length;
    for (const [s, m] of left) {
        const want = target - s;
        let lo = 0, hi = right.length;                // binary search for want in the right sums
        while (lo < hi) { const mid = (lo + hi) >> 1; if (right[mid][0] < want) lo = mid + 1; else hi = mid; }
        if (lo < right.length && right[lo][0] === want) {
            const pick = [];
            for (let i = 0; i < h; i++) if (m >> i & 1) pick.push(i);
            for (let i = 0; i < xs.length - h; i++) if (right[lo][1] >> i & 1) pick.push(h + i);
            return pick;                              // indices of a subset with the target sum
        }
    }
    return null;
}

// the same idea, closest sum not above the target, with a two-pointer sweep over both sorted lists
function closestSubsetSum(xs, target) {
    const h = xs.length >> 1, L = subsetSums(xs.slice(0, h)).map(x => x[0]).sort((a, b) => a - b), Rr = subsetSums(xs.slice(h)).map(x => x[0]).sort((a, b) => a - b);
    let best = -Infinity, j = Rr.length - 1;
    for (const a of L) {                          // as a grows, the best partner b only moves down
        while (j >= 0 && a + Rr[j] > target) j--;
        if (j < 0) break;
        best = Math.max(best, a + Rr[j]);
    }
    return best;
}
// END core
