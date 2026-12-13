// BEGIN core
// Raft (Ongaro and Ousterhout, 2014): a replicated log that a majority of servers agree on, kept by a leader elected
// for a numbered term. A follower that hears nothing for a random timeout starts an election; a candidate that gets
// votes from a majority leads; the leader appends client commands to its log and copies them to the others, and an
// entry is committed once a majority store it. Votes go only to candidates whose log is at least as up to date as the
// voter's, which is what keeps committed entries in every future leader's log.
// A discrete-time simulation: ticks of 1 ms, messages delayed, lost, or cut off by partitions; servers crash and restart.
function raftCluster(n, rnd = Math.random, opts = {}) {
    const o = Object.assign({ minTimeout: 150, maxTimeout: 300, heartbeat: 50, minDelay: 2, maxDelay: 12, loss: 0 }, opts);
    const nodes = Array.from({ length: n }, (_, id) => ({ id, term: 0, votedFor: null, log: [{ term: 0, cmd: null }], commit: 0, role: 'follower', votes: new Set(), next: [], match: [], deadline: 0, beat: 0, alive: true, applied: [] }));
    const C = { n, nodes, t: 0, queue: [], cut: new Set(), leaders: new Map(), committed: new Map(), violations: [], o, rnd, msgs: 0 };
    nodes.forEach(x => resetTimer(C, x));
    return C;
}
function resetTimer(C, x) { x.deadline = C.t + C.o.minTimeout + Math.floor(C.rnd() * (C.o.maxTimeout - C.o.minTimeout)); }
function send(C, from, to, m) {
    if (C.rnd() < C.o.loss) return;
    C.msgs++;
    C.queue.push({ at: C.t + C.o.minDelay + Math.floor(C.rnd() * (C.o.maxDelay - C.o.minDelay)), from, to, m });
}
const linkUp = (C, a, b) => !C.cut.has(a + ',' + b) && !C.cut.has(b + ',' + a);
const lastIndex = x => x.log.length - 1, lastTerm = x => x.log[x.log.length - 1].term;
function stepDown(C, x, term) { x.term = term; x.role = 'follower'; x.votedFor = null; }
function becomeLeader(C, x) {
    x.role = 'leader'; x.next = C.nodes.map(() => x.log.length); x.match = C.nodes.map(() => 0); x.beat = 0;
    // checks: one leader per term, and the new leader holds every entry committed so far (leader completeness)
    if (C.leaders.has(x.term) && C.leaders.get(x.term) !== x.id) C.violations.push('two leaders in term ' + x.term);
    C.leaders.set(x.term, x.id);
    for (const [i, e] of C.committed) if (!x.log[i] || x.log[i].term !== e.term || x.log[i].cmd !== e.cmd) C.violations.push('leader ' + x.id + ' of term ' + x.term + ' lacks committed entry ' + i);
    // a no-op entry of the new term: entries left over from earlier terms are committed only together with one of the
    // leader's own term, so without it they could wait until the next client command
    x.log.push({ term: x.term, cmd: 'no-op' });
}
function replicate(C, x, f) {
    const prev = x.next[f] - 1;
    send(C, x.id, f, { type: 'append', term: x.term, prev, prevTerm: x.log[prev].term, entries: x.log.slice(x.next[f], x.next[f] + 20), commit: x.commit });
}
function advanceCommit(C, x, to) {
    while (x.commit < to) {
        x.commit++;
        const e = x.log[x.commit];
        x.applied[x.commit] = e.cmd;
        // state machine safety: every server applies the same command at the same index
        const known = C.committed.get(x.commit);
        if (known && (known.term !== e.term || known.cmd !== e.cmd)) C.violations.push('index ' + x.commit + ' applied differently');
        if (!known) C.committed.set(x.commit, { term: e.term, cmd: e.cmd });
    }
}
function deliver(C, q) {
    const x = C.nodes[q.to], m = q.m;
    if (!x.alive) return;
    if (m.term > x.term) stepDown(C, x, m.term);
    if (m.type === 'vote') {
        const upToDate = m.lastTerm > lastTerm(x) || (m.lastTerm === lastTerm(x) && m.lastIndex >= lastIndex(x));
        const grant = m.term === x.term && (x.votedFor === null || x.votedFor === q.from) && upToDate;
        if (grant) { x.votedFor = q.from; resetTimer(C, x); }
        send(C, x.id, q.from, { type: 'voted', term: x.term, granted: grant });
    } else if (m.type === 'voted') {
        if (x.role === 'candidate' && m.term === x.term && m.granted) { x.votes.add(q.from); if (x.votes.size * 2 > C.n) { becomeLeader(C, x); C.nodes.forEach(f => f !== x && replicate(C, x, f.id)); } }
    } else if (m.type === 'append') {
        if (m.term < x.term) { send(C, x.id, q.from, { type: 'appended', term: x.term, ok: false, hint: x.log.length }); return; }
        x.role = 'follower'; resetTimer(C, x);
        if (m.prev >= x.log.length || x.log[m.prev].term !== m.prevTerm) { send(C, x.id, q.from, { type: 'appended', term: x.term, ok: false, hint: Math.min(m.prev, x.log.length) }); return; }
        m.entries.forEach((e, i) => { const idx = m.prev + 1 + i; if (x.log[idx] && x.log[idx].term !== e.term) x.log.length = idx; if (!x.log[idx]) x.log.push(e); });
        advanceCommit(C, x, Math.min(m.commit, m.prev + m.entries.length));
        send(C, x.id, q.from, { type: 'appended', term: x.term, ok: true, match: m.prev + m.entries.length });
    } else if (m.type === 'appended') {
        if (x.role !== 'leader' || m.term !== x.term) return;
        if (m.ok) {
            x.match[q.from] = Math.max(x.match[q.from], m.match); x.next[q.from] = x.match[q.from] + 1;
            // commit the highest index a majority stores, but only an entry of the leader's own term: older entries are
            // committed indirectly, by the ones after them (counting replicas of an old entry is unsafe)
            for (let N = lastIndex(x); N > x.commit; N--) {
                if (x.log[N].term !== x.term) break;
                if (1 + C.nodes.filter(f => f !== x && x.match[f.id] >= N).length > C.n / 2) { advanceCommit(C, x, N); break; }
            }
        } else x.next[q.from] = Math.max(1, Math.min(x.next[q.from] - 1, m.hint));
    }
}
function tick(C) {
    C.t++;
    const due = C.queue.filter(q => q.at <= C.t); C.queue = C.queue.filter(q => q.at > C.t);
    for (const q of due) if (linkUp(C, q.from, q.to) && C.nodes[q.from].alive) deliver(C, q);
    for (const x of C.nodes) {
        if (!x.alive) continue;
        if (x.role === 'leader') { if (C.t >= x.beat) { x.beat = C.t + C.o.heartbeat; C.nodes.forEach(f => f !== x && replicate(C, x, f.id)); } }
        else if (C.t >= x.deadline) {
            x.term++; x.role = 'candidate'; x.votedFor = x.id; x.votes = new Set([x.id]); resetTimer(C, x);
            if (C.n === 1) becomeLeader(C, x);
            C.nodes.forEach(f => f !== x && send(C, x.id, f.id, { type: 'vote', term: x.term, lastIndex: lastIndex(x), lastTerm: lastTerm(x) }));
        }
    }
}
function leaderOf(C) { const ls = C.nodes.filter(x => x.alive && x.role === 'leader'); return ls.length ? ls.reduce((a, b) => a.term >= b.term ? a : b) : null; }
// a client command goes to whichever server believes it leads; true if one did
function submit(C, cmd) { const L = leaderOf(C); if (!L) return false; L.log.push({ term: L.term, cmd }); return true; }
function crash(C, id) { C.nodes[id].alive = false; }
// a restart keeps the persistent state (term, vote, log) and loses the volatile state
function restart(C, id) { const x = C.nodes[id]; x.alive = true; x.role = 'follower'; x.commit = 0; x.votes = new Set(); resetTimer(C, x); }
function partition(C, groups) { C.cut.clear(); for (let a = 0; a < C.n; a++) for (let b = 0; b < C.n; b++) if (groups.findIndex(g => g.includes(a)) !== groups.findIndex(g => g.includes(b))) C.cut.add(a + ',' + b); }
function heal(C) { C.cut.clear(); }
// log matching: if two logs have an entry with the same index and term, they are identical up to it
function checkLogMatching(C) {
    for (const a of C.nodes) for (const b of C.nodes) {
        if (a.id >= b.id) continue;
        for (let i = Math.min(a.log.length, b.log.length) - 1; i >= 0; i--) if (a.log[i].term === b.log[i].term) {
            for (let j = 0; j <= i; j++) if (a.log[j].term !== b.log[j].term || a.log[j].cmd !== b.log[j].cmd) return 'logs of ' + a.id + ' and ' + b.id + ' differ at ' + j;
            break;
        }
    }
    return null;
}
// END core
