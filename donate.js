// Support dialog: USDT on TRON (TRC20), with Boosty for paying by card. On every page.
// Opened by the footer's "Support the project" link (which still goes to Boosty without JavaScript) and by the
// button after a result (support.js calls window.openDonate). The address lives only in /donate.json; the QR in
// /img/usdt-trc20-qr.png is made from it (tests/test_donate.py checks that they match). Nothing here loads anything
// from another site. Events: donate_modal_open, donate_address_copy and donate_click (Boosty), each with method and
// place.
(function () {
    const BOOSTY = 'https://boosty.to/formeo';
    const zh = document.documentElement.lang.startsWith('zh');
    const T = zh ? {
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

    let dialog = null, addrEl = null, copyBtn = null, place = 'footer', opener = null, address = null;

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
        addrEl = el('code', 'donate-addr', '…');
        copyBtn = el('button', 'donate-copy', T.copy);
        copyBtn.type = 'button';
        copyBtn.autofocus = true;
        copyBtn.addEventListener('click', copy);
        col.append(el('div', 'donate-net', T.net), addrEl, copyBtn);
        pay.append(img, col);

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

    async function loadAddress() {
        if (address) return;
        try {
            address = (await (await fetch('/donate.json')).json()).usdt_trc20;
            addrEl.textContent = address;
        } catch (e) {
            addrEl.textContent = T.failed;
            copyBtn.hidden = true;
        }
    }

    async function copy() {
        if (!address) return;
        try {
            await navigator.clipboard.writeText(address);
        } catch (e) {   // older browsers, or no permission: a selected textarea and the copy command
            const t = el('textarea');
            t.value = address;
            t.setAttribute('readonly', '');
            t.style.cssText = 'position:fixed;opacity:0';
            dialog.append(t);
            t.select();
            document.execCommand('copy');
            t.remove();
        }
        track('donate_address_copy', { method: 'usdt_trc20', place });
        copyBtn.textContent = T.copied;
        clearTimeout(copy.timer);
        copy.timer = setTimeout(() => { copyBtn.textContent = T.copy; }, 2000);
    }

    // place: 'footer' or 'success_screen'
    window.openDonate = function (where) {
        if (!dialog) build();
        if (dialog.open) return;
        place = where;
        opener = document.activeElement;
        loadAddress();
        dialog.showModal();
        track('donate_modal_open', { method: 'usdt_trc20', place });
    };

    document.addEventListener('click', (e) => {
        const a = e.target.closest && e.target.closest('.at-footer .at-support');
        if (!a || !window.HTMLDialogElement) return;   // no <dialog> support: the link goes to Boosty as before
        e.preventDefault();
        window.openDonate('footer');
    });
})();
