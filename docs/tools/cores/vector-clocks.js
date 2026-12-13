// BEGIN core
// Logical time in a distributed system. Event a "happened before" b (Lamport, 1978) when they are on the same process
// in that order, or a is a send and b its receive, or a chain of these joins them. Lamport clocks give a number with
// a -> b implying L(a) < L(b). Vector clocks (Fidge and Mattern, 1988) keep one counter per process, and then
// a -> b exactly when V(a) < V(b), so they also tell when two events are concurrent.
// A run: a list of steps { p, kind: 'local' | 'send' | 'recv', msg }, in an order that respects send-before-receive.
function runClocks(n, steps) {
    const lam = new Array(n).fill(0), vec = Array.from({ length: n }, () => new Array(n).fill(0)), sent = new Map(), events = [];
    for (const s of steps) {
        const v = vec[s.p];
        if (s.kind === 'recv') {
            const m = sent.get(s.msg);
            lam[s.p] = Math.max(lam[s.p], m.lam);                     // Lamport: max of the two, then tick
            for (let i = 0; i < n; i++) v[i] = Math.max(v[i], m.vec[i]); // vectors: entrywise max, then tick
        }
        lam[s.p]++; v[s.p]++;
        const e = { id: events.length, p: s.p, kind: s.kind, msg: s.msg, lam: lam[s.p], vec: v.slice() };
        if (s.kind === 'send') sent.set(s.msg, e);
        events.push(e);
    }
    return events;
}
// compare two vector timestamps: 'before', 'after', 'equal' or 'concurrent'
function compareVec(a, b) {
    let less = false, more = false;
    for (let i = 0; i < a.length; i++) { if (a[i] < b[i]) less = true; else if (a[i] > b[i]) more = true; }
    return less && more ? 'concurrent' : less ? 'before' : more ? 'after' : 'equal';
}
// the happened-before relation itself, by reachability over program order and messages: the check for the clocks
function happenedBefore(events) {
    const n = events.length, next = Array.from({ length: n }, () => []), lastOn = new Map(), sendOf = new Map();
    for (const e of events) {
        if (lastOn.has(e.p)) next[lastOn.get(e.p)].push(e.id);
        lastOn.set(e.p, e.id);
        if (e.kind === 'send') sendOf.set(e.msg, e.id);
        if (e.kind === 'recv') next[sendOf.get(e.msg)].push(e.id);
    }
    return events.map(e => { const seen = new Set(), st = [...next[e.id]]; while (st.length) { const x = st.pop(); if (!seen.has(x)) { seen.add(x); st.push(...next[x]); } } return seen; });
}
// a random run: each step a process does something local, sends to a random other process, or receives a pending message
function randomRun(n, steps, rnd = Math.random) {
    const out = [], pending = Array.from({ length: n }, () => []); let msg = 0;
    for (let t = 0; t < steps; t++) {
        const p = Math.floor(rnd() * n), r = rnd();
        if (pending[p].length && r < 0.4) out.push({ p, kind: 'recv', msg: pending[p].splice(Math.floor(rnd() * pending[p].length), 1)[0] });
        else if (r < 0.75) { const q = (p + 1 + Math.floor(rnd() * (n - 1))) % n; out.push({ p, kind: 'send', msg, to: q }); pending[q].push(msg++); }
        else out.push({ p, kind: 'local' });
    }
    return out;
}
// a causally consistent delivery check, as in a chat: deliver a message only when every message that happened before it
// has been delivered (Birman, Schiper and Stephenson, 1991). With vector clocks counting sends only, message m from j is
// deliverable at i when V_m[j] = D[j] + 1 and V_m[k] <= D[k] for every other k, D being what i has delivered so far
function causalDeliver(n, messages) {                       // messages: { from, vec } in any arrival order
    const D = new Array(n).fill(0), waiting = messages.slice(), order = [];
    let progress = true;
    while (waiting.length && progress) {
        progress = false;
        for (let i = 0; i < waiting.length; i++) {
            const m = waiting[i];
            if (m.vec[m.from] === D[m.from] + 1 && m.vec.every((v, k) => k === m.from || v <= D[k])) { D[m.from]++; order.push(m); waiting.splice(i, 1); progress = true; break; }
        }
    }
    return { order, stuck: waiting };
}
// END core
