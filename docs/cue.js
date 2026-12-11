// Visual cues for a post: a sticky card in the right margin, mirroring the contents list on the left, with a
// small drawing and a one-line caption for the section being read. The cues are written into the page by
// tools/cues.py as a hidden <aside class="cues"> of <figure data-section="id">; toc.js announces the current
// section with a "sectionchange" event. A section without a cue keeps the last one shown; before the first cued
// section nothing is shown. Like the contents list, the card appears only when the margin is wide enough.
// Some cues are the post's own small figures, moved: tools/margin.py wraps them in <div class="cue-moved">
// in the text, and they are hidden there only while the margin card is shown, so narrow screens keep them.
(function () {
    var MIN_GAP = 210;          // margin width (px) needed beside the text column, as for the contents list

    document.addEventListener('DOMContentLoaded', function () {
        var store = document.querySelector('aside.cues');
        var wrapper = document.getElementById('wrapper');
        if (!store || !wrapper) return;
        var cues = Array.prototype.slice.call(store.querySelectorAll('figure.cue[data-section]'));
        if (!cues.length) return;
        var order = Array.prototype.slice.call(document.querySelectorAll('article h3[id]')).map(function (h) { return h.id; });

        var card = document.createElement('aside');
        card.className = 'cue-card';
        card.setAttribute('aria-hidden', 'true');      // a visual echo of the text beside it, not new content
        document.body.appendChild(card);

        function place() {
            var right = window.innerWidth - wrapper.getBoundingClientRect().right;
            var fits = right >= MIN_GAP;
            card.classList.toggle('shown', fits && card.firstChild !== null);
            card.dataset.fits = fits ? '1' : '';
            // figures moved to the margin leave the text only while the margin is shown
            document.documentElement.classList.toggle('cues-on', fits);
            if (!fits) return;
            var width = Math.min(220, right - 50);
            card.style.width = width + 'px';
            card.style.left = (window.innerWidth - right + 30) + 'px';
        }

        var showing = null;
        function show(sectionId) {
            // the cue of this section, or else of the nearest earlier section that has one
            var at = order.indexOf(sectionId), pick = null;
            for (var i = at; i >= 0 && !pick; i--) pick = cues.filter(function (c) { return c.dataset.section === order[i]; })[0] || null;
            if (pick === showing) return;
            showing = pick;
            card.classList.remove('visible');
            while (card.firstChild) card.removeChild(card.firstChild);
            if (pick) {
                var copy = pick.cloneNode(true);
                card.appendChild(copy);
                card.dataset.section = pick.dataset.section;
                void card.offsetWidth;                   // restart the fade
                card.classList.add('visible');
            } else delete card.dataset.section;
            place();
        }

        document.addEventListener('sectionchange', function (e) { show(e.detail); });
        window.addEventListener('resize', place);
        document.addEventListener('readerchange', place);
        if (window.ResizeObserver) new ResizeObserver(place).observe(wrapper);
        if (window.__currentSection) show(window.__currentSection);    // toc.js may have run first
        place();
    });
})();
