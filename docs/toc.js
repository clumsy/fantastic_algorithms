// Section navigation for a post: every section heading becomes a link to
// itself, so its address can be copied, and a sticky column of links to the
// headings is shown in the left margin when there is room for it, with the
// section being read highlighted.
(function () {
    var MIN_GAP = 210;          // margin width (px) needed beside the text column

    function label(h) {         // headings may hold TeX, e.g. "Computing $\pi$"
        return h.textContent.replace(/\\pi/g, 'π').replace(/\$/g, '').replace(/\\/g, '').trim();
    }

    document.addEventListener('DOMContentLoaded', function () {
        var article = document.querySelector('article');
        var wrapper = document.getElementById('wrapper');
        if (!article || !wrapper) return;
        var heads = Array.prototype.slice.call(article.querySelectorAll('h3[id]'));
        heads.forEach(function (h) {               // wrap each heading's content in a link to itself
            if (h.querySelector('a')) return;
            var a = document.createElement('a');
            a.className = 'heading-link';
            a.href = '#' + h.id;
            while (h.firstChild) a.appendChild(h.firstChild);
            h.appendChild(a);
        });
        if (heads.length < 3) return;

        var nav = document.createElement('nav');
        nav.className = 'toc';
        nav.setAttribute('aria-label', 'Contents');
        var list = document.createElement('ol');
        var links = heads.map(function (h) {
            var li = document.createElement('li');
            var a = document.createElement('a');
            a.href = '#' + h.id;
            a.textContent = label(h);
            li.appendChild(a);
            list.appendChild(li);
            return a;
        });
        nav.appendChild(list);
        document.body.appendChild(nav);

        // show only when the margin beside the text column is wide enough; the
        // column width is a reading setting, so watch the wrapper as well as the window
        function place() {
            var gap = wrapper.getBoundingClientRect().left;
            var fits = gap >= MIN_GAP;
            nav.classList.toggle('shown', fits);
            if (!fits) return;
            var width = Math.min(220, gap - 50);              // keep it close to the text it lists
            nav.style.width = width + 'px';
            nav.style.left = (gap - width - 30) + 'px';
        }
        place();
        window.addEventListener('resize', place);
        document.addEventListener('readerchange', place);               // a new column width from theme.js
        if (window.ResizeObserver) new ResizeObserver(place).observe(wrapper);

        // the current section: the last heading near the top of the window. The line
        // sits just below where a heading reached from the list lands (scroll-margin-top),
        // so a section shorter than the window does not hand the highlight to the next one.
        var LINE = 80, current = -1, chosen = -1;
        function select(idx) {
            if (idx === current) return;
            if (current >= 0) { links[current].classList.remove('current'); links[current].removeAttribute('aria-current'); }
            links[idx].classList.add('current');
            links[idx].setAttribute('aria-current', 'location');
            current = idx;
            // tell other margin aids (cue.js) which section is being read
            window.__currentSection = heads[idx].id;
            try { document.dispatchEvent(new CustomEvent('sectionchange', { detail: heads[idx].id })); } catch (e) { }
        }
        function highlight() {
            if (chosen >= 0) return select(chosen);     // a section picked from the list stays picked
            var idx = 0;
            for (var i = 0; i < heads.length; i++) if (heads[i].getBoundingClientRect().top <= LINE) idx = i;
            if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 2) idx = heads.length - 1;
            select(idx);
        }
        // a link (in the list or a heading's own) jumps to its section, which may be too
        // close to the end of the page to reach the top; keep it highlighted until the
        // reader scrolls
        function choose() {
            var idx = heads.map(function (h) { return '#' + h.id; }).indexOf(decodeURIComponent(location.hash));
            if (idx < 0) return;
            chosen = idx;
            select(idx);
        }
        function release() { chosen = -1; }
        window.addEventListener('hashchange', choose);
        links.forEach(function (a) { a.addEventListener('click', function () { setTimeout(choose, 0); }); });   // also when the hash is unchanged
        ['wheel', 'touchmove', 'keydown', 'mousedown'].forEach(function (e) { window.addEventListener(e, function (ev) {
            if (ev.type === 'mousedown' && nav.contains(ev.target)) return;    // a click on the list is not a scroll
            release();
        }, { passive: true }); });
        window.addEventListener('scroll', highlight, { passive: true });     // a dozen headings: cheap enough per event
        choose();
        highlight();
    });
})();
