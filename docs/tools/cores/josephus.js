// BEGIN core
// The Josephus problem: n people in a circle, numbered 0..n-1; counting from 0, every k-th
// person is removed until one is left. Who survives? After the first removal the circle is
// the same problem with n - 1 people, renumbered from the next person, so
// J(n) = (J(n - 1) + k) mod n with J(1) = 0: O(n). For k = 2, J(n) = 2 (n - 2^floor(log2 n)),
// i.e. move the top bit of n to the bottom (then subtract 1, as people count from 0).
function josephus(n, k) { let j = 0; for (let m = 2; m <= n; m++) j = (j + k) % m; return j; }

function josephusTwo(n) { const top = 2 ** Math.floor(Math.log2(n)); return 2 * (n - top); }

// O(k log n) for small k and huge n: one pass around the circle removes floor(n / k) people
// at once, leaving a problem of n - floor(n / k)
function josephusFast(n, k) {
    if (n === 1) return 0;
    if (k === 1) return n - 1;
    if (k > n) return (josephusFast(n - 1, k) + k) % n;
    const c = Math.floor(n / k);
    let r = josephusFast(n - c, k) - n % k;
    if (r < 0) r += n; else r += Math.floor(r / (k - 1));
    return r;
}

// the order of elimination, by simulation with a Fenwick tree of who is still there: O(n log n)
function eliminationOrder(n, k) {
    const bit = new Array(n + 1).fill(0), add = (i, v) => { for (i++; i <= n; i += i & -i) bit[i] += v; };
    for (let i = 0; i < n; i++) add(i, 1);
    const kth = r => { let pos = 0; for (let step = 1 << Math.floor(Math.log2(n)); step; step >>= 1) if (pos + step <= n && bit[pos + step] <= r) { pos += step; r -= bit[pos]; } return pos; };   // the person at rank r (0-based) among those left
    const out = []; let idx = 0;
    for (let left = n; left > 0; left--) { idx = (idx + k - 1) % left; const p = kth(idx); out.push(p); add(p, -1); }
    return out;
}
// END core
