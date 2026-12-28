// Loads MathJax for every page: inline maths between $...$ or \(...\), drawn as SVG on Windows and with MathJax's
// web fonts (CHTML) elsewhere. A renderer picked in MathJax's own menu (Math Settings, Math Renderer) still wins.
// A page may set window.MathJax first to add options of its own (the index does).
(function () {
    // To the browser a formula is a picture, and a line may end on either side of one. So a full stop, a comma or "-th" after
    // a formula could begin the next line, and a bracket before it could end the last one. This ties them to the formula.
    function tie(math) {
        var at = math.typesetRoot;
        if (!at || math.display || !at.parentNode) return;
        while (/^(A|B|EM|I|SPAN|STRONG)$/.test(at.parentNode.nodeName) && at.parentNode.childNodes.length === 1) at = at.parentNode;
        if (at.parentNode.className === 'tied') return;
        var before = at.previousSibling, after = at.nextSibling;
        var open = before && before.nodeType === 3 && /[(\["\u201c\u2018]$/.test(before.data);
        var close = after && after.nodeType === 3 ? /^[^\s-]{0,5}(?:-(?:[a-z]{1,5}(?![a-z-]))?)?/.exec(after.data)[0].length : 0;
        if (!open && !close) return;
        var span = document.createElement('span');
        span.className = 'tied';
        at.parentNode.insertBefore(span, at);
        if (open) span.appendChild(before.splitText(before.length - 1));
        span.appendChild(at);
        if (close) { after.splitText(close); span.appendChild(after); }
    }

    window.MathJax = Object.assign({
        tex: { inlineMath: [['$', '$'], ['\\(', '\\)']] },
        options: { renderActions: { tie: [250, function (doc) { Array.from(doc.math).forEach(function (math) { tie(math); }); }, tie] } }      // after it is in the page (200)
    }, window.MathJax);
    var script = document.createElement('script');
    script.id = 'MathJax-script';
    script.async = true;
    script.src = 'https://cdn.jsdelivr.net/npm/mathjax@3/es5/' + (/Windows/.test(navigator.userAgent) ? 'tex-svg.js' : 'tex-chtml.js');
    document.head.appendChild(script);
})();
