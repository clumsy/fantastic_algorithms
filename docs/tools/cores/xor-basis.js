// BEGIN core
// A basis of numbers under XOR: Gaussian elimination over GF(2), where adding is XOR and every bit is a coordinate.
// Keep at most one basis number per leading bit. A new number is reduced by the basis numbers of its set bits from
// the top; what is left is either 0 (it was already a XOR of the basis) or a new basis number with a new leading
// bit. With w-bit numbers each insertion costs O(w), and the basis answers questions about all 2^n subset XORs.
class XorBasis {
    constructor(bits = 30) { this.bits = bits; this.b = new Array(bits).fill(0); this.rank = 0; }
    insert(x) {                                    // true when x was independent of the basis
        for (let i = this.bits - 1; i >= 0; i--) {
            if (!(x >> i & 1)) continue;
            if (!this.b[i]) { this.b[i] = x; this.rank++; return true; }
            x ^= this.b[i];
        }
        return false;
    }
    represents(x) { for (let i = this.bits - 1; i >= 0; i--) if (x >> i & 1) { if (!this.b[i]) return false; x ^= this.b[i]; } return true; }
    maxXor(start = 0) { let x = start; for (let i = this.bits - 1; i >= 0; i--) if (this.b[i] && (x ^ this.b[i]) > x) x ^= this.b[i]; return x; }
    count() { return 2 ** this.rank; }             // distinct values of XORs of subsets, 0 included
    kth(k) {                                       // the k-th smallest distinct subset XOR, k = 0 .. 2^rank - 1
        const r = this.b.slice();
        for (let i = 0; i < this.bits; i++) if (r[i]) for (let j = i + 1; j < this.bits; j++) if (r[j] >> i & 1) r[j] ^= r[i];   // reduced form
        const rows = r.filter(Boolean);            // in increasing order of leading bit
        let x = 0; rows.forEach((v, i) => { if (k >> i & 1) x ^= v; });
        return x;
    }
}
// a linear system over GF(2): rows are bitmasks of coefficients, rhs the bits; returns one solution or null
function solveGF2(rows, rhs, n) {
    const A = rows.map((r, i) => [r, rhs[i]]), where = new Array(n).fill(-1);
    let row = 0;
    for (let col = 0; col < n && row < A.length; col++) {
        let p = row; while (p < A.length && !(A[p][0] >> col & 1)) p++;
        if (p === A.length) continue;
        [A[row], A[p]] = [A[p], A[row]];
        for (let i = 0; i < A.length; i++) if (i !== row && (A[i][0] >> col & 1)) { A[i][0] ^= A[row][0]; A[i][1] ^= A[row][1]; }
        where[col] = row++;
    }
    for (let i = row; i < A.length; i++) if (A[i][1]) return null;   // 0 = 1: no solution
    let x = 0; for (let col = 0; col < n; col++) if (where[col] >= 0 && A[where[col]][1]) x |= 1 << col;
    return { x, rank: row };
}
function lightsOut(size, on) {                     // which buttons to press to turn every light off; on: bitmask
    const n = size * size, rows = [], rhs = [];
    for (let r = 0; r < size; r++) for (let c = 0; c < size; c++) {
        let m = 0;                                 // light (r, c) is toggled by its own button and its neighbours'
        for (const [dr, dc] of [[0, 0], [1, 0], [-1, 0], [0, 1], [0, -1]]) { const rr = r + dr, cc = c + dc; if (rr >= 0 && rr < size && cc >= 0 && cc < size) m |= 1 << (rr * size + cc); }
        rows.push(m); rhs.push(on >> (r * size + c) & 1);
    }
    return solveGF2(rows, rhs, n);
}
// END core
