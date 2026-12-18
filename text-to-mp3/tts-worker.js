// English text → PCM, entirely in this Worker. No text or audio leaves the device.
const RUNTIME = '/vendor/sherpa-onnx/';
const MODEL = '/models/sherpa-onnx/vits-piper-en_US-ljspeech-medium-int8/';
const CHUNK_SIZE = 600;
const GAP_SECONDS = 0.2;   // silence between parts, so sentences on either side of a cut don't run together

let tts = null;
let phonemize = null;
let preparing = null;
let activeId = null;

// The upstream wrappers also run in windows and Node; give them a global alias in this Worker.
self.global = self;

// Refuse accidental remote inference or asset fallbacks. Only same-origin files are used.
const sameOriginFetch = self.fetch.bind(self);
self.fetch = (input, options) => {
    const url = new URL(typeof input === 'string' ? input : input.url, self.location.href);
    if (url.origin !== self.location.origin) throw new Error('A remote speech request was blocked.');
    return sameOriginFetch(input, options);
};

function report(id, phase, loaded = 0, total = 0, extra = {}) {
    self.postMessage({ type: 'progress', id, phase, loaded, total, ...extra });
}

async function fetchBinary(url, id, phase) {
    const response = await sameOriginFetch(url);
    if (!response.ok) throw new Error(`Download failed (${response.status}). Check your connection and try again.`);
    const total = Number(response.headers.get('Content-Length')) || 0;
    if (!response.body || !total) {
        const buffer = await response.arrayBuffer();
        report(id, phase, buffer.byteLength, buffer.byteLength);
        return buffer;
    }

    const reader = response.body.getReader();
    const chunks = [];
    let loaded = 0;
    let lastReport = 0;
    while (true) {
        const { done, value } = await reader.read();
        if (done) break;
        chunks.push(value);
        loaded += value.byteLength;
        const now = Date.now();
        if (now - lastReport > 150) {
            report(id, phase, loaded, total);
            lastReport = now;
        }
    }
    const bytes = new Uint8Array(loaded);
    let offset = 0;
    for (const chunk of chunks) {
        bytes.set(chunk, offset);
        offset += chunk.byteLength;
    }
    report(id, phase, loaded, total);
    return bytes.buffer;
}

async function prepare(id) {
    if (tts && phonemize) return;
    if (preparing) return preparing;

    preparing = (async () => {
        report(id, 'runtime-download');
        const wasmBinary = await fetchBinary(RUNTIME + 'sherpa-onnx-wasm-combined.wasm', id, 'runtime-download');

        report(id, 'runtime-start');
        let resolveReady;
        let rejectReady;
        const ready = new Promise((resolve, reject) => { resolveReady = resolve; rejectReady = reject; });
        self.Module = {
            wasmBinary,
            locateFile: (file) => RUNTIME + file,
            onRuntimeInitialized: resolveReady,
            onAbort: (reason) => rejectReady(new Error(`Speech runtime stopped: ${reason}`)),
        };
        importScripts(
            RUNTIME + 'sherpa-onnx-wasm-combined.js',
            RUNTIME + 'sherpa-onnx-core.js',
            RUNTIME + 'sherpa-onnx-tts.js',
        );
        await ready;

        report(id, 'model-download');
        self.SherpaOnnx.onDownloadProgress = ({ loaded, total }) => report(id, 'model-download', loaded, total);
        const loadedModel = await self.SherpaOnnx.TTS.loadModel({
            type: 'vits',
            model: MODEL + 'en_US-ljspeech-medium.onnx',
            tokens: MODEL + 'tokens.txt',
            modelDir: 'text-to-mp3-en-ljspeech',
            debug: false,
        });
        tts = self.SherpaOnnx.TTS.createOfflineTts(loadedModel, { numThreads: 1, debug: false });
        self.SherpaOnnx.onDownloadProgress = null;
        report(id, 'model-download', 1, 1);

        report(id, 'pronunciation');
        ({ phonemize } = await import('/vendor/phonemizer/phonemizer.js'));
    })().catch((error) => {
        tts = null;
        phonemize = null;
        throw error;
    }).finally(() => {
        preparing = null;
    });

    return preparing;
}

// Parts of at most CHUNK_SIZE characters that end at a sentence end where possible, so no part cuts a sentence in two
// (a cut mid-sentence breaks the intonation). A sentence longer than CHUNK_SIZE is split between words.
function splitText(text) {
    const sentences = typeof Intl !== 'undefined' && Intl.Segmenter
        ? Array.from(new Intl.Segmenter('en', { granularity: 'sentence' }).segment(text.trim()), (s) => s.segment.trim()).filter(Boolean)
        : [text.trim()];
    const chunks = [];
    let current = '';
    for (const sentence of sentences) {
        if (sentence.length > CHUNK_SIZE) {
            if (current) chunks.push(current);
            current = '';
            chunks.push(...splitWords(sentence));
        } else if (current && current.length + sentence.length + 1 > CHUNK_SIZE) {
            chunks.push(current);
            current = sentence;
        } else {
            current += (current ? ' ' : '') + sentence;
        }
    }
    if (current) chunks.push(current);
    return chunks;
}

function splitWords(text) {
    const chunks = [];
    let current = '';
    const push = () => {
        if (current) chunks.push(current);
        current = '';
    };

    for (const word of text.trim().split(/\s+/)) {
        if (word.length > CHUNK_SIZE) {
            push();
            const characters = Array.from(word);
            for (let i = 0; i < characters.length; i += CHUNK_SIZE) {
                chunks.push(characters.slice(i, i + CHUNK_SIZE).join(''));
            }
        } else if (current && current.length + word.length + 1 > CHUNK_SIZE) {
            push();
            current = word;
        } else {
            current += (current ? ' ' : '') + word;
        }
    }
    push();
    return chunks;
}

async function generate(id, text, speed = 1) {
    if (!Number.isFinite(speed) || speed < 0.75 || speed > 1.5) {
        throw new Error('Speed must be between 0.75 and 1.5.');
    }
    await prepare(id);
    const chunks = splitText(text);
    const parts = [];
    let length = 0;
    let sampleRate = 0;

    for (let i = 0; i < chunks.length; i++) {
        report(id, 'generation', i, chunks.length, { part: i + 1, totalParts: chunks.length });
        const sentences = await phonemize(chunks[i], 'en-us');
        const phonemeCodepoints = sentences.map((sentence) =>
            Array.from(sentence).map((character) => character.codePointAt(0)),
        ).filter((sentence) => sentence.length);
        if (!phonemeCodepoints.length) throw new Error('No speakable English text was found.');

        const audio = tts.generate({ text: chunks[i], sid: 0, speed, phonemeCodepoints });
        if (!audio.samples.length || audio.samples.some((sample) => !Number.isFinite(sample))) {
            throw new Error('The voice returned invalid audio. Try a shorter text.');
        }
        if (sampleRate && audio.sampleRate !== sampleRate) throw new Error('The voice returned inconsistent audio.');
        sampleRate = audio.sampleRate;
        if (parts.length) {
            const gap = new Float32Array(Math.round(GAP_SECONDS * sampleRate));
            parts.push(gap);
            length += gap.length;
        }
        parts.push(audio.samples);
        length += audio.samples.length;
    }

    const samples = new Float32Array(length);
    let offset = 0;
    for (const part of parts) {
        samples.set(part, offset);
        offset += part.length;
    }
    report(id, 'generation', chunks.length, chunks.length, { part: chunks.length, totalParts: chunks.length });
    self.postMessage({ type: 'result', id, sampleRate, speed, samples: samples.buffer }, [samples.buffer]);
}

self.onmessage = async (event) => {
    const { type, id, text, speed } = event.data;
    if (type !== 'generate') return;
    if (activeId !== null) {
        self.postMessage({ type: 'error', id, message: 'Another generation is still running.' });
        return;
    }
    activeId = id;
    try {
        await generate(id, text, speed);
    } catch (error) {
        self.postMessage({ type: 'error', id, message: error instanceof Error ? error.message : String(error) });
    } finally {
        activeId = null;
    }
};
