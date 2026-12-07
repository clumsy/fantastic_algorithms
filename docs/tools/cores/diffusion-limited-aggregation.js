// BEGIN core
// Diffusion-limited aggregation (Witten and Sander, 1981): particles do random walks one at a time and stick
// where they first touch a growing cluster, starting from one seed. Tips catch walkers before the fjords between
// them can, so the cluster grows branching arms, with fractal dimension about 1.71 in the plane. Speed-ups: launch
// walkers on a circle just outside the cluster, restart those that wander far away, and while a walker is far
// from the cluster, jump it to a random point on the largest circle around it that stays clear of the cluster.
// A walk leaves such a circle at a uniformly random point, so the jumps approximate the walk well on a lattice.
function dla(N, size, rnd = Math.random, onStick) {
    const S = size, grid = new Uint8Array(S * S), c = S >> 1, order = new Int32Array(S * S).fill(-1);
    const idx = (x, y) => y * S + x, near = (x, y) => grid[idx(x + 1, y)] | grid[idx(x - 1, y)] | grid[idx(x, y + 1)] | grid[idx(x, y - 1)];
    grid[idx(c, c)] = 1; order[idx(c, c)] = 0;
    let rmax = 1, stuck = 1, steps = 0;
    const pts = [[0, 0]];
    while (stuck < N) {
        const launch = rmax + 5, kill = Math.min(c - 3, 3 * rmax + 20);
        if (launch >= c - 3) break;            // the grid is full
        const a = 2 * Math.PI * rnd();
        let x = Math.round(c + launch * Math.cos(a)), y = Math.round(c + launch * Math.sin(a));
        for (;;) {
            const dx = x - c, dy = y - c, r = Math.hypot(dx, dy);
            if (r > kill) break;               // wandered off: start a new walker
            if (r > rmax + 4) {                // far from the cluster: jump in a random direction by the free distance
                const jump = Math.floor(r - rmax - 2), b = 2 * Math.PI * rnd();
                x = Math.round(x + jump * Math.cos(b)); y = Math.round(y + jump * Math.sin(b)); steps++;
                continue;
            }
            if (near(x, y)) {
                grid[idx(x, y)] = 1; order[idx(x, y)] = stuck++; pts.push([dx, dy]);
                if (r > rmax) rmax = r;
                if (onStick) onStick(x, y, stuck);
                break;
            }
            const k = Math.floor(4 * rnd());
            if (k === 0) x++; else if (k === 1) x--; else if (k === 2) y++; else y--;
            steps++;
        }
    }
    return { grid, order, size: S, n: stuck, rmax, pts, steps };
}
// mass-radius dimension: the number of particles within radius r grows like r^D; fit log N(r) against log r
function massRadiusDimension(pts, rmin, rmax) {
    const rs = pts.map(([x, y]) => Math.hypot(x, y)).sort((a, b) => a - b);
    const data = [];
    for (let r = rmin; r <= rmax; r *= 1.25) { let lo = 0, hi = rs.length; while (lo < hi) { const m = (lo + hi) >> 1; if (rs[m] <= r) lo = m + 1; else hi = m; } data.push([Math.log(r), Math.log(lo)]); }
    const n = data.length, sx = data.reduce((s, d) => s + d[0], 0), sy = data.reduce((s, d) => s + d[1], 0), sxx = data.reduce((s, d) => s + d[0] * d[0], 0), sxy = data.reduce((s, d) => s + d[0] * d[1], 0);
    return (n * sxy - sx * sy) / (n * sxx - sx * sx);
}
// END core
