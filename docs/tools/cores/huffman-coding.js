// BEGIN core
// Huffman coding: repeatedly merge the two lightest trees; the final tree's
// root-to-leaf paths (0 = left, 1 = right) are an optimal prefix code.
class MinHeap {                                   // on [weight, order, tree]: ties go to the older tree
    constructor() { this.a = []; }
    get size() { return this.a.length; }
    less(i, j) { const x = this.a[i], y = this.a[j]; return x[0] < y[0] || (x[0] === y[0] && x[1] < y[1]); }
    push(x) { const a = this.a; a.push(x); let i = a.length - 1; while (i > 0) { const p = (i - 1) >> 1; if (!this.less(i, p)) break; [a[i], a[p]] = [a[p], a[i]]; i = p; } }
    pop() {
        const a = this.a, top = a[0], last = a.pop();
        if (a.length) { a[0] = last; let i = 0; for (;;) { let m = i; const l = 2 * i + 1, r = l + 1; if (l < a.length && this.less(l, m)) m = l; if (r < a.length && this.less(r, m)) m = r; if (m === i) break; [a[i], a[m]] = [a[m], a[i]]; i = m; } }
        return top;
    }
}

// weights: Map symbol -> count (> 0). Returns { tree, codes: Map symbol -> bit string, merges, leaves }
function huffman(weights) {
    const h = new MinHeap(), merges = [], leaves = [];
    let order = 0;
    for (const [sym, w] of weights) { const leaf = { sym, w }; leaves.push(leaf); h.push([w, order++, leaf]); }
    if (h.size === 0) return { tree: null, codes: new Map(), merges, leaves };
    if (h.size === 1) { const t = h.pop()[2]; return { tree: t, codes: new Map([[t.sym, '0']]), merges, leaves }; }   // one symbol still needs a bit
    while (h.size > 1) {
        const a = h.pop(), b = h.pop(), t = { w: a[0] + b[0], left: a[2], right: b[2] };
        merges.push([a[2], b[2], t]);
        h.push([t.w, order++, t]);
    }
    const tree = h.pop()[2], codes = new Map();
    const walk = (t, path) => { if ('sym' in t) codes.set(t.sym, path); else { walk(t.left, path + '0'); walk(t.right, path + '1'); } };
    walk(tree, '');
    return { tree, codes, merges, leaves };
}

// the same tree with two queues instead of a heap, for weights already sorted: O(n)
function huffmanSortedCost(sorted) {              // sorted ascending; returns the total weighted code length
    const leaves = sorted.slice(), merged = [];
    let i = 0, j = 0, cost = 0;
    const take = () => (j >= merged.length || (i < leaves.length && leaves[i] <= merged[j])) ? leaves[i++] : merged[j++];
    for (let k = 1; k < sorted.length; k++) { const s = take() + take(); merged.push(s); cost += s; }
    return cost;
}

function frequencies(text) {
    const m = new Map();
    for (const c of text) m.set(c, (m.get(c) || 0) + 1);
    return m;
}

function encodedBits(weights, codes) {
    let s = 0;
    for (const [sym, w] of weights) s += w * codes.get(sym).length;
    return s;
}

function entropyBits(weights) {                   // the lower bound: sum of w * log2(total / w)
    let total = 0, s = 0;
    for (const w of weights.values()) total += w;
    for (const w of weights.values()) s += w * Math.log2(total / w);
    return s;
}

// one frame per merge, for the step-through player: the forest before and after
function huffmanSteps(weights) {
    const { merges, leaves } = huffman(weights), frames = [];
    let forest = leaves.slice();
    frames.push({ line: 0, forest: forest.slice(), picked: [], note: 'one slip for each letter, with the number of times it comes up' });
    for (const [a, b, t] of merges) {
        frames.push({ line: 1, forest: forest.slice(), picked: [a, b], note: 'the two smallest are ' + a.w + ' and ' + b.w });
        forest = forest.filter(x => x !== a && x !== b); forest.push(t);
        frames.push({ line: 2, forest: forest.slice(), picked: [t], note: 'glue them together, that makes ' + t.w + '; everything inside gets one bit longer' });
    }
    frames.push({ line: 3, forest: forest.slice(), picked: [], note: 'only one is left, and that is the tree: left is 0, right is 1' });
    return frames;
}
// END core
