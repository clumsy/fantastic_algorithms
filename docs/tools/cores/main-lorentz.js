// BEGIN core
// Main-Lorentz: find squares (tandem repeats) uu in a string in O(n log n) by divide and
// conquer. Split s into halves L and R; squares inside one half are found recursively, and a
// square crossing the middle has its centre in L or in R. For a centre in L at distance k
// from the end of L, a square of half-length len exists when the part of u in L and the part
// in R line up: with Z-functions, that is two lookups per length. Each level does O(n) work.
function zFunction(s) {
    const n = s.length, z = new Array(n).fill(0);
    for (let i = 1, l = 0, r = 0; i < n; i++) {
        if (i < r) z[i] = Math.min(r - i, z[i - l]);
        while (i + z[i] < n && s[z[i]] === s[i + z[i]]) z[i]++;
        if (i + z[i] > r) { l = i; r = i + z[i]; }
    }
    return z;
}

const at = (z, i) => (i >= 0 && i < z.length ? z[i] : 0);

// report(i, len): s[i .. i + 2 len) is a square
function mainLorentz(s, report, shift = 0) {
    const n = s.length; if (n < 2) return;
    const nu = n >> 1, nv = n - nu, u = s.slice(0, nu), v = s.slice(nu);
    const ru = u.split('').reverse().join(''), rv = v.split('').reverse().join('');
    mainLorentz(u, report, shift); mainLorentz(v, report, shift + nu);
    const SEP = '\u0001', z1 = zFunction(ru), z2 = zFunction(v + SEP + u), z3 = zFunction(ru + SEP + rv), z4 = zFunction(v);
    for (let cntr = 0; cntr < n; cntr++) {
        let l, k1, k2;
        if (cntr < nu) { l = nu - cntr; k1 = at(z1, nu - cntr); k2 = at(z2, nv + 1 + cntr); }
        else { l = cntr - nu + 1; k1 = at(z3, nu + nv - (cntr - nu)); k2 = at(z4, cntr - nu + 1); }
        if (k1 + k2 >= l) {                        // squares with this centre and half-length l, at several offsets
            const left = cntr < nu;
            for (let l1 = Math.max(1, l - k2); l1 <= Math.min(l, k1); l1++) {
                if (left && l1 === l) continue;
                const l2 = l - l1, pos = left ? cntr - l1 : cntr - l1 - l2 - l1 + 1;
                report(shift + pos, l);
            }
        }
    }
}

function squares(s) {                             // every square occurrence (start, half-length), sorted
    const out = new Set();
    mainLorentz(s, (i, len) => out.add(i + ',' + len));
    return [...out].map(x => x.split(',').map(Number)).sort((a, b) => a[0] - b[0] || a[1] - b[1]);
}

function squaresNaive(s) {
    const out = [];
    for (let i = 0; i < s.length; i++) for (let len = 1; i + 2 * len <= s.length; len++) if (s.slice(i, i + len) === s.slice(i + len, i + 2 * len)) out.push([i, len]);
    return out;
}
// END core
