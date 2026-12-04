'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const perms = a => a.length <= 1 ? [a] : a.flatMap((x, i) => perms([...a.slice(0, i), ...a.slice(i + 1)]).map(p => [x, ...p]));
    // every position of 2 x 2, 2 x 3, 3 x 2 and 3 x 3 boards: solvable iff reachable from the goal by BFS
    for (const [w, h] of [[2, 2], [2, 3], [3, 2], [3, 3]]) {
        const G = C.goal(w, h), R0 = C.reachable(G, w), all = perms(G);
        let yes = 0;
        for (const p of all) { const s = C.solvable(p, w); ok(s === R0.has(p.join(',')), 'solvable iff reachable ' + w + 'x' + h + ' ' + p); if (s) yes++; }
        ok(yes * 2 === all.length, 'exactly half for ' + w + ' x ' + h);
    }
    // Loyd's 14-15 puzzle: the goal with 14 and 15 swapped cannot be solved
    const loyd = C.goal(4, 4); [loyd[13], loyd[14]] = [loyd[14], loyd[13]];
    ok(!C.solvable(loyd, 4) && C.solvable(C.goal(4, 4), 4), "Loyd's 14-15 position is unsolvable");
    // random solvable positions are solvable, and random moves keep solvability
    for (let t = 0; t < 300; t++) {
        const w = 2 + R(4), h = 2 + R(4), p = C.randomSolvable(w, h); ok(C.solvable(p, w), 'random solvable');
        for (let k = 0; k < 50; k++) { const z = p.indexOf(0), r = Math.floor(z / w), c = z % w, opts = [[1, 0], [-1, 0], [0, 1], [0, -1]].filter(([dr, dc]) => r + dr >= 0 && r + dr < h && c + dc >= 0 && c + dc < w), [dr, dc] = opts[R(opts.length)], y = (r + dr) * w + c + dc; p[z] = p[y]; p[y] = 0; ok(C.solvable(p, w), 'a move keeps solvability'); }
    }
    return 'the parity rule agrees with breadth-first search on every position of the 2 x 2, 2 x 3, 3 x 2 and 3 x 3 boards, exactly half solvable; Loyd\'s 14-15 position is not';
};
