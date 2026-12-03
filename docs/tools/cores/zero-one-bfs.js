// BEGIN core
// 0-1 BFS: shortest paths when every edge weighs 0 or 1, in O(V + E). A deque
// replaces Dijkstra's priority queue: a vertex reached by a 0-edge goes to the
// front, by a 1-edge to the back, so the deque always holds at most two
// consecutive distances, in order.
class Deque {                                     // a ring buffer that doubles when full
    constructor() { this.buf = new Int32Array(16); this.head = 0; this.size = 0; }
    grow() { const b = new Int32Array(this.buf.length * 2); for (let i = 0; i < this.size; i++) b[i] = this.buf[(this.head + i) % this.buf.length]; this.buf = b; this.head = 0; }
    pushFront(x) { if (this.size === this.buf.length) this.grow(); this.head = (this.head - 1 + this.buf.length) % this.buf.length; this.buf[this.head] = x; this.size++; }
    pushBack(x) { if (this.size === this.buf.length) this.grow(); this.buf[(this.head + this.size) % this.buf.length] = x; this.size++; }
    popFront() { const x = this.buf[this.head]; this.head = (this.head + 1) % this.buf.length; this.size--; return x; }
}

function zeroOneBFS(n, adj, s, stats = null) {   // adj[u] = [[v, w]] with w in {0, 1}
    const dist = new Array(n).fill(Infinity), done = new Uint8Array(n), dq = new Deque();
    dist[s] = 0; dq.pushBack(s);
    while (dq.size) {
        const u = dq.popFront();
        if (done[u]) continue;                    // a stale copy: u was settled earlier
        done[u] = 1;
        if (stats) stats.settled++;
        for (const [v, w] of adj[u]) {
            const d = dist[u] + w;
            if (d < dist[v]) { dist[v] = d; if (w === 0) dq.pushFront(v); else dq.pushBack(v); }
        }
    }
    return dist;
}
// the same search, one frame per pop and per relaxed edge, for the step-through player
function zeroOneSteps(n, adj, s) {
    const dist = new Array(n).fill(Infinity), done = new Uint8Array(n), dq = [s], frames = [];
    const snap = (line, u, v, w, note) => frames.push({ line, u, v, w, dist: dist.slice(), done: Array.from(done), dq: dq.slice(), note });
    dist[s] = 0;
    snap(0, -1, -1, -1, 'start: distance 0 at the source, which is the only vertex on the deque');
    while (dq.length) {
        const u = dq.shift();
        if (done[u]) { snap(2, u, -1, -1, 'vertex ' + u + ' was already settled: a stale copy, skip it'); continue; }
        done[u] = 1;
        snap(2, u, -1, -1, 'pop vertex ' + u + ' from the front and settle it at distance ' + dist[u]);
        for (const [v, w] of adj[u]) {
            const d = dist[u] + w;
            if (d < dist[v]) {
                dist[v] = d;
                if (w === 0) dq.unshift(v); else dq.push(v);
                snap(w === 0 ? 4 : 5, u, v, w, 'edge ' + u + ' → ' + v + ' weighs ' + w + ': distance ' + d + ', push ' + v + ' to the ' + (w === 0 ? 'front' : 'back'));
            }
        }
    }
    snap(6, -1, -1, -1, 'the deque is empty: every reachable vertex is settled');
    return frames;
}
// END core
