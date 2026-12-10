// BEGIN core
// Catalan numbers C_n = binom(2n, n) / (n + 1): 1, 1, 2, 5, 14, 42, ... They count balanced strings of n pairs of
// parentheses (Dyck words), binary trees with n internal nodes, triangulations of an (n + 2)-gon, monotone lattice
// paths that never cross the diagonal, non-crossing matchings of 2n points, and stack-sortable permutations.
function catalan(n) {                            // exact, BigInt: C_{k+1} = C_k * 2(2k + 1) / (k + 2)
    let c = 1n; for (let k = 0; k < n; k++) c = c * BigInt(2 * (2 * k + 1)) / BigInt(k + 2); return c;
}
function catalanTable(n) {                       // by the recurrence C_{m+1} = sum_i C_i C_{m-i}: split at the first return
    const C = [1n]; for (let m = 0; m < n; m++) { let s = 0n; for (let i = 0; i <= m; i++) s += C[i] * C[m - i]; C.push(s); } return C;
}
function powMod(b, e, p) { let r = 1n; b %= p; while (e > 0n) { if (e & 1n) r = r * b % p; b = b * b % p; e >>= 1n; } return r; }
// modulo a prime p > 2n: factorials and one Fermat inverse
function catalanMod(n, p) {
    const P = BigInt(p); let num = 1n, den = 1n;
    for (let k = 1; k <= 2 * n; k++) num = num * BigInt(k) % P;
    for (let k = 1; k <= n; k++) den = den * BigInt(k) % P;
    den = den * den % P * BigInt(n + 1) % P;
    return num * powMod(den, P - 2n, P) % P;
}
// paths with n up-steps and n down-steps that dip below zero: reflect the part after the first time it touches
// -1, and it becomes a path from 0 to -2, of which there are binom(2n, n + 1). So C_n = binom(2n, n) - binom(2n, n + 1).
function binom(n, k) { if (k < 0 || k > n) return 0n; let r = 1n; for (let i = 0; i < k; i++) r = r * BigInt(n - i) / BigInt(i + 1); return r; }
// ballot numbers: strings with a ups and b downs (a >= b) whose every prefix has at least as many ups
function ballot(a, b) { return b > a ? 0n : binom(a + b, b) - binom(a + b, b - 1); }
function isDyck(w) { let h = 0; for (const c of w) { h += c === '(' ? 1 : -1; if (h < 0) return false; } return h === 0; }
// ranking and unranking Dyck words in lexicographic order ('(' < ')'), using the ballot table
function dyckRank(w) {
    const n = w.length / 2; let r = 0n, open = 0, close = 0;
    for (const c of w) {
        if (c === ')') r += ballot(n - close, n - open - 1);     // completions had we put '(' here instead
        if (c === '(') open++; else close++;
    }
    return r;
}
function dyckUnrank(n, r) {
    let w = '', open = 0, close = 0; r = BigInt(r);
    while (w.length < 2 * n) {
        const withOpen = open < n ? ballot(n - close, n - open - 1) : 0n;     // completions starting with '('
        if (r < withOpen) { w += '('; open++; } else { r -= withOpen; w += ')'; close++; }
    }
    return w;
}
// a uniformly random Dyck word by the cycle lemma: a random sequence of n + 1 ups and n downs has exactly one
// rotation whose every proper prefix stays positive; rotate to it and drop the first up. O(n).
function randomDyck(n, rnd = Math.random) {
    const s = Array.from({ length: 2 * n + 1 }, (_, i) => i <= n ? 1 : -1);
    for (let i = s.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [s[i], s[j]] = [s[j], s[i]]; }
    let h = 0, low = 0, at = 0;                  // start just after the last time the prefix sum is at its minimum
    for (let i = 0; i < s.length; i++) { h += s[i]; if (h <= low) { low = h; at = (i + 1) % s.length; } }
    const rot = s.slice(at).concat(s.slice(0, at));
    return rot.slice(1).map(x => (x > 0 ? '(' : ')')).join('');
}
// Dyck word <-> binary tree: w = ( left ) right. A tree is null or [left, right].
function dyckToTree(w) {
    let i = 0;
    const parse = () => { if (i >= w.length || w[i] === ')') return null; i++; const l = parse(); i++; const r = parse(); return [l, r]; };
    return parse();
}
function treeToDyck(t) { return t === null ? '' : '(' + treeToDyck(t[0]) + ')' + treeToDyck(t[1]); }
// binary tree <-> triangulation of the polygon 0..n+1: the root is the triangle on the edge (0, n + 1) with apex
// 1 + size(left); the subtrees triangulate the two sides. Returns the n - 1 diagonals.
function treeSize(t) { return t === null ? 0 : 1 + treeSize(t[0]) + treeSize(t[1]); }
function treeToTriangulation(t) {
    const diag = [];
    const go = (t, a, b) => { if (t === null) return; const k = a + 1 + treeSize(t[0]); if (k - a > 1) diag.push([a, k]); if (b - k > 1) diag.push([k, b]); go(t[0], a, k); go(t[1], k, b); };
    go(t, 0, treeSize(t) + 1);
    return diag;
}
// stack-sortable permutations (Knuth): one pass through a stack sorts p iff p avoids the pattern 2-3-1
function stackSorts(p) {
    const st = [], out = [];
    for (const x of p) { while (st.length && st[st.length - 1] < x) out.push(st.pop()); st.push(x); }
    while (st.length) out.push(st.pop());
    return out.every((v, i) => i === 0 || out[i - 1] < v);
}
// END core
