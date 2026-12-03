// BEGIN core
// Gale-Shapley stable matching: free proposers propose to the next acceptor on
// their list; an acceptor keeps the best proposal so far and rejects the rest.
// O(n^2). The result is stable, best for every proposer and worst for every acceptor.
function galeShapley(propPrefs, accPrefs, stats = null) {   // prefs[i] = list of the other side, best first
    const n = propPrefs.length;
    const rank = accPrefs.map(list => { const r = new Int32Array(n); list.forEach((p, i) => r[p] = i); return r; });
    const nextChoice = new Int32Array(n), partnerOfAcc = new Int32Array(n).fill(-1), free = [];
    for (let p = n - 1; p >= 0; p--) free.push(p);
    while (free.length) {
        const p = free.pop(), a = propPrefs[p][nextChoice[p]++];
        if (stats) stats.proposals++;
        const cur = partnerOfAcc[a];
        if (cur < 0) partnerOfAcc[a] = p;
        else if (rank[a][p] < rank[a][cur]) { partnerOfAcc[a] = p; free.push(cur); }   // a trades up; cur is free again
        else free.push(p);                                                             // rejected
    }
    const partnerOfProp = new Int32Array(n);
    partnerOfAcc.forEach((p, a) => partnerOfProp[p] = a);
    return Array.from(partnerOfProp);
}

function blockingPairs(match, propPrefs, accPrefs) {        // pairs (p, a) who both prefer each other to their partners
    const n = match.length, accOf = new Int32Array(n);
    match.forEach((a, p) => accOf[a] = p);
    const out = [];
    for (let p = 0; p < n; p++) for (const a of propPrefs[p]) {
        if (a === match[p]) break;                 // p prefers a to its partner
        if (accPrefs[a].indexOf(p) < accPrefs[a].indexOf(accOf[a])) out.push([p, a]);
    }
    return out;
}
// the proposals one by one, for the player. Lines: 0 pick a free proposer and its
// next choice, 1 the acceptor was free, 2 it trades up, 3 it rejects
function galeShapleySteps(propPrefs, accPrefs) {
    const n = propPrefs.length;
    const rank = accPrefs.map(list => { const r = new Int32Array(n); list.forEach((p, i) => r[p] = i); return r; });
    const nextChoice = new Array(n).fill(0), partner = new Array(n).fill(-1), free = [], frames = [];
    for (let p = n - 1; p >= 0; p--) free.push(p);
    while (free.length) {
        const p = free.pop(), a = propPrefs[p][nextChoice[p]++], cur = partner[a];
        frames.push({ line: 0, p, a, partner: partner.slice(), next: nextChoice.slice() });
        if (cur < 0) { partner[a] = p; frames.push({ line: 1, p, a, result: 'accept', partner: partner.slice(), next: nextChoice.slice() }); }
        else if (rank[a][p] < rank[a][cur]) { partner[a] = p; free.push(cur); frames.push({ line: 2, p, a, dropped: cur, result: 'accept', partner: partner.slice(), next: nextChoice.slice() }); }
        else { free.push(p); frames.push({ line: 3, p, a, result: 'reject', partner: partner.slice(), next: nextChoice.slice() }); }
    }
    return frames;
}
// END core
