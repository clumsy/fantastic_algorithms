// BEGIN core
// Counting lattice points under a line in O(log) steps. floorSum(n, m, a, b) is the sum over
// x = 0..n-1 of floor((a * x + b) / m): the number of lattice points (x, y) with 0 <= x < n and
// 0 < y <= (a * x + b) / m. Pull out the whole parts of a / m and b / m, then swap the roles of
// x and y, which turns (a, m) into (m, a mod m): Euclid's algorithm on the slope.
// With it, Pick's theorem counts the interior points of a lattice polygon with huge coordinates,
// and Ehrhart's theorem says how the count grows when the polygon is scaled by t.
function floorSum(n, m, a, b) {                   // BigInt, n >= 0, m >= 1, a, b >= 0
    let ans = 0n;
    for (;;) {
        if (a >= m) { ans += (n - 1n) * n / 2n * (a / m); a %= m; }
        if (b >= m) { ans += n * (b / m); b %= m; }
        const y = a * n + b;
        if (y < m) return ans;
        [n, b, m, a] = [y / m, y % m, a, m];       // count by columns of the transposed picture
    }
}

const big = x => BigInt(x);
const babs = x => (x < 0n ? -x : x);
function gcd(a, b) { a = babs(a); b = babs(b); while (b) [a, b] = [b, a % b]; return a; }

// Pick: A = I + B/2 - 1, with 2A from the shoelace formula and B from gcds of the edges
function pick(P) {                                // P: lattice polygon, corners as [x, y] BigInts, any orientation
    let twiceA = 0n, B = 0n;
    for (let i = 0; i < P.length; i++) {
        const [x1, y1] = P[i], [x2, y2] = P[(i + 1) % P.length];
        twiceA += x1 * y2 - x2 * y1; B += gcd(x2 - x1, y2 - y1);
    }
    twiceA = babs(twiceA);
    return { area2: twiceA, boundary: B, interior: (twiceA - B + 2n) / 2n };
}

// Ehrhart: the lattice points of t P are A t^2 + (B/2) t + 1 for a lattice polygon
function ehrhart(P, t) { const { area2, boundary } = pick(P), T = big(t); return (area2 * T * T + boundary * T) / 2n + 1n; }

// the lattice points under the segment y = (a * x + b) / m for 0 <= x < n, with y > 0, by brute force (for testing)
function floorSumNaive(n, m, a, b) { let s = 0n; for (let x = 0n; x < n; x++) s += (a * x + b) / m; return s; }

// END core
