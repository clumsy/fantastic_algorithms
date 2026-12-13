// BEGIN core
// Conflict-free replicated data types (Shapiro, Preguiça, Baquero and Zawirski, 2011). Every replica updates its own
// copy without coordination and they exchange states or operations in any order; a merge that is commutative,
// associative and idempotent, a join in a semilattice, makes all replicas that have seen the same updates equal.
// Grow-only counter: one entry per replica, merge takes the maximum of each entry, the value is the sum
const gCounter = {
    empty: () => ({}),
    inc: (s, r, k = 1) => Object.assign({}, s, { [r]: (s[r] || 0) + k }),
    merge: (a, b) => { const out = Object.assign({}, a); for (const r in b) out[r] = Math.max(out[r] || 0, b[r]); return out; },
    value: s => Object.values(s).reduce((x, y) => x + y, 0),
};
// counter that can also go down: two grow-only counters, increments minus decrements
const pnCounter = {
    empty: () => ({ p: {}, n: {} }),
    inc: (s, r, k = 1) => k >= 0 ? { p: gCounter.inc(s.p, r, k), n: s.n } : { p: s.p, n: gCounter.inc(s.n, r, -k) },
    merge: (a, b) => ({ p: gCounter.merge(a.p, b.p), n: gCounter.merge(a.n, b.n) }),
    value: s => gCounter.value(s.p) - gCounter.value(s.n),
};
// last-writer-wins register: keep the write with the largest (timestamp, replica)
const lwwRegister = {
    empty: () => ({ t: 0, r: '', v: undefined }),
    set: (s, r, t, v) => lwwRegister.merge(s, { t, r, v }),
    merge: (a, b) => (b.t > a.t || (b.t === a.t && b.r > a.r)) ? b : a,
    value: s => s.v,
};
// observed-remove set: every add carries a unique tag, a remove deletes the tags it has seen; an add concurrent with a
// remove survives, because the remove did not see its tag ("add wins")
const orSet = {
    empty: () => ({ adds: new Map(), removed: new Set() }),              // element -> set of tags; removed tags
    add: (s, r, x, tag) => { const adds = new Map(s.adds); adds.set(x, new Set([...(adds.get(x) || []), tag])); return { adds, removed: s.removed }; },
    remove: (s, x) => ({ adds: s.adds, removed: new Set([...s.removed, ...(s.adds.get(x) || [])]) }),
    merge: (a, b) => { const adds = new Map(a.adds); for (const [x, t] of b.adds) adds.set(x, new Set([...(adds.get(x) || []), ...t])); return { adds, removed: new Set([...a.removed, ...b.removed]) }; },
    value: s => [...s.adds].filter(([, t]) => [...t].some(tag => !s.removed.has(tag))).map(([x]) => x).sort(),
};
// a replicated text, the RGA of Roh, Jeon, Kim and Lee (2011): every character has an id (counter, replica) and is
// inserted after a given character; deleted characters stay as tombstones. To insert, start just after the reference
// character and skip every character with a larger id, which a concurrent insertion at the same place put there.
// Operations must arrive after the ones they refer to (causal delivery); then every order gives the same text.
const idLess = (a, b) => a[0] < b[0] || (a[0] === b[0] && a[1] < b[1]);
function rgaNew() { return { seq: [{ id: [0, ''], ch: '', dead: true }], index: new Map([['0,', 0]]), clock: 0 }; }
function rgaApply(doc, op) {
    doc.clock = Math.max(doc.clock, op.id[0]);
    if (op.kind === 'del') { doc.seq.find(e => e.id[0] === op.id[0] && e.id[1] === op.id[1]).dead = true; return doc; }
    let i = doc.seq.findIndex(e => e.id[0] === op.after[0] && e.id[1] === op.after[1]) + 1;
    while (i < doc.seq.length && idLess(op.id, doc.seq[i].id)) i++;
    doc.seq.splice(i, 0, { id: op.id, ch: op.ch, dead: false });
    return doc;
}
// local edits produce operations: insert a character at visible position pos, delete the one at pos
function rgaInsertOp(doc, replica, pos, ch) {
    const visible = doc.seq.filter((e, i) => i === 0 || !e.dead), after = visible[pos].id;
    return { kind: 'ins', id: [doc.clock + 1, replica], after, ch };
}
function rgaDeleteOp(doc, pos) { const e = doc.seq.filter(x => !x.dead)[pos]; return { kind: 'del', id: e.id }; }
const rgaText = doc => doc.seq.filter(e => !e.dead).map(e => e.ch).join('');
// END core
