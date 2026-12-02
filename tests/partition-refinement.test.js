'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 300; t++) {                   // the data structure against sets
        const n = 1 + R(12), P = new C.Partition(n);
        let ref = [[...Array(n).keys()]];
        for (let s = 0; s < 6; s++) {
            const S = [...new Set(Array.from({ length: R(n + 1) }, () => R(n)))];
            P.refine(S);
            const inS = new Set(S);
            ref = ref.flatMap(c => [c.filter(x => inS.has(x)), c.filter(x => !inS.has(x))]).filter(c => c.length);
            const got = Array.from({ length: P.count }, (_, c) => P.members(c).sort((a, b) => a - b).join()).sort();
            ok(got.join('|') === ref.map(c => c.slice().sort((a, b) => a - b).join()).sort().join('|'), 'partition');
            for (let x = 0; x < n; x++) ok(P.members(P.cls[x]).includes(x), 'cls');
        }
    }
    for (let t = 0; t < 300; t++) {                   // DFA minimisation against Moore's algorithm
        const n = 1 + R(9), k = 1 + R(3), delta = Array.from({ length: n }, () => Array.from({ length: k }, () => R(n))), acc = Array.from({ length: n }, () => R(2) === 1);
        const cls = C.minimizeDFA(n, [...Array(k).keys()], delta, acc);
        let lab = acc.map(a => a ? 1 : 0);
        for (;;) {
            const sig = Array.from({ length: n }, (_, q) => lab[q] + ':' + delta[q].map(r => lab[r]).join(','));
            const ids = new Map(), next = sig.map(s => { if (!ids.has(s)) ids.set(s, ids.size); return ids.get(s); });
            const same = new Set(next).size === new Set(lab).size;
            lab = next; if (same) break;
        }
        for (let p = 0; p < n; p++) for (let q = 0; q < n; q++) ok((cls[p] === cls[q]) === (lab[p] === lab[q]), 'equivalence');
    }
};
