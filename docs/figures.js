// Theme-aware figures: replace each figure <img> of a post with the SVG itself,
// so the stylesheet can recolour it for the current theme (style.css maps every
// colour the figures use to a theme palette). Where the SVG cannot be fetched,
// as for pages opened from disk, the <img> stays and dark themes invert it.
(function () {
    function inline(img) {
        return fetch(img.getAttribute('src')).then(function (r) {
            if (!r.ok) throw new Error(r.status);
            return r.text();
        }).then(function (text) {
            var doc = new DOMParser().parseFromString(text, 'image/svg+xml'), svg = doc.documentElement;
            if (!svg || svg.nodeName.toLowerCase() !== 'svg' || doc.querySelector('parsererror')) return;
            var vb = (svg.getAttribute('viewBox') || '').split(/[\s,]+/).map(Number);
            svg = document.importNode(svg, true);
            svg.removeAttribute('width'); svg.removeAttribute('height');
            svg.setAttribute('class', 'fig');
            svg.setAttribute('role', 'img');
            svg.setAttribute('aria-label', img.getAttribute('alt') || '');
            svg.setAttribute('style', (img.getAttribute('style') || '') + '; height: auto;' + (vb.length === 4 && vb[3] > 0 ? ' aspect-ratio: ' + vb[2] + ' / ' + vb[3] + ';' : ''));
            img.parentNode.replaceChild(svg, img);
        }).catch(function () { /* keep the image */ });
    }
    document.addEventListener('DOMContentLoaded', function () {
        var imgs = document.querySelectorAll('article img[src$=".svg"], .cue-column img[src$=".svg"]');   // margin cues too
        for (var i = 0; i < imgs.length; i++) inline(imgs[i]);
    });
})();
