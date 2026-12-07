// BEGIN core
// Moser and Tardos (2010): the algorithmic Lovasz Local Lemma. Events (here, clauses of a k-CNF formula being
// false) each depend on a few variables; the Local Lemma says that if each event has probability p and shares
// variables with at most d others, and e p (d + 1) <= 1, then with positive probability none happens. Moser and
// Tardos find such an assignment: start random, and while some clause is false, resample its variables at random.
// Under the same condition the expected number of resamplings is at most m / d for m clauses.
// clauses: arrays of literals, +v for x_v and -v for not x_v, variables 1..n
function falseClause(c, x) { return c.every(l => (l > 0) !== x[Math.abs(l)]); }
function moserTardos(n, clauses, maxSteps = 1e7, trace) {
    const x = [false, ...Array.from({ length: n }, () => Math.random() < 0.5)];
    const occ = Array.from({ length: n + 1 }, () => []);          // clauses containing each variable
    clauses.forEach((c, i) => c.forEach(l => occ[Math.abs(l)].push(i)));
    const bad = new Set();                       // the false clauses, kept up to date after each resampling
    clauses.forEach((c, i) => { if (falseClause(c, x)) bad.add(i); });
    let steps = 0;
    while (bad.size) {
        if (steps >= maxSteps) return null;
        const i = bad.values().next().value;    // any false clause will do
        const touched = new Set();
        for (const l of clauses[i]) { const v = Math.abs(l); x[v] = Math.random() < 0.5; occ[v].forEach(j => touched.add(j)); }
        for (const j of touched) { if (falseClause(clauses[j], x)) bad.add(j); else bad.delete(j); }
        steps++;
        if (trace) trace.push(bad.size);
    }
    return { x, steps };
}
// the largest number of other clauses any clause shares a variable with
function dependencyDegree(n, clauses) {
    const occ = Array.from({ length: n + 1 }, () => []);
    clauses.forEach((c, i) => c.forEach(l => occ[Math.abs(l)].push(i)));
    let d = 0;
    clauses.forEach((c, i) => { const s = new Set(); c.forEach(l => occ[Math.abs(l)].forEach(j => { if (j !== i) s.add(j); })); d = Math.max(d, s.size); });
    return d;
}
// a random k-CNF formula: m clauses, each on k distinct variables with random signs
function randomFormula(n, m, k) {
    return Array.from({ length: m }, () => {
        const vs = new Set(); while (vs.size < k) vs.add(1 + Math.floor(Math.random() * n));
        return [...vs].map(v => Math.random() < 0.5 ? v : -v);
    });
}
const lllHolds = (k, d) => Math.E * (d + 1) <= 2 ** k;           // e p (d + 1) <= 1 with p = 2^-k
// END core
