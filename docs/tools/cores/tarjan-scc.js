// BEGIN core
// Tarjan's strongly connected components, iterative so deep graphs don't
// overflow the call stack. Components come out in reverse topological order.
function tarjanSCC(n, adj, trace = null) {
    const index = new Int32Array(n).fill(-1), low = new Int32Array(n), onStack = new Uint8Array(n);
    const stack = [], comps = [];
    let counter = 0;
    for (let s = 0; s < n; s++) {
        if (index[s] >= 0) continue;
        const work = [[s, 0]];                      // [vertex, next edge to look at]
        index[s] = low[s] = counter++; stack.push(s); onStack[s] = 1;
        while (work.length) {
            const top = work[work.length - 1], v = top[0];
            if (top[1] < adj[v].length) {
                const w = adj[v][top[1]++];
                if (index[w] < 0) { index[w] = low[w] = counter++; stack.push(w); onStack[w] = 1; work.push([w, 0]); }
                else if (onStack[w]) low[v] = Math.min(low[v], index[w]);       // back edge into the current stack
            } else {
                work.pop();
                if (work.length) { const u = work[work.length - 1][0]; low[u] = Math.min(low[u], low[v]); }
                if (low[v] === index[v]) {           // v is the root of a component: pop it off
                    const comp = [];
                    let w;
                    do { w = stack.pop(); onStack[w] = 0; comp.push(w); } while (w !== v);
                    comps.push(comp);
                    if (trace) trace.push({ root: v, comp: comp.slice() });
                }
            }
        }
    }
    return { comps, index: Array.from(index), low: Array.from(low) };
}

// condensation: the DAG of components
function condensation(n, adj, comps) {
    const id = new Int32Array(n);
    comps.forEach((c, i) => c.forEach(v => id[v] = i));
    const edges = new Set();
    for (let v = 0; v < n; v++) for (const w of adj[v]) if (id[v] !== id[w]) edges.add(id[v] + '>' + id[w]);
    return { id: Array.from(id), edges: [...edges].map(e => e.split('>').map(Number)) };
}
// the same search, recorded step by step for the player. Lines: 0 visit, 1 tree edge,
// 2 edge to a vertex on the stack, 3 edge to a finished component, 4 finish and pass
// low up, 5 pop a component
function tarjanSteps(n, adj, nm = v => String(v)) {
    const index = new Array(n).fill(-1), low = new Array(n).fill(-1), onStack = new Array(n).fill(false), comp = new Array(n).fill(-1);
    const stack = [], frames = [];
    let counter = 0, nComp = 0;
    const snap = (line, v, w, note) => frames.push({ line, v, w, note, index: index.slice(), low: low.slice(), stack: stack.slice(), comp: comp.slice() });
    for (let s = 0; s < n; s++) {
        if (index[s] >= 0) continue;
        const work = [[s, 0]];
        index[s] = low[s] = counter++; stack.push(s); onStack[s] = true;
        snap(0, s, -1, 'visit ' + nm(s) + ': index = low = ' + index[s] + ', push it');
        while (work.length) {
            const top = work[work.length - 1], v = top[0];
            if (top[1] < adj[v].length) {
                const w = adj[v][top[1]++];
                if (index[w] < 0) {
                    index[w] = low[w] = counter++; stack.push(w); onStack[w] = true; work.push([w, 0]);
                    snap(1, w, v, 'edge ' + nm(v) + ' → ' + nm(w) + ' leads somewhere new: visit ' + nm(w) + ', index = low = ' + index[w]);
                } else if (onStack[w]) {
                    low[v] = Math.min(low[v], index[w]);
                    snap(2, v, w, 'edge ' + nm(v) + ' → ' + nm(w) + ' goes back to the stack: low(' + nm(v) + ') = ' + low[v]);
                } else snap(3, v, w, 'edge ' + nm(v) + ' → ' + nm(w) + ' leads into a finished component: ignore it');
            } else {
                work.pop();
                if (low[v] === index[v]) {
                    const c = []; let w;
                    do { w = stack.pop(); onStack[w] = false; comp[w] = nComp; c.push(w); } while (w !== v);
                    nComp++;
                    snap(5, v, -1, 'low(' + nm(v) + ') = index(' + nm(v) + '): pop the component {' + c.sort((a, b) => a - b).map(nm).join(', ') + '}');
                }
                if (work.length) {
                    const u = work[work.length - 1][0];
                    low[u] = Math.min(low[u], low[v]);
                    snap(4, u, v, nm(v) + ' is finished; low(' + nm(u) + ') = min(low(' + nm(u) + '), low(' + nm(v) + ')) = ' + low[u]);
                }
            }
        }
    }
    return frames;
}
// END core
