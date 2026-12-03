// BEGIN core
// Ranking and unranking permutations in lexicographic order with the factorial
// number system: the rank of p is sum over i of (number of later elements
// smaller than p[i]) * (n - 1 - i)!. A Fenwick tree makes both O(n log n).
function factorials(n) { const f = [1n]; for (let i = 1; i <= n; i++) f.push(f[i - 1] * BigInt(i)); return f; }

class BIT {                                       // counts of still-available values 0..n-1
    constructor(n) { this.n = n; this.t = new Int32Array(n + 1); }
    add(i, d) { for (i++; i <= this.n; i += i & -i) this.t[i] += d; }
    prefix(i) { let s = 0; for (; i > 0; i -= i & -i) s += this.t[i]; return s; }      // available values < i
    kth(k) {                                      // the k-th (0-based) available value
        let pos = 0, step = 1; while (step * 2 <= this.n) step *= 2;
        for (; step; step >>= 1) if (pos + step <= this.n && this.t[pos + step] <= k) { pos += step; k -= this.t[pos]; }
        return pos;
    }
}

function rankPermutation(p) {                     // p: a permutation of 0..n-1; returns a BigInt
    const n = p.length, f = factorials(n), bit = new BIT(n);
    for (let v = 0; v < n; v++) bit.add(v, 1);
    let r = 0n;
    for (let i = 0; i < n; i++) {
        r += BigInt(bit.prefix(p[i])) * f[n - 1 - i];      // smaller values not used yet
        bit.add(p[i], -1);
    }
    return r;
}

function unrankPermutation(n, r) {                // the permutation of 0..n-1 with rank r
    const f = factorials(n), bit = new BIT(n), p = [];
    for (let v = 0; v < n; v++) bit.add(v, 1);
    r = BigInt(r);
    for (let i = 0; i < n; i++) {
        const d = r / f[n - 1 - i]; r %= f[n - 1 - i];        // the digit of r in the factorial base
        const v = bit.kth(Number(d));
        p.push(v); bit.add(v, -1);
    }
    return p;
}
// END core
