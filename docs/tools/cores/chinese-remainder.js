// BEGIN core
// The Chinese remainder theorem: for pairwise coprime m_1..m_k with product M, every
// x in [0, M) is determined by its residues x mod m_i, and every choice of residues comes
// from exactly one x. So arithmetic modulo M can be done residue by residue, and the
// answer rebuilt at the end - by Gauss's formula with big numbers, or by Garner's
// algorithm with only small ones.
function invMod(a, m) {                           // small numbers: a^-1 mod m by extended Euclid
    let [r0, r1, s0, s1] = [((a % m) + m) % m, m, 1, 0];
    while (r1) { const q = Math.floor(r0 / r1); [r0, r1] = [r1, r0 - q * r1]; [s0, s1] = [s1, s0 - q * s1]; }
    if (r0 !== 1) throw new Error(a + ' has no inverse modulo ' + m);
    return ((s0 % m) + m) % m;
}
function mulMod(a, b, m) { return Number(BigInt(a) * BigInt(b) % BigInt(m)); }

// Gauss: x = sum of r_i * M_i * (M_i^-1 mod m_i), with M_i = M / m_i, reduced mod M
function crtGauss(residues, moduli) {
    const M = moduli.reduce((p, m) => p * BigInt(m), 1n);
    let x = 0n;
    moduli.forEach((m, i) => { const Mi = M / BigInt(m); x += BigInt(residues[i]) * Mi * BigInt(invMod(Number(Mi % BigInt(m)), m)); });
    return { x: x % M, M };
}

// Garner: x = v_1 + v_2 m_1 + v_3 m_1 m_2 + ... (mixed radix), each digit v_k found with
// arithmetic modulo m_k alone; only the final sum needs big numbers
function garner(residues, moduli) {
    const k = moduli.length, v = [];
    for (let i = 0; i < k; i++) {
        let t = ((residues[i] % moduli[i]) + moduli[i]) % moduli[i];
        for (let j = 0; j < i; j++) t = mulMod(((t - v[j]) % moduli[i] + moduli[i]) % moduli[i], invMod(moduli[j], moduli[i]), moduli[i]);
        v.push(t);
    }
    let x = 0n, w = 1n;
    for (let i = 0; i < k; i++) { x += BigInt(v[i]) * w; w *= BigInt(moduli[i]); }
    return { x, digits: v };
}

// residue arithmetic: a product of big numbers from the products of their residues
function residues(x, moduli) { return moduli.map(m => Number(((x % BigInt(m)) + BigInt(m)) % BigInt(m))); }
function rnsMultiply(a, b, moduli) {
    const ra = residues(a, moduli), rb = residues(b, moduli);
    const rc = moduli.map((m, i) => mulMod(ra[i], rb[i], m));
    return { ra, rb, rc, ...garner(rc, moduli) };
}

function primesBelow(limit, count) {              // the largest primes below limit, by trial division
    const out = [];
    for (let n = limit - 1; out.length < count && n > 2; n--) {
        let p = n % 2 === 1;
        for (let d = 3; p && d * d <= n; d += 2) if (n % d === 0) p = false;
        if (p) out.push(n);
    }
    return out;
}
// any moduli, coprime or not: fold the congruences in one at a time. x = r (mod M) and
// x = r_i (mod m_i) meet when g = gcd(M, m_i) divides r_i - r; then x = r + M t with
// (M / g) t = (r_i - r) / g (mod m_i / g), solved by the Bezout coefficient of M.
// Returns [x, lcm] with 0 <= x < lcm, or null when two congruences contradict each other.
function egcd(a, b) {                             // BigInt: [g, p, q] with a p + b q = g >= 0
    let [r0, r1, p0, p1, q0, q1] = [a, b, 1n, 0n, 0n, 1n];
    while (r1 !== 0n) { const k = r0 / r1; [r0, r1] = [r1, r0 - k * r1]; [p0, p1] = [p1, p0 - k * p1]; [q0, q1] = [q1, q0 - k * q1]; }
    return r0 < 0n ? [-r0, -p0, -q0] : [r0, p0, q0];
}
function crt(residues, moduli) {
    const bmod = (a, m) => ((a % m) + m) % m;
    let x = 0n, M = 1n;
    for (let i = 0; i < moduli.length; i++) {
        const m = BigInt(moduli[i]), r = bmod(BigInt(residues[i]), m);
        const [g, p] = egcd(M, m);                // M p = g (mod m)
        if ((r - x) % g !== 0n) return null;
        x = bmod(x + M * bmod((r - x) / g * p, m / g), M / g * m);
        M = M / g * m;
    }
    return [x, M];
}
// END core
