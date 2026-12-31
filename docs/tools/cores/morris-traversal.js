// BEGIN core
// Morris traversal: visit a binary tree in order with O(1) extra memory. Before
// going left from a node, make its in-order predecessor's empty right link point
// back to it (a "thread"); following the thread later returns to the node, and
// the thread is removed then, so the tree ends exactly as it started.
function bstFromKeys(keys) {                     // an unbalanced search tree, in insertion order
    let root = null;
    for (const key of keys) {
        const node = { key, left: null, right: null };
        if (!root) { root = node; continue; }
        for (let t = root; ;) {
            if (key < t.key) { if (!t.left) { t.left = node; break; } t = t.left; }
            else { if (!t.right) { t.right = node; break; } t = t.right; }
        }
    }
    return root;
}

function morrisInorder(root, visit, stats = null) {
    let cur = root;
    while (cur) {
        if (!cur.left) { visit(cur); cur = cur.right; continue; }
        let pred = cur.left;                     // rightmost node of the left subtree, or the thread's start
        while (pred.right && pred.right !== cur) { pred = pred.right; if (stats) stats.steps++; }
        if (!pred.right) { pred.right = cur; cur = cur.left; }          // first visit: thread, then go left
        else { pred.right = null; visit(cur); cur = cur.right; }        // back by the thread: remove it
    }
}

function morrisPreorder(root, visit) {          // the same walk, visiting a node when its thread is made
    let cur = root;
    while (cur) {
        if (!cur.left) { visit(cur); cur = cur.right; continue; }
        let pred = cur.left;
        while (pred.right && pred.right !== cur) pred = pred.right;
        if (!pred.right) { visit(cur); pred.right = cur; cur = cur.left; }
        else { pred.right = null; cur = cur.right; }
    }
}

// the in-order walk one decision at a time, for the step-through player
function morrisSteps(root) {
    const frames = [], out = [], threads = [];
    let cur = root;
    const snap = (line, extra, note) => frames.push({ line, cur: cur && cur.key, out: out.slice(), threads: threads.map(([a, b]) => [a.key, b.key]), ...extra, note });
    snap(0, {}, 'You are at the top and have nothing with you.');
    while (cur) {
        if (!cur.left) {
            out.push(cur.key);
            const next = cur.right, viaThread = threads.some(([a, b]) => a === cur && b === next);
            snap(1, { visit: cur.key }, 'There is nothing on the left of ' + cur.key + ', so visit it. ' + (viaThread ? 'Then go up the rope to ' + next.key + '.' : next ? 'Then slide right to ' + next.key + '.' : 'There is nothing on the right either.'));
            cur = next;
            continue;
        }
        let pred = cur.left;
        while (pred.right && pred.right !== cur) pred = pred.right;
        if (!pred.right) {
            pred.right = cur; threads.push([pred, cur]);
            snap(3, { pred: pred.key }, 'The last one on the left of ' + cur.key + ' is ' + pred.key + '. Tie a rope from there back to ' + cur.key + ' and slide left.');
            cur = cur.left;
        } else {
            pred.right = null;
            threads.splice(threads.findIndex(([a, b]) => a === pred && b === cur), 1);
            out.push(cur.key);
            snap(4, { pred: pred.key, visit: cur.key }, 'The rope from ' + pred.key + ' is here already, so the left side is done. Untie it, visit ' + cur.key + ' and slide right.');
            cur = cur.right;
        }
    }
    frames.push({ line: 5, cur: null, out: out.slice(), threads: [], note: 'All chambers have been visited in order, and no rope is left.' });
    return frames;
}
// END core
