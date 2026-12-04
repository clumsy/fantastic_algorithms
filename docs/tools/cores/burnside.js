// BEGIN core
// Burnside's lemma: the number of colourings up to symmetry is the average, over the
// symmetries g of a group G, of the number of colourings that g leaves unchanged. A
// colouring is unchanged by g exactly when it is constant on each cycle of g, so g fixes
// k^c(g) colourings with k colours, c(g) its number of cycles. Polya's version tracks how
// many positions get each colour. Symmetries are permutations of the positions.
function cycles(perm) {                           // the cycle lengths of a permutation
    const seen = new Array(perm.length).fill(false), out = [];
    for (let i = 0; i < perm.length; i++) if (!seen[i]) { let len = 0; for (let j = i; !seen[j]; j = perm[j]) { seen[j] = true; len++; } out.push(len); }
    return out;
}

function burnside(group, k) {                     // colourings with k colours up to the group, BigInt
    const K = BigInt(k);
    return group.reduce((s, g) => s + K ** BigInt(cycles(g).length), 0n) / BigInt(group.length);
}

// two colours, by how many positions are black: the average of prod over cycles of (1 + x^len)
function polyaTwoColours(group) {
    const n = group[0].length, total = new Array(n + 1).fill(0n);
    for (const g of group) {
        let p = [1n];
        for (const len of cycles(g)) { const q = new Array(p.length + len).fill(0n); p.forEach((c, i) => { q[i] += c; q[i + len] += c; }); p = q; }
        p.forEach((c, i) => total[i] += c);
    }
    return total.map(c => c / BigInt(group.length));   // entry m: colourings with m black positions
}

// groups: rotations of a necklace of n beads, rotations and flips of a bracelet,
// and the 24 rotations of a cube acting on its 6 faces
function rotations(n) { return Array.from({ length: n }, (_, r) => Array.from({ length: n }, (_, i) => (i + r) % n)); }
function dihedral(n) { return [...rotations(n), ...Array.from({ length: n }, (_, r) => Array.from({ length: n }, (_, i) => (r - i + n) % n))]; }
function cubeFaces() {                            // faces 0 up, 1 down, 2 front, 3 back, 4 left, 5 right
    const turnZ = [0, 1, 5, 4, 2, 3], turnX = [2, 3, 1, 0, 4, 5];   // quarter turns about the vertical and left-right axes
    const key = p => p.join(','), group = new Map([[key([0, 1, 2, 3, 4, 5]), [0, 1, 2, 3, 4, 5]]]);
    for (let grew = true; grew;) {
        grew = false;
        for (const g of [...group.values()]) for (const t of [turnZ, turnX]) { const h = g.map(i => t[i]); if (!group.has(key(h))) { group.set(key(h), h); grew = true; } }
    }
    return [...group.values()];
}

// the closed form for necklaces: (1/n) sum over d | n of phi(d) k^(n/d)
function necklaces(n, k) {
    let s = 0n;
    for (let d = 1; d <= n; d++) if (n % d === 0) s += BigInt(totient(d)) * BigInt(k) ** BigInt(n / d);
    return s / BigInt(n);
}
function totient(d) { let r = d, m = d; for (let p = 2; p * p <= m; p++) if (m % p === 0) { while (m % p === 0) m /= p; r -= r / p; } if (m > 1) r -= r / m; return r; }
// END core
