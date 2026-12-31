'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 500; t++) {
        const h = Array.from({ length: R(15) }, () => R(8));
        let best = 0;
        for (let i = 0; i < h.length; i++) { let m = Infinity; for (let j = i; j < h.length; j++) { m = Math.min(m, h[j]); best = Math.max(best, m * (j - i + 1)); } }
        const r = C.largestRectangle(h);
        ok(r.area === best, 'histogram ' + r.area + ' vs ' + best);
        const fr = C.largestRectangleSteps(h);
        ok(fr[fr.length - 1].best.area === best, 'steps: same area');
        if (best) ok(Math.min(...h.slice(r.left, r.right)) >= r.height && r.height * (r.right - r.left) === best, 'rectangle fits');
    }
    for (let t = 0; t < 200; t++) {
        const rows = 1 + R(7), cols = 1 + R(7), g = Array.from({ length: rows }, () => Array.from({ length: cols }, () => R(3) > 0 ? 1 : 0));
        let best = 0;
        for (let a = 0; a < rows; a++) for (let b = a; b < rows; b++) for (let c = 0; c < cols; c++) for (let d = c; d < cols; d++) {
            let all = true; for (let r = a; r <= b && all; r++) for (let q = c; q <= d; q++) if (!g[r][q]) { all = false; break; }
            if (all) best = Math.max(best, (b - a + 1) * (d - c + 1));
        }
        const r = C.largestOnesRectangle(g);
        ok(r.area === best, 'grid ' + r.area + ' vs ' + best);
        if (best) { for (let i = r.top; i < r.bottom; i++) for (let j = r.left; j < r.right; j++) ok(g[i][j] === 1, 'all ones'); ok((r.bottom - r.top) * (r.right - r.left) === best, 'size'); }
    }
    {
    // the post's six houses, and what each of them says when it is done
    const b = C.largestRectangle([3, 5, 6, 1, 4, 2]), done = C.largestRectangleSteps([3, 5, 6, 1, 4, 2]).filter(f => f.line === 2).map(f => f.cand.height + 'x' + (f.cand.right - f.cand.left));
    ok(b.area === 10 && b.left === 1 && b.right === 3 && done.join() === '6x1,5x2,3x3,4x1,2x2,1x6', 'six houses ' + done);
    }
};
