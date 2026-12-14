// Margin cues for a post: small drawings with a one-line caption in the right margin, each one level with the
// paragraph it belongs to, like sidenotes, and scrolling with the text. tools/margin.py writes them into the
// page as a hidden <aside class="cues"> of <figure class="cue" data-anchor="k">, and marks the paragraph with
// data-cue="k". A cue never overlaps the one above it: it moves down just far enough.
// Some cues are the post's own small figures, moved: margin.py wraps each in <div class="cue-moved"> where it
// stood, and it leaves the text only while the margin column is shown, so narrow screens and print keep it.
// The column appears only when the margin beside the text is wide enough, as for the contents list. When it is
// not, each drawn cue moves into the text instead, as a collapsed <details> just after its paragraph: the caption
// is the summary line, and the drawing opens on demand. Moved figures need no such copy, they stay in the text.
(function () {
    var MIN_GAP = 210;          // margin width (px) needed beside the text column, as for the contents list
    var GAP = 14;               // the least vertical space between two cues

    document.addEventListener('DOMContentLoaded', function () {
        var store = document.querySelector('aside.cues');
        var wrapper = document.getElementById('wrapper');
        if (!store || !wrapper) return;
        var cues = Array.prototype.slice.call(store.querySelectorAll('figure.cue[data-anchor]'));
        if (!cues.length) return;

        var column = document.createElement('div');
        column.className = 'cue-column';
        column.setAttribute('aria-hidden', 'true');    // a visual echo of the text beside it, not new content
        cues.forEach(function (c) { column.appendChild(c); });
        document.body.appendChild(column);
        var anchors = cues.map(function (c) { return document.querySelector('[data-cue="' + c.dataset.anchor + '"]'); });
        // the inline places, one per drawn cue, filled only while the margin is hidden
        var inline = cues.map(function (c, i) {
            if (c.dataset.moved || !anchors[i]) return null;
            var d = document.createElement('details');
            d.className = 'cue-inline';
            d.appendChild(document.createElement('summary'));
            anchors[i].insertAdjacentElement('afterend', d);
            return d;
        });
        var mode = null;
        function summarise() {          // the summary repeats the caption, after MathJax has typeset it
            inline.forEach(function (d, i) {
                if (!d) return;
                var cap = cues[i].querySelector('figcaption');
                var html = cap ? cap.innerHTML : '';
                if (d.firstChild.dataset.html !== html) { d.firstChild.innerHTML = html; d.firstChild.dataset.html = html; }
            });
        }
        function setMode(margin) {
            if (mode === margin) return;
            mode = margin;
            cues.forEach(function (c, i) {
                if (margin) column.appendChild(c);
                else if (inline[i]) inline[i].appendChild(c);
            });
        }

        var busy = false;
        function place() {
            if (busy) return;
            busy = true;
            var box = wrapper.getBoundingClientRect(), right = window.innerWidth - box.right;
            var fits = right >= MIN_GAP;
            document.documentElement.classList.toggle('cues-on', fits);
            column.classList.toggle('shown', fits);
            setMode(fits);
            if (!fits) summarise();
            if (fits) {
                var width = Math.min(220, right - 50), left = box.right + window.scrollX + 30, bottom = -Infinity;
                column.style.left = left + 'px';
                column.style.width = width + 'px';
                cues.forEach(function (c, i) {
                    var a = anchors[i];
                    if (!a) { c.style.display = 'none'; return; }
                    c.style.display = '';
                    var top = Math.max(a.getBoundingClientRect().top + window.scrollY, bottom + GAP);
                    c.style.top = top + 'px';
                    bottom = top + c.offsetHeight;
                });
            }
            busy = false;
        }
        window.addEventListener('resize', place);
        window.addEventListener('load', place);
        document.addEventListener('readerchange', place);
        // captions may hold $...$ maths: typeset them once the column is in the page, then place the cues again
        (function typeset(tries) {
            if (window.MathJax && MathJax.typesetPromise) MathJax.typesetPromise(cues).then(function () { summarise(); place(); }).catch(function () {});
            else if (tries > 0) setTimeout(function () { typeset(tries - 1); }, 200);
        })(25);
        // MathJax and inlined figures change heights. Re-place outside the observer's callback: placing can move cues
        // into the article and change its size, which inside the callback would be a resize loop.
        var pending = null;
        function later() { if (pending === null) pending = setTimeout(function () { pending = null; place(); }, 0); }
        if (window.ResizeObserver) new ResizeObserver(later).observe(document.querySelector('article') || wrapper);
        place();
    });
})();
