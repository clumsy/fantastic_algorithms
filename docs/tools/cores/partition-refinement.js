// BEGIN core
// Partition refinement: keep a partition of 0..n-1 and split every class by a
// pivot set S into its part inside S and its part outside, in O(|S|) time.
// Elements live in one array, each class a contiguous slice, so moving an
// element to the front of its class is a swap.
class Partition {
    constructor(n) {
        this.elems = Array.from({ length: n }, (_, i) => i);
        this.pos = Array.from({ length: n }, (_, i) => i);
        this.cls = new Array(n).fill(0);
        this.start = [0]; this.end = [n];            // class c occupies elems[start[c] .. end[c])
    }
    get count() { return this.start.length; }
    members(c) { return this.elems.slice(this.start[c], this.end[c]); }
    // split every class met by S; returns [old class, new class] pairs (new = the part inside S)
    refine(S) {
        const touched = new Map();                    // class -> how many of its elements moved to the front
        for (const x of S) {
            const c = this.cls[x], k = touched.get(c) || 0, target = this.start[c] + k;
            const y = this.elems[target], px = this.pos[x];
            this.elems[target] = x; this.elems[px] = y; this.pos[x] = target; this.pos[y] = px;
            touched.set(c, k + 1);
        }
        const splits = [];
        for (const [c, k] of touched) {
            if (k === this.end[c] - this.start[c]) continue;   // the whole class is in S: no split
            const d = this.start.length;
            this.start.push(this.start[c]); this.end.push(this.start[c] + k);
            this.start[c] += k;
            for (let i = this.start[d]; i < this.end[d]; i++) this.cls[this.elems[i]] = d;
            splits.push([c, d]);
        }
        return splits;
    }
}

// Hopcroft's DFA minimisation: refine {accepting, rest} by the predecessors of a
// splitter class under each letter; after a split, only the smaller half needs to
// be a splitter again, giving O(n k log n) for n states and k letters.
function minimizeDFA(n, alphabet, delta, accepting) {    // delta[q][a] = next state
    const pre = alphabet.map((_, a) => Array.from({ length: n }, () => []));
    for (let q = 0; q < n; q++) alphabet.forEach((_, a) => pre[a][delta[q][a]].push(q));
    const P = new Partition(n);
    P.refine([...Array(n).keys()].filter(q => accepting[q]));
    const work = [];
    for (let c = 0; c < P.count; c++) work.push(c);
    const inWork = new Set(work);
    while (work.length) {
        const c = work.pop(); inWork.delete(c);
        const members = P.members(c);
        for (let a = 0; a < alphabet.length; a++) {
            const S = new Set();
            for (const q of members) for (const p of pre[a][q]) S.add(p);
            for (const [old, fresh] of P.refine(S)) {
                // keep both halves queued if old was queued; otherwise queue the smaller
                if (inWork.has(old)) { work.push(fresh); inWork.add(fresh); }
                else { const small = (P.end[old] - P.start[old]) <= (P.end[fresh] - P.start[fresh]) ? old : fresh; work.push(small); inWork.add(small); }
            }
        }
    }
    return P.cls.slice();                             // equivalent states share a class number
}
// END core
