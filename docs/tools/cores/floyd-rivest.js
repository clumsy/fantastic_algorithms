// BEGIN core
// Floyd-Rivest selection: put the k-th smallest element of a[left..right] at
// index k. On large ranges, first select recursively within a small sample
// around k to get a pivot that lands very close to k; the main partition then
// leaves only a sliver to search. About n + min(k, n - k) comparisons.
function floydRivest(a, k, left = 0, right = a.length - 1, stats = null) {
    const lt = (x, y) => { if (stats) stats.comparisons++; return x < y; };
    while (right > left) {
        if (right - left > 600) {
            // a sample of size s ~ n^(2/3) around k, shifted by about one standard deviation
            const n = right - left + 1, i = k - left + 1, z = Math.log(n);
            const s = 0.5 * Math.exp(2 * z / 3);
            const sd = 0.5 * Math.sqrt(z * s * (n - s) / n) * Math.sign(i - n / 2);
            const newLeft = Math.max(left, Math.floor(k - i * s / n + sd));
            const newRight = Math.min(right, Math.floor(k + (n - i) * s / n + sd));
            floydRivest(a, k, newLeft, newRight, stats);
        }
        // partition a[left..right] around t = a[k]
        const t = a[k];
        let i = left, j = right;
        [a[left], a[k]] = [a[k], a[left]];
        if (lt(t, a[right])) [a[right], a[left]] = [a[left], a[right]];
        while (i < j) {
            [a[i], a[j]] = [a[j], a[i]];
            i++; j--;
            while (lt(a[i], t)) i++;
            while (lt(t, a[j])) j--;
        }
        if (a[left] === t) [a[left], a[j]] = [a[j], a[left]];
        else { j++; [a[j], a[right]] = [a[right], a[j]]; }
        if (j <= k) left = j + 1;
        if (k <= j) right = j - 1;
    }
    return a[k];
}

// quickselect with a random pivot and Hoare's partition, for comparison
function quickselect(a, k, stats = null) {
    const lt = (x, y) => { if (stats) stats.comparisons++; return x < y; };
    let left = 0, right = a.length - 1;
    while (left < right) {
        const p = left + Math.floor(Math.random() * (right - left + 1));
        [a[left], a[p]] = [a[p], a[left]];
        const t = a[left];
        let i = left - 1, j = right + 1;
        for (;;) {
            do i++; while (lt(a[i], t));
            do j--; while (lt(t, a[j]));
            if (i >= j) break;
            [a[i], a[j]] = [a[j], a[i]];
        }
        if (k <= j) right = j; else left = j + 1;
    }
    return a[k];
}
// END core
