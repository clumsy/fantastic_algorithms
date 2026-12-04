// BEGIN core
// Johnson's rule: n jobs, each first on machine A for a_i, then on machine B for b_i; in
// which order should they go to finish everything soonest? Put the jobs with a_i <= b_i
// first, by increasing a_i, then the others by decreasing b_i. An exchange argument shows
// no order does better. O(n log n).
function makespan(jobs, order) {                  // when the last job leaves machine B
    let a = 0, b = 0;
    for (const i of order) { a += jobs[i][0]; b = Math.max(b, a) + jobs[i][1]; }
    return b;
}

function johnson(jobs) {
    const first = [], last = [];
    jobs.forEach(([a, b], i) => (a <= b ? first : last).push(i));
    first.sort((i, j) => jobs[i][0] - jobs[j][0]);
    last.sort((i, j) => jobs[j][1] - jobs[i][1]);
    return [...first, ...last];
}

// the schedule itself: start and end times on both machines, for drawing
function schedule(jobs, order) {
    let a = 0, b = 0;
    return order.map(i => { const sa = a; a += jobs[i][0]; const sb = Math.max(b, a); b = sb + jobs[i][1]; return { job: i, a: [sa, a], b: [sb, b] }; });
}
// END core
