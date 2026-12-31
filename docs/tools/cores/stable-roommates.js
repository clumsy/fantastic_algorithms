// BEGIN core
// Irving's algorithm for the stable roommates problem: pair up n people (n even), each with a
// full preference list over the others, so that no two people prefer each other to their
// partners - or report that no such matching exists, which unlike stable marriage can happen.
// Phase 1: proposals as in Gale-Shapley; whoever accepts someone strikes everyone they like
// less. Phase 2: while some list has two or more names, find a rotation and eliminate it.
// O(n^2) with a careful implementation; this one is O(n^3) for clarity.
function stableRoommates(pref, onStep = null) {
    const n = pref.length, L = pref.map(p => p.slice());
    const snap = (kind, note) => { if (onStep) onStep({ kind, note, lists: L.map(l => l.slice()) }); };
    const drop = (a, b) => { L[a] = L[a].filter(x => x !== b); L[b] = L[b].filter(x => x !== a); };
    const truncateAfter = (q, p) => { const k = L[q].indexOf(p); for (const y of L[q].slice(k + 1)) drop(q, y); };
    // phase 1
    const holder = new Array(n).fill(-1), queue = [...Array(n).keys()];
    while (queue.length) {
        const p = queue.shift();
        if (!L[p].length) { snap('fail', 'Everybody has turned ' + p + ' down. So there is no plan'); return null; }
        const q = L[p][0], old = holder[q];
        holder[q] = p;
        if (old >= 0) queue.push(old);
        truncateAfter(q, p);
        snap('propose', p + ' asks ' + q + (old >= 0 ? ', who lets ' + old + ' go' : '') + '. ' + q + ' crosses out everybody after ' + p);
    }
    if (L.some(l => !l.length)) { snap('fail', 'Somebody has no name left. So there is no plan'); return null; }
    // phase 2: rotations
    for (;;) {
        const p0 = L.findIndex(l => l.length > 1);
        if (p0 < 0) break;
        const ps = [p0], seen = new Map([[p0, 0]]);
        let p = p0;
        for (;;) { const q = L[p][1], nx = L[q][L[q].length - 1]; if (seen.has(nx)) { ps.splice(0, seen.get(nx)); break; } seen.set(nx, ps.length); ps.push(nx); p = nx; }
        const qs = ps.map(x => L[x][1]);
        ps.forEach((x, i) => truncateAfter(qs[i], x));
        snap('rotation', 'A ring: ' + ps.map((x, i) => x + ' turns to ' + qs[i]).join(', '));
        if (L.some(l => !l.length)) { snap('fail', 'Somebody has no name left. So there is no plan'); return null; }
    }
    const partner = L.map(l => l[0]);
    snap('done', 'Everybody has one name left');
    return partner;
}

function blockingPairs(pref, partner) {           // pairs who both prefer each other to their partners
    const n = pref.length, rank = pref.map(l => { const r = new Array(n).fill(Infinity); l.forEach((x, k) => r[x] = k); return r; }), out = [];
    for (let a = 0; a < n; a++) for (let b = a + 1; b < n; b++) if (partner[a] !== b && rank[a][b] < rank[a][partner[a]] && rank[b][a] < rank[b][partner[b]]) out.push([a, b]);
    return out;
}

function randomPreferences(n) {
    return Array.from({ length: n }, (_, p) => { const l = [...Array(n).keys()].filter(x => x !== p); for (let i = l.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [l[i], l[j]] = [l[j], l[i]]; } return l; });
}
// END core
