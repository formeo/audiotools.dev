// Support: the dialog on every page, and the same address on /donate/ (and /zh/donate/, /es/donate/).
// The dialog opens from the footer's "Support the project" link (which goes to /donate/ without JavaScript) and from
// the button after a result (support.js calls window.openDonate). On /donate/ the page itself shows the address:
// its [data-donate-address] is filled in and its [data-donate-copy] button copies it.
// The address lives only in /donate.json; the QR in /img/usdt-trc20-qr.png is made from it (tests/test_donate.py
// checks that they match). Nothing here loads anything from another site.
// Events: donate_modal_open, donate_address_copy and donate_click (Boosty), each with method and place
// (footer, success_screen or donate_page).
(function () {
    const BOOSTY = 'https://boosty.to/formeo';
    const lang = document.documentElement.lang;
    const T = lang.startsWith('zh') ? {
        title: '支持 AudioTools.dev',
        sub: '工具保持免费，无需上传、无需注册。用 USDT 打赏可以帮助它继续免费。',
        qr: 'USDT（TRC20）地址二维码',
        net: 'TRON（TRC20）网络上的 USDT',
        copy: '复制地址', copied: '已复制',
        warn: '请仅通过 TRON（TRC20）网络发送 USDT，发送其他币种或网络的资产将无法找回。',
        card: '想用银行卡支付？', boosty: '在 Boosty 上支持',
        note: '捐赠为自愿行为，不提供任何商品或服务。',
        later: '以后再说', close: '关闭',
        failed: '无法加载地址，请刷新页面后再试。',
    } : lang.startsWith('es') ? {
        title: 'Apoya AudioTools.dev',
        sub: 'Las herramientas siguen siendo gratuitas, sin subir archivos y sin registro. Una propina en USDT ayuda a que sigan así.',
        qr: 'Código QR de la dirección USDT (TRC20)',
        net: 'USDT en TRON (TRC20)',
        copy: 'Copiar dirección', copied: 'Copiada',
        warn: 'Envía solo USDT en la red TRON (TRC20). Otras monedas o redes enviadas a esta dirección se pierden.',
        card: '¿Pagas con tarjeta?', boosty: 'Apoyar en Boosty',
        note: 'Las donaciones son voluntarias. No se entrega ningún bien ni servicio a cambio.',
        later: 'Quizá más tarde', close: 'Cerrar',
        failed: 'No se pudo cargar la dirección. Recarga la página e inténtalo de nuevo.',
    } : {
        title: 'Support AudioTools.dev',
        sub: 'The tools stay free, with no uploads and no sign-up. A tip in USDT helps keep them that way.',
        qr: 'QR code of the USDT (TRC20) address',
        net: 'USDT on TRON (TRC20)',
        copy: 'Copy address', copied: 'Copied',
        warn: 'Send only USDT on the TRON (TRC20) network. Other coins or networks sent to this address are lost.',
        card: 'Paying by card?', boosty: 'Support on Boosty',
        note: 'Donations are voluntary. No goods or services are given in return.',
        later: 'Maybe later', close: 'Close',
        failed: 'Could not load the address. Reload the page and try again.',
    };
    const track = (name, params) => { if (typeof gtag === 'function') gtag('event', name, params); };
    const el = (tag, cls, text) => { const e = document.createElement(tag); if (cls) e.className = cls; if (text) e.textContent = text; return e; };

    let addressPromise = null;
    const getAddress = () => addressPromise || (addressPromise = fetch('/donate.json').then((r) => r.json()).then((d) => d.usdt_trc20));

    // Fill an address element and wire its Copy button; placeOf() names the place for the event, at click time
    function showAddress(addrEl, btn, placeOf) {
        btn.addEventListener('click', () => copy(btn, placeOf()));
        getAddress().then((a) => { addrEl.textContent = a; btn.hidden = false; },
                          () => { addrEl.textContent = T.failed; btn.hidden = true; addressPromise = null; });
    }

    async function copy(btn, place) {
        let address;
        try { address = await getAddress(); } catch (e) { return; }
        try {
            await navigator.clipboard.writeText(address);
        } catch (e) {   // older browsers, or no permission: a selected textarea and the copy command
            const t = el('textarea');
            t.value = address;
            t.setAttribute('readonly', '');
            t.style.cssText = 'position:fixed;opacity:0';
            btn.parentNode.append(t);
            t.select();
            document.execCommand('copy');
            t.remove();
        }
        track('donate_address_copy', { method: 'usdt_trc20', place });
        btn.textContent = T.copied;
        clearTimeout(btn.timer);
        btn.timer = setTimeout(() => { btn.textContent = T.copy; }, 2000);
    }

    // ---- the dialog
    let dialog = null, place = 'footer', opener = null;

    function build() {
        dialog = el('dialog', 'donate');
        dialog.setAttribute('aria-labelledby', 'donate-title');
        const box = el('div', 'donate-box');
        const head = el('div', 'donate-head');
        const titles = el('div');
        const h = el('h2', null, T.title); h.id = 'donate-title';
        titles.append(h, el('p', 'donate-sub', T.sub));
        const x = el('button', 'donate-x');
        x.type = 'button';
        x.setAttribute('aria-label', T.close);
        x.innerHTML = '<svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 3l10 10M13 3L3 13" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>';
        x.addEventListener('click', () => dialog.close());
        head.append(titles, x);

        const pay = el('div', 'donate-pay');
        const img = el('img', 'donate-qr');
        img.src = '/img/usdt-trc20-qr.png'; img.width = 185; img.height = 185; img.alt = T.qr;
        const col = el('div', 'donate-col');
        const addrEl = el('code', 'donate-addr', '…');
        const copyBtn = el('button', 'donate-copy', T.copy);
        copyBtn.type = 'button';
        copyBtn.autofocus = true;
        col.append(el('div', 'donate-net', T.net), addrEl, copyBtn);
        pay.append(img, col);
        showAddress(addrEl, copyBtn, () => place);   // the place the dialog was opened from

        const card = el('p', 'donate-card', T.card + ' ');
        const a = el('a', null, T.boosty);
        a.href = BOOSTY; a.rel = 'noopener'; a.target = '_blank';
        a.addEventListener('click', () => track('donate_click', { method: 'boosty', place }));
        card.append(a);

        const foot = el('div', 'donate-foot');
        const later = el('button', 'donate-later', T.later);
        later.type = 'button';
        later.addEventListener('click', () => dialog.close());
        foot.append(el('p', 'donate-note', T.note), later);

        box.append(head, pay, el('p', 'donate-warn', T.warn), card, foot);
        dialog.append(box);
        // a click on the dimmed backdrop lands on the dialog itself, outside its box
        dialog.addEventListener('click', (e) => { if (e.target === dialog) dialog.close(); });
        dialog.addEventListener('close', () => { if (opener && opener.isConnected) opener.focus(); });
        document.body.append(dialog);
    }

    // place: 'footer' or 'success_screen'
    window.openDonate = function (where) {
        if (!dialog) build();
        if (dialog.open) return;
        place = where;
        opener = document.activeElement;
        dialog.showModal();
        track('donate_modal_open', { method: 'usdt_trc20', place });
    };

    // ---- /donate/: the address on the page itself
    const pageAddr = document.querySelector('[data-donate-address]');
    if (pageAddr) {
        const btn = document.querySelector('[data-donate-copy]');
        showAddress(pageAddr, btn, () => 'donate_page');
        document.querySelectorAll('a[data-donate-boosty]').forEach((a) =>
            a.addEventListener('click', () => track('donate_click', { method: 'boosty', place: 'donate_page' })));
    }

    document.addEventListener('click', (e) => {
        const a = e.target.closest && e.target.closest('.at-footer .at-support');
        if (!a) return;
        if (pageAddr) {   // already on the support page: show its address instead of a dialog over it
            e.preventDefault();
            pageAddr.scrollIntoView({ behavior: 'smooth', block: 'center' });
            document.querySelector('[data-donate-copy]').focus({ preventScroll: true });
            return;
        }
        if (!window.HTMLDialogElement) return;   // no <dialog>: the link opens /donate/
        e.preventDefault();
        window.openDonate('footer');
    });
})();
