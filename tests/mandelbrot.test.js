'use strict';
module.exports = C => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // known points: 0, -1, i, -2 are in M; 1, 0.5, -2.1 are not
    for (const [x, y] of [[0, 0], [-1, 0], [0, 1], [-2, 0], [-0.1, 0.1], [0.25, 0]]) ok(C.escape(x, y, 2000).inside, 'in M: ' + x + ',' + y);
    for (const [x, y] of [[1, 0], [0.5, 0], [-2.1, 0], [0.26, 0], [0, 1.1], [-0.75, 0.1]]) ok(!C.escape(x, y, 2000).inside, 'outside: ' + x + ',' + y);
    // the cardioid and bulb test never claims an outside point: compare with plain iteration on random points
    let skipped = 0;
    for (let t = 0; t < 20000; t++) {
        const x = -2.2 + 3 * Math.random(), y = -1.5 + 3 * Math.random();
        if (C.inCardioidOrBulb(x, y)) {
            skipped++;
            let a = 0, b = 0, n = 0; for (; n < 5000 && a * a + b * b <= 4; n++) [a, b] = [a * a - b * b + x, 2 * a * b + y];
            ok(n === 5000, 'cardioid test claims an outside point ' + x + ',' + y);
        }
    }
    // smooth colouring is continuous: across a band boundary the smooth count changes little
    let jump = 0;
    for (let t = 0; t < 3000; t++) {
        const x = -2 + 2.5 * Math.random(), y = 1.2 * Math.random(), h = 1e-7, a = C.escape(x, y, 500), b = C.escape(x + h, y, 500);
        if (!a.inside && !b.inside && a.dist > 1e-3) jump = Math.max(jump, Math.abs(a.smooth - b.smooth));   // away from the boundary, where counts truly change fast
    }
    ok(jump < 0.01, 'smooth jump ' + jump);
    // distance estimate: for c real and > 1/4 the true distance is c - 1/4; the estimate is within a factor 4 (Koebe)
    for (const x of [0.3, 0.5, 1, 2]) { const d = C.escape(x, 0, 5000).dist; ok(d > (x - 0.25) / 4.5 && d < (x - 0.25) * 4.5, 'distance at ' + x + ': ' + d); }
    // Mariani-Silver gives the same image while computing far fewer pixels
    const W = 200, H = 150, view = { x0: -2.2, y0: -1.2, w: 3.2 }, full = C.renderAll(W, H, view, 300), ms = C.renderMS(W, H, view, 300);
    let diff = 0; for (let k = 0; k < W * H; k++) if (full[k] !== ms.counts[k]) diff++;
    ok(diff / (W * H) < 0.002 && ms.computed < 0.6 * W * H, 'Mariani-Silver differs on ' + diff + ' pixels, computed ' + ms.computed);
    {
    // the post's five numbers and how many steps they take to pass 2
    const past = c => { let z = 0, n = 0; while (Math.abs(z) <= 2 && n < 1000) { z = z * z + c; n++; } return n < 1000 ? n : 'never'; };
    ok([1, 0.5, 0.3, 0.25, -1].map(past).join() === '3,5,12,never,never', 'five numbers ' + [1, 0.5, 0.3, 0.25, -1].map(past));
    }
    return 'known points in and out of M; the cardioid and bulb test skipped ' + skipped + ' of 20,000 random points, all truly inside; smooth counts change by under ' + jump.toFixed(4) + ' between neighbours 1e-7 apart away from the boundary; the distance estimate within the Koebe factor on the real axis; Mariani-Silver on 200 x 150 computes ' + (100 * ms.computed / (W * H)).toFixed(0) + '% of the pixels and differs on ' + diff;
};
