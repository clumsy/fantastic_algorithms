'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    let count = 0, saturated = 0;
    for (let t = 0; t < 1500; t++) {
        const n = 1 + R(7), b = Array.from({ length: n }, () => R(4)), edges = [], unit = t % 2 === 0;
        for (let u = 0; u < n; u++) for (let v = u + 1; v < n; v++) if (Math.random() < 0.5 && edges.length < 12) edges.push([u, v, unit ? 1 : 1 + R(9)]);
        const r = C.bMatching(n, b, edges), deg = new Array(n).fill(0);
        let sum = 0;
        r.chosen.forEach(i => { deg[edges[i][0]]++; deg[edges[i][1]]++; sum += edges[i][2]; });
        ok(deg.every((d, v) => d <= b[v]), 'capacity exceeded');
        ok(sum === r.total && r.total === C.bMatchingBrute(n, b, edges), 'not the best: n=' + n + ' b=' + b + ' ' + JSON.stringify(edges) + ' got ' + r.total);
        if (deg.some((d, v) => d === b[v] && d > 1)) saturated++;
        count++;
    }
    // b = 1 everywhere is ordinary matching: a triangle takes one edge
    ok(C.bMatching(3, [1, 1, 1], [[0, 1, 1], [1, 2, 1], [2, 0, 1]]).total === 1, 'triangle, b = 1');
    // b = 2 everywhere: the whole triangle, and on K4 a 4-cycle, as degrees 2 at 4 vertices allow 4 edges
    ok(C.bMatching(3, [2, 2, 2], [[0, 1, 1], [1, 2, 1], [2, 0, 1]]).total === 3, 'triangle, b = 2');
    const K4 = [[0, 1, 1], [0, 2, 1], [0, 3, 1], [1, 2, 1], [1, 3, 1], [2, 3, 1]];
    ok(C.bMatching(4, [2, 2, 2, 2], K4).total === 4, 'K4, b = 2');
    {
    // the post's chess evening: Ann, Bob, Cleo, Dan
    const ev = C.bMatching(4, [2, 1, 2, 1], [[0, 2, 9], [1, 2, 5], [0, 1, 4], [2, 3, 4], [0, 3, 1]]);
    ok(ev.total === 17 && [...ev.chosen].sort().join() === '0,2,3' && ev.gadget.vertices === 16, 'chess evening ' + ev.total);
    }
    return 'equal to brute force over all edge subsets on ' + count + ' random graphs with up to 7 vertices, 12 edges and capacities 0 to 3, half with weights (' + saturated + ' used a capacity above 1 in full)';
};
