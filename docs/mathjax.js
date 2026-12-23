// Loads MathJax for every page: inline maths between $...$ or \(...\), drawn as SVG on Windows and with MathJax's
// web fonts (CHTML) elsewhere. A renderer picked in MathJax's own menu (Math Settings, Math Renderer) still wins.
// A page may set window.MathJax first to add options of its own (the index does).
(function () {
    window.MathJax = Object.assign({ tex: { inlineMath: [['$', '$'], ['\\(', '\\)']] } }, window.MathJax);
    var script = document.createElement('script');
    script.id = 'MathJax-script';
    script.async = true;
    script.src = 'https://cdn.jsdelivr.net/npm/mathjax@3/es5/' + (/Windows/.test(navigator.userAgent) ? 'tex-svg.js' : 'tex-chtml.js');
    document.head.appendChild(script);
})();
