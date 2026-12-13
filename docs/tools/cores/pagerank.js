// BEGIN core
// PageRank (Brin and Page, 1998): the share of time a random surfer spends on each page, who follows a random link
// with probability d (0.85) and otherwise jumps to a random page. A page with no links sends the surfer anywhere. The
// ranks are the stationary distribution of that Markov chain; power iteration, applying one step of the surfer to a
// distribution again and again, reaches it with error shrinking like d^k, whatever the size of the graph.
// A graph: n and a list of directed edges [from, to].
function outLinks(n, edges) { const out = Array.from({ length: n }, () => []); edges.forEach(([a, b]) => out[a].push(b)); return out; }
// one step of the surfer: rank flows along links, dangling pages spread theirs over every page, plus the teleport
// (to the vector v: uniform for PageRank, concentrated for personalised PageRank)
function surferStep(out, r, d, v) {
    const n = out.length, next = v.map(x => (1 - d) * x);
    let dangling = 0;
    for (let i = 0; i < n; i++) { if (out[i].length) { const share = d * r[i] / out[i].length; for (const j of out[i]) next[j] += share; } else dangling += r[i]; }
    for (let j = 0; j < n; j++) next[j] += d * dangling * v[j];
    return next;
}
function pagerank(n, edges, { d = 0.85, tol = 1e-12, maxIter = 1000, teleport = null } = {}) {
    const out = outLinks(n, edges), v = teleport || new Array(n).fill(1 / n);
    let r = v.slice(), it = 0, change = 1;
    const history = [];
    for (; it < maxIter && change > tol; it++) { const nx = surferStep(out, r, d, v); change = nx.reduce((s, x, i) => s + Math.abs(x - r[i]), 0); r = nx; history.push(change); }
    return { rank: r, iterations: it, history };
}
// personalised PageRank from one page: teleport only back to it, which ranks pages by closeness to the source
function personalised(n, edges, source, d = 0.85) { const v = new Array(n).fill(0); v[source] = 1; return pagerank(n, edges, { d, teleport: v }).rank; }
// the exact answer for a small graph: r = (1 - d) v + d M r is a linear system, (I - d M) r = (1 - d) v, solved by
// Gaussian elimination, with M the surfer's transition matrix (dangling columns uniform)
function pagerankExact(n, edges, d = 0.85) {
    const out = outLinks(n, edges), A = Array.from({ length: n }, (_, i) => Array.from({ length: n + 1 }, (_, j) => j === n ? (1 - d) / n : i === j ? 1 : 0));
    for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) A[i][j] -= d * (out[j].length ? out[j].filter(x => x === i).length / out[j].length : 1 / n);
    for (let c = 0; c < n; c++) {
        let p = c; for (let i = c + 1; i < n; i++) if (Math.abs(A[i][c]) > Math.abs(A[p][c])) p = i;
        [A[c], A[p]] = [A[p], A[c]];
        for (let i = 0; i < n; i++) if (i !== c) { const f = A[i][c] / A[c][c]; for (let j = c; j <= n; j++) A[i][j] -= f * A[c][j]; }
    }
    return A.map((row, i) => row[n] / row[i]);
}
// the surfer simulated directly: visit counts over many steps approach the ranks
function simulateSurfer(n, edges, steps, d = 0.85, rnd = Math.random) {
    const out = outLinks(n, edges), visits = new Array(n).fill(0);
    let at = Math.floor(rnd() * n);
    for (let s = 0; s < steps; s++) { visits[at]++; at = rnd() < d && out[at].length ? out[at][Math.floor(rnd() * out[at].length)] : Math.floor(rnd() * n); }
    return visits.map(x => x / steps);
}
// END core
