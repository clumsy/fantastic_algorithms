'use strict';
module.exports = C => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const D = (pts, a, b) => C.fitDimension(C.boxCounts(pts, C.dyadic(a, b)));
    const line = []; for (let i = 0; i <= 20000; i++) line.push([i / 20000 * 0.9 + 0.05, i / 20000 * 0.6 + 0.2]);
    const square = []; for (let i = 0; i < 400; i++) for (let j = 0; j < 400; j++) square.push([(i + 0.5) / 400, (j + 0.5) / 400]);
    const r = {
        line: D(line, 2, 9), square: D(square, 2, 7), koch: D(C.kochCurve(7), 2, 9),
        sierpinski: D(C.sierpinski(300000), 2, 8), cantor: C.fitDimension(C.boxCounts(C.cantorDust(6), C.dyadic(1, 5, 3))), cantor2: D(C.cantorDust(6), 1, 8),
    };
    ok(Math.abs(r.line - 1) < 0.05 && Math.abs(r.square - 2) < 0.05, 'line and square ' + r.line + ' ' + r.square);
    ok(Math.abs(r.koch - Math.log(4) / Math.log(3)) < 0.05, 'Koch ' + r.koch);
    ok(Math.abs(r.sierpinski - Math.log(3) / Math.log(2)) < 0.05, 'Sierpinski ' + r.sierpinski);
    ok(Math.abs(r.cantor - 2 * Math.log(2) / Math.log(3)) < 0.01, 'Cantor dust ' + r.cantor);
    ok(Math.abs(r.cantor2 - r.cantor) > 0.02, 'binary boxes misjudge a set built in thirds: ' + r.cantor2);
    // too few points: below the sampling scale every point has its own box and the count saturates at the number of points
    const few = C.boxCounts(C.sierpinski(1000), [2 ** -12]);
    ok(few[0].count > 950, 'saturates ' + few[0].count);
    // a random walk's trace fills more of the plane than a line
    const bw = D(C.brownianPath(400000), 3, 8);
    ok(bw > 1.4, 'Brownian ' + bw);
    return 'fitted dimensions: line ' + r.line.toFixed(3) + ', filled square ' + r.square.toFixed(3) + ', Koch curve ' + r.koch.toFixed(3) + ' (1.262), Sierpinski triangle ' + r.sierpinski.toFixed(3) + ' (1.585), Cantor dust ' + r.cantor.toFixed(3) + ' (1.262) with boxes in powers of 1/3, but ' + r.cantor2.toFixed(3) + ' with powers of 1/2, random-walk trace ' + bw.toFixed(2) + '; with too few points the count saturates at the number of points';
};
