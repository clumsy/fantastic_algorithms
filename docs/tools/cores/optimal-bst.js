// BEGIN core
// Optimal binary search tree: keys k_0 < ... < k_{n-1} searched w_0, ..., w_{n-1}
// times; find the tree with the smallest total cost, sum of w_i * depth(k_i), the
// root at depth 1. cost[i][j] covers keys i..j-1 (half-open), root[i][j] is its best root.
function optimalBSTNaive(w, stats = null) {      // O(n^3): try every root of every range
    const n = w.length, pre = [0]; w.forEach(x => pre.push(pre[pre.length - 1] + x));
    const cost = Array.from({ length: n + 1 }, () => new Array(n + 1).fill(0)), root = Array.from({ length: n + 1 }, () => new Array(n + 1).fill(-1));
    for (let len = 1; len <= n; len++) for (let i = 0; i + len <= n; i++) {
        const j = i + len; let best = Infinity;
        for (let r = i; r < j; r++) {
            if (stats) stats.tries++;
            const c = cost[i][r] + cost[r + 1][j];
            if (c < best) { best = c; root[i][j] = r; }
        }
        cost[i][j] = best + pre[j] - pre[i];       // every key in the range goes one level deeper
    }
    return { cost: cost[0][n], root, table: cost };
}

// Knuth (1971): the best root of keys i..j-1 lies between the best roots of i..j-2 and
// i+1..j-1, so each diagonal of the table costs O(n) in total, and the whole table O(n^2)
function optimalBST(w, stats = null) {
    const n = w.length, pre = [0]; w.forEach(x => pre.push(pre[pre.length - 1] + x));
    const cost = Array.from({ length: n + 1 }, () => new Array(n + 1).fill(0)), root = Array.from({ length: n + 1 }, () => new Array(n + 1).fill(-1));
    for (let i = 0; i < n; i++) { cost[i][i + 1] = w[i]; root[i][i + 1] = i; if (stats) stats.tries++; }
    for (let len = 2; len <= n; len++) for (let i = 0; i + len <= n; i++) {
        const j = i + len; let best = Infinity;
        for (let r = root[i][j - 1]; r <= root[i + 1][j]; r++) {
            if (stats) stats.tries++;
            const c = cost[i][r] + cost[r + 1][j];
            if (c < best) { best = c; root[i][j] = r; }
        }
        cost[i][j] = best + pre[j] - pre[i];
    }
    return { cost: n ? cost[0][n] : 0, root, table: cost };
}

// the tree itself from the root table: { key index, left, right }
function buildTree(root, i, j) {
    if (i >= j) return null;
    const r = root[i][j];
    return { k: r, left: buildTree(root, i, r), right: buildTree(root, r + 1, j) };
}

function treeCost(t, w, depth = 1) {
    return t ? w[t.k] * depth + treeCost(t.left, w, depth + 1) + treeCost(t.right, w, depth + 1) : 0;
}
// END core
