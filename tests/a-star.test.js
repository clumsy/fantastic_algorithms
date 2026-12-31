'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const bfs = (grid, s, t) => { const H = grid.length, W = grid[0].length, d = Array.from({ length: H }, () => new Array(W).fill(Infinity)), q = [s]; d[s[0]][s[1]] = 0;
        for (let i = 0; i < q.length; i++) { const [r, c] = q[i]; for (const [a, b] of [[0, 1], [1, 0], [0, -1], [-1, 0]]) { const x = r + a, y = c + b; if (x >= 0 && y >= 0 && x < H && y < W && !grid[x][y] && d[x][y] === Infinity) { d[x][y] = d[r][c] + 1; q.push([x, y]); } } } return d[t[0]][t[1]]; };
    let saved = 0, runs = 0;
    for (let t = 0; t < 400; t++) {
        const H = 2 + R(15), W = 2 + R(15), grid = Array.from({ length: H }, () => Array.from({ length: W }, () => (Math.random() < 0.3 ? 1 : 0)));
        const s = [R(H), R(W)], g = [R(H), R(W)]; grid[s[0]][s[1]] = 0; grid[g[0]][g[1]] = 0;
        const a = C.aStar(grid, s, g), d = C.dijkstraGrid(grid, s, g), want = bfs(grid, s, g);
        ok(a.dist === want && d.dist === want, 'distance ' + a.dist + ' ' + d.dist + ' ' + want);
        if (a.path) {
            ok(a.path.length === a.dist + 1 && a.path.every(([r, c]) => !grid[r][c]) && a.path.every((p, i) => !i || Math.abs(p[0] - a.path[i - 1][0]) + Math.abs(p[1] - a.path[i - 1][1]) === 1), 'path');
            ok(a.expanded <= d.expanded, 'A* expands no more than Dijkstra');
            const w = C.aStar(grid, s, g, C.manhattan, 2); ok(w.dist >= want && w.dist <= 2 * want, 'weighted A* within a factor 2');
            saved += d.expanded / a.expanded; runs++;
        }
        const fr = C.aStarSteps(grid, s, g); ok(fr.length === a.expanded + 1, 'one frame per expansion');
    }
    {
    // the post's drive to Rome, in the order in which the cities have their turn
    const at = { Paris: 1105, Brussels: 1173, Lyon: 749, Strasbourg: 829, Turin: 524, Milan: 477, Rome: 0 }, road = [['Paris', 'Brussels', 315], ['Paris', 'Lyon', 465], ['Paris', 'Strasbourg', 490], ['Lyon', 'Turin', 315], ['Turin', 'Rome', 690], ['Strasbourg', 'Milan', 490], ['Milan', 'Rome', 575]];
    const far = { Paris: 0 }, turn = []; while (!turn.includes('Rome')) { const u = Object.keys(far).filter(v => !turn.includes(v)).sort((a, b) => far[a] + at[a] - far[b] - at[b])[0]; turn.push(u); for (const [a, b, d] of road) if (a === u && !(far[b] <= far[a] + d)) far[b] = far[a] + d; }
    ok(turn.join() === 'Paris,Lyon,Turin,Strasbourg,Milan,Rome' && far.Rome === 1470 && far.Brussels + at.Brussels === 1488, 'to Rome ' + turn);
    }
    return 'random grids: Dijkstra expanded ' + (saved / runs).toFixed(1) + ' times as many cells as A* on average';
};
