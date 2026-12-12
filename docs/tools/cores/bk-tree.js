// BEGIN core
// The BK-tree (Burkhard and Keller, 1973): a tree for searching by distance in any metric with integer
// distances, such as the edit distance between words. Each child of a node hangs on the edge labelled with
// its distance to that node. To find every word within distance k of a query q, compute d = dist(q, node); by
// the triangle inequality a word w under the edge labelled j has |d - j| <= dist(q, w), so only the edges
// with j in [d - k, d + k] can lead to answers.
// edit distance (Levenshtein): insertions, deletions and substitutions, two rows of the table
function levenshtein(a, b) {
    if (a.length < b.length) [a, b] = [b, a];
    let prev = Array.from({ length: b.length + 1 }, (_, j) => j), cur = new Array(b.length + 1);
    for (let i = 1; i <= a.length; i++) {
        cur[0] = i;
        for (let j = 1; j <= b.length; j++) cur[j] = Math.min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
        [prev, cur] = [cur, prev];
    }
    return prev[b.length];
}
function hamming(a, b) { let x = a ^ b, c = 0; for (; x; x &= x - 1) c++; return c; }

class BKTree {
    constructor(dist) { this.dist = dist; this.root = null; this.size = 0; }
    insert(w) {                                   // false if w is already in the tree
        if (!this.root) { this.root = { w, kids: new Map() }; this.size = 1; return true; }
        let node = this.root;
        for (;;) {
            const d = this.dist(w, node.w);
            if (d === 0) return false;
            const next = node.kids.get(d);
            if (!next) { node.kids.set(d, { w, kids: new Map() }); this.size++; return true; }
            node = next;
        }
    }
    // every stored word within distance k of q, as [word, distance], and how many distances were computed
    within(q, k, stats = null) {
        const out = [], stack = this.root ? [this.root] : [];
        while (stack.length) {
            const node = stack.pop(), d = this.dist(q, node.w);
            if (stats) stats.dist++;
            if (d <= k) out.push([node.w, d]);
            for (const [j, kid] of node.kids) if (j >= d - k && j <= d + k) stack.push(kid);
        }
        return out.sort((x, y) => x[1] - y[1] || (x[0] < y[0] ? -1 : x[0] > y[0] ? 1 : 0));
    }
    // the closest stored word: the same search with a radius that shrinks as better words are found
    nearest(q, stats = null) {
        let best = null, bd = Infinity;
        const stack = this.root ? [this.root] : [];
        while (stack.length) {
            const node = stack.pop(), d = this.dist(q, node.w);
            if (stats) stats.dist++;
            if (d < bd) { bd = d; best = node.w; }
            for (const [j, kid] of node.kids) if (Math.abs(j - d) < bd) stack.push(kid);
        }
        return best === null ? null : [best, bd];
    }
    depth() { const go = n => 1 + Math.max(0, ...[...n.kids.values()].map(go)); return this.root ? go(this.root) : 0; }
}
// END core
