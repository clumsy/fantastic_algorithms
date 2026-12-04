// BEGIN core
// Push-relabel maximum flow (Goldberg and Tarjan): instead of finding augmenting paths,
// flood the network. The source pushes as much as its edges allow; every other vertex may
// hold excess, and pushes it along residual edges to a neighbour exactly one level lower.
// A vertex with excess and no such neighbour is relabelled one above its lowest residual
// neighbour. Excess that cannot reach the sink climbs back over the source's height and
// drains home. FIFO order, with the gap heuristic, O(V^3).
function pushRelabel(n, edges, s, t, onStep = null) {
    const head = new Array(n).fill(-1), to = [], cap = [], next = [];
    const addEdge = (u, v, c) => { to.push(v); cap.push(c); next.push(head[u]); head[u] = to.length - 1; to.push(u); cap.push(0); next.push(head[v]); head[v] = to.length - 1; };
    edges.forEach(([u, v, c]) => addEdge(u, v, c));
    const h = new Array(n).fill(0), ex = new Array(n).fill(0), count = new Array(2 * n + 1).fill(0), Q = [], inQ = new Array(n).fill(false);
    let pushes = 0, relabels = 0;
    h[s] = n; count[0] = n - 1; count[n] = 1;
    const enqueue = v => { if (!inQ[v] && v !== s && v !== t && ex[v] > 0) { inQ[v] = true; Q.push(v); } };
    const push = (e, u) => {
        const v = to[e], d = Math.min(ex[u], cap[e]);
        cap[e] -= d; cap[e ^ 1] += d; ex[u] -= d; ex[v] += d; pushes++;
        if (onStep) onStep({ kind: 'push', u, v, amount: d, h: h.slice(), ex: ex.slice(), flow: edges.map((_, i) => cap[2 * i + 1]) });
        enqueue(v);
    };
    for (let e = head[s]; e >= 0; e = next[e]) { ex[s] += cap[e]; push(e, s); }
    while (Q.length) {
        const u = Q.shift(); inQ[u] = false;
        while (ex[u] > 0) {
            let pushed = false;
            for (let e = head[u]; e >= 0 && ex[u] > 0; e = next[e]) if (cap[e] > 0 && h[u] === h[to[e]] + 1) { push(e, u); pushed = true; }
            if (ex[u] === 0) break;
            if (!pushed || ex[u] > 0) {
                const old = h[u];
                let lowest = 2 * n;
                for (let e = head[u]; e >= 0; e = next[e]) if (cap[e] > 0) lowest = Math.min(lowest, h[to[e]]);
                count[old]--; h[u] = lowest + 1; count[h[u]]++; relabels++;
                if (onStep) onStep({ kind: 'relabel', u, from: old, h: h.slice(), ex: ex.slice(), flow: edges.map((_, i) => cap[2 * i + 1]) });
                if (count[old] === 0 && old < n)          // the gap: nothing at height old, so nothing above it reaches t
                    for (let v = 0; v < n; v++) if (v !== s && h[v] > old && h[v] < n) { count[h[v]]--; h[v] = n + 1; count[h[v]]++; }
            }
        }
    }
    const flow = edges.map((_, i) => cap[2 * i + 1]);
    // the minimum cut: vertices still able to reach t in the residual graph are on t's side
    const side = new Array(n).fill(true), st = [t]; side[t] = false;
    while (st.length) { const v = st.pop(); for (let e = head[v]; e >= 0; e = next[e]) if (cap[e ^ 1] > 0 && side[to[e]]) { side[to[e]] = false; st.push(to[e]); } }
    return { value: ex[t], flow, sourceSide: side, pushes, relabels };
}
// END core
