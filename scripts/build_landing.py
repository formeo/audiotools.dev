#!/usr/bin/env python3
"""Build the English, Chinese and Spanish format pages declared in PAGES.

    python3 scripts/build_landing.py   # then runs scripts/seo_sync.py (FAQ JSON-LD)

Each format page is the matching localized converter page with its own head, heading, text and FAQ, and the output
format chosen in advance (<body data-default-format>). The converter code is not copied by hand: after changing
the converter, run this script again.

The stem pages (/stem-splitter/, /drum-remover/ and their /zh/ versions) are built the same way from the Vocal
Remover (vocal-remover/index.html and zh/vocal-remover/index.html, so run build_i18n.py zh first), with "Also split
the drums and the bass" ticked and the stems opened after the result (<body data-view>).
"""
import re
import subprocess
import sys
from html import escape
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import nav  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SITE = 'https://audiotools.dev'

# Shared numbers used in the copy (MP3 size = bitrate × time; WAV = 44.1 kHz × 16 bit × 2 channels)
# 128 kbps ≈ 0.96 MB/min, 192 kbps ≈ 1.44 MB/min, 320 kbps = 2.4 MB/min, CD-quality WAV ≈ 10.6 MB/min.

PAGES = {
'mp4-to-mp3': {'format': 'mp3', 'en': {
    'title': 'MP4 to MP3 Converter — Free, No Upload | AudioTools.dev',
    'description': 'Convert MP4 to MP3 in your browser: drop the video, keep MP3, download. The video is never uploaded. Free, no sign-up, works with several files at once.',
    'keywords': 'mp4 to mp3, mp4 to mp3 converter, convert mp4 to mp3, mp4 to mp3 free, extract audio from mp4, mp4 audio to mp3',
    'og_title': 'MP4 to MP3 Converter — Free, No Upload',
    'app': 'MP4 to MP3 Converter',
    'h1': 'MP4 to MP3 Converter',
    'lead': 'Take the sound from an MP4 video and save it as MP3, right in your browser. Nothing is uploaded.',
    'steps_title': 'How to convert MP4 to MP3',
    'steps': [('Drop your MP4', 'Or several of them: they are converted one after another.'),
              ('Keep MP3 selected', 'Pick a bitrate; 192 kbps is high quality.'),
              ('Download the MP3', 'The video never leaves your device.')],
    'body': '''<h2>Convert MP4 to MP3 online, free</h2>
            <p>To convert MP4 to MP3, drop the video on the box above, keep MP3 selected and click “Convert”. The converter reads the audio track in your browser and saves it as an MP3 at the bitrate you choose (128–320 kbps). The video is never uploaded, and the original file stays as it was.</p>
            <h3>What happens to the picture?</h3>
            <p>Only the sound is kept. The video track is skipped, so the MP3 is a fraction of the MP4's size: about 1.4 MB per minute at 192 kbps, whatever the video's resolution.</p>
            <h3>Which bitrate to choose</h3>
            <ul>
                <li>128 kbps — speech, lectures, podcasts (about 1 MB per minute)</li>
                <li>192 kbps — music in high quality, the default</li>
                <li>320 kbps — maximum quality (2.4 MB per minute)</li>
            </ul>
            <h3>Long videos and many files</h3>
            <p>The file is read in pieces instead of being loaded whole, so long videos and files of several hundred megabytes work in current browsers. Drop several MP4s at once to get each MP3 separately or all of them in a ZIP.</p>
            <h3>Videos from iPhone and Android</h3>
            <p>Phone videos are MP4 or MOV with AAC sound. Chrome, Edge and Safari read them on computers and phones; Firefox depends on the codecs your system provides.</p>''',
    'faq_title': 'Frequently asked questions',
    'faq': [('How do I convert MP4 to MP3?', 'Drop the MP4 on this page, keep MP3 selected, choose a bitrate and click Convert. Download the MP3 when it is ready; the video is converted in your browser.'),
            ('Is my MP4 uploaded anywhere?', 'No. The audio is read and encoded in your browser, so the video never leaves your device.'),
            ('Does converting MP4 to MP3 reduce quality?', 'The sound in an MP4 is usually AAC, and converting it to MP3 encodes it again. At 192 kbps or more the difference is hard to hear. For no further loss, choose WAV or FLAC instead of MP3.'),
            ('Can I convert several MP4 files at once?', 'Yes. Drop several videos: they are converted one after another, and you can download each MP3 or all of them as a ZIP.'),
            ('Does it work on an iPhone?', 'Yes. Open this page in Safari, pick the video from your photos or files and download the MP3.')],
}, 'zh': {
    'title': 'MP4 转 MP3 — 免费在线转换，无需上传 | AudioTools.dev',
    'description': '在浏览器中把 MP4 转为 MP3：拖入视频，保持 MP3，下载即可。视频不会被上传。免费，无需注册，可一次转换多个文件。',
    'keywords': 'MP4转MP3, MP4转MP3在线, 视频转MP3, 提取MP4音频, 免费MP4转MP3, MP4音频提取',
    'og_title': 'MP4 转 MP3 — 免费在线转换，无需上传',
    'app': 'MP4 转 MP3 转换器',
    'h1': 'MP4 转 MP3',
    'lead': '在浏览器中提取 MP4 视频的声音并保存为 MP3，不上传任何内容。',
    'steps_title': '如何把 MP4 转为 MP3',
    'steps': [('拖入 MP4', '也可以一次拖入多个，它们会依次转换。'), ('保持选择 MP3', '选择码率；192 kbps 即为高品质。'), ('下载 MP3', '视频不会离开您的设备。')],
    'body': '''<h2>免费在线把 MP4 转为 MP3</h2>
            <p>要把 MP4 转为 MP3，只需把视频拖到上方的框中，保持选择 MP3，然后点击“转换”。转换器会在浏览器中读取音轨，并按您选择的码率（128–320 kbps）保存为 MP3。视频不会被上传，原文件保持不变。</p>
            <h3>画面会怎样？</h3>
            <p>只保留声音，视频轨会被跳过，因此 MP3 只有 MP4 的一小部分大小：192 kbps 约每分钟 1.4 MB，与视频分辨率无关。</p>
            <h3>如何选择码率</h3>
            <ul>
                <li>128 kbps — 语音、讲座、播客（约每分钟 1 MB）</li>
                <li>192 kbps — 高品质音乐，默认选项</li>
                <li>320 kbps — 最高品质（每分钟 2.4 MB）</li>
            </ul>
            <h3>长视频和多个文件</h3>
            <p>文件是分块读取的，而不是一次性载入，因此在新版浏览器中，长视频和几百 MB 的文件也能处理。一次拖入多个 MP4，可以分别下载每个 MP3，也可以打包成 ZIP 下载。</p>
            <h3>iPhone 和 Android 拍的视频</h3>
            <p>手机视频是带 AAC 声音的 MP4 或 MOV。Chrome、Edge 和 Safari 在电脑和手机上都能读取；Firefox 取决于系统提供的编解码器。</p>''',
    'faq_title': '常见问题',
    'faq': [('如何把 MP4 转为 MP3？', '把 MP4 拖到本页，保持选择 MP3，选择码率后点击“转换”。完成后下载 MP3；视频在您的浏览器中转换。'),
            ('我的 MP4 会被上传吗？', '不会。音频在您的浏览器中读取和编码，视频不会离开您的设备。'),
            ('MP4 转 MP3 会降低音质吗？', 'MP4 里的声音通常是 AAC，转成 MP3 会再编码一次。在 192 kbps 及以上很难听出区别。如果不想再有任何损失，请选择 WAV 或 FLAC 而不是 MP3。'),
            ('可以一次转换多个 MP4 吗？', '可以。拖入多个视频，它们会依次转换，可以单独下载每个 MP3，也可以打包成 ZIP 下载。'),
            ('在 iPhone 上能用吗？', '能。在 Safari 中打开本页，从照片或文件中选择视频，然后下载 MP3。')],
}, 'es': {
    'title': 'Convertir MP4 a MP3 — Gratis y sin subir videos | AudioTools.dev',
    'description': 'Convierte MP4 a MP3 en tu navegador: arrastra el video, conserva MP3 y descarga. El video nunca se sube. Gratis, sin registro y con varios archivos a la vez.',
    'keywords': 'convertir mp4 a mp3, mp4 a mp3, convertidor mp4 a mp3, extraer audio de mp4, pasar video a mp3, mp4 a mp3 gratis',
    'og_title': 'Convertir MP4 a MP3 — Gratis y sin subir videos',
    'app': 'Conversor de MP4 a MP3',
    'h1': 'Convertir MP4 a MP3',
    'lead': 'Extrae el sonido de un video MP4 y guárdalo como MP3 en tu navegador. No se sube nada.',
    'steps_title': 'Cómo convertir MP4 a MP3',
    'steps': [('Arrastra tu MP4', 'O varios: se convertirán uno tras otro.'),
              ('Conserva MP3 seleccionado', 'Elige la tasa de bits; 192 kbps ofrece alta calidad.'),
              ('Descarga el MP3', 'El video nunca sale de tu dispositivo.')],
    'body': '''<h2>Convertir MP4 a MP3 online gratis</h2>
            <p>Para convertir MP4 a MP3, arrastra el video al cuadro superior, conserva MP3 seleccionado y haz clic en «Convertir». El conversor lee la pista de audio en tu navegador y la guarda como MP3 con la tasa de bits que elijas (128–320 kbps). El video nunca se sube y el archivo original permanece intacto.</p>
            <h3>¿Qué ocurre con la imagen?</h3>
            <p>Solo se conserva el sonido. Se omite la pista de video, por lo que el MP3 ocupa una pequeña parte del MP4: unos 1,4 MB por minuto a 192 kbps, independientemente de la resolución.</p>
            <h3>Qué tasa de bits elegir</h3>
            <ul>
                <li>128 kbps: voz, clases y pódcasts (aproximadamente 1 MB por minuto)</li>
                <li>192 kbps: música en alta calidad, la opción predeterminada</li>
                <li>320 kbps: máxima calidad (2,4 MB por minuto)</li>
            </ul>
            <h3>Videos largos y varios archivos</h3>
            <p>El archivo se lee por partes en lugar de cargarse entero, por lo que los videos largos y los archivos de varios cientos de megabytes funcionan en navegadores actuales. Arrastra varios MP4 para obtener cada MP3 por separado o todos en un ZIP.</p>
            <h3>Videos de iPhone y Android</h3>
            <p>Los videos de teléfono suelen ser MP4 o MOV con sonido AAC. Chrome, Edge y Safari los leen en ordenadores y teléfonos; Firefox depende de los códecs del sistema.</p>''',
    'faq_title': 'Preguntas frecuentes',
    'faq': [('¿Cómo convierto MP4 a MP3?', 'Arrastra el MP4 a esta página, conserva MP3 seleccionado, elige una tasa de bits y haz clic en Convertir. Descarga el MP3 cuando esté listo; el video se convierte en tu navegador.'),
            ('¿Mi MP4 se sube a algún sitio?', 'No. El audio se lee y codifica en tu navegador, por lo que el video nunca sale de tu dispositivo.'),
            ('¿Convertir MP4 a MP3 reduce la calidad?', 'El sonido de un MP4 suele ser AAC y se vuelve a codificar al convertirlo en MP3. A 192 kbps o más, la diferencia es difícil de apreciar. Para evitar otra pérdida, elige WAV o FLAC en lugar de MP3.'),
            ('¿Puedo convertir varios archivos MP4 a la vez?', 'Sí. Arrastra varios videos: se convertirán uno tras otro y podrás descargar cada MP3 o todos en un ZIP.'),
            ('¿Funciona en un iPhone?', 'Sí. Abre esta página en Safari, elige el video de tus fotos o archivos y descarga el MP3.')],
}},

'video-to-mp3': {'format': 'mp3', 'en': {
    'title': 'Video to MP3 Converter — Extract Audio Online | AudioTools.dev',
    'description': 'Extract audio from video online: MP4, MOV, MKV or WebM to MP3, M4A or WAV. Free, no sign-up, nothing is uploaded — the conversion runs in your browser.',
    'keywords': 'video to mp3, extract audio from video, video to audio converter, mov to mp3, mkv to mp3, webm to mp3, convert video to mp3 free',
    'og_title': 'Video to MP3 — Extract Audio Online, No Upload',
    'app': 'Video to MP3 Converter',
    'h1': 'Video to MP3',
    'lead': 'Pull the audio out of any video — MP4, MOV, MKV, WebM — and save it as MP3. Free, nothing is uploaded.',
    'steps_title': 'How to extract audio from a video',
    'steps': [('Drop the video', 'MP4, MOV, MKV, WebM or M4V, one or several.'),
              ('Choose the format', 'MP3 for listening anywhere, M4A for small files, WAV or FLAC for editing.'),
              ('Download the audio', 'Everything happens in your browser.')],
    'body': '''<h2>Extract audio from video online</h2>
            <p>To get the audio from a video, drop the file on the box above and click “Convert”. The converter keeps only the sound and saves it as MP3 by default, or as M4A, WAV or FLAC. It runs in your browser, so the video is never uploaded.</p>
            <h3>Supported video formats</h3>
            <p>MP4, MOV (iPhone), MKV, WebM and M4V. The sound inside can be AAC, MP3, Opus or Vorbis. Opus, Vorbis and MP3 work in every current browser; AAC, the usual sound in phone videos, is read by Chrome, Edge and Safari, and by Firefox where your system provides the codec.</p>
            <h3>Common uses</h3>
            <ul>
                <li>A talk, lecture or webinar recording to listen to on the go</li>
                <li>The music or sound from a clip</li>
                <li>Voice notes that were recorded as video</li>
                <li>A podcast episode from a video recording</li>
            </ul>
            <h3>MP3, M4A, WAV or FLAC?</h3>
            <p>MP3 plays everywhere. M4A (AAC) is a little smaller at the same quality. WAV and FLAC are lossless, which is what you want if you will edit the audio afterwards.</p>
            <h3>Videos from websites</h3>
            <p>The converter works with video files on your device. It does not download videos from YouTube or other sites.</p>''',
    'faq_title': 'Frequently asked questions',
    'faq': [('How do I extract audio from a video?', 'Drop the video on this page, choose MP3 (or M4A, WAV, FLAC) and click Convert. The sound is saved as a new file; the video is converted in your browser.'),
            ('Which video formats work?', 'MP4, MOV, MKV, WebM and M4V. Phone videos with AAC sound work in Chrome, Edge and Safari; Firefox depends on your system.'),
            ('Can I get the audio as M4A or WAV instead of MP3?', 'Yes. Choose M4A, WAV or FLAC before converting. WAV and FLAC are lossless.'),
            ('Is my video uploaded?', 'No. The video is read in your browser and never leaves your device.'),
            ('Can I paste a YouTube link?', 'No. The converter works with video files on your device; it does not download from YouTube or other websites.')],
}, 'zh': {
    'title': '视频转 MP3 — 免费在线提取音频 | AudioTools.dev',
    'description': '从 MP4、MOV、MKV 或 WebM 视频中提取音频，保存为 MP3、M4A 或 WAV。在浏览器中运行，不上传任何内容。免费，无需注册。',
    'keywords': '视频转MP3, 视频提取音频, 视频转音频, MOV转MP3, MKV转MP3, WebM转MP3, 免费视频转MP3',
    'og_title': '视频转 MP3 — 免费在线提取音频，无需上传',
    'app': '视频转 MP3 转换器',
    'h1': '视频转 MP3',
    'lead': '从任意视频（MP4、MOV、MKV、WebM）中提取声音并保存为 MP3。免费，不上传任何内容。',
    'steps_title': '如何从视频中提取音频',
    'steps': [('拖入视频', 'MP4、MOV、MKV、WebM 或 M4V，一个或多个。'), ('选择格式', 'MP3 到处都能播放，M4A 文件更小，WAV 或 FLAC 适合编辑。'), ('下载音频', '一切都在浏览器中完成。')],
    'body': '''<h2>在线从视频中提取音频</h2>
            <p>要获取视频中的音频，只需把文件拖到上方的框中并点击“转换”。转换器只保留声音，默认保存为 MP3，也可以保存为 M4A、WAV 或 FLAC。它在浏览器中运行，视频不会被上传。</p>
            <h3>支持的视频格式</h3>
            <p>MP4、MOV（iPhone）、MKV、WebM 和 M4V。其中的声音可以是 AAC、MP3、Opus 或 Vorbis。Opus、Vorbis 和 MP3 在所有新版浏览器中都可用；手机视频常见的 AAC 声音可由 Chrome、Edge 和 Safari 读取，Firefox 则取决于系统是否提供该编解码器。</p>
            <h3>常见用途</h3>
            <ul>
                <li>把演讲、讲座或网络研讨会的录像变成随时可听的音频</li>
                <li>提取短片中的音乐或声音</li>
                <li>把录成视频的语音备忘转为音频</li>
                <li>从视频录像中做出一期播客</li>
            </ul>
            <h3>MP3、M4A、WAV 还是 FLAC？</h3>
            <p>MP3 到处都能播放。M4A（AAC）在同等音质下略小。WAV 和 FLAC 是无损格式，如果之后还要编辑音频，就选它们。</p>
            <h3>网站上的视频</h3>
            <p>转换器处理的是您设备上的视频文件，不会从 YouTube 或其他网站下载视频。</p>''',
    'faq_title': '常见问题',
    'faq': [('如何从视频中提取音频？', '把视频拖到本页，选择 MP3（或 M4A、WAV、FLAC）后点击“转换”。声音会保存为一个新文件；视频在您的浏览器中转换。'),
            ('支持哪些视频格式？', 'MP4、MOV、MKV、WebM 和 M4V。带 AAC 声音的手机视频可在 Chrome、Edge 和 Safari 中使用；Firefox 取决于您的系统。'),
            ('可以把音频保存为 M4A 或 WAV 而不是 MP3 吗？', '可以。转换前选择 M4A、WAV 或 FLAC 即可。WAV 和 FLAC 是无损格式。'),
            ('我的视频会被上传吗？', '不会。视频在您的浏览器中读取，不会离开您的设备。'),
            ('可以粘贴 YouTube 链接吗？', '不可以。转换器处理的是您设备上的视频文件，不会从 YouTube 或其他网站下载。')],
}},

'mp3-to-wav': {'format': 'wav', 'en': {
    'title': 'MP3 to WAV Converter — Free, No Upload | AudioTools.dev',
    'description': 'Convert MP3 to WAV (16-bit PCM) in your browser for editors, samplers and apps that need WAV. Free, no upload, convert one file or a whole batch.',
    'keywords': 'mp3 to wav, mp3 to wav converter, convert mp3 to wav, mp3 to wav free, mp3 to wav online, mp3 to wav 16 bit',
    'og_title': 'MP3 to WAV Converter — Free, No Upload',
    'app': 'MP3 to WAV Converter',
    'h1': 'MP3 to WAV Converter',
    'lead': 'Turn MP3 into uncompressed WAV for editors, samplers and apps that need WAV. Free, in your browser.',
    'steps_title': 'How to convert MP3 to WAV',
    'steps': [('Drop your MP3', 'One file or many at once.'),
              ('Keep WAV selected', 'It is already chosen on this page.'),
              ('Download the WAV', 'Converted on your device, never uploaded.')],
    'body': '''<h2>Convert MP3 to WAV online, free</h2>
            <p>To convert MP3 to WAV, drop the MP3 on the box above, keep WAV selected and click “Convert”. You get an uncompressed 16-bit PCM WAV with the same sample rate and channels as the MP3. It is made in your browser; nothing is uploaded.</p>
            <h3>Why convert MP3 to WAV?</h3>
            <ul>
                <li>Audio editors and DAWs that work best with WAV</li>
                <li>Samplers, drum machines and DJ gear that only load WAV</li>
                <li>Apps, phone systems and game engines that ask for WAV files</li>
                <li>Editing without encoding to MP3 again after every save</li>
            </ul>
            <h3>Will the WAV sound better?</h3>
            <p>No. MP3 is lossy: what it dropped when it was made cannot come back. The WAV keeps exactly the sound the MP3 had, no better and no worse. What WAV gives you is that further editing and saving loses nothing more.</p>
            <h3>How big will the WAV be?</h3>
            <p>About 10.6 MB per minute for CD-quality stereo (44.1 kHz, 16-bit), roughly ten times the MP3. A 4-minute song becomes about 42 MB.</p>''',
    'faq_title': 'Frequently asked questions',
    'faq': [('How do I convert MP3 to WAV?', 'Drop the MP3 on this page, keep WAV selected and click Convert, then download the WAV. The conversion happens in your browser.'),
            ('Does converting MP3 to WAV improve quality?', 'No. The WAV has exactly the sound of the MP3; it only stops further loss when you edit and save again.'),
            ('What bit depth and sample rate is the WAV?', '16-bit PCM, with the same sample rate and number of channels as the original MP3.'),
            ('Can I convert many MP3 files to WAV at once?', 'Yes. Drop them all: they are converted one after another, and you can download each WAV or all of them as a ZIP.'),
            ('Is my MP3 uploaded?', 'No. The file is converted in your browser and never leaves your device.')],
}, 'zh': {
    'title': 'MP3 转 WAV — 免费在线转换，无需上传 | AudioTools.dev',
    'description': '在浏览器中把 MP3 转为 WAV（16 位 PCM），供需要 WAV 的编辑软件、采样器和应用使用。免费，无需上传，可单个或批量转换。',
    'keywords': 'MP3转WAV, MP3转WAV在线, MP3转WAV免费, MP3转换WAV, 16位WAV',
    'og_title': 'MP3 转 WAV — 免费在线转换，无需上传',
    'app': 'MP3 转 WAV 转换器',
    'h1': 'MP3 转 WAV',
    'lead': '把 MP3 转为无压缩的 WAV，供需要 WAV 的编辑软件、采样器和应用使用。免费，在浏览器中完成。',
    'steps_title': '如何把 MP3 转为 WAV',
    'steps': [('拖入 MP3', '一个文件或一次多个。'), ('保持选择 WAV', '本页已经为您选好。'), ('下载 WAV', '在您的设备上转换，绝不上传。')],
    'body': '''<h2>免费在线把 MP3 转为 WAV</h2>
            <p>要把 MP3 转为 WAV，只需把 MP3 拖到上方的框中，保持选择 WAV，然后点击“转换”。您会得到一个无压缩的 16 位 PCM WAV，采样率和声道与 MP3 相同。它在浏览器中生成，不上传任何内容。</p>
            <h3>为什么要把 MP3 转为 WAV？</h3>
            <ul>
                <li>更适合使用 WAV 的音频编辑器和 DAW</li>
                <li>只能载入 WAV 的采样器、鼓机和 DJ 设备</li>
                <li>要求 WAV 文件的应用、电话系统和游戏引擎</li>
                <li>编辑时不必每次保存都重新编码为 MP3</li>
            </ul>
            <h3>WAV 会更好听吗？</h3>
            <p>不会。MP3 是有损格式，编码时丢掉的部分无法恢复。WAV 只是完整保留 MP3 原有的声音，不会更好也不会更差。它的好处是之后再编辑、保存时不会继续损失。</p>
            <h3>WAV 会有多大？</h3>
            <p>CD 音质立体声（44.1 kHz、16 位）约每分钟 10.6 MB，大约是 MP3 的十倍。一首 4 分钟的歌约为 42 MB。</p>''',
    'faq_title': '常见问题',
    'faq': [('如何把 MP3 转为 WAV？', '把 MP3 拖到本页，保持选择 WAV，点击“转换”，然后下载 WAV。转换在您的浏览器中完成。'),
            ('MP3 转 WAV 能提高音质吗？', '不能。WAV 的声音与 MP3 完全相同，只是在之后编辑、保存时不会继续损失。'),
            ('WAV 的位深和采样率是多少？', '16 位 PCM，采样率和声道数与原 MP3 相同。'),
            ('可以一次把多个 MP3 转为 WAV 吗？', '可以。全部拖入即可，它们会依次转换，可以单独下载每个 WAV，也可以打包成 ZIP 下载。'),
            ('我的 MP3 会被上传吗？', '不会。文件在您的浏览器中转换，不会离开您的设备。')],
}},

'wav-to-mp3': {'format': 'mp3', 'en': {
    'title': 'WAV to MP3 Converter — Free, No Upload | AudioTools.dev',
    'description': 'Convert WAV to MP3 in your browser and make files about 10 times smaller. Choose 128–320 kbps, convert one file or a folder at once. Free, no upload.',
    'keywords': 'wav to mp3, wav to mp3 converter, convert wav to mp3, wav to mp3 free, wav to mp3 online, compress wav to mp3',
    'og_title': 'WAV to MP3 Converter — Free, No Upload',
    'app': 'WAV to MP3 Converter',
    'h1': 'WAV to MP3 Converter',
    'lead': 'Make big WAV files about ten times smaller as MP3. Choose the bitrate and convert in your browser.',
    'steps_title': 'How to convert WAV to MP3',
    'steps': [('Drop your WAV', 'One file or a whole folder of them.'),
              ('Choose a bitrate', '128 kbps for speech, 192 kbps for music.'),
              ('Download the MP3', 'Converted on your device, never uploaded.')],
    'body': '''<h2>Convert WAV to MP3 online, free</h2>
            <p>To convert WAV to MP3, drop the WAV on the box above, keep MP3 selected, choose a bitrate and click “Convert”. The MP3 is encoded in your browser with the LAME encoder compiled to WebAssembly; nothing is uploaded.</p>
            <h3>How much smaller will it be?</h3>
            <p>CD-quality WAV takes about 10.6 MB per minute. As MP3 it takes about 1 MB per minute at 128 kbps (11 times smaller), 1.4 MB at 192 kbps (7 times) and 2.4 MB at 320 kbps (4 times).</p>
            <h3>Which bitrate to choose</h3>
            <ul>
                <li>128 kbps — speech, voice recordings, podcasts</li>
                <li>192 kbps — music in high quality, the default</li>
                <li>320 kbps — maximum quality, for archiving music as MP3</li>
            </ul>
            <h3>Recordings from voice recorders and studios</h3>
            <p>Voice recorders, field recorders and DAWs save WAV, which is too big to send. Converting to MP3 makes recordings easy to email or share; drop a whole folder of them to get all the MP3s in one ZIP.</p>
            <p>To pick a size rather than a bitrate, use the <a href="/audio-compressor/">audio compressor</a>, which shows the estimated size before you start.</p>''',
    'faq_title': 'Frequently asked questions',
    'faq': [('How do I convert WAV to MP3?', 'Drop the WAV on this page, keep MP3 selected, choose a bitrate and click Convert, then download the MP3. The conversion happens in your browser.'),
            ('How much smaller will the MP3 be?', 'About 11 times smaller at 128 kbps, 7 times at 192 kbps and 4 times at 320 kbps, compared with CD-quality WAV.'),
            ('Which bitrate should I choose?', '128 kbps for speech, 192 kbps for music, 320 kbps if you want the best quality MP3 can give.'),
            ('Can I convert a whole folder of WAV files?', 'Yes. Select or drop all the files: they are converted one after another, and you can download all the MP3s as a ZIP.'),
            ('Is my WAV uploaded?', 'No. The file is converted in your browser and never leaves your device.')],
}, 'zh': {
    'title': 'WAV 转 MP3 — 免费在线转换，无需上传 | AudioTools.dev',
    'description': '在浏览器中把 WAV 转为 MP3，文件约小 10 倍。可选 128–320 kbps，可一次转换整个文件夹。免费，无需上传。',
    'keywords': 'WAV转MP3, WAV转MP3在线, WAV转MP3免费, WAV转换MP3, WAV压缩成MP3',
    'og_title': 'WAV 转 MP3 — 免费在线转换，无需上传',
    'app': 'WAV 转 MP3 转换器',
    'h1': 'WAV 转 MP3',
    'lead': '把体积很大的 WAV 转为 MP3，文件约小十倍。选择码率，在浏览器中完成转换。',
    'steps_title': '如何把 WAV 转为 MP3',
    'steps': [('拖入 WAV', '一个文件或整个文件夹。'), ('选择码率', '语音选 128 kbps，音乐选 192 kbps。'), ('下载 MP3', '在您的设备上转换，绝不上传。')],
    'body': '''<h2>免费在线把 WAV 转为 MP3</h2>
            <p>要把 WAV 转为 MP3，只需把 WAV 拖到上方的框中，保持选择 MP3，选择码率后点击“转换”。MP3 由编译为 WebAssembly 的 LAME 编码器在浏览器中编码，不上传任何内容。</p>
            <h3>会小多少？</h3>
            <p>CD 音质的 WAV 约每分钟 10.6 MB。转为 MP3 后，128 kbps 约每分钟 1 MB（小 11 倍），192 kbps 约 1.4 MB（小 7 倍），320 kbps 为 2.4 MB（小 4 倍）。</p>
            <h3>如何选择码率</h3>
            <ul>
                <li>128 kbps — 语音、录音、播客</li>
                <li>192 kbps — 高品质音乐，默认选项</li>
                <li>320 kbps — 最高品质，适合以 MP3 存档音乐</li>
            </ul>
            <h3>录音笔和录音室的录音</h3>
            <p>录音笔、外录设备和 DAW 保存的是 WAV，体积太大不便发送。转为 MP3 后，录音就能轻松通过邮件发送或分享；一次拖入整个文件夹，即可把所有 MP3 打包成一个 ZIP。</p>
            <p>如果想按文件大小而不是码率来选择，请使用<a href="/zh/audio-compressor/">音频压缩</a>，它会在开始前显示预计大小。</p>''',
    'faq_title': '常见问题',
    'faq': [('如何把 WAV 转为 MP3？', '把 WAV 拖到本页，保持选择 MP3，选择码率后点击“转换”，然后下载 MP3。转换在您的浏览器中完成。'),
            ('MP3 会小多少？', '与 CD 音质的 WAV 相比，128 kbps 约小 11 倍，192 kbps 约小 7 倍，320 kbps 约小 4 倍。'),
            ('应该选择什么码率？', '语音选 128 kbps，音乐选 192 kbps，想要 MP3 能达到的最佳音质就选 320 kbps。'),
            ('可以一次转换整个文件夹的 WAV 吗？', '可以。选择或拖入所有文件，它们会依次转换，可以把所有 MP3 打包成 ZIP 下载。'),
            ('我的 WAV 会被上传吗？', '不会。文件在您的浏览器中转换，不会离开您的设备。')],
}},
}

OTHER = {'en': ('Other conversions', 'All formats'), 'zh': ('其他转换', '全部格式'), 'es': ('Otras conversiones', 'Todos los formatos')}
LABEL = {'mp4-to-mp3': ('MP4 to MP3', 'MP4 转 MP3', 'MP4 a MP3'), 'video-to-mp3': ('Video to MP3', '视频转 MP3', 'Video a MP3'),
         'mp3-to-wav': ('MP3 to WAV', 'MP3 转 WAV', 'MP3 a WAV'), 'wav-to-mp3': ('WAV to MP3', 'WAV 转 MP3', 'WAV a MP3')}
LANGUAGE_ORDER = ('en', 'zh', 'es', 'pt', 'fr', 'fa', 'ar')


def path(slug, lang):
    return f'/{lang}/{slug}/' if lang != 'en' else f'/{slug}/'


def conversions_list(lang, current=None):
    """Only format pages that exist in this language; used on format and converter pages."""
    i = LANGUAGE_ORDER.index(lang)
    items = [f'<li><a href="{path(s, lang)}">{LABEL[s][i]}</a></li>' for s in PAGES if s != current and lang in PAGES[s]]
    if current:
        items.append(f'<li><a href="{path("converter", lang)}">{OTHER[lang][1]}</a></li>')
    return '<ul class="conversions">' + ''.join(items) + '</ul>'



def with_key_facts(below, base):
    """The base page's Key facts block (scripts/key_facts.py), kept right before the new FAQ."""
    m = re.search(r'        <section class="key-facts".*?</section>\n\n', base, re.S)
    return below.replace('        <section class="faq">', (m.group(0) if m else '') + '        <section class="faq">', 1)

def build(slug, lang):
    page, c = PAGES[slug], PAGES[slug][lang]
    base = ROOT / path('converter', lang).strip('/') / 'index.html'
    s = base.read_text(encoding='utf-8')
    url, en_url = SITE + path(slug, lang), SITE + path(slug, 'en')
    img = f'{SITE}/og/{"zh-" if lang == "zh" else ""}{slug}.png'
    e = lambda v: escape(v, quote=True)

    def sub(pattern, repl, count=1):
        nonlocal s
        s, n = re.subn(pattern, lambda m: repl, s, count=count, flags=re.S)
        assert n, f'{slug}/{lang}: no match for {pattern[:60]}'

    sub(r'<title>[^<]*</title>', f'<title>{escape(c["title"], quote=False)}</title>')
    sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{e(c["description"])}">')
    sub(r'<meta name="keywords" content="[^"]*">', f'<meta name="keywords" content="{e(c["keywords"])}">')
    s = re.sub(r'    <link rel="alternate" hreflang="[^"]+" href="[^"]+">\n', '', s)   # wherever the base page has them
    alternates = ''.join(f'    <link rel="alternate" hreflang="{code}" href="{SITE + path(slug, code)}">\n'
                         for code in LANGUAGE_ORDER if code in page)
    sub(r'<link rel="canonical" href="[^"]*">\n',
        f'<link rel="canonical" href="{url}">\n{alternates}    <link rel="alternate" hreflang="x-default" href="{en_url}">\n')
    for prop, val in [('og:url', url), ('og:title', c['og_title']), ('og:description', c['description']), ('og:image', img), ('og:image:alt', c['og_title'])]:
        sub(rf'<meta property="{prop}" content="[^"]*">', f'<meta property="{prop}" content="{e(val)}">')
    for name, val in [('twitter:title', c['og_title']), ('twitter:description', c['description']), ('twitter:image', img)]:
        sub(rf'<meta name="{name}" content="[^"]*">', f'<meta name="{name}" content="{e(val)}">')
    s = re.sub(r'("@type": "WebApplication",\s*"name": ")[^"]*(",\s*"description": ")[^"]*(",)',
               lambda m: m.group(1) + c['app'] + m.group(2) + c['description'].replace('"', '\\"') + m.group(3), s, count=1)
    sub(r'"url": "https://audiotools\.dev/(?:[a-z]{2}/)?converter/"', f'"url": "{url}"')
    sub(r'<body>', f'<body data-default-format="{page["format"]}">')
    # navigation: this is a format page, not the converter itself
    s = re.sub(r'(<a href="(?:/[a-z]{2})?/converter/") aria-current="page"', r'\1', s)
    # heading and lead
    s = re.sub(r'(<section class="hero">.*?)<h1>[^<]*</h1>(\s*)<p>[^<]*</p>',
               lambda m: m.group(1) + f'<h1>{c["h1"]}</h1>' + m.group(2) + f'<p>{c["lead"]}</p>', s, count=1, flags=re.S)
    # everything under the panel
    steps = ''.join(f'''
                <div class="step">
                    <div class="step-num">{n}</div>
                    <div class="step-title">{t}</div>
                    <div class="step-desc">{d}</div>
                </div>''' for n, (t, d) in enumerate(c['steps'], 1))
    faq = ''.join(f'''
            <div class="faq-item">
                <div class="faq-q">{q}</div>
                <div class="faq-a">{a}</div>
            </div>''' for q, a in c['faq'])
    below = f'''        <section class="how-it-works">
            <h2>{c["steps_title"]}</h2>
            <div class="steps">{steps}
            </div>
        </section>

        <section class="seo-content">
            {c["body"]}
            <h3>{OTHER[lang][0]}</h3>
            {conversions_list(lang, slug)}
        </section>

        <section class="faq">
            <h2>{c["faq_title"]}</h2>{faq}
        </section>'''
    i, j = s.index('        <!-- HOW IT WORKS -->'), s.index('</section>', s.index('<section class="faq">')) + len('</section>')
    s = s[:i] + with_key_facts(below, s) + s[j:]
    s = nav.apply(s, lang, slug)
    out = ROOT / path(slug, lang).strip('/') / 'index.html'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(s, encoding='utf-8')
    print('built', out.relative_to(ROOT))


# ---------- stem pages: the Vocal Remover with drums and bass split ----------

STEM_PAGES = {
'stem-splitter': {'view': 'stems', 'en': {
    'title': 'Stem Splitter Online — Free, No Upload | AudioTools.dev',
    'description': 'Split a song into vocals, drums, bass and the rest in your browser. Free, no account, no upload — the song never leaves your computer.',
    'keywords': 'stem splitter, stem separator, split song into stems, separate drums bass vocals, music stem separation, stem splitter online free, no upload',
    'og_title': 'Stem Splitter — Vocals, Drums, Bass, No Upload',
    'app': 'Stem Splitter',
    'h1': 'Stem Splitter',
    'lead': 'Split a song into vocals, drums, bass and the rest — on your computer, without uploading it.',
    'body': """<h2>Split a song into stems, free and without uploading it</h2>
            <p>Stem Splitter separates a song into four parts: the vocals, the drums, the bass and everything else (guitars, keys, strings). It runs SCNet, an open-source separation model trained on the MUSDB18 music collection, in your browser. The song stays on your computer: nothing is uploaded, there is no account and no limit on the number of songs.</p>
            <h3>How to split a song into stems</h3>
            <ol>
                <li>Drop a song on the box above: MP3, M4A, WAV, FLAC, OGG, or a video.</li>
                <li>Keep “Also split the drums and the bass” ticked and click “Remove vocals”. The first time, the model downloads once (13 MB).</li>
                <li>Open “More stems” under the results and download the parts you need, as MP3 or WAV.</li>
            </ol>
            <h3>What you get</h3>
            <ul>
                <li><strong>Vocals</strong> and the <strong>instrumental</strong> — the voice alone and the song without it.</li>
                <li><strong>Drums</strong>, <strong>bass</strong> and <strong>other</strong> — each part on its own, for remixes, samples or learning a part.</li>
                <li><strong>Without drums</strong> and <strong>without bass</strong> — the song with one part taken out, to play that part along.</li>
            </ul>
            <h3>Computer or phone?</h3>
            <p>Keeping four parts of a whole song needs more memory than the vocals alone, so the drums and the bass are split on computers; on a phone this page makes the vocals and the instrumental. The time is the same as for the vocals alone: the model works out all four parts in every pass anyway, and the page keeps them instead of discarding them.</p>
            <h3>How clean are the stems?</h3>
            <p>A separation model estimates each part, so a stem can keep faint traces of the others, most often on loud passages, in live recordings and in heavily processed mixes. Everything the model does not count as vocals, drums or bass goes to “other”. For less bleed, choose <strong>Cleaner</strong> (SCNet-large); it takes three to four times as long.</p>
            <h3>Privacy</h3>
            <p>The song is decoded and split in your browser with ONNX Runtime Web; only the model file is downloaded, once. AudioTools.dev has no server that could receive your audio.</p>""",
    'faq': [('How do I split a song into stems for free?', 'Drop the song here, keep “Also split the drums and the bass” ticked and start. Under the results, open “More stems” and download the vocals, drums, bass and the rest as MP3 or WAV. It is free, with no account.'),
            ('Is my song uploaded to a server?', 'No. The separation model runs in your browser; only the model file is downloaded, once. The song never leaves your computer.'),
            ('Which stems do I get?', 'Vocals, drums, bass and other (everything else), plus the instrumental and the song without the drums or without the bass.'),
            ('Does it work on a phone?', 'The page works on a phone, but there it splits only the vocals and the instrumental: four parts of a whole song need more memory than a phone browser usually has. Use a computer for the drums and the bass.'),
            ('Can I get the guitar or the piano on its own?', 'No. The model knows four sources: vocals, drums, bass and other. Guitar, piano, strings and synths all go to “other”.')],
}, 'zh': {
    'title': '音轨分离 — 免费分离人声、鼓和贝斯，无需上传 | AudioTools.dev',
    'description': '在浏览器中把歌曲分离为人声、鼓、贝斯和其他乐器。免费、无需账号、无需上传——歌曲不会离开您的电脑。',
    'keywords': '音轨分离, 歌曲分轨, 分离鼓, 分离贝斯, 人声分离, 伴奏提取, 在线分轨, 免费, 无需上传',
    'og_title': '音轨分离 — 人声、鼓、贝斯，无需上传',
    'app': '音轨分离',
    'h1': '音轨分离',
    'lead': '把歌曲分成人声、鼓、贝斯和其他乐器——在您的电脑上完成，无需上传。',
    'body': """<h2>免费分离歌曲音轨，无需上传</h2>
            <p>音轨分离会把一首歌分成四部分：人声、鼓、贝斯和其余所有乐器（吉他、键盘、弦乐等）。它在浏览器中运行在 MUSDB18 音乐数据集上训练的开源分离模型 SCNet。歌曲始终留在您的电脑上：不上传任何内容，无需账号，歌曲数量不限。</p>
            <h3>如何把歌曲分离成音轨</h3>
            <ol>
                <li>把歌曲拖到上面的框中：MP3、M4A、WAV、FLAC、OGG 或视频。</li>
                <li>保持勾选“同时分离鼓和贝斯”，点击“消除人声”。首次使用时会下载一次模型（13 MB）。</li>
                <li>在结果下方展开“更多音轨”，把需要的部分下载为 MP3 或 WAV。</li>
            </ol>
            <h3>您会得到什么</h3>
            <ul>
                <li><strong>人声</strong>和<strong>伴奏</strong>——单独的人声，以及去掉人声的歌曲。</li>
                <li><strong>鼓</strong>、<strong>贝斯</strong>和<strong>其他</strong>——每个部分单独一轨，可用于混音、采样或扒谱。</li>
                <li><strong>去掉鼓</strong>和<strong>去掉贝斯</strong>——去掉其中一个部分的歌曲，方便跟着演奏。</li>
            </ul>
            <h3>电脑还是手机？</h3>
            <p>保留整首歌的四个部分比只保留人声需要更多内存，所以鼓和贝斯只在电脑上分离；在手机上，本页面只生成人声和伴奏。所需时间与只分离人声相同：模型每一次计算本来就会得出全部四个部分，页面只是把它们保留下来，而不是丢掉。</p>
            <h3>分离得有多干净？</h3>
            <p>分离模型只能估计每个部分，所以某一轨可能残留其他部分的轻微痕迹，常见于响亮的段落、现场录音和经过大量处理的混音。模型不认为是人声、鼓或贝斯的声音都会归入“其他”。想减少串音，请选择<strong>更干净</strong>（SCNet-large），用时约为三到四倍。</p>
            <h3>隐私</h3>
            <p>歌曲在您的浏览器中用 ONNX Runtime Web 解码和分离，只会下载一次模型文件。AudioTools.dev 没有可以接收您音频的服务器。</p>""",
    'faq': [('如何免费把歌曲分离成音轨？', '把歌曲拖到这里，保持勾选“同时分离鼓和贝斯”，然后开始。在结果下方展开“更多音轨”，把人声、鼓、贝斯和其他乐器下载为 MP3 或 WAV。完全免费，无需账号。'),
            ('我的歌曲会上传到服务器吗？', '不会。分离模型在您的浏览器中运行，只会下载一次模型文件。歌曲绝不离开您的电脑。'),
            ('会得到哪些音轨？', '人声、鼓、贝斯和其他（其余所有乐器），以及伴奏和去掉鼓或去掉贝斯的版本。'),
            ('手机上能用吗？', '页面在手机上可以使用，但只分离人声和伴奏：整首歌的四个部分需要的内存通常超过手机浏览器所能提供的。要分离鼓和贝斯，请用电脑。'),
            ('能单独分离吉他或钢琴吗？', '不能。模型只认识四种来源：人声、鼓、贝斯和其他。吉他、钢琴、弦乐和合成器都归入“其他”。')],
}},
'drum-remover': {'view': 'nodrums', 'en': {
    'title': 'Drum Remover — Remove Drums from a Song, Free | AudioTools.dev',
    'description': 'Remove the drums from any song to play along, or keep the drums alone. Free, no account, no upload — the song is split on your computer.',
    'keywords': 'drum remover, remove drums from song, drumless track, drumless backing track, extract drums from song, drum isolation, play along drums, no upload',
    'og_title': 'Drum Remover — Drumless Tracks, No Upload',
    'app': 'Drum Remover',
    'h1': 'Drum Remover',
    'lead': 'Take the drums out of a song to play along — or keep only the drums. On your computer, never uploaded.',
    'body': """<h2>Make a drumless track, free and without uploading the song</h2>
            <p>Drum Remover splits a song with SCNet, an open-source separation model, and gives you the song without its drums — a backing track for drummers — and the drums on their own. The vocals, the bass and the rest come as separate files too. It runs in your browser, so the song never leaves your computer; there is no account and no limit on the number of songs.</p>
            <h3>How to remove the drums from a song</h3>
            <ol>
                <li>Drop a song on the box above: MP3, M4A, WAV, FLAC, OGG, or a video.</li>
                <li>Keep “Also split the drums and the bass” ticked and click “Remove vocals”: the same pass separates the drums. The first time, the model downloads once (13 MB).</li>
                <li>Under “More stems”, play or download “Without drums”, or the drums alone, as MP3 or WAV.</li>
            </ol>
            <h3>What drummers use it for</h3>
            <ul>
                <li><strong>Playing along</strong> — the drumless track keeps the vocals, the bass and the other instruments, so you take the drummer’s place.</li>
                <li><strong>Learning a part</strong> — the drums alone are easier to follow. To slow them down without changing the pitch, continue in the <a href="/audio-speed-changer/">audio speed changer</a>.</li>
                <li><strong>Covers and lessons</strong> — record yourself over the original band, or show a pupil the part on its own.</li>
            </ul>
            <h3>Computer or phone?</h3>
            <p>Splitting the drums keeps four parts of the whole song in memory, so it runs on computers; on a phone this page makes the vocals and the instrumental only. On a computer it takes as long as removing the vocals: the model works out all four parts in every pass anyway.</p>
            <h3>How clean is it?</h3>
            <p>A separation model estimates the drums, so faint cymbals or reverb can stay in the drumless track, most often in live recordings and heavily processed mixes. For less of them, choose <strong>Cleaner</strong> (SCNet-large); it takes three to four times as long.</p>
            <h3>Privacy</h3>
            <p>The song is decoded and split in your browser with ONNX Runtime Web; only the model file is downloaded, once. AudioTools.dev has no server that could receive your audio.</p>""",
    'faq': [('How do I remove the drums from a song?', 'Drop the song here, keep “Also split the drums and the bass” ticked and start. Under “More stems”, download “Without drums” as MP3 or WAV. It is free, with no account.'),
            ('Can I get only the drums?', 'Yes. “Drums” under “More stems” is the drum track on its own.'),
            ('Is my song uploaded to a server?', 'No. The separation model runs in your browser; only the model file is downloaded, once. The song never leaves your computer.'),
            ('Does it work on a phone?', 'The page works on a phone, but there it splits only the vocals and the instrumental, because the drums need more memory than a phone browser usually has. Use a computer to remove the drums.'),
            ('Why can I still hear some cymbals?', 'A separation model estimates the drums; it cannot know them exactly. Cymbals and reverb can leave faint traces, especially in live recordings. Cleaner, on a computer, leaves less.')],
}, 'zh': {
    'title': '去鼓伴奏 — 免费去掉歌曲里的鼓，无需上传 | AudioTools.dev',
    'description': '去掉任意歌曲中的鼓，方便跟着打鼓；也可以只保留鼓声。免费、无需账号、无需上传——歌曲在您的电脑上分离。',
    'keywords': '去鼓, 去鼓伴奏, 无鼓伴奏, 去掉歌曲里的鼓, 提取鼓声, 鼓分离, 打鼓伴奏, 免费, 无需上传',
    'og_title': '去鼓伴奏 — 无鼓伴奏，无需上传',
    'app': '去鼓伴奏',
    'h1': '去鼓伴奏',
    'lead': '去掉歌曲里的鼓，跟着打鼓——或者只保留鼓声。在您的电脑上完成，绝不上传。',
    'body': """<h2>免费制作无鼓伴奏，无需上传歌曲</h2>
            <p>去鼓伴奏用开源分离模型 SCNet 分离歌曲，给您去掉鼓的歌曲（鼓手的练习伴奏）和单独的鼓声。人声、贝斯和其他乐器也会作为单独的文件提供。它在浏览器中运行，歌曲绝不离开您的电脑；无需账号，歌曲数量不限。</p>
            <h3>如何去掉歌曲里的鼓</h3>
            <ol>
                <li>把歌曲拖到上面的框中：MP3、M4A、WAV、FLAC、OGG 或视频。</li>
                <li>保持勾选“同时分离鼓和贝斯”，点击“消除人声”：同一次计算就会分离出鼓。首次使用时会下载一次模型（13 MB）。</li>
                <li>在“更多音轨”中试听或下载“去掉鼓”，或者单独的鼓声，格式为 MP3 或 WAV。</li>
            </ol>
            <h3>鼓手用它做什么</h3>
            <ul>
                <li><strong>跟着演奏</strong>——无鼓伴奏保留了人声、贝斯和其他乐器，由您来担任鼓手。</li>
                <li><strong>扒鼓谱</strong>——单独的鼓声更容易听清。想放慢而不变调，可以继续用<a href="/zh/audio-speed-changer/">音频变速</a>。</li>
                <li><strong>翻奏和教学</strong>——跟着原乐队录制自己的演奏，或者把鼓的部分单独放给学生听。</li>
            </ul>
            <h3>电脑还是手机？</h3>
            <p>分离鼓需要在内存中保留整首歌的四个部分，所以只在电脑上运行；在手机上，本页面只生成人声和伴奏。在电脑上，用时与消除人声相同：模型每一次计算本来就会得出全部四个部分。</p>
            <h3>分离得有多干净？</h3>
            <p>分离模型只能估计鼓声，所以无鼓伴奏里可能残留轻微的镲片或混响，常见于现场录音和经过大量处理的混音。想减少残留，请选择<strong>更干净</strong>（SCNet-large），用时约为三到四倍。</p>
            <h3>隐私</h3>
            <p>歌曲在您的浏览器中用 ONNX Runtime Web 解码和分离，只会下载一次模型文件。AudioTools.dev 没有可以接收您音频的服务器。</p>""",
    'faq': [('如何去掉歌曲里的鼓？', '把歌曲拖到这里，保持勾选“同时分离鼓和贝斯”，然后开始。在“更多音轨”中把“去掉鼓”下载为 MP3 或 WAV。完全免费，无需账号。'),
            ('可以只要鼓声吗？', '可以。“更多音轨”中的“鼓”就是单独的鼓声。'),
            ('我的歌曲会上传到服务器吗？', '不会。分离模型在您的浏览器中运行，只会下载一次模型文件。歌曲绝不离开您的电脑。'),
            ('手机上能用吗？', '页面在手机上可以使用，但只分离人声和伴奏，因为分离鼓需要的内存通常超过手机浏览器所能提供的。要去掉鼓，请用电脑。'),
            ('为什么还能听到一点镲片声？', '分离模型只能估计鼓声，无法完全精确。镲片和混响可能留下轻微痕迹，尤其是现场录音。在电脑上使用“更干净”，残留更少。')],
}},
}

STEM_RELATED = {'en': ('Related tools', [('vocal-remover', 'Vocal Remover'), ('stem-splitter', 'Stem Splitter'), ('drum-remover', 'Drum Remover'), ('audio-speed-changer', 'Speed Changer')]),
                'zh': ('相关工具', [('vocal-remover', '人声消除'), ('stem-splitter', '音轨分离'), ('drum-remover', '去鼓伴奏'), ('audio-speed-changer', '音频变速')])}


def build_stem(slug, lang):
    page, c = STEM_PAGES[slug], STEM_PAGES[slug][lang]
    base = ROOT / ('zh/vocal-remover' if lang == 'zh' else 'vocal-remover') / 'index.html'
    s = base.read_text(encoding='utf-8')
    url, en_url, zh_url = SITE + path(slug, lang), SITE + path(slug, 'en'), SITE + path(slug, 'zh')
    e = lambda v: escape(v, quote=True)

    def sub(pattern, repl, count=1):
        nonlocal s
        s, n = re.subn(pattern, lambda m: repl, s, count=count, flags=re.S)
        assert n, f'{slug}/{lang}: no match for {pattern[:60]}'

    sub(r'<title>[^<]*</title>', f'<title>{escape(c["title"], quote=False)}</title>')
    sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{e(c["description"])}">')
    sub(r'<meta name="keywords" content="[^"]*">', f'<meta name="keywords" content="{e(c["keywords"])}">')
    s = re.sub(r'    <link rel="alternate" hreflang="[^"]+" href="[^"]+">\n', '', s)
    sub(r'<link rel="canonical" href="[^"]*">\n',
        f'<link rel="canonical" href="{url}">\n    <link rel="alternate" hreflang="en" href="{en_url}">\n'
        f'    <link rel="alternate" hreflang="zh" href="{zh_url}">\n    <link rel="alternate" hreflang="x-default" href="{en_url}">\n')
    for prop, val in [('og:url', url), ('og:title', c['og_title']), ('og:description', c['description']), ('og:image:alt', c['og_title'])]:
        sub(rf'<meta property="{prop}" content="[^"]*">', f'<meta property="{prop}" content="{e(val)}">')
    for name, val in [('twitter:title', c['og_title']), ('twitter:description', c['description'])]:
        sub(rf'<meta name="{name}" content="[^"]*">', f'<meta name="{name}" content="{e(val)}">')
    # the Vocal Remover's WebApplication markup is on one line: "name", "url", "description" in a row
    sub(r'"name":"[^"]*","url":"https://audiotools\.dev/(?:zh/)?vocal-remover/","description":"[^"]*"',
        f'"name":"{c["app"]} — AudioTools.dev","url":"{url}","description":"{c["description"]}"')
    sub(r'<body>', f'<body data-view="{page["view"]}">')
    # no current item in the navigation; the language menu links the existing versions of this page
    s = re.sub(r'(<a href="(?:/zh)?/vocal-remover/") aria-current="page"', r'\1', s)
    s = re.sub(r'(<section class="hero">.*?)<h1>[^<]*</h1>(\s*)<p>[^<]*</p>',
               lambda m: m.group(1) + f'<h1>{c["h1"]}</h1>' + m.group(2) + f'<p>{c["lead"]}</p>', s, count=1, flags=re.S)
    title, links = STEM_RELATED[lang]
    related = ''.join(f'<li><a href="{path(t, lang)}">{n}</a></li>' for t, n in links if t != slug)
    faq = ''.join(f'\n            <div class="faq-item"><div class="faq-q">{q}</div><div class="faq-a">{a}</div></div>' for q, a in c['faq'])
    below = f"""        <section class="seo-content">
            {c["body"]}
            <h3>{title}</h3>
            <ul class="conversions">{related}</ul>
        </section>

        <section class="faq">
            <h2>{'常见问题' if lang == 'zh' else 'Frequently asked questions'}</h2>{faq}
        </section>"""
    i, j = s.index('        <div class="features">'), s.index('</section>', s.index('<section class="faq">')) + len('</section>')
    s = s[:i] + with_key_facts(below, s) + s[j:]
    s = nav.apply(s, lang, slug)
    out = ROOT / path(slug, lang).strip('/') / 'index.html'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(s, encoding='utf-8')
    print('built', out.relative_to(ROOT))


def link_from_converters():
    """The localized conversion links on each converter page, kept in step with PAGES."""
    for lang, rel, title in [('en', 'converter', 'Popular conversions'), ('zh', 'zh/converter', '常用转换'),
                             ('es', 'es/converter', 'Conversiones populares')]:
        f = ROOT / rel / 'index.html'
        s = f.read_text(encoding='utf-8')
        block = (f'        <!-- CONVERSIONS (scripts/build_landing.py) -->\n        <section class="seo-content">\n            <h2>{title}</h2>\n'
                 f'            {conversions_list(lang)}\n        </section>\n        <!-- /CONVERSIONS -->\n\n')
        s = re.sub(r'        <!-- CONVERSIONS .*?<!-- /CONVERSIONS -->\n\n', '', s, flags=re.S)
        s = s.replace('        <!-- FAQ -->', block + '        <!-- FAQ -->', 1)
        f.write_text(s, encoding='utf-8')


def main():
    link_from_converters()
    for slug in PAGES:
        for lang in LANGUAGE_ORDER:
            if lang in PAGES[slug]:
                build(slug, lang)
    for slug in STEM_PAGES:
        for lang in ('en', 'zh'):
            build_stem(slug, lang)
    subprocess.run([sys.executable, str(ROOT / 'scripts' / 'nav.py')], check=True)
    subprocess.run([sys.executable, str(ROOT / 'scripts' / 'seo_sync.py')], check=True)


if __name__ == '__main__':
    main()
