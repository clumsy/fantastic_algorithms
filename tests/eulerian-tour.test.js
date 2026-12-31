'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const check = (E, path, directed) => {
        const left = new Map();
        E.forEach(([u, v]) => { const k = directed ? u + '>' + v : Math.min(u, v) + '-' + Math.max(u, v); left.set(k, (left.get(k) || 0) + 1); });
        for (let i = 0; i + 1 < path.length; i++) {
            const u = path[i], v = path[i + 1], k = directed ? u + '>' + v : Math.min(u, v) + '-' + Math.max(u, v);
            if (!left.get(k)) return false; left.set(k, left.get(k) - 1);
        }
        return [...left.values()].every(x => x === 0);
    };
    const brute = (n, E, directed) => {          // does any Eulerian path exist? (try all orders on tiny graphs)
        const m = E.length; let found = false;
        const go = (v, used, cnt) => { if (found) return; if (cnt === m) { found = true; return; }
            E.forEach(([a, b], i) => { if (used & (1 << i)) return; if (a === v) go(b, used | (1 << i), cnt + 1); else if (!directed && b === v) go(a, used | (1 << i), cnt + 1); }); };
        for (let s = 0; s < n && !found; s++) go(s, 0, 0);
        return found;
    };
    for (let t = 0; t < 600; t++) {
        const n = 1 + R(5), m = 1 + R(7), directed = t % 2 === 1, E = Array.from({ length: m }, () => [R(n), R(n)]);
        const p = C.eulerianTour(n, E, directed);
        ok((p !== null) === brute(n, E, directed), 'existence ' + JSON.stringify(E) + ' ' + directed);
        if (p) ok(check(E, p, directed), 'valid tour');
        if (p) { const fr = C.eulerianSteps(n, E, directed, p[0]); ok(fr[fr.length - 1].tour.slice().reverse().join() === p.join(), 'steps give the same tour'); }
    }
    // de Bruijn sequence: an Eulerian circuit of the de Bruijn graph contains every k-letter word once
    const k = 10, n = 1 << (k - 1), E = [];
    for (let v = 0; v < n; v++) for (const b of [0, 1]) E.push([v, ((v << 1) | b) & (n - 1)]);
    const p = C.eulerianTour(n, E, true, 0);
    ok(p && p.length === E.length + 1 && p[0] === p[p.length - 1], 'de Bruijn circuit');
    {
    // the post's little house: a tour from A or B with 8 lines, none from the roof, and Koenigsberg has none
    const home = [[0, 1], [1, 3], [3, 0], [0, 2], [2, 1], [2, 3], [3, 4], [4, 2]], way = C.eulerianTour(5, home);
    ok(way && way.length === 9 && [way[0], way[8]].sort().join() === '0,1' && !C.eulerianTour(4, [[0, 1], [0, 1], [0, 2], [0, 2], [0, 3], [1, 3], [2, 3]]), 'little house ' + way);
    }
    return 'de Bruijn circuit for 10-bit words: ' + (p.length - 1) + ' edges';
};
