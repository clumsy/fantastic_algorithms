'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    let yes = 0;
    for (let t = 0; t < 3000; t++) {
        const n = 1 + R(8), g = t % 3 === 0 ? 4 : t % 3 === 1 ? 8 : 100;
        const segs = Array.from({ length: n }, () => { const a = [R(g), R(g)]; let b = [R(g), R(g)]; if (t % 7 === 0) b = [a[0], R(g)]; return [a, b]; });
        const fast = C.anyIntersection(segs), brute = C.anyIntersectionBrute(segs);
        ok((fast === null) === (brute === null), 'agree on ' + JSON.stringify(segs));
        if (fast) { yes++; ok(C.intersects(segs[fast.pair[0]], segs[fast.pair[1]]), 'reported pair intersects'); }
    }
    // larger sets of short segments, where intersections are rarer, against the brute force
    let none = 0;
    for (let t = 0; t < 300; t++) {
        const segs = Array.from({ length: 40 }, () => { const a = [R(1000), R(1000)]; return [a, [a[0] + R(60) - 30, a[1] + R(60) - 30]]; });
        const f = C.anyIntersection(segs), b = C.anyIntersectionBrute(segs);
        ok((f === null) === (b === null), 'short segments'); if (!f) none++;
    }
    // stacked segments whose x-ranges overlap but which never cross: every one is in the sweep at once
    const n = 20000, segs = Array.from({ length: n }, (_, i) => [[R(1000), 10 * i], [1000 + R(1000), 10 * i + 3]]), st = { tests: 0 };
    ok(C.anyIntersection(segs, st) === null, 'stacked segments do not cross');
    {
    // the post's five sticks: the order under the ruler, and five looks
    const sticks = [[[5, 20], [80, 30]], [[10, 80], [90, 60]], [[20, 50], [45, 55]], [[55, 90], [85, 40]], [[60, 5], [95, 12]]], way = [], five = C.anyIntersection(sticks, null, way);
    ok(five.pair.slice().sort().join() === '1,3' && way.filter(t => t.op === 'test').length === 5 && way.filter(t => t.op !== 'test').map(t => t.status.map(i => 'ABCDE'[i]).join('')).join() === 'A,AB,ACB,AB,ABD', 'five sticks');
    }
    return 'agrees with checking every pair on 3,300 random sets (' + none + ' of the 300 larger ones without an intersection); ' + n.toLocaleString() + ' overlapping, non-crossing segments in ' + st.tests.toLocaleString() + ' pair tests';
};
