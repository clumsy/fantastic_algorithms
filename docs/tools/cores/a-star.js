// BEGIN core
// A* search on a grid of open (0) and wall (1) cells, moving to the four
// neighbours at cost 1. It expands cells in order of f = g + h, where g is the
// distance from the start and h an estimate of the distance left. With h = 0 it
// is Dijkstra's algorithm; with an h that never overestimates it is still exact.
class Heap {                                      // a binary min-heap of [key1, key2, value]
    constructor() { this.a = []; }
    get size() { return this.a.length; }
    less(i, j) { const x = this.a[i], y = this.a[j]; return x[0] < y[0] || (x[0] === y[0] && x[1] < y[1]); }
    push(x) { const a = this.a; a.push(x); let i = a.length - 1; while (i > 0) { const p = (i - 1) >> 1; if (!this.less(i, p)) break; [a[i], a[p]] = [a[p], a[i]]; i = p; } }
    pop() { const a = this.a, top = a[0], last = a.pop(); if (a.length) { a[0] = last; let i = 0; for (;;) { let m = i; const l = 2 * i + 1, r = l + 1; if (l < a.length && this.less(l, m)) m = l; if (r < a.length && this.less(r, m)) m = r; if (m === i) break; [a[i], a[m]] = [a[m], a[i]]; i = m; } } return top; }
}

const manhattan = (r, c, gr, gc) => Math.abs(r - gr) + Math.abs(c - gc);

// grid: array of rows of 0/1. Returns { dist, path: [[r, c], ...] or null, expanded, order }
// weight > 1 gives weighted A*: faster, and at most weight times longer than the shortest path
function aStar(grid, start, goal, heuristic = manhattan, weight = 1, onPop = null) {
    const R = grid.length, C = grid[0].length, id = (r, c) => r * C + c;
    const g = new Float64Array(R * C).fill(Infinity), from = new Int32Array(R * C).fill(-1), closed = new Uint8Array(R * C);
    const h = (r, c) => weight * heuristic(r, c, goal[0], goal[1]);
    const open = new Heap(), order = [];
    g[id(...start)] = 0;
    open.push([h(...start), h(...start), id(...start)]);    // ties: the smaller h, closer to the goal, first
    while (open.size) {
        const [, , u] = open.pop();
        if (closed[u]) continue;                  // a stale entry
        closed[u] = 1; order.push(u);
        const ur = Math.floor(u / C), uc = u % C;
        if (onPop) onPop(u, g, closed, open);
        if (ur === goal[0] && uc === goal[1]) {
            const path = []; for (let v = u; v >= 0; v = from[v]) path.push([Math.floor(v / C), v % C]);
            return { dist: g[u], path: path.reverse(), expanded: order.length, order };
        }
        for (const [dr, dc] of [[0, 1], [1, 0], [0, -1], [-1, 0]]) {
            const vr = ur + dr, vc = uc + dc;
            if (vr < 0 || vc < 0 || vr >= R || vc >= C || grid[vr][vc]) continue;
            const v = id(vr, vc), d = g[u] + 1;
            if (d < g[v]) { g[v] = d; from[v] = u; open.push([d + h(vr, vc), h(vr, vc), v]); }
        }
    }
    return { dist: Infinity, path: null, expanded: order.length, order };
}

const dijkstraGrid = (grid, start, goal) => aStar(grid, start, goal, () => 0);

// one frame per expanded cell, for the step-through player
function aStarSteps(grid, start, goal) {
    const frames = [], C = grid[0].length;
    const res = aStar(grid, start, goal, manhattan, 1, (u, g, closed, open) => {
        const r = Math.floor(u / C), c = u % C, h = manhattan(r, c, goal[0], goal[1]);
        frames.push({ line: 1, cur: u, closed: Array.from(closed), open: open.a.map(x => x[2]), g: g[u], h,
            note: 'Row ' + (r + 1) + ', column ' + (c + 1) + ': ' + g[u] + ' steps so far, at least ' + h + ' left, together ' + (g[u] + h) + '.' });
    });
    const last = frames[frames.length - 1];
    frames.push({ line: res.path ? 2 : 4, cur: -1, closed: last ? last.closed : [], open: [], path: res.path, note: res.path ? 'The goal has its turn. The shortest way has ' + res.dist + ' steps, and ' + res.expanded + ' squares were looked at.' : 'Nobody is waiting any more, so there is no way to the goal.' });
    return frames;
}
// END core
