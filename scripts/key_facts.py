#!/usr/bin/env python3
"""The "Key facts" block on every tool page: one short list of what the tool does, takes, gives, where it runs and its
limits. Assistants and search engines quote these lines, so each fact comes from the tool's code or its FAQ.

Edit the facts here, then run:
    python3 scripts/key_facts.py       # writes the block into the English tool pages and zh/converter/
    python3 scripts/build_i18n.py zh   # the other Chinese pages (it takes the translations from FACTS)
    python3 scripts/build_i18n.py es   # Spanish pages with translated facts
    python3 scripts/build_landing.py   # format and stem pages copy the block from their base page
llms-full.txt (scripts/build_llms_full.py) reads the English blocks from the pages.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TITLE = {'en': 'Key facts', 'zh': '要点', 'es': 'Datos clave'}

FACTS = {
'converter': {
    'en': [('What it does', 'Converts audio, or the soundtrack of a video, to another format. Several files at once, saved one by one or as a ZIP.'),
           ('Input', 'MP3, M4A, AAC, WAV, FLAC, OGG and WebM audio; MP4, MOV, MKV, WebM and MPEG video.'),
           ('Output', 'MP3 or M4A at 128–320 kbps; WAV or FLAC, lossless.'),
           ('Where it runs', 'In your browser, with its built-in codecs and WebAssembly. Files are never uploaded.'),
           ('Offline', 'Works offline once the page and its encoders have loaded.'),
           ('Limits', 'AC-3 (DVD) sound is not supported. Older browsers handle files up to about 100–200 MB.')],
    'zh': [('功能', '把音频或视频中的声音转换为其他格式。可一次处理多个文件，逐个保存或打包为 ZIP。'),
           ('输入', '音频：MP3、M4A、AAC、WAV、FLAC、OGG、WebM；视频：MP4、MOV、MKV、WebM、MPEG。'),
           ('输出', 'MP3 或 M4A，128–320 kbps；WAV 或 FLAC，无损。'),
           ('在哪里运行', '在您的浏览器中，使用其内置编解码器和 WebAssembly。文件绝不上传。'),
           ('离线', '页面和编码器加载完成后即可离线使用。'),
           ('限制', '暂不支持 AC-3（DVD）音轨。较旧的浏览器只能处理约 100–200 MB 的文件。')],
    'es': [('Qué hace', 'Convierte audio, o la pista de sonido de un video, a otro formato. Varios archivos a la vez, guardados por separado o en un ZIP.'),
           ('Entrada', 'Audio MP3, M4A, AAC, WAV, FLAC, OGG y WebM; video MP4, MOV, MKV, WebM y MPEG.'),
           ('Salida', 'MP3 o M4A a 128–320 kbps; WAV o FLAC sin pérdida.'),
           ('Dónde se ejecuta', 'En tu navegador, con sus códecs integrados y WebAssembly. Los archivos nunca se suben.'),
           ('Sin conexión', 'Funciona sin conexión una vez cargados la página y sus codificadores.'),
           ('Límites', 'No admite sonido AC-3 (DVD). Los navegadores antiguos admiten archivos de hasta unos 100–200 MB.')],
},
'voice-to-text': {
    'en': [('What it does', 'Turns audio files, recordings and voice messages into text; live dictation writes down speech as you talk.'),
           ('Input', 'Audio and video files, a recording from the microphone, WhatsApp and Telegram voice messages (.opus, .ogg).'),
           ('Output', 'Text to copy, a .txt file, or .srt subtitles with timestamps.'),
           ('Where it runs', 'Private mode: Whisper in your browser (WebAssembly, or WebGPU when available); the audio is never uploaded. Live dictation uses the browser’s speech engine, which in Chrome and Safari sends audio to Google or Apple.'),
           ('Model', 'OpenAI Whisper (MIT license), downloaded once and kept by the browser: Base about 80 MB, Small about 250 MB (more with WebGPU), Turbo about 1.6 GB (WebGPU only). Where Hugging Face is unreachable, Base loads from AudioTools.dev.'),
           ('Languages', 'About 100 in Private mode; 60+ in live dictation, depending on the browser.')],
    'zh': [('功能', '把音频文件、录音和语音消息转成文字；实时听写会在您说话时记下内容。'),
           ('输入', '音频和视频文件、麦克风录音，以及 WhatsApp 和 Telegram 语音消息（.opus、.ogg）。'),
           ('输出', '可复制的文字、.txt 文件，或带时间戳的 .srt 字幕。'),
           ('在哪里运行', '私密模式：Whisper 在您的浏览器中运行（WebAssembly，可用时使用 WebGPU），音频绝不上传。实时听写使用浏览器的语音引擎，Chrome 和 Safari 会把音频发送给 Google 或 Apple。'),
           ('模型', 'OpenAI Whisper（MIT 许可），只下载一次并由浏览器保存：Base 约 80 MB，Small 约 250 MB（使用 WebGPU 时更大），Turbo 约 1.6 GB（仅限 WebGPU）。无法访问 Hugging Face 时，Base 从 AudioTools.dev 加载。'),
           ('语言', '私密模式约 100 种；实时听写 60 多种，取决于浏览器。')],
},
'text-to-speech': {   # no "AI" here: see the check in .github/workflows/seo-check.yml
    'en': [('What it does', 'Reads text aloud, with adjustable speed and pitch.'),
           ('Voices', 'The voices of your browser and operating system; Chrome usually offers 50+ in many languages. Nothing is downloaded.'),
           ('Where it runs', 'Web Speech Synthesis API. System voices run on your device; voices marked “online”, such as Chrome’s Google voices, are processed by the browser vendor.'),
           ('Output', 'Plays through your speakers. Saving the speech as an audio file is not available.'),
           ('Price', 'Free, with no sign-up and no length limit.')],
    'zh': [('功能', '朗读文字，可调节语速和音调。'),
           ('声音', '使用浏览器和操作系统自带的声音；Chrome 通常提供多种语言的 50 多种声音。无需下载任何内容。'),
           ('在哪里运行', 'Web Speech Synthesis API。系统声音在您的设备上运行；标有“在线”的声音（例如 Chrome 的“Google”声音）由浏览器厂商处理。'),
           ('输出', '通过扬声器播放。暂不支持把语音保存为音频文件。'),
           ('价格', '免费，无需注册，没有长度限制。')],
    'es': [('Qué hace', 'Lee texto en voz alta, con velocidad y tono ajustables.'),
           ('Voces', 'Las voces de tu navegador y sistema operativo; Chrome suele ofrecer más de 50 en varios idiomas. No se descarga nada.'),
           ('Dónde se ejecuta', 'Web Speech Synthesis API. Las voces del sistema se ejecutan en tu dispositivo; las marcadas como «online», como las voces de Google en Chrome, las procesa el proveedor del navegador.'),
           ('Salida', 'Se reproduce por los altavoces. No está disponible guardar la voz como archivo de audio.'),
           ('Precio', 'Gratis, sin registro ni límite de longitud.')],
},
'audio-trimmer': {
    'en': [('What it does', 'Cuts a part out of an audio file: drag the handles on the waveform or type exact times, listen, then save.'),
           ('Input', 'Any format your browser plays: MP3, WAV, FLAC, OGG, AAC, M4A, WebM.'),
           ('Output', 'MP3 (192 kbps) or WAV.'),
           ('Where it runs', 'In your browser, with the Web Audio API. The file is never uploaded.')],
    'zh': [('功能', '从音频文件中剪出一段：拖动波形上的手柄或输入精确时间，试听后保存。'),
           ('输入', '浏览器能播放的任何格式：MP3、WAV、FLAC、OGG、AAC、M4A、WebM。'),
           ('输出', 'MP3（192 kbps）或 WAV。'),
           ('在哪里运行', '在您的浏览器中，使用 Web Audio API。文件绝不上传。')],
},
'audio-speed-changer': {
    'en': [('What it does', 'Slows down or speeds up audio from 0.25× to 4× and keeps the pitch (WSOLA time-stretching).'),
           ('Input', 'MP3, M4A/AAC, WAV, FLAC, OGG, WebM.'),
           ('Output', 'MP3 (192 kbps) or WAV.'),
           ('Where it runs', 'In your browser, with the Web Audio API. The file is never uploaded.')],
    'zh': [('功能', '把音频放慢或加快到 0.25× 至 4×，音调保持不变（WSOLA 时间伸缩）。'),
           ('输入', 'MP3、M4A/AAC、WAV、FLAC、OGG、WebM。'),
           ('输出', 'MP3（192 kbps）或 WAV。'),
           ('在哪里运行', '在您的浏览器中，使用 Web Audio API。文件绝不上传。')],
},
'audio-compressor': {
    'en': [('What it does', 'Makes audio files smaller by re-encoding them to MP3, and shows the expected size first. One file or a batch, saved as a ZIP.'),
           ('Input', 'MP3, WAV, M4A, FLAC, OGG.'),
           ('Output', 'MP3 at 64–320 kbps, or at the highest bitrate that fits a chosen size (8, 10, 16, 20 or 25 MB); the sample rate kept, or 44.1, 22.05 or 16 kHz.'),
           ('Typical size', 'About 1 MB per minute at 128 kbps, 0.5 MB per minute at 64 kbps.'),
           ('Where it runs', 'In your browser, with the LAME MP3 encoder compiled to WebAssembly. Files are never uploaded.')],
    'zh': [('功能', '把音频重新编码为 MP3 来减小文件，并先显示预计大小。可处理单个文件或一批文件，打包为 ZIP。'),
           ('输入', 'MP3、WAV、M4A、FLAC、OGG。'),
           ('输出', 'MP3，64–320 kbps，或按所选大小（8、10、16、20、25 MB）自动取能放下的最高码率；采样率保持不变，或 44.1、22.05、16 kHz。'),
           ('常见大小', '128 kbps 时每分钟约 1 MB，64 kbps 时每分钟约 0.5 MB。'),
           ('在哪里运行', '在您的浏览器中，使用编译为 WebAssembly 的 LAME MP3 编码器。文件绝不上传。')],
},
'text-to-mp3': {
    'en': [('What it does', 'Turns English text into speech and saves it as an MP3 or WAV file.'),
           ('Voice', 'One US English voice (Piper, LJSpeech), mono 22,050 Hz; speed 0.75×–1.5×.'),
           ('Length', 'Up to 5,000 characters per file, generated in parts that end at sentence ends.'),
           ('First use', 'Downloads about 36 MB (speech runtime and voice) from AudioTools.dev, then the browser keeps it.'),
           ('Where it runs', 'In a Web Worker in your browser. The text and the audio are never uploaded.')],
},
'audio-mixer': {
    'en': [('What it does', 'Plays several audio files at the same time and saves them as one file, such as a voice over background music.'),
           ('Per track', 'Volume 0–200%, start time, fade in and fade out; a track can repeat until the mix ends.'),
           ('Length', 'Until the longest track ends, or until the first track ends.'),
           ('Output', 'MP3 (192 kbps) or WAV; lowered automatically if the mix would clip.'),
           ('Where it runs', 'In your browser, with the Web Audio API. Files are never uploaded.')],
    'zh': [('功能', '让多个音频文件同时播放并保存为一个文件，例如人声配背景音乐。'),
           ('每条音轨', '音量 0–200%、开始时间、淡入和淡出；音轨可以循环到混音结束。'),
           ('长度', '到最长的音轨结束，或到第一条音轨结束。'),
           ('输出', 'MP3（192 kbps）或 WAV；混音过响时会自动降低音量，避免削波。'),
           ('运行位置', '在浏览器中使用 Web Audio API 运行，文件绝不上传。')],
},
'volume-booster': {
    'en': [('What it does', 'Raises or lowers the volume by up to 500%, or normalizes the loudest peak to −1 dBFS without clipping.'),
           ('Input', 'Audio files your browser plays: MP3, WAV, M4A, FLAC, OGG and others.'),
           ('Output', 'MP3 (192 kbps) or WAV.'),
           ('Where it runs', 'In your browser, with the Web Audio API. The file is never uploaded.')],
    'zh': [('功能', '把音量提高或降低，最高 500%；或把最响的峰值标准化到 −1 dBFS，不削波。'),
           ('输入', '浏览器能播放的音频文件：MP3、WAV、M4A、FLAC、OGG 等。'),
           ('输出', 'MP3（192 kbps）或 WAV。'),
           ('在哪里运行', '在您的浏览器中，使用 Web Audio API。文件绝不上传。')],
},
'audio-joiner': {
    'en': [('What it does', 'Joins audio files one after another into one track, in the order you set, with an optional crossfade of up to 3 seconds.'),
           ('Input', 'MP3, WAV, M4A, FLAC, OGG and Opus, mixed in any combination.'),
           ('Output', 'MP3 (192 kbps) or WAV.'),
           ('Where it runs', 'In your browser, with the Web Audio API. Files are never uploaded.'),
           ('Limits', 'No fixed number of files: your device’s memory is the limit. Playing two files at the same time (overlay) is not available.')],
    'zh': [('功能', '按您设定的顺序把多个音频文件首尾相接合并为一条音轨，可选最长 3 秒的交叉淡化。'),
           ('输入', 'MP3、WAV、M4A、FLAC、OGG 和 Opus，可任意混合。'),
           ('输出', 'MP3（192 kbps）或 WAV。'),
           ('在哪里运行', '在您的浏览器中，使用 Web Audio API。文件绝不上传。'),
           ('限制', '文件数量没有固定上限，只受设备内存限制。暂不支持让两个文件同时播放（叠加）。')],
},
'vocal-remover': {
    'en': [('What it does', 'Splits a song into the instrumental and the vocals; on a computer, also the drums, the bass and the rest.'),
           ('Input', 'MP3, M4A, WAV, FLAC, OGG, or the soundtrack of a video.'),
           ('Output', 'MP3 (192 kbps) or WAV, and a practice mix with the voice level and the key (±4 semitones) you choose.'),
           ('Where it runs', 'In your browser, with ONNX Runtime Web (WebAssembly). The song is never uploaded.'),
           ('Model', 'SCNet, open source with MIT weights, downloaded once: Fast 13 MB; Cleaner (SCNet-large) 45 MB, for computers with 8 GB of memory or more.'),
           ('Limits', 'Takes a few times longer than the song on a computer, longer on a phone. On a phone, songs over about 8 minutes may run out of memory.')],
    'zh': [('功能', '把歌曲分离为伴奏和人声；在电脑上还能分离鼓、贝斯和其他乐器。'),
           ('输入', 'MP3、M4A、WAV、FLAC、OGG，或视频中的声音。'),
           ('输出', 'MP3（192 kbps）或 WAV，以及可自选原唱音量和调（±4 个半音）的练习混音。'),
           ('在哪里运行', '在您的浏览器中，使用 ONNX Runtime Web（WebAssembly）。歌曲绝不上传。'),
           ('模型', 'SCNet，开源，权重采用 MIT 许可，只下载一次：快速 13 MB；更干净（SCNet-large）45 MB，适用于 8 GB 及以上内存的电脑。'),
           ('限制', '在电脑上用时是歌曲时长的几倍，在手机上更长。在手机上，超过约 8 分钟的歌曲可能内存不足。')],
    'es': [('Qué hace', 'Separa una canción en la instrumental y la voz; en un ordenador, también la batería, el bajo y el resto.'),
           ('Entrada', 'MP3, M4A, WAV, FLAC, OGG o la pista de sonido de un video.'),
           ('Salida', 'MP3 (192 kbps) o WAV, y una mezcla de práctica con el nivel de voz y la tonalidad (±4 semitonos) que elijas.'),
           ('Dónde se ejecuta', 'En tu navegador, con ONNX Runtime Web (WebAssembly). La canción nunca se sube.'),
           ('Modelo', 'SCNet, de código abierto y con pesos MIT, se descarga una vez: Rápido, 13 MB; Más limpio (SCNet-large), 45 MB, para ordenadores con 8 GB de memoria o más.'),
           ('Límites', 'En un ordenador tarda varias veces la duración de la canción, y más en un teléfono. En un teléfono, las canciones de más de unos 8 minutos pueden agotar la memoria.')],
},
'slowed-reverb': {
    'en': [('What it does', 'Makes slowed + reverb, sped-up and nightcore versions of a song; speed, reverb and room size change while it plays.'),
           ('Settings', 'Speed 0.5×–1.5×, and the pitch follows the speed, as on a record. Reverb 0–100%, room 1–8 seconds.'),
           ('Input', 'MP3, M4A, WAV, FLAC, OGG, or the soundtrack of a video.'),
           ('Output', 'MP3 (192 kbps) or WAV.'),
           ('Where it runs', 'In your browser, with the Web Audio API. The song is never uploaded.')],
    'zh': [('功能', '制作歌曲的慢速混响、加速和 nightcore 版本；播放时即可调整速度、混响和房间大小。'),
           ('设置', '速度 0.5×–1.5×，音调随速度变化，就像唱片一样。混响 0–100%，房间 1–8 秒。'),
           ('输入', 'MP3、M4A、WAV、FLAC、OGG，或视频中的声音。'),
           ('输出', 'MP3（192 kbps）或 WAV。'),
           ('在哪里运行', '在您的浏览器中，使用 Web Audio API。歌曲绝不上传。')],
},
}

BLOCK_RE = re.compile(r'        <section class="key-facts".*?</section>\n\n', re.S)


def render(tool, lang):
    rows = ''.join(f'\n                <div><dt>{t}</dt><dd>{d}</dd></div>' for t, d in FACTS[tool][lang])
    return (f'        <section class="key-facts" aria-labelledby="key-facts">\n'
            f'            <h2 id="key-facts">{TITLE[lang]}</h2>\n'
            f'            <dl>{rows}\n            </dl>\n'
            f'        </section>\n\n')


def write(path, block):
    """Replace the page's block, or put it right before its FAQ."""
    s = path.read_text(encoding='utf-8')
    if BLOCK_RE.search(s):
        s = BLOCK_RE.sub(lambda m: block, s, count=1)
    else:
        for marker in ('        <!-- FAQ -->\n', '        <section class="faq">\n',
                       '    <section class="seo-content" style="margin-top: 0;">\n        <h2>Frequently asked questions</h2>'):
            if marker in s:
                s = s.replace(marker, block + marker, 1)
                break
        else:
            raise SystemExit(f'{path}: no FAQ to put the key facts before')
    path.write_text(s, encoding='utf-8')


def translations(tool, lang='zh'):
    """For build_i18n.py: the English block and its localized version."""
    return [(render(tool, 'en'), render(tool, lang))]


def main():
    for tool in FACTS:
        write(ROOT / tool / 'index.html', render(tool, 'en'))
    write(ROOT / 'zh' / 'converter' / 'index.html', render('converter', 'zh'))   # hand-maintained, not built
    print('key facts written:', ', '.join(FACTS))


if __name__ == '__main__':
    main()
