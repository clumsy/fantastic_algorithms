// BEGIN core
// 2-SAT: every clause (a or b) gives two implications, not a -> b and
// not b -> a. The formula is satisfiable exactly when no variable shares a
// strongly connected component with its negation; then setting each variable
// true when its literal's component comes later in topological order works.
// Literals: variable x is 2x, its negation 2x + 1.
function twoSat(nVars, clauses) {                 // clauses: [[a, b]] of literals, e.g. [lit(0), neg(1)]
    const N = 2 * nVars, adj = Array.from({ length: N }, () => []);
    for (const [a, b] of clauses) { adj[a ^ 1].push(b); adj[b ^ 1].push(a); }
    // Tarjan's SCC, iterative; components come out in reverse topological order
    const index = new Int32Array(N).fill(-1), low = new Int32Array(N), comp = new Int32Array(N).fill(-1), on = new Uint8Array(N);
    const stack = []; let counter = 0, nComp = 0;
    for (let s = 0; s < N; s++) {
        if (index[s] >= 0) continue;
        const work = [[s, 0]]; index[s] = low[s] = counter++; stack.push(s); on[s] = 1;
        while (work.length) {
            const top = work[work.length - 1], v = top[0];
            if (top[1] < adj[v].length) {
                const w = adj[v][top[1]++];
                if (index[w] < 0) { index[w] = low[w] = counter++; stack.push(w); on[w] = 1; work.push([w, 0]); }
                else if (on[w]) low[v] = Math.min(low[v], index[w]);
            } else {
                work.pop();
                if (work.length) { const u = work[work.length - 1][0]; low[u] = Math.min(low[u], low[v]); }
                if (low[v] === index[v]) { let w; do { w = stack.pop(); on[w] = 0; comp[w] = nComp; } while (w !== v); nComp++; }
            }
        }
    }
    const value = new Array(nVars);
    for (let x = 0; x < nVars; x++) {
        if (comp[2 * x] === comp[2 * x + 1]) return null;       // x and not x imply each other
        value[x] = comp[2 * x] < comp[2 * x + 1];               // smaller number = later in topological order
    }
    return value;
}
const lit = x => 2 * x;                       // the literal "x"
const neg = x => 2 * x + 1;                   // the literal "not x"
// END core
