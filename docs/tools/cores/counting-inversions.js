// BEGIN core
// Counting inversions, pairs i < j with a[i] > a[j], by merge sort: when an
// element of the right half is placed before the remaining elements of the
// left half, it forms an inversion with each of them. O(n log n).
function countInversions(a, stats = null) {
    const b = a.slice(), tmp = new Array(a.length);
    const sort = (lo, hi) => {                    // sorts b[lo..hi), returns the inversions inside
        if (hi - lo < 2) return 0;
        const mid = (lo + hi) >> 1;
        let inv = sort(lo, mid) + sort(mid, hi), i = lo, j = mid, k = lo;
        while (i < mid || j < hi) {
            if (j >= hi || (i < mid && b[i] <= b[j])) tmp[k++] = b[i++];
            else { inv += mid - i; tmp[k++] = b[j++]; }    // b[j] jumps over the mid - i left elements still waiting
            if (stats) stats.moves++;
        }
        for (k = lo; k < hi; k++) b[k] = tmp[k];
        return inv;
    };
    return sort(0, b.length);
}

// the merges of countInversions in their order: the two sorted halves, and each jump as
// [who, those still waiting in the left half]
function mergeSteps(a) {
    const steps = [];
    const sort = b => {
        if (b.length < 2) return b;
        const mid = b.length >> 1, left = sort(b.slice(0, mid)), right = sort(b.slice(mid)), out = [], jumps = [];
        let i = 0, j = 0;
        while (i < left.length || j < right.length) {
            if (j >= right.length || (i < left.length && left[i] <= right[j])) out.push(left[i++]);
            else { if (i < left.length) jumps.push([right[j], left.slice(i)]); out.push(right[j++]); }
        }
        steps.push({ left, right, jumps, count: jumps.reduce((sum, jump) => sum + jump[1].length, 0) });
        return out;
    };
    sort(a);
    return steps;
}

// for every position, how many larger elements come before it (left) and how
// many smaller ones after it (right); both sum to the inversion count
function inversionVectors(a) {
    const n = a.length, idx = a.map((_, i) => i), left = new Array(n).fill(0), right = new Array(n).fill(0), tmp = new Array(n);
    const sort = (lo, hi) => {
        if (hi - lo < 2) return;
        const mid = (lo + hi) >> 1;
        sort(lo, mid); sort(mid, hi);
        let i = lo, j = mid, k = lo;
        while (i < mid || j < hi) {
            if (j >= hi || (i < mid && a[idx[i]] <= a[idx[j]])) { right[idx[i]] += j - mid; tmp[k++] = idx[i++]; }
            else { left[idx[j]] += mid - i; tmp[k++] = idx[j++]; }
        }
        for (k = lo; k < hi; k++) idx[k] = tmp[k];
    };
    sort(0, n);
    return { left, right };
}

// Kendall's tau distance between two rankings of the same items: the number of
// pairs they order differently, which is the inversions of one read in the other's order
function kendallDistance(r1, r2) {
    const pos = new Map(r2.map((x, i) => [x, i]));
    return countInversions(r1.map(x => pos.get(x)));
}

function kendallTau(r1, r2) {                     // the correlation, from -1 (reversed) to 1 (equal)
    const n = r1.length, pairs = n * (n - 1) / 2;
    return pairs ? 1 - 2 * kendallDistance(r1, r2) / pairs : 1;
}
// END core
