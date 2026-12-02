// Growth charts: time an algorithm against a simpler method in the reader's
// browser at a few input sizes and plot both on log-log axes.
//   growthChart(element, {
//     sizes: [1000, 10000, 100000],
//     make: n => input,                       // built once per size, not timed
//     copy: input => input,                   // optional: a fresh copy before each run (for in-place methods)
//     methods: [{ name, run: input => result, order: n => n * n }],
//     same: (a, b) => bool,                   // optional: check the methods agree
//     budget: 3000                            // skip a run predicted to take longer (ms); it is estimated instead
//   })
// Nothing runs until the reader presses the button.
(function () {
    const COLORS = ['blue', 'red', 'green', 'darkorange'];
    const pause = () => new Promise(r => setTimeout(r, 0));
    const fmtMs = ms => ms >= 120000 ? Math.round(ms / 60000).toLocaleString() + ' min' : ms >= 10000 ? Math.round(ms / 1000) + ' s' : ms >= 1000 ? (ms / 1000).toFixed(1) + ' s' : ms >= 10 ? Math.round(ms) + ' ms' : ms >= 1 ? ms.toFixed(1) + ' ms' : ms.toFixed(2) + ' ms';
    const fmtN = n => n >= 1e6 && n % 1e6 === 0 ? n / 1e6 + 'M' : n >= 1e3 && n % 1e3 === 0 ? n / 1e3 + 'k' : String(n);

    function time(spec, m, input) {          // the fastest of at least two runs (the first warms up), batched when fast
        let best = Infinity, result, spent = 0;
        for (let round = 0; round < 5 && (round < 2 || spent < 200); round++) {
            let reps = 0, t = performance.now(), el;
            do { const x = spec.copy ? spec.copy(input) : input; const t0 = performance.now(); result = m.run(x); el = performance.now() - t0; best = Math.min(best, el); reps++; } while (performance.now() - t < 20 && reps < 200);
            spent += performance.now() - t;
            if (best > 1500) break;            // slow enough that warming up does not matter
        }
        return { ms: best, result };
    }

    function draw(spec, rows) {
        const W = 520, H = 290, L = 64, Rm = 16, T = 14, B = 40;
        const ms = rows.flatMap(r => r.cells.filter(Boolean).map(c => c.ms));
        let lo = Math.pow(10, Math.floor(Math.log10(Math.min(...ms, 1)))), hi = Math.pow(10, Math.ceil(Math.log10(Math.max(...ms, 1))));
        if (hi / lo < 100) hi = lo * 100;
        const xs = spec.sizes, x0 = Math.log10(xs[0]) - 0.25, x1 = Math.log10(xs[xs.length - 1]) + 0.25;
        const X = n => L + (Math.log10(n) - x0) / (x1 - x0) * (W - L - Rm), Y = v => T + (Math.log10(hi) - Math.log10(v)) / (Math.log10(hi) - Math.log10(lo)) * (H - T - B);
        let s = '<svg class="fig" viewBox="0 0 ' + W + ' ' + H + '" width="' + W + '" style="display: block; max-width: 100%; margin: 1em auto 0;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" font-size="13" role="img" aria-label="running time against input size, log-log">';
        for (let v = lo; v <= hi * 1.001; v *= 10) s += '<line x1="' + L + '" y1="' + Y(v) + '" x2="' + (W - Rm) + '" y2="' + Y(v) + '" stroke="#dddddd"/><text x="' + (L - 6) + '" y="' + (Y(v) + 4) + '" text-anchor="end" fill="gray">' + fmtMs(v) + '</text>';
        xs.forEach(n => s += '<line x1="' + X(n) + '" y1="' + T + '" x2="' + X(n) + '" y2="' + (H - B) + '" stroke="#eeeeee"/><text x="' + X(n) + '" y="' + (H - B + 18) + '" text-anchor="middle" fill="gray">n = ' + fmtN(n) + '</text>');
        spec.methods.forEach((m, k) => {
            const col = m.color || COLORS[k % COLORS.length], pts = xs.map((n, i) => rows[i] && rows[i].cells[k] ? [X(n), Y(rows[i].cells[k].ms), rows[i].cells[k].est] : null).filter(Boolean);
            for (let i = 1; i < pts.length; i++) s += '<line x1="' + pts[i - 1][0] + '" y1="' + pts[i - 1][1] + '" x2="' + pts[i][0] + '" y2="' + pts[i][1] + '" stroke="' + col + '" stroke-width="2"' + (pts[i][2] ? ' stroke-dasharray="5,4"' : '') + '/>';
            pts.forEach(p => s += '<circle cx="' + p[0] + '" cy="' + p[1] + '" r="4.5" fill="' + (p[2] ? 'white' : col) + '" stroke="' + col + '" stroke-width="1.5"/>');
            s += '<line x1="' + (L + 10) + '" y1="' + (T + 10 + 18 * k) + '" x2="' + (L + 34) + '" y2="' + (T + 10 + 18 * k) + '" stroke="' + col + '" stroke-width="2"/><text x="' + (L + 40) + '" y="' + (T + 14 + 18 * k) + '" fill="black">' + m.name + '</text>';
        });
        s += '<text x="' + (W - Rm) + '" y="' + (H - 4) + '" text-anchor="end" fill="gray">hollow points: estimated from the growth rate, not run</text>';
        return s + '</svg>';
    }

    window.growthChart = function (host, spec) {
        const budget = spec.budget || 3000;
        host.innerHTML = '';
        const btn = document.createElement('button'); btn.type = 'button';
        btn.textContent = 'Time it in this browser at n = ' + spec.sizes.map(fmtN).join(', ');
        const chart = document.createElement('div'), note = document.createElement('p');
        host.appendChild(btn); host.appendChild(chart); host.appendChild(note);
        btn.addEventListener('click', async () => {
            btn.disabled = true;
            const rows = [], agree = [];
            for (let i = 0; i < spec.sizes.length; i++) {
                const n = spec.sizes[i];
                note.textContent = 'Preparing n = ' + n.toLocaleString() + '...'; await pause();
                const input = spec.make(n), row = { n, cells: [] };
                rows.push(row);
                for (let k = 0; k < spec.methods.length; k++) {
                    const m = spec.methods[k], prev = i > 0 && rows[i - 1].cells[k];
                    const guess = prev && m.order ? prev.ms * m.order(n) / m.order(spec.sizes[i - 1]) : 0;
                    if (prev && (prev.est || guess > budget)) { row.cells[k] = { ms: guess, est: true }; continue; }
                    note.textContent = 'Timing ' + m.name + ' at n = ' + n.toLocaleString() + '...'; await pause();
                    row.cells[k] = time(spec, m, input);
                }
                if (spec.same) { const ran = row.cells.filter(c => !c.est); agree.push(ran.every(c => spec.same(ran[0].result, c.result))); }
                chart.innerHTML = draw(spec, rows); await pause();
            }
            const last = rows[rows.length - 1];
            note.textContent = 'At n = ' + last.n.toLocaleString() + ': ' + spec.methods.map((m, k) => m.name + ' ' + (last.cells[k].est ? 'about ' : '') + fmtMs(last.cells[k].ms) + (last.cells[k].est ? ' (estimated)' : '')).join(', ') + '.' +
                (spec.same ? (agree.every(Boolean) ? ' The answers agree wherever both ran.' : ' The answers differ!') : '');
            btn.disabled = false; btn.textContent = 'Time it again';
        });
    };
})();
