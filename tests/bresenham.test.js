'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 3000; t++) {
        const x0 = R(41) - 20, y0 = R(41) - 20, x1 = R(41) - 20, y1 = R(41) - 20, pts = C.bresenham(x0, y0, x1, y1);
        const dx = x1 - x0, dy = y1 - y0, major = Math.max(Math.abs(dx), Math.abs(dy));
        ok(pts.length === major + 1, 'one pixel per major-axis step');
        ok(pts[0][0] === x0 && pts[0][1] === y0 && pts[major][0] === x1 && pts[major][1] === y1, 'endpoints');
        pts.forEach(([x, y], i) => {
            if (i) ok(Math.max(Math.abs(x - pts[i - 1][0]), Math.abs(y - pts[i - 1][1])) === 1, '8-connected');
            // distance from the ideal line, measured along the minor axis, is at most 1/2
            if (Math.abs(dx) >= Math.abs(dy)) { if (dx) ok(Math.abs(y - (y0 + (x - x0) * dy / dx)) <= 0.5 + 1e-12, 'close in y'); }
            else ok(Math.abs(x - (x0 + (y - y0) * dx / dy)) <= 0.5 + 1e-12, 'close in x');
        });
    }
    for (let r = 1; r < 40; r++) C.midpointCircle(0, 0, r).forEach(([x, y]) => ok(Math.abs(Math.hypot(x, y) - r) < 0.75, 'circle radius'));
    {
    // the post's line, seven to the right and three up
    ok(C.bresenham(0, 0, 7, 3).map(p => p[1]).join('') === '00112233', 'seven and three');
    }
};
