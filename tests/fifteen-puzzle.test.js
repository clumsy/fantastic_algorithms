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
    {
    // the post's three moves: 12 down, 11 right, 15 up; the sum stays odd, and the prize puzzle has the sum 2
    const b0 = C.goal(4, 4), slide = (t, v) => { const u = t.slice(), a = u.indexOf(0), b = u.indexOf(v); [u[a], u[b]] = [u[b], u[a]]; return u; }, sum = t => C.inversions(t) + ' ' + (4 - Math.floor(t.indexOf(0) / 4));
    const b1 = slide(b0, 12), b2 = slide(b1, 11), b3 = slide(b2, 15);
    ok([b0, b1, b2, b3].map(sum).join() === '0 1,3 2,3 2,6 1' && [b0, b1, b2, b3].every(t => C.solvable(t, 4)), 'three moves ' + [b0, b1, b2, b3].map(sum));
    ok(b3.filter(x => x >= 9).join(' ') === '9 10 15 11 13 14 12', 'read in order');
    }
    return 'the parity rule agrees with breadth-first search on every position of the 2 x 2, 2 x 3, 3 x 2 and 3 x 3 boards, exactly half solvable; Loyd\'s 14-15 position is not';
};
