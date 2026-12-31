'use strict';
module.exports = C => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const t0 = Date.now(), r = C.dla(6000, 401), ms = Date.now() - t0;
    ok(r.n === 6000, 'grew to 6000: ' + r.n);
    // connected: every particle but the seed touches one that stuck before it
    const S = r.size;
    let connected = true;
    for (let k = 0; k < S * S; k++) {
        const o = r.order[k]; if (o <= 0) continue;
        const x = k % S, y = (k - x) / S, nb = [r.order[k + 1], r.order[k - 1], r.order[k + S], r.order[k - S]];
        if (!nb.some(v => v >= 0 && v < o)) { connected = false; break; }
    }
    ok(connected, 'each particle sticks next to an earlier one');
    // fractal: mass-radius dimension near 1.71 (well below 2, the dimension of a compact blob)
    let ds = [];
    for (let s = 0; s < 3; s++) { const g = s ? C.dla(6000, 401) : r; ds.push(C.massRadiusDimension(g.pts, 5, g.rmax / 2)); }
    const D = ds.reduce((a, b) => a + b, 0) / ds.length;
    ok(D > 1.55 && D < 1.85, 'dimension ' + ds);
    // compare: particles placed at random next to the cluster (Eden growth) give a compact blob, dimension 2
    const eden = [[0, 0]], set = new Set(['0,0']), front = [[1, 0], [-1, 0], [0, 1], [0, -1]];
    while (eden.length < 6000) {
        const i = Math.floor(Math.random() * front.length), [x, y] = front[i]; front[i] = front[front.length - 1]; front.pop();
        if (set.has(x + ',' + y)) continue;
        set.add(x + ',' + y); eden.push([x, y]);
        for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) if (!set.has((x + dx) + ',' + (y + dy))) front.push([x + dx, y + dy]);
    }
    const rmaxE = Math.max(...eden.map(([x, y]) => Math.hypot(x, y))), DE = C.massRadiusDimension(eden, 5, rmaxE / 2);
    ok(DE > 1.9, 'Eden ' + DE);
    {
    // the post's seven grains: the chance of each place for the eighth. The walk ends at the places next to the lump, so solve for a
    // function that is 0 there and 1 far away; how steeply it rises at a place says how many walkers end there.
    const cell = (x, y) => (y + 25) * 51 + x + 25, lump = [[-2, 0], [-1, 0], [0, 0], [1, 0], [2, 0], [0, 1], [0, 2]].map(p => cell(...p)), side = [1, -1, 51, -51];
    const stick = [...new Set(lump.flatMap(p => side.map(d => p + d)))].filter(p => !lump.includes(p)), h = new Float64Array(51 * 51).fill(1), free = [];
    [...lump, ...stick].forEach(p => h[p] = 0); for (let y = -24; y <= 24; y++) for (let x = -24; x <= 24; x++) if (Math.hypot(x, y) < 24 && !lump.includes(cell(x, y)) && !stick.includes(cell(x, y))) free.push(cell(x, y));
    for (let i = 0; i < 300; i++) for (const p of free) h[p] += 1.85 * ((h[p + 1] + h[p - 1] + h[p + 51] + h[p - 51]) / 4 - h[p]);
    const in_ = stick.map(p => side.reduce((s, d) => s + h[p + d], 0)), all = in_.reduce((a, b) => a + b), at = (x, y) => Math.round(100 * in_[stick.indexOf(cell(x, y))] / all);
    ok([[0, 3], [1, 2], [2, 1], [3, 0], [2, -1], [1, -1], [0, -1], [1, 1]].map(p => at(...p)).join() === '13,7,7,14,9,4,4,0', 'seven grains');
    }
    return '6,000 particles in ' + ms + ' ms, each stuck next to an earlier one; mass-radius dimension ' + ds.map(d => d.toFixed(2)).join(', ') + ' over three clusters (about 1.71 expected), against ' + DE.toFixed(2) + ' for Eden growth, which adds particles at random sites on the edge';
};
