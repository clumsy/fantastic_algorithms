// Theme selection: light, dark or nord. Runs in <head> so the page never
// flashes the wrong colours; the switcher is added once the page has loaded.
(function () {
    var THEMES = ['light', 'dark', 'nord'];
    var root = document.documentElement;

    function stored() {
        try { return localStorage.getItem('theme'); } catch (e) { return null; }
    }

    function apply(theme) {
        root.setAttribute('data-theme', theme);
        var links = document.querySelectorAll('.theme-switch a');
        for (var i = 0; i < links.length; i++) {
            links[i].classList.toggle('current', links[i].getAttribute('data-theme') === theme);
        }
    }

    var param = /[?&]theme=(\w+)/.exec(window.location.search);
    var initial = param ? param[1] : stored();
    if (THEMES.indexOf(initial) === -1) {
        initial = window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
    }
    apply(initial);

    document.addEventListener('DOMContentLoaded', function () {
        var nav = document.querySelector('nav.home');
        if (!nav) return;
        var box = document.createElement('span');
        box.className = 'theme-switch';
        THEMES.forEach(function (theme, i) {
            if (i > 0) box.appendChild(document.createTextNode(' · '));
            var a = document.createElement('a');
            a.href = '#';
            a.textContent = theme;
            a.setAttribute('data-theme', theme);
            a.addEventListener('click', function (ev) {
                ev.preventDefault();
                try { localStorage.setItem('theme', theme); } catch (e) { }
                apply(theme);
            });
            box.appendChild(a);
        });
        nav.appendChild(box);
        apply(root.getAttribute('data-theme'));
    });
})();
