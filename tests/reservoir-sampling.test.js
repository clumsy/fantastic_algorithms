'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const counts = new Array(8).fill(0), T = 40000, idx = [...Array(8).keys()];
    for (let t = 0; t < T; t++) C.reservoir(idx, 3, C.randInt).forEach(i => counts[i]++);
    counts.forEach(c => ok(Math.abs(c / T - 3 / 8) < 0.015, 'frequency ' + c / T));
    ok(C.reservoir([1, 2], 5, C.randInt).length === 2, 'short stream');
    // broken, as in the demo: everyone gets in, so an item survives each of the later ones with chance 2/3, and the last is always there
    const bad = new Array(8).fill(0);
    for (let t = 0; t < T; t++) C.reservoir(idx, 3, () => C.randInt(3)).forEach(i => bad[i]++);
    bad.forEach((c, i) => ok(Math.abs(c / T - (2 / 3) ** (7 - Math.max(i, 2))) < 0.015, 'broken frequency of ' + i + ': ' + c / T));
    {
    // the post's rolls: d 2, e 5, f 1, g 6, h 3, and one chair
    const rolls = [2, 5, 1, 6, 3], sides = []; ok(C.reservoir([...'abcdefgh'], 3, m => { sides.push(m); return rolls.shift(); }).join('') === 'fdh' && sides.join() === '4,5,6,7,8', 'three chairs');
    }
};
