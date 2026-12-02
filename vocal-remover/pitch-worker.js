// Key change for the Vocal Remover's practice mix, off the main thread.
// Pitch shift by n semitones = WSOLA time-stretch by r = 2^(n/12) (the same algorithm as /audio-speed-changer/:
// ~50 ms grains, 50% overlap, similarity search on the first channel), then linear resampling back to the
// original length, which multiplies every frequency by r. The length and tempo stay as they were.
//
// in:  { tracks: Float32Array[][] (each track = its channels), sampleRate, semitones }
// out: { type: 'progress', fraction } | { type: 'done', tracks: Float32Array[][] }

function stretch(inCh, sr, factor) {   // factor > 1: longer
    const ch = inCh.length, inLen = inCh[0].length;
    const win = Math.max(512, Math.round(sr * 0.05)), Hs = Math.round(win / 2), Ha = Hs / factor;
    const seek = Math.round(sr * 0.010), tol = Math.round(sr * 0.008);
    const w = new Float32Array(win);
    for (let i = 0; i < win; i++) w[i] = 0.5 - 0.5 * Math.cos((2 * Math.PI * i) / (win - 1));
    const outLen = Math.max(win, Math.floor(inLen * factor) + win);
    const outCh = inCh.map(() => new Float32Array(outLen)), norm = new Float32Array(outLen), mono = inCh[0];
    let prevPos = 0, nominal = 0, outPos = 0, frame = 0;
    while (outPos + win < outLen) {
        let readPos = 0;
        if (frame > 0) {
            const target = prevPos + Hs, center = Math.round(nominal);
            const lo = Math.max(0, center - tol), hi = Math.min(inLen - win - 1, center + tol);
            if (target + seek >= inLen) break;
            let best = lo, bestScore = -Infinity;
            for (let k = lo; k <= hi; k++) {
                let dot = 0;
                for (let j = 0; j < seek; j++) dot += mono[k + j] * mono[target + j];
                if (dot > bestScore) { bestScore = dot; best = k; }
            }
            readPos = best;
        }
        if (readPos + win >= inLen) break;
        for (let i = 0; i < win; i++) {
            for (let c = 0; c < ch; c++) outCh[c][outPos + i] += inCh[c][readPos + i] * w[i];
            norm[outPos + i] += w[i];
        }
        prevPos = readPos; nominal += Ha; outPos += Hs; frame++;
    }
    const len = Math.min(outLen, outPos + win);
    return outCh.map((o) => Float32Array.from({ length: len }, (_, i) => (norm[i] > 1e-6 ? o[i] / norm[i] : 0)));
}

function resample(x, step, len) {   // read x every `step` samples, `len` samples out
    const out = new Float32Array(len);
    for (let i = 0; i < len; i++) {
        const p = i * step, k = Math.floor(p), f = p - k;
        out[i] = k + 1 < x.length ? x[k] + (x[k + 1] - x[k]) * f : (x[k] || 0);
    }
    return out;
}

function shift(channels, sr, semitones) {
    const r = 2 ** (semitones / 12), len = channels[0].length;
    return stretch(channels, sr, r).map((c) => resample(c, r, len));
}

self.onmessage = ({ data: { tracks, sampleRate, semitones } }) => {
    const out = tracks.map((t, i) => {
        self.postMessage({ type: 'progress', fraction: i / tracks.length });
        return shift(t, sampleRate, semitones);
    });
    self.postMessage({ type: 'done', tracks: out }, out.flat().map((c) => c.buffer));
};
