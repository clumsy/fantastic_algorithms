// BEGIN core
// Square root decomposition: cut an array into blocks of about sqrt(n) and keep one summary
// per block, so a range is O(sqrt n) whole blocks plus O(sqrt n) loose elements.
class BlockSums {
    constructor(a) { this.a = a.slice(); this.B = Math.max(1, Math.round(Math.sqrt(a.length))); this.s = []; a.forEach((x, i) => { const b = Math.floor(i / this.B); this.s[b] = (this.s[b] || 0) + x; }); }
    set(i, x) { this.s[Math.floor(i / this.B)] += x - this.a[i]; this.a[i] = x; }
    sum(l, r) {                                   // inclusive
        let t = 0;
        while (l <= r && l % this.B) t += this.a[l++];
        while (l + this.B - 1 <= r) { t += this.s[l / this.B]; l += this.B; }
        while (l <= r) t += this.a[l++];
        return t;
    }
}

// Mo's algorithm: answer offline range queries with a window [L, R] that grows and shrinks
// one element at a time. Sort the queries by the block of l, and by r within a block
// (alternating direction); the window moves O((n + q) sqrt n) steps in total. Here the
// question is how many distinct values a range holds, with a count per value.
function moOrder(queries, n) {
    const B = Math.max(1, Math.round(n / Math.sqrt(Math.max(1, queries.length))));
    return queries.map((q, i) => i).sort((i, j) => {
        const bi = Math.floor(queries[i][0] / B), bj = Math.floor(queries[j][0] / B);
        if (bi !== bj) return bi - bj;
        return bi % 2 ? queries[j][1] - queries[i][1] : queries[i][1] - queries[j][1];
    });
}

function distinctInRanges(a, queries, onStep = null) {
    const cnt = new Map(), ans = new Array(queries.length);
    let L = 0, R = -1, distinct = 0, moves = 0;
    const add = i => { const c = (cnt.get(a[i]) || 0) + 1; cnt.set(a[i], c); if (c === 1) distinct++; moves++; };
    const remove = i => { const c = cnt.get(a[i]) - 1; cnt.set(a[i], c); if (c === 0) distinct--; moves++; };
    for (const qi of moOrder(queries, a.length)) {
        const [l, r] = queries[qi];
        while (R < r) add(++R);
        while (L > l) add(--L);
        while (R > r) remove(R--);
        while (L < l) remove(L++);
        ans[qi] = distinct;
        if (onStep) onStep({ qi, l, r, distinct, moves });
    }
    return { ans, moves };
}
// END core
