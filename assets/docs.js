/* KINETIKA docs: lightbox, search, mobile nav, copy buttons. */
(function () {
    'use strict';

    var year = String(new Date().getFullYear());
    document.querySelectorAll('[data-year]').forEach(function (node) { node.textContent = year; });

    // Mobile navigation
    var menuBtn = document.querySelector('[data-menu-toggle]');
    var nav = document.getElementById('docs-nav');
    if (menuBtn && nav) {
        menuBtn.addEventListener('click', function () { nav.classList.toggle('is-open'); });
    }

    // Screenshot lightbox
    var shots = Array.prototype.slice.call(document.querySelectorAll('[data-lightbox]'));
    var lightbox = document.getElementById('lightbox');
    if (lightbox && shots.length) {
        var image = lightbox.querySelector('img');
        var caption = lightbox.querySelector('[data-lightbox-caption]');
        var index = 0;
        function show(next) {
            index = (next + shots.length) % shots.length;
            var shot = shots[index];
            image.src = shot.getAttribute('data-lightbox');
            image.alt = shot.getAttribute('data-caption') || '';
            caption.textContent = shot.getAttribute('data-caption') || '';
            lightbox.classList.add('is-open');
            document.body.style.overflow = 'hidden';
        }
        function close() {
            lightbox.classList.remove('is-open');
            document.body.style.overflow = '';
        }
        shots.forEach(function (shot, position) {
            shot.addEventListener('click', function () { show(position); });
        });
        lightbox.querySelector('[data-lightbox-close]').addEventListener('click', close);
        lightbox.querySelector('[data-lightbox-prev]').addEventListener('click', function () { show(index - 1); });
        lightbox.querySelector('[data-lightbox-next]').addEventListener('click', function () { show(index + 1); });
        lightbox.addEventListener('click', function (event) { if (event.target === lightbox) close(); });
        document.addEventListener('keydown', function (event) {
            if (!lightbox.classList.contains('is-open')) return;
            if (event.key === 'Escape') close();
            if (event.key === 'ArrowLeft') show(index - 1);
            if (event.key === 'ArrowRight') show(index + 1);
        });
    }

    // Search overlay
    var overlay = document.getElementById('search-overlay');
    var input = document.getElementById('docs-search-input');
    var results = document.getElementById('docs-search-results');
    var index = null;
    function openSearch() {
        if (!overlay) return;
        overlay.classList.add('is-open');
        input.value = '';
        render('');
        setTimeout(function () { input.focus(); }, 30);
        document.body.style.overflow = 'hidden';
        if (index === null) {
            fetch('search-index.json').then(function (response) { return response.json(); }).then(function (data) { index = data; render(input.value); }).catch(function () { index = []; });
        }
    }
    function closeSearch() {
        if (!overlay) return;
        overlay.classList.remove('is-open');
        document.body.style.overflow = '';
    }
    function render(term) {
        if (!results) return;
        results.innerHTML = '';
        var query = term.trim().toLowerCase();
        var entries = (index || []).filter(function (entry) {
            return !query || (entry.title + ' ' + entry.text + ' ' + entry.url).toLowerCase().indexOf(query) !== -1;
        }).slice(0, 24);
        if (!entries.length) {
            results.innerHTML = '<div class="search-empty">' + (index === null ? 'Loading the index…' : 'No matches. Try a broader term.') + '</div>';
            return;
        }
        entries.forEach(function (entry) {
            var link = document.createElement('a');
            link.className = 'search-result';
            link.href = entry.url;
            var strong = document.createElement('strong');
            strong.textContent = entry.title;
            var span = document.createElement('span');
            span.textContent = entry.text;
            link.appendChild(strong);
            link.appendChild(span);
            results.appendChild(link);
        });
    }
    document.querySelectorAll('[data-search-open]').forEach(function (button) { button.addEventListener('click', openSearch); });
    document.querySelectorAll('[data-search-close]').forEach(function (button) { button.addEventListener('click', closeSearch); });
    if (input) input.addEventListener('input', function () { render(input.value); });
    if (overlay) overlay.addEventListener('click', function (event) { if (event.target === overlay) closeSearch(); });
    document.addEventListener('keydown', function (event) {
        if (event.key === 'Escape') { closeSearch(); if (nav) nav.classList.remove('is-open'); }
        if ((event.metaKey || event.ctrlKey) && event.key.toLowerCase() === 'k') { event.preventDefault(); openSearch(); }
    });

    // Copy buttons
    document.querySelectorAll('[data-copy]').forEach(function (button) {
        button.addEventListener('click', function () {
            var value = button.getAttribute('data-copy');
            if (navigator.clipboard) {
                navigator.clipboard.writeText(value).then(function () {
                    var original = button.textContent;
                    button.textContent = 'Copied';
                    setTimeout(function () { button.textContent = original; }, 1400);
                });
            }
        });
    });
})();
