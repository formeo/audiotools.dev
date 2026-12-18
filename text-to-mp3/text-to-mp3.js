// UI for the local English voice. Typed text, generated audio and file names are never sent to analytics.
(() => {
    const textInput = document.getElementById('textInput');
    const charCount = document.getElementById('charCount');
    const exampleBtn = document.getElementById('exampleBtn');
    const speedInput = document.getElementById('speedInput');
    const speedValue = document.getElementById('speedValue');
    const samplePlayer = document.getElementById('samplePlayer');
    const generateBtn = document.getElementById('generateBtn');
    const cancelBtn = document.getElementById('cancelBtn');
    const status = document.getElementById('status');
    const progressWrap = document.getElementById('progressWrap');
    const progressBar = document.getElementById('progressBar');
    const progressText = document.getElementById('progressText');
    const result = document.getElementById('result');
    const resultMeta = document.getElementById('resultMeta');
    const resultSize = document.getElementById('resultSize');
    const player = document.getElementById('player');
    const formatSelect = document.getElementById('formatSelect');
    const downloadBtn = document.getElementById('downloadBtn');

    let worker = null;
    let runId = 0;
    let busy = false;
    let audioBuffer = null;
    let wavBlob = null;
    let mp3Blob = null;
    let resultUrl = null;

    // Analytics: sizes and timings in coarse buckets only, never the text or the audio
    const device = () => (window.matchMedia && matchMedia('(pointer: coarse)').matches ? 'mobile' : 'desktop');
    const bucket = (value, edges, labels) => labels[edges.findIndex((edge) => value < edge) === -1 ? labels.length - 1 : edges.findIndex((edge) => value < edge)];
    const charsBucket = (n) => bucket(n, [200, 1000, 3000], ['<200', '200-1000', '1000-3000', '3000+']);
    const secondsBucket = (n) => bucket(n, [5, 15, 60], ['<5', '5-15', '15-60', '60+']);
    const track = (name, params) => { if (typeof gtag === 'function') gtag('event', name, { device: device(), ...params }); };
    let startedAt = 0, lastPhase = '', usedBefore = false;

    const EXAMPLE_TEXT = 'Welcome to AudioTools. Turn English text into speech for a presentation, a short announcement, or a pronunciation check — right in your browser.';

    function setStatus(message, error = false) {
        status.textContent = message;
        status.className = `status ${error ? 'error' : 'active'}`;
        status.setAttribute('role', error ? 'alert' : 'status');
    }

    function clearStatus() {
        status.textContent = '';
        status.className = 'status';
        status.setAttribute('role', 'status');
    }

    function updateProgress(data) {
        lastPhase = data.phase;
        progressWrap.classList.remove('hidden');
        const labels = {
            'runtime-download': 'Downloading speech runtime',
            'runtime-start': 'Starting speech runtime',
            'model-download': 'Preparing English voice (19 MB)',
            pronunciation: 'Preparing English pronunciation',
        };
        let label = labels[data.phase];
        if (data.phase === 'generation') {
            label = `Generating part ${data.part} of ${data.totalParts}`;
        }
        if (data.total > 0) {
            const percent = Math.min(100, Math.round((data.loaded / data.total) * 100));
            progressBar.value = percent;
            progressText.textContent = `${label}… ${percent}%`;
        } else {
            progressBar.removeAttribute('value');
            progressText.textContent = `${label}…`;
        }
    }

    function setBusy(value) {
        busy = value;
        textInput.readOnly = value;
        exampleBtn.disabled = value;
        speedInput.disabled = value;
        generateBtn.disabled = value || !textInput.value.trim();
        generateBtn.textContent = value ? 'Generating…' : 'Generate audio';
        cancelBtn.classList.toggle('hidden', !value);
        result.setAttribute('aria-busy', String(value));
    }

    function clearResult() {
        player.pause();
        player.removeAttribute('src');
        player.load();
        if (resultUrl) URL.revokeObjectURL(resultUrl);
        resultUrl = null;
        audioBuffer = null;
        wavBlob = null;
        mp3Blob = null;
        resultSize.textContent = '';
        result.classList.add('hidden');
    }

    function formatBytes(bytes) {
        if (bytes >= 1000000) return `${(bytes / 1000000).toFixed(1)} MB`;
        return `${Math.max(1, Math.round(bytes / 1000))} KB`;
    }

    function updateResultSize() {
        if (!wavBlob) return;
        if (formatSelect.value === 'wav') {
            resultSize.textContent = `WAV file size: ${formatBytes(wavBlob.size)}`;
        } else {
            resultSize.textContent = mp3Blob
                ? `MP3 file size: ${formatBytes(mp3Blob.size)}`
                : 'MP3 size is calculated during download.';
        }
    }

    function stopWorker() {
        if (worker) worker.terminate();
        worker = null;
    }

    function fail(message) {
        runId++;
        stopWorker();
        setBusy(false);
        progressWrap.classList.add('hidden');
        clearResult();
        setStatus(`Could not generate audio. ${message}`, true);
        track('t2m_error', { stage: lastPhase || 'start' });
    }

    function makeWav(samples, sampleRate) {
        const header = new ArrayBuffer(44);
        const view = new DataView(header);
        const dataSize = samples.length * 2;
        view.setUint32(0, 0x46464952, true); // RIFF
        view.setUint32(4, 36 + dataSize, true);
        view.setUint32(8, 0x45564157, true); // WAVE
        view.setUint32(12, 0x20746d66, true); // fmt
        view.setUint32(16, 16, true);
        view.setUint16(20, 1, true); // PCM
        view.setUint16(22, 1, true); // mono
        view.setUint32(24, sampleRate, true);
        view.setUint32(28, sampleRate * 2, true);
        view.setUint16(32, 2, true);
        view.setUint16(34, 16, true);
        view.setUint32(36, 0x61746164, true); // data
        view.setUint32(40, dataSize, true);

        const pcm = new Int16Array(samples.length);
        for (let i = 0; i < samples.length; i++) {
            const sample = Math.max(-1, Math.min(1, samples[i]));
            pcm[i] = Math.round(sample < 0 ? sample * 32768 : sample * 32767);
        }
        return new Blob([header, pcm], { type: 'audio/wav' });
    }

    function showResult(data) {
        let samples = new Float32Array(data.samples);
        if (!samples.length || data.sampleRate !== 22050) throw new Error('The voice returned an unexpected audio format.');
        audioBuffer = new AudioBuffer({ length: samples.length, numberOfChannels: 1, sampleRate: data.sampleRate });
        audioBuffer.copyToChannel(samples, 0);
        wavBlob = makeWav(samples, data.sampleRate);
        samples = null;

        resultUrl = URL.createObjectURL(wavBlob);
        player.src = resultUrl;
        resultMeta.textContent = `${audioBuffer.duration.toFixed(1)} seconds · English (US) · mono · 22,050 Hz · ${data.speed.toFixed(2)}×`;
        updateResultSize();
        result.classList.remove('hidden');
        setBusy(false);
        progressWrap.classList.add('hidden');
        clearStatus();   // the result box below says it; announced through its role="status" title
        track('t2m_done', { chars: charsBucket(textInput.value.trim().length), seconds: secondsBucket((performance.now() - startedAt) / 1000), cached: usedBefore ? 'yes' : 'no' });
        usedBefore = true;
        if (typeof toolSuccess === 'function') toolSuccess('text-to-mp3', result);
    }

    function ensureWorker() {
        if (worker) return;
        worker = new Worker('/text-to-mp3/tts-worker.js');
        worker.onmessage = (event) => {
            const data = event.data;
            if (data.id !== runId) return;
            if (data.type === 'progress') updateProgress(data);
            if (data.type === 'error') fail(data.message);
            if (data.type === 'result') {
                try {
                    showResult(data);
                } catch (error) {
                    fail(error.message);
                }
            }
        };
        worker.onerror = (event) => {
            event.preventDefault();
            fail('The speech worker stopped. Try again, or use a computer with more free memory.');
        };
    }

    function generate() {
        const text = textInput.value.trim();
        if (!text || busy) return;
        clearStatus();
        clearResult();
        samplePlayer.pause();
        setBusy(true);
        progressBar.value = 0;
        progressText.textContent = 'Starting…';
        progressWrap.classList.remove('hidden');
        const id = ++runId;
        startedAt = performance.now(); lastPhase = '';
        track('t2m_start', { chars: charsBucket(text.length), speed: Number(speedInput.value).toFixed(2) });
        try {
            ensureWorker();
            worker.postMessage({ type: 'generate', id, text, speed: Number(speedInput.value) });
        } catch (error) {
            fail(error.message);
        }
    }

    function cancel() {
        if (!busy) return;
        runId++;
        stopWorker();
        setBusy(false);
        progressWrap.classList.add('hidden');
        setStatus('Canceled. You can start again.');
    }

    function updateInput() {
        charCount.textContent = textInput.value.length.toLocaleString('en-US');
        generateBtn.disabled = busy || !textInput.value.trim();
    }

    textInput.addEventListener('input', updateInput);
    textInput.addEventListener('keydown', (event) => {   // Ctrl+Enter / Cmd+Enter generates, as in chat boxes
        if (event.key === 'Enter' && (event.ctrlKey || event.metaKey)) { event.preventDefault(); generate(); }
    });
    exampleBtn.addEventListener('click', () => {
        textInput.value = EXAMPLE_TEXT;
        updateInput();
        textInput.focus();
    });
    speedInput.addEventListener('input', () => {
        speedValue.textContent = `${Number(speedInput.value).toFixed(2)}×`;
    });
    samplePlayer.addEventListener('play', () => player.pause());
    player.addEventListener('play', () => samplePlayer.pause());
    generateBtn.addEventListener('click', generate);
    cancelBtn.addEventListener('click', cancel);
    formatSelect.addEventListener('change', () => {
        downloadBtn.textContent = `Download ${formatSelect.value.toUpperCase()}`;
        updateResultSize();
    });
    downloadBtn.addEventListener('click', async () => {
        if (!audioBuffer || !wavBlob) return;
        const resultAtStart = wavBlob;
        track('t2m_download', { format: formatSelect.value });
        const blob = await window.downloadAudio(audioBuffer, wavBlob, formatSelect, 'audiotools-speech', downloadBtn);
        if (blob && wavBlob === resultAtStart && formatSelect.value === 'mp3') {
            mp3Blob = blob;
            updateResultSize();
        }
    });
    window.addEventListener('pagehide', () => {
        stopWorker();
        if (resultUrl) URL.revokeObjectURL(resultUrl);
    });

    // Text typed on the Text to Speech page, carried over by its "Text to MP3" link
    try {
        const carried = sessionStorage.getItem('at_tts_text');
        sessionStorage.removeItem('at_tts_text');
        if (carried && !textInput.value) textInput.value = carried;
    } catch (e) { /* storage unavailable */ }
    updateInput();
})();
