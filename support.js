// Shared by tool pages: GA4 events + a support line shown after a successful result, once a session; its button
// opens the support dialog (/donate.js).
// Events carry only tool names, how the user got to the tool and link placement — never file names, file content or typed text.
(function () {
    const track = (name, params) => { if (typeof gtag === 'function') gtag('event', name, params); };

    // Call when a tool has successfully produced its result.
    // The support line is inserted right after `anchor`, once a session (not again on the next tool).
    // via: how the user got here with this file ('assistant' / 'next', set by assistant.js) or 'direct'.
    window.toolSuccess = function (tool, anchor) {
        let via = 'direct';
        try { via = sessionStorage.getItem('at_via:' + location.pathname) || 'direct'; } catch (e) { /* private mode */ }
        track('file_processed', { tool, via });
        document.dispatchEvent(new CustomEvent('at:processed', { detail: { tool } }));
        if (!anchor || document.getElementById('support-cta') || !window.openDonate) return;
        try { if (sessionStorage.getItem('at_support_shown')) return; sessionStorage.setItem('at_support_shown', '1'); } catch (e) { /* private mode */ }
        const lang = document.documentElement.lang;
        const zh = lang.startsWith('zh'), es = lang.startsWith('es');
        const el = document.createElement('div');
        el.id = 'support-cta';
        el.className = 'at-support-box';
        el.innerHTML = '<svg width="34" height="24" viewBox="0 0 28 20" fill="none" aria-hidden="true"><path class="g-acc" d="M1 10h4l2-7 3 14 3-11 3 8 2-4h9" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
            + '<p>' + (zh ? '这个工具帮到你了吗？AudioTools.dev 免费且由一个人开发，欢迎支持。'
                          : es ? '¿Te ha ahorrado tiempo? AudioTools.dev es gratuito y lo desarrolla una sola persona; puedes apoyarlo.'
                          : 'Did this save you time? AudioTools.dev is free and made by one person — you can support it.') + '</p>'
            + '<button type="button">' + (zh ? '支持' : es ? 'Apoyar' : 'Support') + '</button>';
        el.querySelector('button').addEventListener('click', () => window.openDonate('success_screen'));
        anchor.after(el);
    };

    // While a dropped file is being read (decoding a long one takes seconds), its drop zone says so.
    window.readingFile = function (zone, on) {
        if (!zone) return;
        zone.dataset.reading = document.documentElement.lang.startsWith('zh') ? '正在读取文件…' : document.documentElement.lang.startsWith('es') ? 'Leyendo el archivo…' : 'Reading the file…';
        zone.classList.toggle('reading', on);
        zone.setAttribute('aria-busy', on ? 'true' : 'false');
    };
})();
