// BEGIN core
// Prufer codes: a labelled tree on vertices 0..n-1 as a sequence of n - 2 vertex labels.
// Encode: repeatedly remove the smallest leaf and write down its neighbour. Decode: the
// leaves of the tree are the labels missing from the sequence; repeatedly join the smallest
// current leaf to the next label of the sequence. Every sequence gives exactly one tree,
// which is Cayley's formula: n^(n - 2) labelled trees. A heap makes both O(n log n).
class MinHeap {
    constructor() { this.a = []; }
    push(x) { const a = this.a; a.push(x); for (let i = a.length - 1; i > 0;) { const p = (i - 1) >> 1; if (a[p] <= a[i]) break; [a[p], a[i]] = [a[i], a[p]]; i = p; } }
    pop() { const a = this.a, top = a[0], last = a.pop(); if (a.length) { a[0] = last; for (let i = 0; ;) { const l = 2 * i + 1, r = l + 1; let m = i; if (l < a.length && a[l] < a[m]) m = l; if (r < a.length && a[r] < a[m]) m = r; if (m === i) break; [a[m], a[i]] = [a[i], a[m]]; i = m; } } return top; }
    get size() { return this.a.length; }
}

function encode(n, edges, onStep = null) {
    const adj = Array.from({ length: n }, () => new Set()), deg = new Array(n).fill(0);
    edges.forEach(([a, b]) => { adj[a].add(b); adj[b].add(a); deg[a]++; deg[b]++; });
    const H = new MinHeap(); for (let v = 0; v < n; v++) if (deg[v] === 1) H.push(v);
    const seq = [];
    while (seq.length < n - 2) {
        const leaf = H.pop(), [nb] = adj[leaf];
        seq.push(nb);
        if (onStep) onStep({ leaf, nb, seq: seq.slice() });
        adj[nb].delete(leaf); adj[leaf].clear();
        if (--deg[nb] === 1) H.push(nb);
    }
    return seq;
}

function decode(seq, n) {
    const deg = new Array(n).fill(1); seq.forEach(v => deg[v]++);
    const H = new MinHeap(); for (let v = 0; v < n; v++) if (deg[v] === 1) H.push(v);
    const edges = [];
    for (const v of seq) { const leaf = H.pop(); edges.push([leaf, v]); if (--deg[v] === 1) H.push(v); }
    edges.push([H.pop(), H.pop()]);
    return edges;
}
// END core
