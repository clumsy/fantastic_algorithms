// BEGIN core
// De Bruijn sequences: a cyclic sequence over k symbols in which every length-n word appears exactly once as a
// window, so it has length k^n. The FKM algorithm (Fredricksen, Kessler and Maiorana) writes out, in
// lexicographic order, every Lyndon word whose length divides n; their concatenation is the lexicographically
// smallest de Bruijn sequence. The Lyndon words come from Duval's generator: a[1..n], next word by incrementing
// the last symbol below k - 1 and repeating the prefix periodically. O(k^n) in all.
function deBruijn(k, n) {
    const a = new Array(n + 1).fill(0), out = [];
    const db = (t, p) => {                    // the recursive form of the generator
        if (t > n) { if (n % p === 0) for (let j = 1; j <= p; j++) out.push(a[j]); return; }
        a[t] = a[t - p]; db(t + 1, p);
        for (let j = a[t - p] + 1; j < k; j++) { a[t] = j; db(t + 1, t); }
    };
    db(1, 1);
    return out;
}
// the same sequence as an Eulerian circuit of the de Bruijn graph: vertices are the k^(n-1) words of length
// n - 1, and each length-n word is an edge from its first n - 1 symbols to its last n - 1
function deBruijnEuler(k, n) {
    if (n === 1) return [...Array(k).keys()];
    const V = k ** (n - 1), next = new Array(V).fill(0), out = [], stack = [0];
    while (stack.length) {                    // Hierholzer: take the smallest unused symbol at each vertex
        const v = stack[stack.length - 1];
        if (next[v] < k) { const c = next[v]++; stack.push((v * k + c) % V); }
        else { stack.pop(); if (stack.length) out.push(v % k); }
    }
    return out.reverse();
}
// a classic use: the index of the lowest set bit of a 32-bit word in a few operations. 0x077CB531 is a de
// Bruijn sequence for k = 2, n = 5, so multiplying it by a single bit 2^i and keeping the top 5 bits gives a
// different window for each i; a 32-entry table maps the window back to i (Leiserson, Prokop and Randall, 1998)
const DB32 = 0x077CB531, DB_TABLE = (() => { const t = new Array(32); for (let i = 0; i < 32; i++) t[(Math.imul(DB32, 2 ** i) >>> 27) & 31] = i; return t; })();
function lowestBit(x) { return x === 0 ? -1 : DB_TABLE[(Math.imul(x & -x, DB32) >>> 27) & 31]; }
// END core
