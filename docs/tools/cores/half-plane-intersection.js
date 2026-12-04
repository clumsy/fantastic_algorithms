// BEGIN core
// Half-plane intersection: the region satisfying every constraint "point p is to the left of
// the directed line through a with direction d". Sort the lines by angle, keep a deque of the
// lines that bound the region so far, and drop lines from either end whose corner falls
// outside a new half-plane. O(n log n) for the sort, O(n) for the sweep. A bounding box keeps
// the region bounded; the result is a convex polygon, or empty.
const EPS = 1e-9;
function cross(ax, ay, bx, by) { return ax * by - ay * bx; }
function side(L, x, y) { return cross(L.dx, L.dy, x - L.x, y - L.y); }            // > 0: left of L, inside
function meet(A, B) {                             // the intersection point of two lines
    const t = cross(B.x - A.x, B.y - A.y, B.dx, B.dy) / cross(A.dx, A.dy, B.dx, B.dy);
    return [A.x + t * A.dx, A.y + t * A.dy];
}
function halfPlane(x1, y1, x2, y2) { return { x: x1, y: y1, dx: x2 - x1, dy: y2 - y1, ang: Math.atan2(y2 - y1, x2 - x1) }; }

function intersectHalfPlanes(lines, box = 1e6, onStep = null) {
    const B = [halfPlane(-box, -box, box, -box), halfPlane(box, -box, box, box), halfPlane(box, box, -box, box), halfPlane(-box, box, -box, -box)];
    const L = [...lines, ...B].sort((a, b) => a.ang - b.ang);
    const dq = [];
    let head = 0;
    const inside = (P, x, y) => side(P, x, y) > -EPS;
    for (const H of L) {
        if (dq.length - head && Math.abs(H.ang - dq[dq.length - 1].ang) < EPS) {   // parallel, same direction: keep the tighter one
            if (side(dq[dq.length - 1], H.x, H.y) > 0) { dq.pop(); } else continue;
        }
        while (dq.length - head >= 2 && !inside(H, ...meet(dq[dq.length - 1], dq[dq.length - 2]))) dq.pop();
        while (dq.length - head >= 2 && !inside(H, ...meet(dq[head], dq[head + 1]))) head++;
        dq.push(H);
        if (onStep) onStep(dq.slice(head));
        // anti-parallel lines that face away from each other leave nothing
        if (dq.length - head >= 2) { const A = dq[dq.length - 2]; if (Math.abs(cross(A.dx, A.dy, H.dx, H.dy)) < EPS && A.dx * H.dx + A.dy * H.dy < 0 && side(A, H.x, H.y) < EPS) return []; }
    }
    while (dq.length - head >= 3 && !inside(dq[head], ...meet(dq[dq.length - 1], dq[dq.length - 2]))) dq.pop();
    while (dq.length - head >= 3 && !inside(dq[dq.length - 1], ...meet(dq[head], dq[head + 1]))) head++;
    const Q = dq.slice(head);
    if (Q.length < 3) return [];
    const poly = Q.map((A, i) => meet(A, Q[(i + 1) % Q.length]));
    let area = 0; poly.forEach(([x, y], i) => { const [u, v] = poly[(i + 1) % poly.length]; area += x * v - y * u; });
    return area / 2 > EPS ? poly : [];
}

function polygonArea(P) { let a = 0; P.forEach(([x, y], i) => { const [u, v] = P[(i + 1) % P.length]; a += x * v - y * u; }); return Math.abs(a) / 2; }

// the kernel of a simple polygon given counter-clockwise: the points that see all of it
function kernel(P) { return intersectHalfPlanes(P.map(([x, y], i) => halfPlane(x, y, ...P[(i + 1) % P.length]))); }
// END core
