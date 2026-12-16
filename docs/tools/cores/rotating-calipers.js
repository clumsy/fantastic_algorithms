// BEGIN core
// Rotating calipers on a convex polygon (counter-clockwise, no three corners collinear). Every quantity below is
// attained with one side of the polygon flush against a line: the width (the narrowest strip), the bounding
// rectangle of least area and the one of least perimeter. For each edge, the farthest corner from it and the
// extreme corners along it only move forward as the edge turns, so each pointer goes round once: O(h).
function sub(a, b) { return [a[0] - b[0], a[1] - b[1]]; }
function dot(a, b) { return a[0] * b[0] + a[1] * b[1]; }
function cross(a, b) { return a[0] * b[1] - a[1] * b[0]; }

function convexHull(points) {                    // Andrew's monotone chain, counter-clockwise, corners only
    const P = points.slice().sort((a, b) => a[0] - b[0] || a[1] - b[1]);
    if (P.length < 3) return [...new Map(P.map(p => [p.join(), p])).values()];
    const half = list => {
        const h = [];
        for (const p of list) {
            while (h.length >= 2 && cross(sub(h[h.length - 1], h[h.length - 2]), sub(p, h[h.length - 2])) <= 0) h.pop();
            h.push(p);
        }
        h.pop();
        return h;
    };
    return half(P).concat(half(P.slice().reverse()));
}

// for edge i -> i+1 with direction e: the corner farthest from its line (top), the one farthest along e (right)
// and the one farthest against e (left). All three pointers advance monotonically as i goes round.
function calipers(H) {
    const h = H.length, out = [];
    if (h < 3) return out;
    let top = 1, right = 1, left = 1;
    for (let i = 0; i < h; i++) {
        const a = H[i], e = sub(H[(i + 1) % h], a), L = Math.hypot(e[0], e[1]);
        while (cross(e, sub(H[(top + 1) % h], a)) > cross(e, sub(H[top], a))) top = (top + 1) % h;
        while (dot(e, sub(H[(right + 1) % h], a)) > dot(e, sub(H[right], a))) right = (right + 1) % h;
        if (i === 0) left = top;                  // start the left pointer past the top, then let it run
        while (dot(e, sub(H[(left + 1) % h], a)) < dot(e, sub(H[left], a))) left = (left + 1) % h;
        const height = cross(e, sub(H[top], a)) / L;
        const length = (dot(e, sub(H[right], a)) - dot(e, sub(H[left], a))) / L;
        out.push({ edge: i, top, right, left, height, length, area: height * length, perimeter: 2 * (height + length) });
    }
    return out;
}

function width(H) {                              // the narrowest strip between two parallel lines
    const c = calipers(H);
    return c.reduce((b, x) => (x.height < b.height ? x : b), c[0]);
}

function minRectangle(H, key = 'area') {         // key 'area' or 'perimeter'; returns the rectangle's four corners too
    const c = calipers(H);
    const best = c.reduce((b, x) => (x[key] < b[key] ? x : b), c[0]);
    const a = H[best.edge], e = sub(H[(best.edge + 1) % H.length], a), L = Math.hypot(e[0], e[1]);
    const u = [e[0] / L, e[1] / L], n = [-u[1], u[0]];
    const s0 = dot(u, sub(H[best.left], a)), s1 = dot(u, sub(H[best.right], a)), t1 = best.height;
    const at = (s, t) => [a[0] + s * u[0] + t * n[0], a[1] + s * u[1] + t * n[1]];
    return { ...best, corners: [at(s0, 0), at(s1, 0), at(s1, t1), at(s0, t1)] };
}
// END core
