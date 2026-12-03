// BEGIN core
// Held-Karp: the shortest Hamiltonian cycle (travelling salesman) by dynamic
// programming over subsets. best[S][v] = the shortest path that starts at 0,
// visits exactly the set S and ends at v. O(2^n n^2) time instead of n!.
function heldKarp(dist) {                         // dist[i][j], Infinity for no edge
    const n = dist.length;
    if (n === 1) return { length: 0, tour: [0, 0] };
    const FULL = 1 << n, best = new Float64Array(FULL * n).fill(Infinity), from = new Int8Array(FULL * n).fill(-1);
    best[1 * n + 0] = 0;
    for (let S = 1; S < FULL; S += 2) {            // only sets containing 0
        for (let v = 0; v < n; v++) {
            const cur = best[S * n + v];
            if (cur === Infinity) continue;
            for (let w = 1; w < n; w++) {
                if (S & (1 << w)) continue;
                const T = S | (1 << w), c = cur + dist[v][w];
                if (c < best[T * n + w]) { best[T * n + w] = c; from[T * n + w] = v; }
            }
        }
    }
    let length = Infinity, last = -1;
    for (let v = 1; v < n; v++) { const c = best[(FULL - 1) * n + v] + dist[v][0]; if (c < length) { length = c; last = v; } }
    if (last < 0) return { length: Infinity, tour: null };    // no Hamiltonian cycle
    const tour = [0];
    for (let S = FULL - 1, v = last; v > 0;) { tour.push(v); const u = from[S * n + v]; S ^= 1 << v; v = u; }
    tour.push(0);
    return { length, tour: tour.reverse() };
}
// END core
