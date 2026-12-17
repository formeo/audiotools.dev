// "Drop a file or say what you need" helper (home pages), "continue with this file" (tool pages),
// and the hand-off of the file (and settings like "compress to 10 MB") to the next tool page.
// Everything stays in the browser: the file is analyzed with Web Audio and passed to the tool
// through IndexedDB, which is cleared as soon as the tool picks it up.
(function () {
    const ZH = document.documentElement.lang.startsWith('zh');
    const ES = document.documentElement.lang.startsWith('es');
    const T = (en, zh, es) => (ZH ? zh : ES ? (es || en) : en);
    const track = (name, params) => { if (typeof gtag === 'function') gtag('event', name, params); };

    // ---------- settings in plain words (EN / RU / ZH): "compress to 10 MB", "keep the first 30 s", "1.5x faster" ----------
    const num = (v) => parseFloat(v.replace(',', '.'));
    const has = (q, words) => words.some((w) => q.includes(w));
    const N = '(\\d+(?:[.,]\\d+)?)';
    const TIME = '(\\d+:\\d{1,2}(?:[.,]\\d+)?|\\d+(?:[.,]\\d+)?)\\s*(min|minutos|мин|分钟|分|s|sec|seg|segundos|с|сек|秒)?';
    const sec = (v, unit) => (v.includes(':') ? +v.split(':')[0] * 60 + num(v.split(':')[1]) : num(v) * (/^(min|мин|分)/.test(unit || '') ? 60 : 1));
    const clock = (t) => Math.floor(t / 60) + ':' + String(Math.round(t % 60)).padStart(2, '0');
    const FMT = { mp3: 'mp3', m4a: 'm4a', aac: 'm4a', wav: 'wav', flac: 'flac' };

    // → { tool: settings } for every setting found in the request
    function parseSettings(q) {
        q = q.toLowerCase();
        const out = {};
        let m;
        const louder = has(q, ['louder', 'boost', 'volume', 'amplif', 'aument', 'volumen', 'subir', 'громч', 'громк', 'усил', '大声', '音量', '放大', '增强']);
        const faster = has(q, ['faster', 'speed up', 'aceler', 'rápid', 'rapid', 'быстр', 'ускор', '快', '加速']);
        const slower = has(q, ['slower', 'slow down', 'ralent', 'lento', 'lenta', 'медлен', 'замедл', '慢', '减速']);
        const times = q.match(new RegExp(N + '\\s*(x|х|×|раза?|倍)(?![a-zа-я])'));
        const pct = q.match(/(\d+)\s*%/);
        // size or bitrate → compressor (or converter, if a target format is named)
        if ((m = q.match(new RegExp(N + '\\s*(mb|мб|мегабайт|兆)')))) out['audio-compressor'] = { targetMB: num(m[1]) };
        const kb = q.match(/(\d{2,3})\s*(kbps|kb\/s|кбит|кбпс|k)(?![a-zа-я])/);
        const to = q.match(/(?:\bto\b|\binto\b|\ba\b|\ben\b|(?:^|\s)в\s|转成|转为|转换为|转换成|转)\s*(mp3|m4a|aac|wav|flac)/);
        const speechFile = has(q, ['text to mp3', 'text to wav', 'speech to mp3', 'voice to mp3', 'save text to speech', 'text to audio file',
            'текст в mp3', 'озвучка в mp3', 'скачать озвуч', 'сохранить озвуч', 'сохранить речь', '文字转mp3', '文字转 mp3', '语音转mp3', '语音转 mp3', '下载语音', '保存语音', 'texto a mp3', 'texto a wav']);
        if (to && !speechFile) out.converter = { format: FMT[to[1]], ...(kb && { bitrate: +kb[1] }) };
        else if (kb) out['audio-compressor'] = { ...out['audio-compressor'], bitrate: +kb[1] };
        // volume
        if (has(q, ['normaliz', 'нормализ', '标准化'])) out['volume-booster'] = { normalize: true };
        else if (louder) {
            let gain = null;
            if ((m = q.match(/\+?(\d+(?:[.,]\d+)?)\s*(db|дб|分贝)/))) gain = 100 * Math.pow(10, num(m[1]) / 20);
            else if (pct) gain = +pct[1] > 100 ? +pct[1] : 100 + +pct[1];
            else if (times) gain = 100 * num(times[1]);
            if (gain) out['volume-booster'] = { gain: Math.min(500, Math.round(gain / 5) * 5) };
        }
        // speed
        if (!louder && times && (faster || slower || has(q, ['speed', 'скорост', '速度', '倍速']))) {
            const v = num(times[1]);
            out['audio-speed-changer'] = { speed: slower && v > 1 ? 1 / v : v };
        } else if (!louder && pct && (faster || slower)) out['audio-speed-changer'] = { speed: faster ? 1 + pct[1] / 100 : 1 - pct[1] / 100 };
        else if (!louder && (faster || slower) && (m = q.match(new RegExp('(?:到|至|\\bto\\b|до|^|\\s)\\s*' + N + '(?![\\d.,:]|\\s*(?:%|mb|мб|k|s|с|сек|秒|分|min|мин|db|дб))')))) {
            const v = num(m[1]);   // a bare number after "slow down / faster": 0.25–4, as the speed changer takes
            if (v >= 0.25 && v <= 4 && v !== 1) out['audio-speed-changer'] = { speed: slower && v > 1 ? 1 / v : v };
        }
        // trim
        const remove = has(q, ['remove', 'delete', 'cut off', 'drop', 'quita', 'elimina', 'borra', 'corta', 'убер', 'убра', 'удал', 'отрез', 'отреж', 'обрез', 'обреж', '去掉', '删除', '删掉', '剪掉']);
        if ((m = q.match(new RegExp('(?:from|de|desde|от|(?:^|\\s)с|从)\\s*' + TIME + '\\s*(?:to|a|hasta|до|по|-|–|到|至)\\s*' + TIME)))) out['audio-trimmer'] = { start: sec(m[1], m[2]), end: sec(m[3], m[4] || m[2]) };
        else if ((m = q.match(new RegExp('(?:first|primer\\S*|перв\\S*|前)\\s*' + TIME)))) out['audio-trimmer'] = remove ? { start: sec(m[1], m[2]) } : { start: 0, end: sec(m[1], m[2]) };
        else if ((m = q.match(new RegExp('(?:last|últim\\S*|ultim\\S*|последн\\S*|最后|后)\\s*' + TIME)))) out['audio-trimmer'] = remove ? { cutEnd: sec(m[1], m[2]) } : { fromEnd: sec(m[1], m[2]) };
        return out;
    }

    // [start, end] in seconds for a trim setting on a recording of `d` seconds
    function trimRange(t, d) {
        if (t.fromEnd != null) return [Math.max(0, d - t.fromEnd), d];
        if (t.cutEnd != null) return [0, Math.max(0, d - t.cutEnd)];
        return [Math.min(t.start || 0, d), Math.min(t.end != null ? t.end : d, d)];
    }
    const RATES = [64, 128, 192, 256, 320];
    const bitrateFor = (mb, d) => mb * 8 * 1048576 / d / 1000 * 0.97;   // kbps that fits `mb` (3% for headers)
    const pickRate = (kbps, options = RATES) => options.filter((r) => r <= kbps).pop() || options[0];

    // Short description of a setting, concrete when the recording length is known
    function describe(tool, st, d) {
        if (tool === 'audio-compressor') {
            if (st.targetMB && d) { const r = pickRate(bitrateFor(st.targetMB, d)); return T(`≤ ${st.targetMB} MB → MP3 at ${r} kbps (≈ ${(r * 1000 / 8 * d / 1048576).toFixed(1)} MB)`, `≤ ${st.targetMB} MB → MP3 ${r} kbps（约 ${(r * 1000 / 8 * d / 1048576).toFixed(1)} MB）`, `≤ ${st.targetMB} MB → MP3 a ${r} kbps (≈ ${(r * 1000 / 8 * d / 1048576).toFixed(1)} MB)`); }
            if (st.targetMB) return T(`Make it ${st.targetMB} MB or smaller`, `压缩到 ${st.targetMB} MB 以内`, `Reducir a ${st.targetMB} MB o menos`);
            return T(`MP3 at ${pickRate(st.bitrate)} kbps`, `MP3 ${pickRate(st.bitrate)} kbps`, `MP3 a ${pickRate(st.bitrate)} kbps`);
        }
        if (tool === 'converter') return T(`Convert to ${st.format.toUpperCase()}`, `转换为 ${st.format.toUpperCase()}`, `Convertir a ${st.format.toUpperCase()}`) + (st.bitrate ? ` · ${st.bitrate} kbps` : '');
        if (tool === 'volume-booster') return st.normalize ? T('Normalize the peak level', '将峰值标准化', 'Normalizar el nivel máximo')
            : T(`Volume ${st.gain}% (${st.gain > 100 ? '+' : ''}${(20 * Math.log10(st.gain / 100)).toFixed(1)} dB)`, `音量 ${st.gain}%（${st.gain > 100 ? '+' : ''}${(20 * Math.log10(st.gain / 100)).toFixed(1)} dB）`, `Volumen ${st.gain}% (${st.gain > 100 ? '+' : ''}${(20 * Math.log10(st.gain / 100)).toFixed(1)} dB)`);
        if (tool === 'audio-speed-changer') return T(`Speed ×${+st.speed.toFixed(2)}, pitch stays put`, `${+st.speed.toFixed(2)} 倍速，音调不变`, `Velocidad ×${+st.speed.toFixed(2)}, sin cambiar el tono`);
        if (tool === 'audio-trimmer') {
            if (d) { const [a, b] = trimRange(st, d); return T(`Keep ${clock(a)}–${clock(b)}`, `保留 ${clock(a)}–${clock(b)}`, `Conservar ${clock(a)}–${clock(b)}`); }
            if (st.fromEnd != null) return T(`Keep the last ${clock(st.fromEnd)}`, `保留最后 ${clock(st.fromEnd)}`, `Conservar los últimos ${clock(st.fromEnd)}`);
            if (st.cutEnd != null) return T(`Remove the last ${clock(st.cutEnd)}`, `去掉最后 ${clock(st.cutEnd)}`, `Quitar los últimos ${clock(st.cutEnd)}`);
            if (st.end == null) return T(`Remove the first ${clock(st.start)}`, `去掉前 ${clock(st.start)}`, `Quitar los primeros ${clock(st.start)}`);
            return T(`Keep ${clock(st.start)}–${clock(st.end)}`, `保留 ${clock(st.start)}–${clock(st.end)}`, `Conservar ${clock(st.start)}–${clock(st.end)}`);
        }
        return '';
    }

    // Tool pages: put the settings into the tool's own controls once it has loaded a file.
    // `buffer` is the decoded file each of these tools keeps in a top-level variable.
    const decoded = () => (typeof buffer !== 'undefined' && buffer) || null; // eslint-disable-line no-undef
    const shown = (id) => { const el = document.getElementById(id); return el && !el.classList.contains('hidden'); };
    function setControl(id, value, event) { const el = document.getElementById(id); el.value = value; el.dispatchEvent(new Event(event, { bubbles: true })); }
    const APPLY = {
        'converter': { ready: () => document.querySelector('#convertSection.show') && /Hz/.test(document.getElementById('fileMeta').textContent),
            run: (st) => {
                if (st.format) document.querySelector(`.format-chip[data-fmt="${st.format}"]`).click();
                if (st.bitrate) setControl('mp3Bitrate', pickRate(st.bitrate, [128, 192, 256, 320]), 'change');
            } },
        'audio-compressor': { ready: () => shown('panel') && decoded(),
            run: (st) => setControl('bitrate', pickRate(st.bitrate || bitrateFor(st.targetMB, decoded().duration)), 'change') },
        'audio-trimmer': { ready: () => shown('editor') && decoded(),
            run: (st) => {
                const [a, b] = trimRange(st, decoded().duration);
                const f = (t) => Math.floor(t / 60) + ':' + (t % 60).toFixed(2).padStart(5, '0');
                setControl('startTime', f(a), 'change');
                setControl('endTime', f(b), 'change');
            } },
        'audio-speed-changer': { ready: () => shown('panel') && decoded(), run: (st) => setControl('speed', st.speed, 'input') },
        'volume-booster': { ready: () => shown('panel') && decoded(),
            run: (st) => {
                document.querySelector(`.mode-btn[data-mode="${st.normalize ? 'normalize' : 'boost'}"]`).click();
                if (!st.normalize) setControl('gain', st.gain, 'input');
            } },
    };
    // Controls a setting lands in; compared when the file is processed to see if the user kept it.
    const SNAPSHOT = { 'converter': ['#mp3Bitrate', '.format-chip.active'], 'audio-compressor': ['#bitrate'],
        'audio-trimmer': ['#startTime', '#endTime'], 'audio-speed-changer': ['#speed'], 'volume-booster': ['#gain', '.mode-btn.active'] };
    const snapshot = (tool) => SNAPSHOT[tool].map((sel) => { const el = document.querySelector(sel); return el ? el.dataset.fmt || el.dataset.mode || el.value : ''; }).join('|');
    function applyWhenReady(settings) {
        const tool = location.pathname.replace(/^\/(?:zh|es)/, '').replace(/\//g, '');
        const a = APPLY[tool], st = settings && settings[tool];
        if (!a || !st) return;
        const timer = setInterval(() => {
            if (!a.ready()) return;
            clearInterval(timer);
            a.run(st);
            const applied = snapshot(tool);
            document.addEventListener('at:processed', () => track('settings_kept', { tool, kept: snapshot(tool) === applied ? 'yes' : 'no' }), { once: true });
        }, 250);
    }

    // ---------- hand-off store (one pending entry) ----------
    function store(mode, fn) {
        return new Promise((resolve, reject) => {
            const open = indexedDB.open('audiotools', 1);
            open.onupgradeneeded = () => open.result.createObjectStore('handoff');
            open.onerror = () => reject(open.error);
            open.onsuccess = () => {
                const tx = open.result.transaction('handoff', mode);
                const result = fn(tx.objectStore('handoff'));
                tx.oncomplete = () => resolve(result && result.result);
                tx.onerror = () => reject(tx.error);
            };
        });
    }
    // via: 'assistant' (home helper) or 'next' ("continue with this file"); reported with file_processed
    const putPending = (files, settings, via) => store('readwrite', (s) => s.put({ files, settings, via }, 'pending'));
    const takePending = () => store('readwrite', (s) => { const g = s.get('pending'); s.delete('pending'); return g; });

    // ---------- tool pages: "continue with this file" after a result ----------
    const ZH_PAGES = ['converter', 'volume-booster', 'text-to-speech', 'audio-joiner', 'audio-compressor',
        'audio-trimmer', 'audio-speed-changer', 'voice-to-text', 'vocal-remover', 'slowed-reverb', 'audio-mixer'];
    const ES_PAGES = ['converter', 'vocal-remover', 'text-to-speech'];
    const toolUrl = (tool) => ZH && ZH_PAGES.includes(tool) ? '/zh/' + tool + '/'
        : ES && ES_PAGES.includes(tool) ? '/es/' + tool + '/' : '/' + tool + '/';
    const NEXT = [['audio-compressor', 'Compress', '压缩', 'Comprimir'], ['audio-trimmer', 'Trim', '剪辑', 'Recortar'],
                  ['volume-booster', 'Boost volume', '增强音量', 'Aumentar volumen'], ['converter', 'Convert format', '转换格式', 'Convertir formato'],
                  ['audio-speed-changer', 'Change speed', '变速', 'Cambiar velocidad'], ['audio-joiner', 'Join with more', '合并', 'Unir con más']];
    // first: tools to offer before the usual order (e.g. the speed changer after the vocal remover)
    window.offerNext = function (tool, anchor, file, first = []) {
        const old = document.getElementById('next-actions');
        if (old) old.remove();
        const el = document.createElement('div');
        el.id = 'next-actions';
        el.className = 'next-actions';
        el.append(T('Continue with this file:', '继续处理此文件：', 'Continuar con este archivo:'));
        const order = [...first.map((t) => NEXT.find(([n]) => n === t)).filter(Boolean), ...NEXT.filter(([t]) => !first.includes(t))];
        order.filter(([t]) => t !== tool).slice(0, 3).forEach(([t, en, zh, es]) => {
            const a = document.createElement('a');
            a.href = toolUrl(t);
            a.textContent = T(en, zh, es);
            a.addEventListener('click', async (e) => {
                e.preventDefault();
                track('next_pick', { from: tool, tool: t });
                await putPending([file], null, 'next');
                location.href = a.href + '#from-assistant';
            });
            el.appendChild(a);
        });
        anchor.after(el);
    };

    // ---------- tool pages: pick up a file sent from the home page or another tool ----------
    const assistant = document.getElementById('assistant');
    if (!assistant) {
        if (location.hash !== '#from-assistant') return;
        history.replaceState(null, '', location.pathname + location.search);
        takePending().then((pending) => {
            const input = document.getElementById('fileInput') || document.getElementById('whisperFile');
            if (!pending || !input) return;
            try { sessionStorage.setItem('at_via:' + location.pathname, pending.via || 'assistant'); } catch (e) { /* private mode */ }
            applyWhenReady(pending.settings);   // also works if the user picks the file here
            const files = pending.files;
            if (!files || !files.length) return;
            const dt = new DataTransfer();
            files.forEach((f) => dt.items.add(f));
            input.files = dt.files;
            input.dispatchEvent(new Event('change', { bubbles: true }));
        });
        return;
    }

    // ---------- home page: suggestions ----------
    const TOOLS = {
        'converter': { url: toolUrl('converter'), name: T('Audio Converter', '音频转换器', 'Conversor de audio'),
            kw: ['convert', 'format', 'mp3', 'wav', 'flac', 'ogg', 'm4a', 'aac', 'webm', 'mp4', 'video', 'extract audio', 'audio from video', 'mp4 to mp3', 'to audio', 'extract sound', 'извлечь звук', '提取声音',
                 'конверт', 'формат', 'преобраз', 'видео', '转换', '格式', '视频', '提取音频', 'convertir', 'conversor', 'convierte', 'formato', 'extraer audio', 'audio de video', 'sonido de video', 'mp4 a mp3', 'pasar a mp3'] },
        'audio-compressor': { url: toolUrl('audio-compressor'), name: T('Audio Compressor', '音频压缩', 'Compresor de audio'),
            kw: ['compress', 'smaller', 'reduce', 'file size', 'shrink', 'bitrate', 'email', 'telegram', 'whatsapp', 'too big', 'too large', 'reduce size', 'discord', '太大', '发不出',
                 'сжать', 'уменьш', 'размер', 'меньше', 'битрейт', '压缩', '变小', '缩小', '大小', '体积', 'comprimir', 'comprime', 'reducir', 'más pequeño', 'mas pequeno', 'tamaño', 'archivo grande', 'pesa mucho', 'correo'] },
        'volume-booster': { url: toolUrl('volume-booster'), name: T('Volume Booster', '音量增强', 'Amplificador de volumen'),
            kw: ['quiet', 'louder', 'volume', 'boost', 'normalize', 'amplify', 'gain', 'too quiet', 'low volume', 'make louder', 'increase volume', '声音小', '太轻',
                 'тих', 'громк', 'громч', 'усил', 'нормализ', '音量', '声音太小', '太小声', '放大', '增强', '标准化', 'volumen', 'más alto', 'mas alto', 'subir volumen', 'aumentar', 'amplificar', 'normalizar', 'se oye bajo', 'audio bajo'] },
        'audio-trimmer': { url: toolUrl('audio-trimmer'), name: T('Audio Trimmer', '音频剪辑', 'Recortar audio'),
            kw: ['trim', 'cut', 'crop', 'shorten', 'ringtone', 'clip', 'remove the start', 'remove the end', 'split', 'cut out', 'slice',
                 'обрез', 'обреж', 'вырез', 'отрез', 'отреж', 'рингтон', 'укорот', '剪辑', '裁剪', '剪切', '铃声', '截取', 'recortar', 'cortar', 'recorte', 'fragmento', 'trozo', 'tono de llamada', 'dividir'] },
        'audio-joiner': { url: toolUrl('audio-joiner'), name: T('Audio Joiner', '音频合并', 'Unir audio'),
            kw: ['join', 'merge', 'combine', 'concatenate', 'several files', 'multiple files', 'joiner', 'merge songs', 'combine songs', '拼成', '合成一个',
                 'склеить', 'склей', 'объедин', 'соедин', 'несколько', '合并', '拼接', '连接', '多个', 'unir', 'combinar', 'fusionar', 'juntar', 'varios archivos', 'varias canciones'] },
        'audio-mixer': { url: toolUrl('audio-mixer'), name: T('Audio Mixer', '音频混音', 'Mezclar audio'),
            kw: ['overlay', 'overlap', 'mixer', 'mix audio', 'mix two', 'mix songs', 'mix tracks', 'at the same time', 'on top of', 'background music', 'voice over music', 'music under', 'layer audio', 'layering',
                 'наложить', 'наложи', 'микш', 'смикшир', 'фоновую музыку', 'фоновой музык', 'музыку на фон', 'одновременно', '混音', '叠加', '背景音乐', '配乐', '同时播放', 'mezclar', 'superponer', 'música de fondo', 'musica de fondo', 'al mismo tiempo'] },
        'audio-speed-changer': { url: toolUrl('audio-speed-changer'), name: T('Speed Changer', '音频变速', 'Cambiador de velocidad'),
            kw: ['speed', 'slow down', 'speed up', 'faster', 'slower', 'tempo', 'playback speed', 'slowmo', '不变调',
                 'скорост', 'замедл', 'ускор', 'темп', '速度', '变速', '放慢', '加快', '加速', '减速', 'velocidad', 'acelerar', 'ralentizar', 'más rápido', 'mas rapido', 'más lento', 'mas lento', 'ralenti'] },
        'slowed-reverb': { url: toolUrl('slowed-reverb'), name: T('Slowed + Reverb', '慢速混响', 'Slowed + Reverb'),
            kw: ['slowed', 'reverb', 'nightcore', 'sped up', 'echo', 'tiktok', 'lofi', 'lo-fi', 'dreamy', 'daycore', 'vaporwave', 'aesthetic',
                 'реверб', 'эхо', 'замедленн', 'найткор', 'тикток', '混响', '慢速', '降速', '回声', '抖音', '加速版', 'reverberancia', 'eco', 'versión lenta', 'version lenta', 'acelerada'] },
        'voice-to-text': { url: toolUrl('voice-to-text'), name: T('Voice to Text', '语音转文字', 'Voz a texto'),
            kw: ['transcri', 'to text', 'subtitle', 'speech to text', 'dictat', 'voice message', 'lecture', 'interview', 'speech recognition', 'voice to text', 'stt', 'meeting notes', '识别', '会议记录',
                 'расшифр', 'в текст', 'субтитр', 'голосов', 'лекци', 'диктов', '转文字', '转录', '字幕', '语音转', '听写', 'voz a texto', 'dictado', 'subtítulos', 'subtitulos', 'reconocimiento de voz', 'mensaje de voz', 'reunión', 'entrevista', 'notas de voz'] },
        'vocal-remover': { url: toolUrl('vocal-remover'), name: T('Vocal Remover', '人声消除', 'Quitar voz'),
            kw: ['vocal', 'karaoke', 'instrumental', 'acapella', 'a cappella', 'backing track', 'remove voice', 'remove the voice', 'remove singer', 'remove vocals', 'voice remover', 'isolate vocals', 'moises', 'lalal', '提取伴奏', '消除人声',
                 'минус', 'вокал', 'караоке', 'убрать голос', 'без голоса', '伴奏', '人声', '去人声', '消音', '卡拉ok', 'ktv', 'vocales', 'a capela', 'quitar voz', 'quitar la voz', 'eliminar voz', 'eliminar voces', 'sin voz', 'extraer voz', 'separar voz', 'pista de acompañamiento', 'eliminador de voces'] },
        'text-to-mp3': { url: toolUrl('text-to-mp3'), name: T('Text to MP3', '英文文字转 MP3', 'Texto inglés a MP3'),
            kw: ['text to mp3', 'text to wav', 'speech to mp3', 'voice to mp3', 'tts mp3', 'download speech', 'save speech', 'download narration', 'save narration', 'download my narration', 'save my narration', 'download voiceover', 'download voice over', 'voiceover file', 'voiceover mp3', 'voice over mp3', 'save text to speech', 'text to audio file', 'save voice as wav',
                 'текст в mp3', 'озвучка в mp3', 'скачать озвуч', 'сохранить озвуч', 'сохранить речь', '文字转mp3', '文字转 mp3', '语音转mp3', '语音转 mp3', '下载语音', '保存语音', '英文配音', 'texto a mp3', 'texto a wav', 'descargar voz', 'guardar voz'] },
        'text-to-speech': { url: toolUrl('text-to-speech'), name: T('Text to Speech', '文字转语音', 'Texto a voz'),
            kw: ['text to speech', 'read aloud', 'read this aloud', 'read this text', 'tts', 'voice over', 'narrat', 'speak', 'text to voice', 'read text', 'voice generator', 'text to audio', '文字朗读', '读文字',
                 'озвуч', 'вслух', 'синтез речи', 'прочитать', '朗读', '配音', '文字转语音', '语音合成', 'texto a voz', 'voz alta', 'leer en voz alta', 'leer texto', 'locución', 'locucion', 'narrar', 'síntesis de voz', 'sintesis de voz', 'texto a audio'] },
    };

    const input = document.getElementById('assistantText');
    const fileInput = document.getElementById('assistantFile');
    const results = document.getElementById('assistantResults');
    let files = null;            // files dropped on the helper, handed to the picked tool
    let fileInfo = null;         // { duration, text, items } of the dropped file
    const used = {};
    let noMatchTimer;
    let semanticPromise;
    let queryVersion = 0;

    function render(items, method, message) {
        clearTimeout(noMatchTimer);
        results.innerHTML = '';
        if (message) {
            const p = document.createElement('p');
            p.className = 'assistant-msg';
            p.textContent = message;
            results.appendChild(p);
        }
        items.forEach(({ tool, why, settings }, i) => {
            const a = document.createElement('a');
            a.className = 'assistant-pick';
            a.href = TOOLS[tool].url;
            a.innerHTML = '<b></b><span></span>';
            a.querySelector('b').textContent = TOOLS[tool].name;
            a.querySelector('span').textContent = why;
            a.addEventListener('click', async (e) => {
                track('assistant_pick', { tool, method, rank: i + 1, with_settings: settings ? 'yes' : 'no' });
                if (!files && !settings) return;
                e.preventDefault();
                await putPending(files || [], settings ? { [tool]: settings } : null, 'assistant');
                location.href = a.href + '#from-assistant';
            });
            results.appendChild(a);
        });
        if (items.length && !used[method]) { used[method] = true; track('assistant_used', { method }); }
    }

    // --- text: keyword match, longer matches weigh more ("text to speech" beats "to text");
    // a Chinese character carries about a word, so it counts 3x (变小 beats mp3)
    const weight = (k) => k.length * (/[\u4e00-\u9fff]/.test(k) ? 3 : 1);
    function suggestByText(q) {
        const method = files ? 'file' : 'text';
        const message = fileInfo && fileInfo.text;
        const found = parseSettings(q);
        q = q.toLowerCase();
        const scored = Object.entries(TOOLS)
            .map(([tool, t]) => [tool, t.kw.filter((k) => q.includes(k)).reduce((s, k) => s + weight(k), 0) + (found[tool] ? 1000 : 0)])
            .filter(([, score]) => score > 0)
            .sort((a, b) => b[1] - a[1])
            .slice(0, 3);
        if (!scored.length) {
            semanticSuggest(q, method, message, queryVersion);
            return;
        }
        render(scored.map(([tool]) => (found[tool]
            ? { tool, settings: found[tool], why: describe(tool, found[tool], fileInfo && fileInfo.duration) }
            : { tool, why: tool === 'vocal-remover' ? VOCAL_ADVICE : WHY[tool] })), method, message);
    }

    const VOCAL_ADVICE = T(
        'Start with Fast: you get the instrumental and vocals separately. Still hear singing? Try Cleaner on a computer. Reverb or backing vocals may remain; long songs are easier on a computer.',
        '先用 Fast：会分别得到伴奏和人声。仍有歌声？可在电脑上尝试 Cleaner。混响或伴唱可能残留；长歌曲也更适合在电脑上处理。',
        'Empieza con Rápido: obtendrás la instrumental y la voz por separado. ¿Todavía se oye el cantante? Prueba Más limpio en un ordenador. Puede quedar reverberación o algún coro; las canciones largas se procesan mejor en un ordenador.'
    );
    // Do not load a model for unrelated chit-chat. Audio-specific unsupported tasks
    // still reach the model, whose "unsupported" class can reject them.
    const AUDIO_DOMAIN = /audio|song|music|track|record|sound|voice|listen|hear|play|podcast|lecture|interview|narrat|speech|speaker|discussion|conversation|dialogue|article|document|essay|paragraph|story|page|sing|chorus|verse|band|instrument|melody|memo|clip|file|mp3|wav|аудио|песн|музык|трек|запис|звук|голос|слуша|слыш|воспроиз|подкаст|лекци|интервью|диктор|речь|спикер|обсужден|бесед|разговор|диалог|стать|документ|сочинен|абзац|рассказ|страниц|петь|пение|пою|куплет|припев|групп|инструмент|мелод|заметк|файл|клип|音频|音乐|歌曲|录音|声音|语音|听|播放|播客|讲座|采访|旁白|讲话|说话|讨论|对话|文章|文档|段落|故事|页面|唱|主歌|副歌|乐队|乐器|旋律|文件|影片|视频/;

    function showNoMatch(method, message) {
        render([], method, [message, T('Not sure what you need — try other words, or pick a tool below.',
                                       '没太明白您的需求——换个说法试试，或直接在下方选择工具。', 'No entiendo bien qué necesitas. Prueba con otras palabras o elige una herramienta abajo.')].filter(Boolean).join(' · '));
        // counted once per visit, after typing settles; the text itself is never sent
        noMatchTimer = setTimeout(() => { if (!used.nomatch) { used.nomatch = true; track('assistant_nomatch', { method }); } }, 1500);
    }

    function loadSemantic() {
        if (semanticPromise) return semanticPromise;
        semanticPromise = new Promise((resolve) => {
            const script = document.createElement('script');
            let settled = false;
            const finish = (classify) => {
                if (settled) return;
                settled = true;
                clearTimeout(timeout);
                resolve(classify);
            };
            script.onload = () => finish(typeof window.assistantClassify === 'function' ? window.assistantClassify : null);
            script.onerror = () => finish(null);
            const timeout = setTimeout(() => finish(null), 5000);
            script.src = '/assistant-model.js';
            script.async = true;
            document.head.appendChild(script);
        });
        return semanticPromise;
    }

    async function semanticSuggest(q, method, message, version) {
        if (!AUDIO_DOMAIN.test(q)) {
            showNoMatch(method, message);
            return;
        }
        render([], method, [message, T('Checking a broader match…', '正在尝试理解其他说法…', 'Buscando una coincidencia más amplia…')].filter(Boolean).join(' · '));
        const classify = await loadSemantic();
        if (version !== queryVersion) return;   // a newer query already owns the results
        if (!classify) {
            showNoMatch(method, message);
            return;
        }
        const [best, second] = classify(q);
        if (best.tool === 'unsupported' || best.probability < 0.80 || best.probability - second.probability < 0.15) {
            showNoMatch(method, message);
            if (!used.semanticEvent) { used.semanticEvent = true; track('assistant_semantic', { outcome: 'nomatch' }); }
            return;
        }
        render([{ tool: best.tool, why: best.tool === 'vocal-remover' ? VOCAL_ADVICE : WHY[best.tool] }],
               'semantic', [message, T('Closest match — check that it fits:', '最接近的工具——请确认是否符合需求：', 'Coincidencia más cercana; comprueba que se ajusta:')].filter(Boolean).join(' · '));
        if (!used.semanticEvent) { used.semanticEvent = true; track('assistant_semantic', { outcome: 'match' }); }
    }
    const WHY = {
        'converter': T('MP3, M4A, WAV or FLAC, also from video', '转换为 MP3、M4A、WAV 或 FLAC，也可从视频提取', 'MP3, M4A, WAV o FLAC, también desde video'),
        'audio-compressor': T('Make the file smaller (MP3, choose the bitrate)', '减小文件体积（MP3，可选码率）', 'Reduce el archivo (MP3, con tasa de bits a elegir)'),
        'volume-booster': T('Make a quiet recording louder or normalize it', '提高音量或标准化', 'Aumenta el volumen o normaliza la grabación'),
        'audio-trimmer': T('Cut out the part you need', '剪出需要的片段', 'Recorta la parte que necesitas'),
        'audio-joiner': T('Merge several files into one', '将多个文件合并为一个', 'Une varios archivos en uno'),
        'audio-mixer': T('Play files at the same time, such as a voice over music', '让多个文件同时播放，例如人声配背景音乐', 'Reproduce archivos a la vez, como una voz sobre música'),
        'audio-speed-changer': T('Slow down or speed up without changing pitch', '变速不变调', 'Acelera o ralentiza sin cambiar el tono'),
        'voice-to-text': T('Turn speech into text — Private mode runs Whisper on your device', '语音转文字——隐私模式在本机运行 Whisper', 'Convierte voz en texto; el modo privado ejecuta Whisper en tu dispositivo'),
        'text-to-mp3': T('Generate an English voiceover and download MP3 or WAV, without uploading the text', '生成英文配音并下载 MP3 或 WAV，不上传文字', 'Genera voz en inglés y descarga MP3 o WAV sin subir el texto'),
        'text-to-speech': T('Read text aloud in 50+ languages', '用 50 多种语言朗读文字', 'Lee texto en voz alta en más de 50 idiomas'),
        'vocal-remover': T('Split a song into the instrumental (karaoke) and the vocals', '把歌曲分成伴奏（卡拉 OK）和人声', 'Separa la canción en instrumental (karaoke) y voz'),
        'slowed-reverb': T('Make a slowed + reverb or sped-up version of a song', '制作歌曲的慢速混响版或加速版', 'Crea una versión lenta con reverberación o acelerada'),
    };

    // --- file: look at format, size, length and loudness, then suggest
    const fmtTime = (s) => Math.floor(s / 60) + ':' + String(Math.round(s % 60)).padStart(2, '0');
    async function suggestByFile(list) {
        queryVersion++;
        files = Array.from(list);
        fileInfo = null;
        if (files.length > 1) {
            fileInfo = { text: '', items: [{ tool: 'audio-joiner', why: T(`${files.length} files → merge them into one`, `${files.length} 个文件 → 合并为一个`, `${files.length} archivos → unirlos en uno`) },
                                            { tool: 'audio-mixer', why: T('Play them at the same time, e.g. a voice over music', '让它们同时播放，例如人声配背景音乐', 'Reproducirlos a la vez, p. ej. una voz sobre música') },
                                            { tool: 'converter', why: T(`Convert all ${files.length} at once, download as ZIP`, `一次转换全部 ${files.length} 个，打包下载`, `Convierte los ${files.length} a la vez y descárgalos en ZIP`) },
                                            { tool: 'audio-compressor', why: T(`Make all ${files.length} smaller at once`, `一次压缩全部 ${files.length} 个文件`, `Reduce los ${files.length} archivos a la vez`) }] };
            render(fileInfo.items, 'file');
            return;
        }
        const f = files[0];
        render([], 'file', T('Analyzing in your browser…', '正在浏览器中分析…', 'Analizando en tu navegador…'));
        let buf;
        try {
            const ctx = new (window.AudioContext || window.webkitAudioContext)();
            buf = await ctx.decodeAudioData(await f.arrayBuffer());
            ctx.close();
        } catch (e) {
            render([], 'file', T('Could not read this file as audio. Try another file.', '无法将此文件识别为音频，请换一个文件。', 'No se pudo leer este archivo como audio. Prueba con otro.'));
            return;
        }
        let peak = 0;
        for (let c = 0; c < buf.numberOfChannels; c++) {
            const d = buf.getChannelData(c);
            for (let i = 0; i < d.length; i++) { const v = Math.abs(d[i]); if (v > peak) peak = v; }
        }
        const peakDb = peak > 0 ? 20 * Math.log10(peak) : -Infinity;
        const mb = f.size / 1048576;
        const mp3mb = buf.duration * 128000 / 8 / 1048576;
        const ext = (f.name.split('.').pop() || '').toUpperCase();
        const len = fmtTime(buf.duration);
        const out = [];
        if (peakDb < -12) out.push({ tool: 'volume-booster', why: T(`Quiet recording (peak ${peakDb.toFixed(0)} dB) → make it louder`, `录音偏小声（峰值 ${peakDb.toFixed(0)} dB）→ 提高音量`, `Grabación baja (pico ${peakDb.toFixed(0)} dB) → aumenta el volumen`) });
        if (mb > 5 && mp3mb < mb * 0.7) out.push({ tool: 'audio-compressor', why: T(`${mb.toFixed(1)} MB → about ${mp3mb.toFixed(1)} MB as MP3 (128 kbps)`, `${mb.toFixed(1)} MB → 转为 MP3 约 ${mp3mb.toFixed(1)} MB（128 kbps）`, `${mb.toFixed(1)} MB → unos ${mp3mb.toFixed(1)} MB en MP3 (128 kbps)`) });
        if (buf.duration >= 20) out.push({ tool: 'voice-to-text', why: T(`${len} long — if it's speech, turn it into text on your device`, `时长 ${len}——如果是语音，可在本机转为文字`, `Duración ${len}: si es voz, conviértela en texto en tu dispositivo`) });
        out.push({ tool: 'converter', why: T(`${ext} → MP3, M4A, WAV or FLAC`, `${ext} → MP3、M4A、WAV 或 FLAC`, `${ext} → MP3, M4A, WAV o FLAC`) });
        out.push({ tool: 'audio-trimmer', why: T(`Cut a part of the ${len} recording`, `从 ${len} 的录音中剪出片段`, `Recorta una parte de la grabación de ${len}`) });
        out.push({ tool: 'audio-speed-changer', why: WHY['audio-speed-changer'] });
        fileInfo = { duration: buf.duration, text: `${f.name} · ${len} · ${mb.toFixed(1)} MB`, items: out.slice(0, 3) };
        const q = input.value.trim();
        if (q.length >= 2) return suggestByText(q);   // "compress to 10 MB" typed before the file was dropped
        render(fileInfo.items, 'file', fileInfo.text);
    }

    let timer;
    input.addEventListener('input', () => {
        queryVersion++;
        clearTimeout(timer);
        const q = input.value.trim();
        timer = setTimeout(() => (q.length >= 2 ? suggestByText(q) : fileInfo ? render(fileInfo.items, 'file', fileInfo.text) : render([], 'text')), 250);
    });
    fileInput.addEventListener('change', () => { if (fileInput.files.length) suggestByFile(fileInput.files); fileInput.value = ''; });
    assistant.addEventListener('dragover', (e) => { e.preventDefault(); assistant.classList.add('drag'); });
    assistant.addEventListener('dragleave', () => assistant.classList.remove('drag'));
    assistant.addEventListener('drop', (e) => {
        e.preventDefault();
        assistant.classList.remove('drag');
        if (e.dataTransfer.files.length) suggestByFile(e.dataTransfer.files);
    });
})();
