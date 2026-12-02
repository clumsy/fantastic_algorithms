// Editable figures: points in an SVG that can be dragged, added and removed.
//   editable(host, { points, onChange, add, remove, snap })
// host: an element whose current <svg> draws each point as an element with
// data-i="index" (it may be redrawn at any time; events are delegated).
// points: an array of [x, y] in the SVG's own coordinates, edited in place.
// onChange(points): called after every edit, usually to redraw.
// add: a click on empty space adds a point; remove: a double click removes one;
// snap: round coordinates to multiples of this value; toData([x, y]): map SVG
// coordinates to the points' own (applied before snapping; default: identity).
(function () {
    function toSvg(svg, ev) {
        const pt = svg.createSVGPoint(); pt.x = ev.clientX; pt.y = ev.clientY;
        const m = svg.getScreenCTM();
        return m ? pt.matrixTransform(m.inverse()) : { x: 0, y: 0 };
    }
    window.editable = function (host, opts) {
        let drag = -1, moved = false;
        const snap = v => opts.snap ? Math.round(v / opts.snap) * opts.snap : v;
        const at = (svg, ev) => { const p = toSvg(svg, ev), q = opts.toData ? opts.toData([p.x, p.y]) : [p.x, p.y]; return [snap(q[0]), snap(q[1])]; };
        host.style.touchAction = 'none';
        host.addEventListener('pointerdown', ev => {
            const svg = host.querySelector('svg');
            if (!svg || !svg.contains(ev.target)) return;
            const hit = ev.target.closest('[data-i]');
            moved = false;
            if (hit) {
                drag = Number(hit.getAttribute('data-i'));
                host.setPointerCapture(ev.pointerId);
                ev.preventDefault();
            } else if (opts.add) {
                opts.points.push(at(svg, ev));
                opts.onChange(opts.points);
            }
        });
        host.addEventListener('pointermove', ev => {
            if (drag < 0) return;
            const q = at(host.querySelector('svg'), ev);
            if (q[0] === opts.points[drag][0] && q[1] === opts.points[drag][1]) return;
            opts.points[drag] = q; moved = true;
            opts.onChange(opts.points);
        });
        const end = () => { drag = -1; };
        host.addEventListener('pointerup', end);
        host.addEventListener('pointercancel', end);
        host.addEventListener('dblclick', ev => {
            const hit = ev.target.closest && ev.target.closest('[data-i]');
            if (!hit || !opts.remove || moved) return;
            opts.points.splice(Number(hit.getAttribute('data-i')), 1);
            opts.onChange(opts.points);
        });
    };
})();
