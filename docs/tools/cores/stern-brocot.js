// BEGIN core
// The Stern-Brocot tree holds every positive fraction exactly once, in lowest terms:
// start from 0/1 and 1/0 and keep inserting mediants (a + c)/(b + d) between neighbours.
// The path to p/q, as runs of L and R, is its continued fraction, and the fractions met
// on the way are the best rational approximations. BigInt so the numbers can grow.
function continuedFraction(p, q) {                // [a0; a1, a2, ...] of p/q, q > 0
    const out = [];
    while (q !== 0n) { const a = p >= 0n ? p / q : (p - q + 1n) / q; out.push(a); [p, q] = [q, p - a * q]; }
    return out;
}

function convergents(cf) {                        // h_k / k_k with h_k = a_k h_(k-1) + h_(k-2)
    const out = []; let [h0, h1, k0, k1] = [0n, 1n, 1n, 0n];
    for (const a of cf) { [h0, h1] = [h1, a * h1 + h0]; [k0, k1] = [k1, a * k1 + k0]; out.push([h1, k1]); }
    return out;
}

// the path from the root 1/1 to p/q > 0 in the Stern-Brocot tree: runs of R and L
function sternBrocotPath(p, q) {
    const cf = continuedFraction(p, q), runs = [];
    cf.forEach((a, i) => { let r = i === cf.length - 1 ? a - 1n : a; if (r > 0n) runs.push([i % 2 ? 'L' : 'R', r]); });
    return runs;
}

// the same walk directly: compare with the mediant and go left or right, one step at a time
function sternBrocotWalk(p, q, maxSteps = 10000) {
    let [a, b, c, d] = [0n, 1n, 1n, 0n], path = '';
    for (let s = 0; s < maxSteps; s++) {
        const m = a + c, n = b + d;
        if (m * q === p * n) return { path, steps: s };
        if (p * n < m * q) { c = m; d = n; path += 'L'; } else { a = m; b = n; path += 'R'; }
    }
    return { path, steps: maxSteps };
}

// the best rational approximation of p/q with denominator at most N: the last convergent
// within the bound, or the best semiconvergent between it and the next
function bestApproximation(p, q, N) {
    const cf = continuedFraction(p, q);
    let [h0, h1, k0, k1] = [0n, 1n, 1n, 0n];
    for (const a of cf) {
        const h = a * h1 + h0, k = a * k1 + k0;
        if (k > N) {
            const t = (N - k0) / k1;              // largest semiconvergent with denominator <= N
            const sh = t * h1 + h0, sk = t * k1 + k0;
            const err = (x, y) => { const v = x * q - y * p; return (v < 0n ? -v : v) * 1n; };
            // compare |sh/sk - p/q| with |h1/k1 - p/q| by cross-multiplying
            return t > 0n && err(sh, sk) * k1 < err(h1, k1) * sk ? [sh, sk] : [h1, k1];
        }
        [h0, h1, k0, k1] = [h1, h, k1, k];
    }
    return [h1, k1];
}

// the Farey sequence of order n: fractions in [0, 1] with denominators <= n, in order,
// each next one from the previous two
function farey(n) {
    const out = [[0, 1]]; let [a, b, c, d] = [0, 1, 1, n];
    while (c <= n) { out.push([c, d]); const k = Math.floor((n + b) / d); [a, b, c, d] = [c, d, k * c - a, k * d - b]; }
    return out;
}
// END core
