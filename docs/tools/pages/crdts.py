import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Two people count the visitors at two doors. Now and then they call each
other. If each adds the other's number to his own, the same visitors are soon
counted twice. Instead, each keeps two numbers, "my door" and "your door", and
when they talk, the larger one is right. Now they may call as often as they
like, and nothing can go wrong.</p>
<p>This post describes conflict-free replicated data types (CRDTs): counters, sets, registers and texts that many
replicas can update at the same time, offline and without locks, and that always end up equal once they have exchanged
their updates.</p>
<p>Marc Shapiro, Nuno Preguiça, Carlos Baquero and Marek Zawirski named and characterised them in 2011, after
the collaborative text structures of the 2000s. They are behind the offline editing of Apple Notes, the collaborative
editing libraries Automerge and Yjs, and the counters and sets of Riak and Redis Enterprise.
Where <a href="../vector-clocks/index.html">Lamport Clocks and Vector Clocks</a> detect that two updates conflict, a CRDT is designed so that
concurrent updates never conflict at all.</p>
<p>I like them because the hard part of distributed systems, agreeing, is replaced by
a bit of algebra that makes agreement unnecessary.</p>

<h3 id="merging-is-a-join">Merging Is a Join</h3>
<p>A state-based CRDT has a merge operation that is commutative, associative and idempotent: merging $a$ and $b$ is the same
as merging $b$ and $a$, the grouping does not matter, and merging something with itself changes nothing. Then any two replicas
that have received the same updates, in any order, any number of times, through any route, hold the same state. Updates
must only move a state upwards, so that a merge never undoes one.</p>
<p>The simplest is a counter that only grows. Each replica keeps a vector with one entry per replica and increments only
its own entry; the merge takes the larger value of every entry, and the counter's value is the sum:</p>
<img src="img/counter.svg" alt="two replicas of a grow-only counter, each with entries for a and b; apart, A raises its own entry to 5 and B raises its own to 4; merging takes the maximum of each entry, giving 5 and 4 on both, value 9" style="display: block; width: 85%; margin: 2em auto;"/>
<p>A counter that can also go down is two of them, increments and decrements, and its value is the difference. A
<em>last-writer-wins</em> register keeps the value with the largest timestamp, with ties broken by replica, which is simple
but silently drops concurrent writes. The demo's tests let four replicas update and gossip at random; once everyone had merged
everyone, every counter equalled the exact sum of all updates.</p>

<h3 id="sets-and-add-wins">Sets and Add Wins</h3>
<p>A set where one replica adds $x$ while another removes it has no single right answer, so a CRDT picks one. The
<em>observed-remove set</em> gives every add a unique tag, and a remove deletes only the tags its replica has seen. An add
that the remove had not seen keeps its tag, so $x$ stays: concurrent add and remove resolve as "add wins", which is what a
shopping cart or a list of collaborators usually wants. The cost is metadata: tombstones of removed tags, which systems compact
once every replica is known to have seen them.</p>

<h3 id="text">Text</h3>
<p>Collaborative text is the hard case, because a position like "the fifth character" changes meaning as others type.
The RGA of Roh, Jeon, Kim and Lee gives every character a unique id, a pair of a counter and a replica name, and records each
insertion as "after the character with id $p$". Deleted characters stay as invisible tombstones, so references to them still
resolve.</p>
<p>To apply an insertion, start just after $p$ and skip over every character with a larger id: those were inserted
concurrently at the same place and sort first. Every replica skips the same characters, so all replicas build the same
sequence, whatever order the operations arrive in, as long as an operation arrives after the ones it refers to. Two people
typing a word each at the same spot get the two words side by side, never letter by letter interleaved.</p>
<p>In the tests,
$4{,}500$ concurrent edits on three replicas, delivered in different orders, always converged.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>g_counter:  inc at replica r: S[r] += 1
            merge(A, B): S[r] = max(A[r], B[r]) for every r
            value: sum of S

or_set:     add x: give it a fresh tag t; adds[x] += {t}
            remove x: removed += adds[x]           # only the tags seen here
            value: {x : some tag of x is not removed}

rga insert (id, after p, char c):
  i <- position just after p
  while the character at i has an id larger than id: i <- i + 1
  insert c at i                                   # deletes only mark tombstones
</code></pre>

<h3 id="demo">Demo</h3>
<p>Two editors share one replicated text. Type in either while they are offline from each other, then sync: each sends
the other the operations it has not seen, and both show the same text.</p>
'''
demo_js = ESC + r'''

const cr = { a: { doc: rgaNew(), mine: [], got: 0 }, b: { doc: rgaNew(), mine: [], got: 0 } };
function crEdit(side) {
    const S = cr[side], el = document.getElementById('cr' + side), now = el.value, old = rgaText(S.doc);
    let p = 0; while (p < old.length && p < now.length && old[p] === now[p]) p++;
    let s = 0; while (s < old.length - p && s < now.length - p && old[old.length - 1 - s] === now[now.length - 1 - s]) s++;
    for (let k = old.length - s - 1; k >= p; k--) { const o = rgaDeleteOp(S.doc, k); rgaApply(S.doc, o); S.mine.push(o); }
    for (let k = p; k < now.length - s; k++) { const o = rgaInsertOp(S.doc, side, k, now[k]); rgaApply(S.doc, o); S.mine.push(o); }
    crNote();
}
// each side sends the operations it made that the other has not applied yet; they refer only to characters both have
function crSync() {
    for (const [x, y] of [['a', 'b'], ['b', 'a']]) { const X = cr[x], Y = cr[y]; X.mine.slice(Y.got).forEach(o => rgaApply(Y.doc, o)); Y.got = X.mine.length; }
    document.getElementById('cra').value = rgaText(cr.a.doc); document.getElementById('crb').value = rgaText(cr.b.doc); crNote('synced');
}
function crNote(what) {
    const ta = rgaText(cr.a.doc), tb = rgaText(cr.b.doc);
    document.getElementById('crnote').textContent = (what ? 'Synced. ' : '') + (ta === tb ? 'The two copies are equal.' : 'The copies differ until they sync.') + ' Operations made: ' + cr.a.mine.length + ' on the left, ' + cr.b.mine.length + ' on the right; tombstones kept: ' + cr.a.doc.seq.filter((e, i) => i && e.dead).length + '.';
}
function crInit() { document.getElementById('cra').value = 'The cat sat.'; crEdit('a'); crSync(); }
'''
demo_html = r'''
<div id="demo">
  <div style="display: flex; gap: 1em; flex-wrap: wrap;">
    <textarea id="cra" rows="4" cols="28" oninput="crEdit('a')"></textarea>
    <textarea id="crb" rows="4" cols="28" oninput="crEdit('b')"></textarea>
  </div>
  <button onClick="crSync()">Sync</button>
  <p id="crnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/978-3-642-24550-3_29">Conflict-Free Replicated Data Types</a> - Shapiro, Preguiça, Baquero and Zawirski (2011), SSS.</li>',
 '<li><a rel="external" href="https://doi.org/10.1016/j.jpdc.2010.12.006">Replicated Abstract Data Types: Building Blocks for Collaborative Applications</a> - Roh, Jeon, Kim and Lee (2011), Journal of Parallel and Distributed Computing: RGA.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/3359591.3359737">Local-First Software: You Own Your Data, in Spite of the Cloud</a> - Kleppmann, Wiggins, van Hardenberg and McGranaghan (2019), Onward!</li>',
]
page('crdts/index.html', 'CRDTs: Data That Merges Without Conflicts', body, 'cores/crdts.js', demo_js, demo_html, 'crInit();', further)
