# Spanish translations and page configuration for scripts/build_i18n.py.
from .zh import ALLOWED

CODE = 'es'
HTML_LANG = 'es'
OG_LOCALE = 'es_ES'
OG_PREFIX = ''  # Use the existing English social images until localized assets are commissioned.
PAGES = ['home', 'converter', 'vocal-remover', 'mp4-to-mp3', 'text-to-speech']
BUILT = ['home', 'converter', 'vocal-remover', 'text-to-speech']
HAND_MADE = []
MAIN_ARIA = 'Navegación principal'
FOOTER_ARIA = 'Todas las herramientas'
FOOTER_TEXT = 'Herramientas de audio gratuitas y de código abierto que se ejecutan en tu navegador. Desarrollado por'
FOOTER_SUFFIX = ''
FOOTER_ITEMS = [('converter', 'Conversor'), ('voice-to-text', 'Voz a texto'), ('text-to-speech', 'Texto a voz'), ('audio-trimmer', 'Recorte'),
                ('audio-speed-changer', 'Velocidad'), ('volume-booster', 'Volumen'), ('audio-joiner', 'Unir'), ('audio-compressor', 'Compresor'),
                ('vocal-remover', 'Quitar voz'), ('slowed-reverb', 'Slowed + Reverb')]
FOOTER_META = [('/about/', 'Acerca de'), ('/changelog/', 'Novedades'), ('/privacy/', 'Privacidad'), ('/terms/', 'Términos')]
SUPPORT_TEXT = 'Apoya el proyecto'

COMMON = [
    ('<p class="no-touch"><strong>Drop an audio file here</strong></p>', '<p class="no-touch"><strong>Arrastra un archivo de audio aquí</strong></p>'),
    ('<button type="button" class="dz-choose">Choose file</button>', '<button type="button" class="dz-choose">Elegir archivo</button>'),
    ('<button type="button" class="dz-choose">Choose files</button>', '<button type="button" class="dz-choose">Elegir archivos</button>'),
    ('<p>MP3, WAV, FLAC, OGG, M4A — processed locally, never uploaded</p>', '<p>MP3, WAV, FLAC, OGG, M4A: se procesan localmente y nunca se suben</p>'),
    ('title="Remove"', 'title="Eliminar"'),
    ('>Reset</button>', '>Restablecer</button>'),
    ('<label class="out-format">Format <select', '<label class="out-format">Formato <select'),
    ('>WAV · lossless</option>', '>WAV · sin pérdida</option>'),
    ('<div class="feature-title">100% Private</div>', '<div class="feature-title">100 % privado</div>'),
    ('<h2>Frequently asked questions</h2>', '<h2>Preguntas frecuentes</h2>'),
    ('<h3>How it works</h3>', '<h3>Cómo funciona</h3>'),
    ('<h3>Common use cases</h3>', '<h3>Usos habituales</h3>'),
    ("alert('Could not decode this audio file. Try a different format (MP3, WAV, FLAC, OGG, M4A).');", "alert('No se pudo decodificar este archivo de audio. Prueba otro formato (MP3, WAV, FLAC, OGG, M4A).');"),
]

HOME = [
    ('title="LLM info"', 'title="Información para LLM"'),
    ('Free Online Audio Tools — No Upload | AudioTools.dev', 'Herramientas de audio gratis, sin subir archivos | AudioTools.dev'),
    ('Free audio tools that run in your browser: convert, trim, join, boost, change speed, compress, remove vocals, text to speech and voice to text. No upload.',
     'Herramientas de audio gratis en tu navegador: quita la voz, convierte, recorta, une, comprime y transcribe. Sin subir archivos ni registrarte.'),
    ('audio tools online, audio converter, voice to text, text to speech, audio trimmer, mp3 converter, audio editor online, free audio tools, browser audio processing',
     'herramientas de audio online, conversor de audio, voz a texto, texto a voz, recortar audio, conversor mp3, editor de audio online, quitar voz de una canción, convertir mp4 a mp3'),
    ('Audio tools that never upload your files — AudioTools.dev', 'Herramientas de audio que nunca suben tus archivos — AudioTools.dev'),
    ('Free open source audio processing tools that run in your browser.', 'Herramientas gratuitas y de código abierto para procesar audio en tu navegador.'),
    ('AudioTools Online Tools', 'Herramientas de audio online de AudioTools'),
    ('<h1>Audio tools that never upload your files.</h1>', '<h1>Herramientas de audio que nunca suben tus archivos.</h1>'),
    ('Convert, trim, join, boost, slow down, compress, remove vocals, add reverb, read aloud and transcribe — right here in your browser. Free, with no account and no limits.',
     'Convierte, recorta, une, aumenta el volumen, cambia la velocidad, comprime, quita la voz, añade reverberación, lee en voz alta y transcribe, directamente en tu navegador. Gratis, sin cuenta ni límites.'),
    ('<li>No uploads</li><li>No account</li><li>No usage limits</li><li>Open source, MIT</li>',
     '<li>Sin subidas</li><li>Sin cuenta</li><li>Sin límites de uso</li><li>Código abierto, MIT</li>'),
    ('aria-label="Find the right tool"', 'aria-label="Encuentra la herramienta adecuada"'),
    ('<span class="no-touch">Drop an audio or video file</span><span class="touch-only">Start with an audio or video file</span>',
     '<span class="no-touch">Arrastra un archivo de audio o video</span><span class="touch-only">Empieza con un archivo de audio o video</span>'),
    ("It's analyzed in this tab, and we suggest the right tool for it.", 'Se analiza en esta pestaña y te sugerimos la herramienta adecuada.'),
    ('>Choose a file</button>', '>Elegir un archivo</button>'),
    ('>Or say what you need</label>', '>O explica qué necesitas</label>'),
    ('placeholder="compress to 10 MB, keep the first 30 s…"', 'placeholder="comprimir a 10 MB, conservar los primeros 30 s…"'),
    ('<h2>What should happen to your sound?</h2>', '<h2>¿Qué quieres hacer con tu audio?</h2>'),
    ('Each tool shows what it does to the waveform.', 'Cada herramienta muestra cómo modifica la forma de onda.'),
    ('<b>Convert</b>', '<b>Convertir</b>'),
    ('Change the format of any recording.', 'Cambia el formato de cualquier grabación.'),
    ('Audio or video to MP3, M4A, WAV, FLAC', 'Audio o video a MP3, M4A, WAV, FLAC'),
    ('<b>Trim</b>', '<b>Recortar</b>'),
    ('Keep only the part you need.', 'Conserva solo la parte que necesitas.'),
    ('Visual waveform, exact timestamps', 'Forma de onda visual y tiempos exactos'),
    ('<b>Join</b>', '<b>Unir</b>'),
    ('Merge several files into one.', 'Une varios archivos en uno solo.'),
    ('Reorder, crossfade up to 3 s', 'Reordena y añade fundidos de hasta 3 s'),
    ('<b>Boost volume</b>', '<b>Aumentar volumen</b>'),
    ('Make quiet audio louder, or normalize it.', 'Aumenta el volumen de audios bajos o normalízalo.'),
    ('Up to 500%, soft limiter', 'Hasta el 500 %, limitador suave'),
    ('<b>Change speed</b>', '<b>Cambiar velocidad</b>'),
    ('Slow down or speed up, pitch stays put.', 'Acelera o ralentiza sin cambiar el tono.'),
    ('<b>Compress</b>', '<b>Comprimir</b>'),
    ('Make the file smaller for email or chat.', 'Reduce el tamaño del archivo para correo o chat.'),
    ('<b>Read aloud</b>', '<b>Leer en voz alta</b>'),
    ('Turn written text into speech.', 'Convierte texto escrito en voz.'),
    ('50+ languages, adjustable voice', 'Más de 50 idiomas y voz ajustable'),
    ('<b>Transcribe</b>', '<b>Transcribir</b>'),
    ('Turn speech into text, privately with Whisper.', 'Convierte voz en texto de forma privada con Whisper.'),
    ('Files, recordings or live dictation', 'Archivos, grabaciones o dictado en directo'),
    ('<em class="strip-tag">Most used</em>', '<em class="strip-tag">Lo más usado</em>'),
    ('<b>Remove vocals from a song</b>', '<b>Quitar la voz de una canción</b>'),
    ('Split any song into the instrumental and the voice: karaoke tracks, acapellas, a practice mix with a little voice left in. On a computer it also separates drums and bass.',
     'Separa cualquier canción en la pista instrumental y la voz: karaoke, a capela o una mezcla para practicar con un poco de voz. En un ordenador también separa la batería y el bajo.'),
    ('Hear a 30-second preview first. The song never leaves your device.', 'Escucha antes una vista previa de 30 segundos. La canción nunca sale de tu dispositivo.'),
    ('A slower, deeper version in a big room, or sped up.', 'Una versión más lenta y profunda con espacio, o acelerada.'),
    ('Hear it as you adjust', 'Escucha los cambios en tiempo real'),
    ('<h2>Where your file goes</h2>', '<h2>Adónde va tu archivo</h2>'),
    ("Nowhere you can't see. Every step runs inside the browser tab you're reading this in.", 'A ningún lugar que no puedas ver. Cada paso se ejecuta en esta pestaña del navegador.'),
    ('<b>Your file</b><p>On your computer or phone</p>', '<b>Tu archivo</b><p>En tu ordenador o teléfono</p>'),
    ('<b>This browser tab</b><p>Decodes, edits and encodes the audio with Web Audio and WebAssembly</p>',
     '<b>Esta pestaña del navegador</b><p>Decodifica, edita y codifica el audio con Web Audio y WebAssembly</p>'),
    ('<b>Your downloads</b><p>The result, saved by your browser</p>', '<b>Tus descargas</b><p>El resultado, guardado por tu navegador</p>'),
    ('<s>A server</s><span>There isn\'t one. AudioTools.dev is a set of static pages.</span>',
     '<s>Un servidor</s><span>No hay ninguno. AudioTools.dev es un conjunto de páginas estáticas.</span>'),
    ('<h3>Check it yourself</h3>', '<h3>Compruébalo tú mismo</h3>'),
    ("Open your browser's developer tools, go to the Network tab and process a file. No request carries your audio.",
     'Abre las herramientas para desarrolladores, ve a la pestaña Red y procesa un archivo. Ninguna solicitud contiene tu audio.'),
    ('<h3>Read every line</h3>', '<h3>Lee cada línea</h3>'),
    ('The code is open source under the MIT license.', 'El código es abierto y está bajo la licencia MIT.'),
    ('See it on GitHub', 'Ver en GitHub'),
    ('how it works', 'cómo funciona'),
    ('<h2>For your terminal, from the same author</h2>', '<h2>Para tu terminal, del mismo autor</h2>'),
    ('Pure Go converter, no FFmpeg, one binary', 'Conversor en Go puro, sin FFmpeg, en un solo binario'),
    ('Bulk voice message transcription with Whisper', 'Transcripción por lotes de mensajes de voz con Whisper'),
    ('Identify and tag a whole music folder', 'Identifica y etiqueta una carpeta completa de música'),
    ('AI noise removal for audiobooks', 'Eliminación de ruido en audiolibros mediante redes neuronales'),
    ('<h2>AudioTools.dev — free browser-based audio processing</h2>', '<h2>AudioTools.dev: procesamiento de audio gratuito en el navegador</h2>'),
    ('AudioTools.dev is a collection of free, open-source audio tools that run entirely in your browser. No files are uploaded to any server — all processing happens locally using modern Web APIs (Web Audio API, Web Speech API, MediaRecorder API). Every tool is free, with no limits, no ads, and no account required.',
     'AudioTools.dev es una colección de herramientas de audio gratuitas y de código abierto que funcionan completamente en tu navegador. Ningún archivo se sube a un servidor: todo se procesa localmente con API web modernas (Web Audio API, Web Speech API y MediaRecorder API). Todas las herramientas son gratuitas, sin límites, anuncios ni registro.'),
    ('>How each tool works</summary>', '>Cómo funciona cada herramienta</summary>'),
    ('<p>Convert audio (<strong>WAV, FLAC, OGG, AAC, M4A, WebM</strong>) or the soundtrack of a video (<strong>MP4, MOV, MKV</strong>) to <strong>MP3, M4A, WAV or FLAC</strong>. The <a href="/converter/">audio converter</a> reads the file in pieces with the browser\'s built-in codecs, then re-encodes it in the target format. WAV encoding is native and MP3 uses the LAME encoder (lamejs). File sizes up to several hundred MB are supported depending on your device\'s memory.</p>',
     '<p>Convierte audio (<strong>WAV, FLAC, OGG, AAC, M4A, WebM</strong>) o la pista de sonido de un video (<strong>MP4, MOV, MKV</strong>) a <strong>MP3, M4A, WAV o FLAC</strong>. El <a href="/converter/">conversor de audio</a> lee el archivo por partes con los códecs del navegador y lo vuelve a codificar en el formato elegido. WAV se codifica de forma nativa y MP3 usa el codificador LAME (lamejs). Se admiten archivos de varios cientos de MB, según la memoria del dispositivo.</p>'),
    ('<p>Real-time speech transcription using the <strong>Web Speech Recognition API</strong>. The <a href="/voice-to-text/">voice-to-text</a> tool supports 60+ languages including English, Spanish, French, German, Japanese, Chinese, Korean, Russian, Arabic, Hindi, and many more. Punctuation and formatting are automatic. Great for transcribing meetings, lectures, interviews, and voice notes. <strong>Private mode</strong> transcribes audio files and recordings with the Whisper speech model running entirely in your browser — the audio never leaves your device.</p>',
     '<p>Transcripción de voz en tiempo real con la <strong>Web Speech Recognition API</strong>. La herramienta de <a href="/voice-to-text/">voz a texto</a> admite más de 60 idiomas, incluidos inglés, español, francés, alemán, japonés, chino, coreano, ruso, árabe e hindi. La puntuación y el formato son automáticos. Es útil para reuniones, clases, entrevistas y notas de voz. El <strong>modo privado</strong> transcribe archivos y grabaciones con Whisper completamente en tu navegador: el audio nunca sale de tu dispositivo.</p>'),
    ('<p>Convert written text to natural-sounding speech using the <strong>Web Speech Synthesis API</strong>. The <a href="/text-to-speech/">text-to-speech</a> tool offers 50+ voices across dozens of languages. Adjust speed (0.25x to 3x), pitch, and volume. Useful for proofreading, language learning, accessibility, and content creation.</p>',
     '<p>Convierte texto escrito en voz natural con la <strong>Web Speech Synthesis API</strong>. La herramienta de <a href="/text-to-speech/">texto a voz</a> ofrece más de 50 voces en decenas de idiomas. Ajusta la velocidad (0,25× a 3×), el tono y el volumen. Es útil para corregir textos, aprender idiomas, mejorar la accesibilidad y crear contenido.</p>'),
    ('<p>Cut and trim audio files with a <strong>visual waveform editor</strong>. The <a href="/audio-trimmer/">audio trimmer</a> shows your file as a waveform — drag the start and end handles to select the portion you want, preview the selection, and download the result as MP3 or WAV. Uses OfflineAudioContext for precise sample-accurate trimming.</p>',
     '<p>Corta y recorta archivos de audio con un <strong>editor visual de forma de onda</strong>. La <a href="/audio-trimmer/">herramienta de recorte</a> muestra el archivo como una onda: arrastra los controles de inicio y fin, escucha la selección y descarga el resultado en MP3 o WAV. Usa OfflineAudioContext para recortar con precisión de muestra.</p>'),
    ('<p>Slow down or speed up audio from <strong>0.25x to 4x without changing pitch</strong>. The <a href="/audio-speed-changer/">audio speed changer</a> uses a WSOLA (Waveform Similarity Overlap-Add) time-stretching algorithm, so voices stay natural instead of sounding like chipmunks. Useful for language learning, transcription, and practising music.</p>',
     '<p>Acelera o ralentiza el audio de <strong>0,25× a 4× sin cambiar el tono</strong>. El <a href="/audio-speed-changer/">cambiador de velocidad</a> usa el algoritmo WSOLA (Waveform Similarity Overlap-Add), para que las voces suenen naturales. Es útil para aprender idiomas, transcribir y practicar música.</p>'),
    ('<p>Make quiet recordings louder — boost up to 500% or <strong>normalize</strong> to a consistent peak level. The <a href="/volume-booster/">volume booster</a> applies a soft limiter when you push past the ceiling, so peaks are rounded off instead of crackling. Good for phone recordings, podcasts, and audiobook chapters.</p>',
     '<p>Aumenta el volumen de grabaciones bajas hasta un 500 % o <strong>normaliza</strong> el pico a un nivel uniforme. El <a href="/volume-booster/">amplificador de volumen</a> aplica un limitador suave al superar el nivel máximo para evitar chasquidos. Es útil para grabaciones de teléfono, pódcasts y capítulos de audiolibros.</p>'),
    ('<p>Merge multiple audio files into one track. The <a href="/audio-joiner/">audio joiner</a> lets you reorder tracks by drag and drop, mix different formats, and add a <strong>crossfade</strong> between tracks for seamless transitions. The result is saved as MP3 or WAV.</p>',
     '<p>Combina varios archivos de audio en una sola pista. La herramienta para <a href="/audio-joiner/">unir audio</a> permite reordenar las pistas arrastrándolas, mezclar formatos y añadir un <strong>fundido cruzado</strong> entre ellas. El resultado se guarda en MP3 o WAV.</p>'),
    ('<p>Reduce audio file size by re-encoding to <strong>MP3 at the bitrate and sample rate you choose</strong>. With the <a href="/audio-compressor/">audio compressor</a>, a 44 MB WAV can become about 4 MB at 128 kbps — handy for email attachments and messaging apps.</p>',
     '<p>Reduce el tamaño del audio volviéndolo a codificar en <strong>MP3 con la tasa de bits y de muestreo que elijas</strong>. Con el <a href="/audio-compressor/">compresor de audio</a>, un WAV de 44 MB puede quedar en unos 4 MB a 128 kbps, ideal para correo y mensajería.</p>'),
    ('<h3>Vocal Remover</h3>', '<h3>Quitar voz</h3>'),
    ('<p>Split a song into an <strong>instrumental (karaoke) track and the vocals</strong>. The <a href="/vocal-remover/">vocal remover</a> runs the SCNet separation model in your browser, and a 30-second preview lets you hear the result before you process the whole song. On a computer the <a href="/stem-splitter/">stem splitter</a> also separates drums, bass and the other instruments.</p>',
     '<p>Separa una canción en una <strong>pista instrumental (karaoke) y la voz</strong>. La herramienta para <a href="/vocal-remover/">quitar la voz</a> ejecuta el modelo de separación SCNet en tu navegador, y una vista previa de 30 segundos te deja oír el resultado antes de procesar la canción completa. En un ordenador, el <a href="/stem-splitter/">separador de pistas</a> también separa la batería, el bajo y los demás instrumentos.</p>'),
    ('<h3>Slowed + Reverb</h3>', '<h3>Slowed + Reverb</h3>'),
    ('<p>Make a <strong>slowed + reverb</strong>, sped-up or nightcore version of a song. The <a href="/slowed-reverb/">slowed + reverb</a> tool lets you set the speed and the reverb and hear each change as you go, then download MP3 or WAV.</p>',
     '<p>Crea una versión <strong>slowed + reverb</strong>, acelerada o nightcore de una canción. La herramienta <a href="/slowed-reverb/">slowed + reverb</a> te deja ajustar la velocidad y la reverberación y oír cada cambio al momento; después descarga MP3 o WAV.</p>'),
    ('<h3>How browser audio processing works</h3>', '<h3>Cómo funciona el procesamiento de audio en el navegador</h3>'),
    ('Modern browsers include powerful audio processing capabilities through the Web Audio API. When you load a file, the browser decodes it into raw PCM audio data (an AudioBuffer). This data can then be processed — trimmed, converted, analyzed, or played back — entirely in JavaScript. The result is encoded back into a file format and downloaded. No network requests are made during processing.',
     'Los navegadores modernos incluyen potentes funciones de audio mediante la Web Audio API. Al cargar un archivo, el navegador lo decodifica en datos PCM sin procesar (un AudioBuffer). Después puede recortarlo, convertirlo, analizarlo o reproducirlo completamente en JavaScript. El resultado se codifica y se descarga sin realizar solicitudes de red durante el procesamiento.'),
    ('<h3>Privacy & security</h3>', '<h3>Privacidad y seguridad</h3>'),
    ('Your audio files never leave your device: there is no server-side processing and nothing is uploaded. The site uses Google Analytics for anonymous page-view statistics only — it never sees your audio or the files you process (see the <a href="/privacy/">privacy policy</a>). The entire source code is available on <a href="https://github.com/formeo" target="_blank" rel="noopener">GitHub</a> under the MIT license for full transparency.',
     'Tus archivos de audio nunca salen de tu dispositivo: no hay procesamiento en servidores ni subidas. El sitio usa Google Analytics solo para estadísticas anónimas de páginas vistas y nunca recibe tu audio ni tus archivos (consulta la <a href="/privacy/">política de privacidad</a>). Todo el código fuente está disponible en <a href="https://github.com/formeo" target="_blank" rel="noopener">GitHub</a> bajo la licencia MIT.'),
    ('Also check out our developer tools at <a href="https://www.devtoolkit.site/" target="_blank" rel="noopener">DevToolKit.site</a> — 21 free browser-based tools for JSON formatting, JWT decoding, PostgreSQL config generation, and more.',
     'Descubre también las herramientas para desarrolladores de <a href="https://www.devtoolkit.site/" target="_blank" rel="noopener">DevToolKit.site</a>: 21 utilidades gratuitas en el navegador para formatear JSON, decodificar JWT, generar configuraciones de PostgreSQL y más.'),
    ('<h2>Frequently asked questions</h2>', '<h2>Preguntas frecuentes</h2>'),
    ('Are AudioTools really free?', '¿AudioTools es realmente gratuito?'),
    ('Yes, all tools are completely free with no limits, no ads, and no sign-up. The entire project is open source under the MIT license.',
     'Sí, todas las herramientas son completamente gratuitas, sin límites, anuncios ni registro. Todo el proyecto es de código abierto bajo la licencia MIT.'),
    ('Are my files uploaded to a server?', '¿Mis archivos se suben a un servidor?'),
    ("No. Every tool processes audio in your browser, so your files never leave your device. The one exception is live dictation in Voice to Text: it uses your browser's speech engine, which Chrome and Safari may run on Google's or Apple's servers. Private mode does not.",
     'No. Todas las herramientas procesan el audio en tu navegador, por lo que los archivos nunca salen de tu dispositivo. La única excepción es el dictado en directo de Voz a texto: usa el motor de voz del navegador, que Chrome y Safari pueden ejecutar en servidores de Google o Apple. El modo privado no lo hace.'),
    ('What audio formats are supported?', '¿Qué formatos de audio se admiten?'),
    ('The tools read WAV, MP3, FLAC, OGG, AAC, M4A and WebM, or anything else your browser can decode; the converter also takes video (MP4, MOV, MKV). The converter saves MP3, M4A, WAV or FLAC, the other tools MP3 or WAV.',
     'Las herramientas leen WAV, MP3, FLAC, OGG, AAC, M4A y WebM, además de otros formatos que tu navegador pueda decodificar; el conversor también admite video (MP4, MOV, MKV). El conversor guarda en MP3, M4A, WAV o FLAC; las demás herramientas, en MP3 o WAV.'),
    ('Does voice-to-text work offline?', '¿Voz a texto funciona sin conexión?'),
    ("Private mode does: Whisper runs in your browser, and after the model downloads once it works without a connection. Live dictation uses your browser's speech engine, which in Chrome and Safari may run on Google's or Apple's servers. Once a page has loaded, the other tools also work without a connection.",
     'El modo privado sí: Whisper se ejecuta en tu navegador y, tras descargar el modelo una vez, funciona sin conexión. El dictado en directo usa el motor de voz del navegador, que Chrome y Safari pueden ejecutar en servidores de Google o Apple. Una vez cargada la página, las demás herramientas también funcionan sin conexión.'),
    ('Can I use AudioTools on mobile?', '¿Puedo usar AudioTools en el móvil?'),
    ('Yes. All tools work on mobile browsers including Chrome on Android and Safari on iOS. The interface is fully responsive.',
     'Sí. Todas las herramientas funcionan en navegadores móviles, incluidos Chrome en Android y Safari en iOS. La interfaz se adapta completamente a la pantalla.'),
]

TABLES = {'home': HOME}


CONVERTER = [
    ('Audio Converter Online — Free, No Upload | AudioTools.dev', 'Conversor de audio online gratis, sin subidas | AudioTools.dev'),
    ('Convert audio or video files to MP3, M4A, WAV or FLAC in your browser. No upload, no server, 100% private. Free online audio converter.',
     'Convierte audio o video a MP3, M4A, WAV o FLAC en tu navegador. Sin subidas ni servidores, 100 % privado. Conversor de audio online gratuito.'),
    ('audio converter online, convert mp3 wav, wav to mp3, mp3 converter, audio format converter, free audio converter, browser audio converter, private audio converter',
     'conversor de audio online, convertir mp3 wav, wav a mp3, convertir mp4 a mp3, conversor mp3, convertidor de audio gratis, conversor de audio privado'),
    ('Audio Converter Online — Free, Private, No Upload', 'Conversor de audio online — Gratis, privado y sin subidas'),
    ('Convert audio or video to MP3, M4A, WAV or FLAC directly in your browser. No server, 100% private.',
     'Convierte audio o video a MP3, M4A, WAV o FLAC directamente en tu navegador. Sin servidor, 100 % privado.'),
    ('"name": "Audio Converter Online"', '"name": "Conversor de audio online"'),
    ('Convert audio (MP3, WAV, FLAC, OGG, M4A, AAC, WebM) or the soundtrack of a video (MP4, MOV, MKV) to MP3, M4A, WAV or FLAC directly in your browser. No upload required.',
     'Convierte audio (MP3, WAV, FLAC, OGG, M4A, AAC, WebM) o la pista de sonido de un video (MP4, MOV, MKV) a MP3, M4A, WAV o FLAC directamente en tu navegador. No necesitas subir archivos.'),
    ('"operatingSystem": "Any (browser-based)"', '"operatingSystem": "Cualquiera (en el navegador)"'),
    ('<h1>Audio Converter Online</h1>', '<h1>Conversor de audio online</h1>'),
    ('Convert audio, or the soundtrack of a video, to MP3, M4A, WAV or FLAC right in your browser. No upload, no registration, 100% free.',
     'Convierte audio o la pista de sonido de un video a MP3, M4A, WAV o FLAC en tu navegador. Sin subidas ni registro, 100 % gratis.'),
    ('Your files never leave your device', 'Tus archivos nunca salen de tu dispositivo'),
    ('<div class="drop-text no-touch"><b>Drop audio or video files here</b>, one or several</div>',
     '<div class="drop-text no-touch"><b>Arrastra archivos de audio o video aquí</b>, uno o varios</div>'),
    ('Audio: MP3, WAV, FLAC, OGG, M4A, AAC, WebM · Video: MP4, MOV, MKV, WebM, MPEG',
     'Audio: MP3, WAV, FLAC, OGG, M4A, AAC, WebM · Video: MP4, MOV, MKV, WebM, MPEG'),
    ('title="Remove file"', 'title="Eliminar archivo"'),
    ('<label>Bitrate:</label>', '<label>Tasa de bits:</label>'),
    ('128 kbps — Good (smaller file)', '128 kbps — Buena (archivo más pequeño)'),
    ('192 kbps — High quality', '192 kbps — Alta calidad'),
    ('256 kbps — Very high', '256 kbps — Muy alta'),
    ('320 kbps — Maximum', '320 kbps — Máxima'),
    ('>Decoding audio...</div>', '>Decodificando audio…</div>'),
    ('<div class="result-title">Conversion complete!</div>', '<div class="result-title">¡Conversión completada!</div>'),
    ('<h2>How it works</h2>', '<h2>Cómo funciona</h2>'),
    ('<div class="step-title">Choose a file</div>', '<div class="step-title">Elige un archivo</div>'),
    ('Drop or select one or several audio or video files', 'Arrastra o selecciona uno o varios archivos de audio o video'),
    ('<div class="step-title">Pick a format</div>', '<div class="step-title">Elige un formato</div>'),
    ('Select the output format: MP3, M4A, WAV or FLAC', 'Selecciona el formato de salida: MP3, M4A, WAV o FLAC'),
    ('<div class="step-title">Download</div>', '<div class="step-title">Descargar</div>'),
    ('Your file is converted instantly in the browser', 'Tu archivo se convierte al instante en el navegador'),
    ('<h2>Supported formats</h2>', '<h2>Formatos compatibles</h2>'),
    ('<tr><th>Input</th><th>→ MP3</th><th>→ M4A</th><th>→ WAV</th><th>→ FLAC</th></tr>',
     '<tr><th>Entrada</th><th>→ MP3</th><th>→ M4A</th><th>→ WAV</th><th>→ FLAC</th></tr>'),
    ('<tr><td>Video: MP4, MOV, MKV, WebM, MPEG (.mpg, .mpeg, .vob, .ts)</td>', '<tr><td>Video: MP4, MOV, MKV, WebM, MPEG (.mpg, .mpeg, .vob, .ts)</td>'),
    ('Files are read and converted in your browser with', 'Los archivos se leen y convierten en tu navegador con'),
    ("using the browser's built-in codecs. MP3 and FLAC are encoded with WebAssembly encoders; AAC (M4A) uses", 'mediante los códecs integrados del navegador. MP3 y FLAC se codifican con WebAssembly; AAC (M4A) usa'),
    ("the browser's own encoder where it has one. MPEG files (.mpg, .mpeg, .vob) are opened by the site itself and", 'el codificador del navegador cuando está disponible. El sitio abre directamente los archivos MPEG (.mpg, .mpeg, .vob) y'),
    ('their MP2 sound is decoded with', 'su audio MP2 se decodifica con'),
    ('</a> in WebAssembly;\n', '</a> en WebAssembly;\n'),
    ('AC-3 sound, found on most DVDs, is not supported yet. Input support depends on your browser.',
     'el audio AC-3, habitual en los DVD, todavía no es compatible. Los formatos de entrada dependen de tu navegador.'),
    ('<h2>Popular conversions</h2>', '<h2>Conversiones populares</h2>'),
    ('<h2>Frequently asked questions</h2>', '<h2>Preguntas frecuentes</h2>'),
    ('Is my audio file uploaded to a server?', '¿Mi archivo de audio se sube a un servidor?'),
    ('No. All conversion happens directly in your browser, using its built-in codecs and WebAssembly. Your files never leave your device. There is no server-side processing — check the network tab in DevTools to verify.',
     'No. Toda la conversión se realiza en tu navegador con sus códecs integrados y WebAssembly. Tus archivos nunca salen de tu dispositivo. No hay procesamiento en servidores: compruébalo en la pestaña Red de las herramientas para desarrolladores.'),
    ('How is this different from converters that upload your file?', '¿En qué se diferencia de los conversores que suben tu archivo?'),
    ('Upload converters send the file to their server, convert it there and send it back. Here the conversion runs in your browser, so the file stays on your device, with no size quota, no queue and no account. The speed depends on your device: a long video takes longer on an old phone than on a computer.',
     'Los conversores con subida envían el archivo a su servidor, lo convierten allí y lo devuelven. Aquí la conversión se ejecuta en tu navegador, por lo que el archivo permanece en tu dispositivo, sin cuota de tamaño, cola ni cuenta. La velocidad depende de tu dispositivo: un video largo tarda más en un teléfono antiguo que en un ordenador.'),
    ('What is the maximum file size?', '¿Cuál es el tamaño máximo de archivo?'),
    ('The converter reads the file in pieces instead of loading it whole, so large audio files and long videos work in current browsers. Older browsers decode the whole file in memory, which limits them to roughly 100–200 MB. For very large files, consider using our CLI tool:',
     'El conversor lee el archivo por partes en lugar de cargarlo entero, por lo que admite audios grandes y videos largos en navegadores actuales. Los navegadores antiguos decodifican todo el archivo en memoria, con un límite aproximado de 100–200 MB. Para archivos muy grandes, puedes usar nuestra herramienta de línea de comandos:'),
    ('a pure Go converter with no file size limits.', 'un conversor en Go puro sin límite de tamaño.'),
    ('What audio quality can I expect?', '¿Qué calidad de audio puedo esperar?'),
    ('WAV and FLAC are lossless: FLAC keeps the same sound in a file about half the size. MP3 and M4A at 192 kbps sound high quality for most uses, and you can choose up to 320 kbps.',
     'WAV y FLAC no tienen pérdida: FLAC conserva el mismo sonido en un archivo de aproximadamente la mitad de tamaño. MP3 y M4A a 192 kbps ofrecen alta calidad para la mayoría de usos, y puedes elegir hasta 320 kbps.'),
    ('Can I convert several files at once?', '¿Puedo convertir varios archivos a la vez?'),
    ('Yes. Drop or select several files: they are converted one after another, and you can download each one or all of them as a ZIP.',
     'Sí. Arrastra o selecciona varios archivos: se convertirán uno tras otro y podrás descargarlos por separado o todos en un ZIP.'),
    ('Does it work offline?', '¿Funciona sin conexión?'),
    ('The converter works offline once the page and its encoders have loaded. Bookmark this page for quick access.',
     'El conversor funciona sin conexión una vez cargados la página y sus codificadores. Guarda esta página en favoritos para acceder rápidamente.'),
    ('Can I use a command-line tool instead?', '¿Puedo usar una herramienta de línea de comandos?'),
    ('Yes! Our open source', '¡Sí! Nuestra herramienta de código abierto'),
    ('is a pure Go audio converter — no FFmpeg, no CGO, single binary. It supports WAV, MP3, FLAC conversion and runs on any platform including as WebAssembly.',
     'es un conversor de audio en Go puro: sin FFmpeg ni CGO, en un solo binario. Convierte WAV, MP3 y FLAC y funciona en cualquier plataforma, también como WebAssembly.'),
    ('const B = { files: (n) => n + \' files\', convert: (n, f) => \'Convert \' + n + \' files to \' + f, video: \'video\',\n            done: (ok, bad) => bad ? ok + \' converted, \' + bad + \' failed\' : (ok === 1 ? \'1 file converted\' : ok + \' files converted\'), zip: \'Download all (ZIP)\' };',
     'const B = { files: (n) => n + \' archivos\', convert: (n, f) => \'Convertir \' + n + \' archivos a \' + f, video: \'video\',\n            done: (ok, bad) => bad ? ok + \' convertidos, \' + bad + \' con errores\' : (ok === 1 ? \'1 archivo convertido\' : ok + \' archivos convertidos\'), zip: \'Descargar todo (ZIP)\' };'),
    ("(batch ? B.convert(batch.items.length, FORMATS[selectedOutput].label) : 'Convert to ' + FORMATS[selectedOutput].label)",
     "(batch ? B.convert(batch.items.length, FORMATS[selectedOutput].label) : 'Convertir a ' + FORMATS[selectedOutput].label)"),
    ("alert('Unsupported format. Supported: ' + INPUT_EXTS.join(', '));", "alert('Formato no compatible. Formatos admitidos: ' + INPUT_EXTS.join(', '));"),
    ("(info && info.hasVideo ? ' (video)' : '')", "(info && info.hasVideo ? ' (video)' : '')"),
    ("fileMeta.textContent = 'Error: Could not read audio from this file. ' + e.message;", "fileMeta.textContent = 'Error: no se pudo leer el audio de este archivo. ' + e.message;"),
    ("convertBtn.textContent = 'Converting...';", "convertBtn.textContent = 'Convirtiendo…';"),
    ("'Encoding ' + label + '…'", "'Codificando ' + label + '…'"),
    ("'Decoding audio…'", "'Decodificando audio…'"),
    ("updateProgress(100, 'Done!');", "updateProgress(100, '¡Listo!');"),
    ("alert('Conversion error: ' + e.message);", "alert('Error de conversión: ' + e.message);"),
]

TABLES['converter'] = CONVERTER


VOCAL_REMOVER = [('<div class="quality" role="radiogroup" aria-label="Quality">', '<div class="quality" role="radiogroup" aria-label="Calidad">'),
 ("<b>Fast</b><span>SCNet · 13 MB · a few times the song's length</span>",
  '<b>Rápido</b><span>SCNet · 13 MB · varias veces la duración de la canción</span>'),
 ('<b>Cleaner</b><span>SCNet-large · 45 MB · less voice left, about 3–4 times longer · for computers</span>',
  '<b>Más limpio</b><span>SCNet-large · 45 MB · menos restos de voz, unas 3–4 veces más lento · para ordenadores</span>'),
 ('<b>Best (test)</b><span>Mel-RoFormer · 464 MB from Hugging Face · graphics card (WebGPU)</span>',
  '<b>Mejor (prueba)</b><span>Mel-RoFormer · 464 MB desde Hugging Face · tarjeta gráfica (WebGPU)</span>'),
 ('<p class="retry" id="retry" hidden>Can you still hear the voice? <button class="btn btn-secondary" id="retryBtn" type="button">Try '
  'Cleaner</button></p>',
  '<p class="retry" id="retry" hidden>¿Todavía se oye la voz? <button class="btn btn-secondary" id="retryBtn" type="button">Probar Más '
  'limpio</button></p>'),
 ("note: 'This takes a few times longer than the song itself on a computer, and longer still on a phone. The first time, the separation model "
  "downloads once (13 MB).' },",
  "note: 'En un ordenador tarda varias veces la duración de la canción, y aún más en un teléfono. La primera vez, el modelo de separación se "
  "descarga una sola vez (13 MB).' },"),
 ("note: 'Cleaner leaves less of the voice in the instrumental, but takes three to four times as long as Fast, and needs a computer with 8 GB of "
  "memory or more. The first time, its model downloads once (45 MB).' },",
  "note: 'Más limpio deja menos restos de voz en la instrumental, pero tarda entre tres y cuatro veces más que Rápido y necesita un ordenador con 8 "
  "GB de memoria o más. La primera vez, su modelo se descarga una sola vez (45 MB).' },"),
 ("note: 'A test: the best model for vocals, on the graphics card. The first time it downloads 464 MB from Hugging Face. If it stalls, use Cleaner.' "
  '},',
  "note: 'Una prueba: el mejor modelo para voces, ejecutado en la tarjeta gráfica. La primera vez descarga 464 MB desde Hugging Face. Si se detiene, "
  "usa Más limpio.' },"),
 ('<title>Vocal Remover Online — Free Karaoke &amp; Acapella Maker | AudioTools.dev</title>',
  '<title>Quitar la voz de una canción online gratis | AudioTools.dev</title>'),
 ('Remove vocals from any song: make a karaoke instrumental or extract the acapella. Free, unlimited, no upload, no account — the song never leaves '
  'your device.',
  'Quita la voz de una canción y crea la pista para karaoke o la voz a capela. Gratis y sin registro: la canción nunca sale de tu dispositivo.'),
 ('vocal remover, remove vocals from song, karaoke maker, instrumental maker, acapella extractor, isolate vocals, backing track, vocal remover '
  'online free, no upload',
  'quitar voz de una canción, eliminador de voces, quitar voz online, crear karaoke, pista instrumental, extraer acapella, separar voz y música, '
  'quitar voz gratis sin subir'),
 ('Vocal Remover — Karaoke &amp; Acapella Maker, No Upload', 'Quitar voz de una canción — Karaoke y a capela sin subir archivos'),
 ('"name":"Vocal Remover — AudioTools.dev"', '"name":"Eliminador de voces — AudioTools.dev"'),
 ('<h1>Vocal Remover</h1>', '<h1>Quitar voz de una canción</h1>'),
 ('<p>Split a song into the music and the vocals — for karaoke, practice or a remix. Runs on your device; the song is never uploaded</p>',
  '<p>Separa una canción en música y voz para karaoke, practicar o hacer un remix. Funciona en tu dispositivo; la canción nunca se sube</p>'),
 ('<p class="no-touch"><strong>Drop a song here</strong></p>', '<p class="no-touch"><strong>Arrastra una canción aquí</strong></p>'),
 ('<button type="button" class="dz-choose">Choose a song</button>', '<button type="button" class="dz-choose">Elegir una canción</button>'),
 ('<p>MP3, M4A, WAV, FLAC, OGG or a video — processed on your device, never uploaded</p>',
  '<p>MP3, M4A, WAV, FLAC, OGG o un video: se procesa en tu dispositivo y nunca se sube</p>'),
 ('<p class="note" id="note">This takes a few times longer than the song itself on a computer, and longer still on a phone. The first time, the '
  'separation model downloads once (13 MB).</p>',
  '<p class="note" id="note">En un ordenador tarda varias veces la duración de la canción, y aún más en un teléfono. La primera vez, el modelo de '
  'separación se descarga una sola vez (13 MB).</p>'),
 ('style="flex:1;">Remove vocals</button>', 'style="flex:1;">Quitar la voz</button>'),
 ('<div class="lane-title">Instrumental <span>— the song without vocals</span></div>',
  '<div class="lane-title">Instrumental <span>— la canción sin voz</span></div>'),
 ('<div class="lane-title">Vocals <span>— the voice on its own</span></div>', '<div class="lane-title">Voz <span>— solo la voz</span></div>'),
 ('id="instBtn">Download</button>', 'id="instBtn">Descargar</button>'),
 ('id="vocBtn">Download</button>', 'id="vocBtn">Descargar</button>'),
 ('<div class="feature-title">Two files from one song</div><div class="feature-desc">The instrumental (a karaoke or backing track) and the vocals on '
  'their own.</div>',
  '<div class="feature-title">Dos archivos de una canción</div><div class="feature-desc">La instrumental para karaoke o acompañamiento y la voz por '
  'separado.</div>'),
 ('<div class="feature-title">A trained separation model</div><div class="feature-desc">SCNet, an open-source neural network, not the old trick of '
  'cancelling the center channel.</div>',
  '<div class="feature-title">Un modelo de separación entrenado</div><div class="feature-desc">SCNet, una red neuronal de código abierto, no el '
  'antiguo truco de cancelar el canal central.</div>'),
 ('<div class="feature-title">Songs and videos</div><div class="feature-desc">MP3, M4A, WAV, FLAC, OGG, or the soundtrack of a video. Save as MP3 or '
  'WAV.</div>',
  '<div class="feature-title">Canciones y videos</div><div class="feature-desc">MP3, M4A, WAV, FLAC, OGG o la pista de sonido de un video. Guarda en '
  'MP3 o WAV.</div>'),
 ('<div class="feature-desc">The song is separated in your browser and never uploaded.</div>',
  '<div class="feature-desc">La canción se separa en tu navegador y nunca se sube.</div>'),
 ('<h2>Remove vocals from a song, free and without uploading it</h2>', '<h2>Quita la voz de una canción gratis y sin subirla</h2>'),
 ('<p>Vocal Remover splits a song into two files: the instrumental, with the singing taken out, and the vocals on their own. It runs SCNet, an '
  'open-source music separation model, in your browser, so the song stays on your device. There is no account, no queue and no limit on the number '
  'of songs.</p>',
  '<p>El eliminador de voces separa una canción en dos archivos: la instrumental, sin la voz principal, y la voz por separado. Ejecuta SCNet, un '
  'modelo de separación musical de código abierto, en tu navegador, por lo que la canción permanece en tu dispositivo. No necesitas cuenta, no hay '
  'colas ni límite de canciones.</p>'),
 ('<h3>How to make an instrumental or karaoke track</h3>', '<h3>Cómo crear una pista instrumental o de karaoke</h3>'),
 ('<li>Drop a song on the box above: MP3, M4A, WAV, FLAC, OGG, or a video.</li>',
  '<li>Arrastra una canción al cuadro superior: MP3, M4A, WAV, FLAC, OGG o un video.</li>'),
 ('<li>Click “Remove vocals”. The first time, the model downloads once (13 MB).</li>',
  '<li>Haz clic en «Quitar la voz». La primera vez, el modelo se descarga una sola vez (13 MB).</li>'),
 ('<li>Listen to both results and download the instrumental, the vocals, or both, as MP3 or WAV.</li>',
  '<li>Escucha los dos resultados y descarga la instrumental, la voz o ambas en MP3 o WAV.</li>'),
 ('<h3>What it is good for</h3>', '<h3>Para qué sirve</h3>'),
 ('<li><strong>Karaoke and singing practice</strong> — sing over the original backing track.</li>',
  '<li><strong>Karaoke y práctica de canto</strong>: canta sobre la pista de acompañamiento original.</li>'),
 ('<li><strong>Learning an instrument</strong> — hear the guitar, piano or bass without the voice on top. To slow it down without changing the key, '
  'continue in the <a href="/audio-speed-changer/">audio speed changer</a>.</li>',
  '<li><strong>Aprender un instrumento</strong>: escucha la guitarra, el piano o el bajo sin la voz encima. Para ralentizarlo sin cambiar la '
  'tonalidad, continúa en el <a href="/audio-speed-changer/">cambiador de velocidad</a>.</li>'),
 ('<li><strong>Acapella and remixes</strong> — take the vocals for a cover, a mashup or a sample.</li>',
  '<li><strong>A capela y remixes</strong>: extrae la voz para una versión, un mashup o un sample.</li>'),
 ('<li><strong>Transcribing lyrics</strong> — the vocals alone are easier to follow, and <a href="/voice-to-text/">voice to text</a> can write them '
  'down.</li>',
  '<li><strong>Transcribir letras</strong>: la voz aislada es más fácil de seguir y <a href="/voice-to-text/">Voz a texto</a> puede '
  'transcribirla.</li>'),
 ('<h3>How good is it?</h3>', '<h3>¿Qué calidad ofrece?</h3>'),
 ('<p>On studio recordings SCNet removes most of the singing, usually leaving faint traces on loud notes, reverb tails or backing vocals. Live '
  'recordings, heavy distortion and very old mono songs separate less cleanly. The vocals file can keep a little of the drums or guitar. The model '
  'was trained on the MUSDB18 music collection; on its test songs it separates vocals better than the widely used Demucs. If you can still hear the '
  'voice, choose <strong>Cleaner</strong>: SCNet-large, the bigger version of the same model, leaves less of it (vocals SDR 11.0 against 9.9 on '
  'those songs) and takes three to four times as long.</p>',
  '<p>En grabaciones de estudio, SCNet elimina la mayor parte de la voz, aunque suele dejar restos leves en notas fuertes, colas de reverberación o '
  'coros. Las grabaciones en directo, con mucha distorsión o mono antiguas se separan con menos limpieza. El archivo de voz puede conservar algo de '
  'batería o guitarra. El modelo se entrenó con la colección musical MUSDB18 y, en sus canciones de prueba, separa la voz mejor que el popular '
  'Demucs. Si todavía oyes la voz, elige <strong>Más limpio</strong>: SCNet-large, la versión más grande del mismo modelo, deja menos restos (SDR '
  'vocal de 11,0 frente a 9,9 en esas canciones) y tarda entre tres y cuatro veces más.</p>'),
 ('<h3>How long does it take?</h3>', '<h3>¿Cuánto tarda?</h3>'),
 ('<p>Separation is heavy work for a browser: on a computer it takes a few times longer than the song itself, on a phone longer still, and it needs '
  'free memory, so a computer is the better choice for long songs. Cleaner takes three to four times as long as Fast and needs a computer with 8 GB '
  'of memory or more. The page shows which part it is working on and about how much time is left, also in the tab’s title. To hear the quality before '
  'you wait, “Try 30 seconds first” separates half a minute of the song.</p>',
  '<p>La separación exige mucho al navegador: en un ordenador tarda varias veces la duración de la canción y en un teléfono aún más. También '
  'necesita memoria libre, por lo que conviene usar un ordenador para canciones largas. Más limpio tarda entre tres y cuatro veces más que Rápido y '
  'necesita un ordenador con 8 GB de memoria o más. La página muestra la parte en proceso y el tiempo aproximado restante, también en el título de '
  'la pestaña. Para escuchar la calidad antes de esperar, «Probar 30 segundos primero» separa medio minuto de la canción.</p>'),
 ('<h3>Privacy</h3>', '<h3>Privacidad</h3>'),
 ('<p>The song is decoded and separated in your browser with ONNX Runtime Web. The page downloads the model file (13 MB, or 45 MB for Cleaner) and '
  'the runtime once; your audio is never sent anywhere. AudioTools.dev has no server that could receive it.</p>',
  '<p>La canción se decodifica y separa en tu navegador con ONNX Runtime Web. La página descarga el modelo (13 MB, o 45 MB para Más limpio) y el '
  'entorno una sola vez; tu audio nunca se envía a ningún sitio. AudioTools.dev no tiene ningún servidor que pueda recibirlo.</p>'),
 ('<p>Need something else? Split the drums and the bass with the <a href="/stem-splitter/">stem splitter</a>, make a drumless track with the '
  '<a href="/drum-remover/">drum remover</a>, cut out a part with the <a href="/audio-trimmer/">audio trimmer</a>, make it louder with the '
  '<a href="/volume-booster/">volume booster</a>, or change the format with the <a href="/converter/">audio converter</a>.</p>',
  '<p>¿Necesitas otra cosa? Separa la batería y el bajo con el <a href="/stem-splitter/">separador de pistas</a>, crea una pista sin batería '
  'con el <a href="/drum-remover/">eliminador de batería</a>, recorta una parte con el <a href="/audio-trimmer/">editor de recorte</a>, sube '
  'el volumen con el <a href="/volume-booster/">amplificador</a> o cambia el formato con el <a href="/converter/">conversor de audio</a>.</p>'),
 ('<div class="faq-q">How do I remove vocals from a song for free?</div><div class="faq-a">Drop the song here and click Remove vocals. When it '
  'finishes, download the instrumental as MP3 or WAV. It is free, with no account and no limit.</div>',
  '<div class="faq-q">¿Cómo quito la voz de una canción gratis?</div><div class="faq-a">Arrastra la canción aquí y haz clic en Quitar la voz. Al '
  'terminar, descarga la instrumental en MP3 o WAV. Es gratis, sin cuenta ni límites.</div>'),
 ('<div class="faq-q">Is my song uploaded to a server?</div><div class="faq-a">No. The separation model runs in your browser; only the model file is '
  'downloaded, once. The song never leaves your device.</div>',
  '<div class="faq-q">¿Mi canción se sube a un servidor?</div><div class="faq-a">No. El modelo de separación se ejecuta en tu navegador; solo se '
  'descarga el archivo del modelo, una sola vez. La canción nunca sale de tu dispositivo.</div>'),
 ('<div class="faq-q">Can I get the vocals only (acapella)?</div><div class="faq-a">Yes. You get two files: the instrumental and the vocals. '
  'Download either or both.</div>',
  '<div class="faq-q">¿Puedo obtener solo la voz (a capela)?</div><div class="faq-a">Sí. Obtienes dos archivos: la instrumental y la voz. Descarga '
  'cualquiera de los dos o ambos.</div>'),
 ('<div class="faq-q">Does it work on a phone?</div><div class="faq-a">Yes, in current Chrome and Safari, but it is several times slower than on a '
  'computer and needs free memory. For long songs, use a computer.</div>',
  '<div class="faq-q">¿Funciona en un teléfono?</div><div class="faq-a">Sí, en versiones actuales de Chrome y Safari, pero es varias veces más lento '
  'que en un ordenador y necesita memoria libre. Para canciones largas, usa un ordenador.</div>'),
 ('<div class="faq-q">Why can I still hear some of the voice?</div><div class="faq-a">A separation model estimates the voice; it cannot know it '
  'exactly. Reverb, backing vocals and loud notes can leave faint traces, especially in live or heavily processed recordings. Cleaner, on a '
  'computer, leaves less of the voice.</div>',
  '<div class="faq-q">¿Por qué todavía se oye parte de la voz?</div><div class="faq-a">El modelo estima la voz; no puede conocerla con exactitud. La '
  'reverberación, los coros y las notas fuertes pueden dejar restos leves, sobre todo en grabaciones en directo o muy procesadas. Más limpio, en un '
  'ordenador, deja menos voz.</div>'),
 ("const timeLeft = (s) => (s < 60 ? 'less than a minute left' : 'about ' + Math.round(s / 60) + ' min left');",
  "const timeLeft = (s) => (s < 60 ? 'queda menos de un minuto' : 'quedan unos ' + Math.round(s / 60) + ' min');"),
 ("showError('Could not read this file. Convert it to MP3 or WAV first, then try again.');",
  "showError('No se pudo leer este archivo. Conviértelo primero a MP3 o WAV y vuelve a intentarlo.');"),
 ("setProgress('Preparing…', null);", "setProgress('Preparando…', null);"),
 ("setProgress('Starting the model…', null);", "setProgress('Iniciando el modelo…', null);"),
 ('`Downloading the model (first time only): ${mb.toFixed(1)} of ${MODEL.mb} MB…`',
  '`Descargando el modelo (solo la primera vez): ${mb.toFixed(1)} de ${MODEL.mb} MB…`'),
 ('`Separating… part ${data.done + 1} of ${data.total} · ${timeLeft(left)}`',
  '`Separando… parte ${data.done + 1} de ${data.total} · ${timeLeft(left)}`'),
 ('`Separating… part 1 of ${data.total}`', '`Separando… parte 1 de ${data.total}`'),
 ("showError('Separation failed: ' + data.message);", "showError('Error al separar: ' + data.message);"),
 ('<h3>Vocal Remover, Moises or LALAL.AI?</h3>', '<h3>AudioTools, Moises o LALAL.AI?</h3>'),
 ('Online vocal removers do the same job, but they work differently. Here is how this one compares:',
  'Los eliminadores de voz online hacen el mismo trabajo, pero funcionan de forma distinta. Así se compara esta herramienta:'),
 ('<tr><th></th><th>AudioTools.dev</th><th>Moises, LALAL.AI and similar</th></tr>',
  '<tr><th></th><th>AudioTools.dev</th><th>Moises, LALAL.AI y similares</th></tr>'),
 ('<tr><td>Your song</td><td>Never leaves your device</td><td>Uploaded to their servers</td></tr>',
  '<tr><td>Tu canción</td><td>Nunca sale de tu dispositivo</td><td>Se sube a sus servidores</td></tr>'),
 ('<tr><td>Account</td><td>Not needed</td><td>Required</td></tr>', '<tr><td>Cuenta</td><td>No es necesaria</td><td>Obligatoria</td></tr>'),
 ('<tr><td>Free use</td><td>Unlimited songs</td><td>A few songs, then a subscription</td></tr>',
  '<tr><td>Uso gratuito</td><td>Canciones ilimitadas</td><td>Unas pocas canciones y luego suscripción</td></tr>'),
 ('<tr><td>Waiting</td><td>Starts immediately, runs on your device</td><td>Upload and queue first</td></tr>',
  '<tr><td>Espera</td><td>Empieza de inmediato y se ejecuta en tu dispositivo</td><td>Primero subida y cola</td></tr>'),
 ('<tr><td>Source code and model</td><td>Open source (MIT)</td><td>Closed</td></tr>',
  '<tr><td>Código fuente y modelo</td><td>Código abierto (MIT)</td><td>Cerrado</td></tr>'),
 ('If you want the stems without sending your music to anyone, this page is the free alternative.',
  'Si quieres separar las pistas sin enviar tu música a nadie, esta página es la alternativa gratuita.'),
 ('<div class="faq-item"><div class="faq-q">Is this a free alternative to Moises or LALAL.AI?</div><div class="faq-a">Yes, for vocal removal. You '
  'get the instrumental and the acapella with no account, no song limit and no upload — the separation runs on your device. Paid services add more '
  'stem types and mobile apps; on a computer this page also splits the drums and the bass.</div></div>',
  '<div class="faq-item"><div class="faq-q">¿Es una alternativa gratuita a Moises o LALAL.AI?</div><div class="faq-a">Sí, para quitar la voz. '
  'Obtienes la instrumental y la voz a capela sin cuenta, límite de canciones ni subidas: la separación se ejecuta en tu dispositivo. Los servicios '
  'de pago añaden más tipos de pistas y aplicaciones móviles; en un ordenador, esta página también separa la batería y el bajo.</div></div>'),
 # practice mix, stems, preview and waiting
 ('<input type="checkbox" id="stemsChk"> Also split the drums and the bass <span>(no extra time, needs more memory)</span>',
  '<input type="checkbox" id="stemsChk"> Separar también la batería y el bajo <span>(sin tiempo adicional, necesita más memoria)</span>'),
 ('<p class="msg" id="longHint" hidden>This song is long for a phone and may not finish. Try 30 seconds first, cut out the part you need, or use a computer.</p>',
  '<p class="msg" id="longHint" hidden>Esta canción es larga para un teléfono y es posible que no termine. Prueba primero 30 segundos, recorta la parte que necesitas o usa un ordenador.</p>'),
 ('onclick="run(0, true)">Try 30 seconds first</button>', 'onclick="run(0, true)">Probar 30 segundos primero</button>'),
 ('id="notifyBtn">Notify me when it’s done</button>', 'id="notifyBtn">Avisarme cuando termine</button>'),
 ('<p class="msg" id="previewNote" hidden>This is a 30-second preview. To separate the whole song, click “Remove vocals”.</p>',
  '<p class="msg" id="previewNote" hidden>Esta es una prueba de 30 segundos. Para separar la canción completa, haz clic en «Quitar la voz».</p>'),
 ('<option value="0" selected>Original</option>', '<option value="0" selected>Original</option>'),
 ('<div class="lane-title">Practice mix <span>— keep a little of the voice as a guide, or change the key</span></div>',
  '<div class="lane-title">Mezcla de práctica <span>— conserva un poco de la voz como guía o cambia la tonalidad</span></div>'),
 ('id="mixBtn">Download</button>', 'id="mixBtn">Descargar</button>'),
 ('<label>Voice <input', '<label>Voz <input'),
 ('<label>Key <select', '<label>Tonalidad <select'),
 ('<summary>More stems: drums, bass and the rest</summary>', '<summary>Más pistas: batería, bajo y el resto</summary>'),
 ('<div class="lane-title">Drums</div>', '<div class="lane-title">Batería</div>'),
 ('<div class="lane-title">Bass</div>', '<div class="lane-title">Bajo</div>'),
 ('<div class="lane-title">Other <span>— guitars, keys and the rest</span></div>',
  '<div class="lane-title">Otros <span>— guitarras, teclados y el resto</span></div>'),
 ('<div class="lane-title">Without drums <span>— to play the drums along</span></div>',
  '<div class="lane-title">Sin batería <span>— para tocar la batería encima</span></div>'),
 ('<div class="lane-title">Without bass <span>— to play the bass along</span></div>',
  '<div class="lane-title">Sin bajo <span>— para tocar el bajo encima</span></div>'),
 ('id="drumsBtn">Download</button>', 'id="drumsBtn">Descargar</button>'),
 ('id="bassBtn">Download</button>', 'id="bassBtn">Descargar</button>'),
 ('id="otherBtn">Download</button>', 'id="otherBtn">Descargar</button>'),
 ('id="nodrumsBtn">Download</button>', 'id="nodrumsBtn">Descargar</button>'),
 ('id="nobassBtn">Download</button>', 'id="nobassBtn">Descargar</button>'),
 ("new Notification('Vocal Remover', { body: 'Your song is ready.' })", "new Notification('Eliminador de voces', { body: 'Tu canción está lista.' })"),
 ("mixStatus.textContent = 'Changing the key…';", "mixStatus.textContent = 'Cambiando la tonalidad…';"),
 ('<div class="faq-item"><div class="faq-q">Can I separate the drums and the bass too?</div><div class="faq-a">Yes, on a computer: tick “Also split the drums and the bass” before you start. You also get everything else on its own, and the song without the drums or without the bass, to play along. It takes the same time but more memory, so phones get vocals and music only.</div></div>',
  '<div class="faq-item"><div class="faq-q">¿También puedo separar la batería y el bajo?</div><div class="faq-a">Sí, en un ordenador: marca «Separar también la batería y el bajo» antes de empezar. También obtienes el resto por separado y la canción sin batería o sin bajo para tocar encima. Tarda lo mismo, pero necesita más memoria, por lo que los teléfonos solo generan voz y música.</div></div>'),
 ('<div class="faq-item"><div class="faq-q">Can I change the key of the instrumental?</div><div class="faq-a">Yes. In the practice mix under the results, move the key up or down by up to four semitones, keep a little of the original voice as a guide if you like, and download the mix. The tempo stays the same.</div></div>',
  '<div class="faq-item"><div class="faq-q">¿Puedo cambiar la tonalidad de la instrumental?</div><div class="faq-a">Sí. En la mezcla de práctica, debajo de los resultados, sube o baja la tonalidad hasta cuatro semitonos, conserva un poco de la voz original como guía si quieres y descarga la mezcla. El tempo no cambia.</div></div>')]

TABLES['vocal-remover'] = VOCAL_REMOVER


TEXT_TO_SPEECH = [    ('<p class="file-note">Need an audio file? <a href="/text-to-mp3/" id="toMp3">Text to MP3</a> saves English speech as MP3 or WAV.</p>',
     '<p class="file-note">¿Necesitas un archivo de audio? <a href="/text-to-mp3/" id="toMp3">Texto a MP3</a> (en inglés) guarda la voz en inglés como MP3 o WAV.</p>'),
('<title>Text to Speech Online — Free, No Sign-Up | AudioTools.dev</title>',
  '<title>Texto a voz online — Lector gratis sin registro | AudioTools.dev</title>'),
 ('Free text to speech online: natural voices in 50+ languages, adjustable speed, pitch and volume. No sign-up, no limits, runs in your browser.',
  'Texto a voz online gratis: voces naturales en más de 50 idiomas, con velocidad, tono y volumen ajustables. Sin registro ni límites, funciona en '
  'tu navegador.'),
 ('text to speech online, tts free, text to speech converter, read text aloud, text to audio, free tts, browser text to speech, speech synthesis',
  'texto a voz online, tts gratis, convertir texto a voz, leer texto en voz alta, texto a audio, sintetizador de voz, lector de texto online, voz '
  'natural'),
 ('Text to Speech Online — Free TTS Reader', 'Texto a voz online — Lector TTS gratuito'),
 ('Free text to speech online: natural voices in 50+ languages. No sign-up, runs in your browser.',
  'Texto a voz online gratis: voces naturales en más de 50 idiomas. Sin registro, funciona en tu navegador.'),
 ('"name": "Text to Speech — AudioTools.dev"', '"name": "Texto a voz — AudioTools.dev"'),
 ('"description": "Free online text-to-speech tool supporting 50+ languages. Uses the browser\'s Speech Synthesis API; AudioTools.dev has no '
  'server."',
  '"description": "Herramienta gratuita de texto a voz online compatible con más de 50 idiomas. Usa la API de síntesis de voz del navegador; '
  'AudioTools.dev no tiene servidor."'),
 ('<h1>Text to Speech</h1>', '<h1>Texto a voz</h1>'),
 ('<p>Convert text to natural speech in 50+ languages — free, no sign-up, runs in your browser</p>',
  '<p>Convierte texto en voz natural en más de 50 idiomas: gratis, sin registro y en tu navegador</p>'),
 ('placeholder="Type or paste your text here..."', 'placeholder="Escribe o pega tu texto aquí…"'),
 ('maxlength="10000">AudioTools is a free, open-source collection of audio processing tools that run entirely in your browser. No uploads, no '
  'accounts, complete privacy.</textarea>',
  'maxlength="10000">AudioTools es una colección gratuita y de código abierto de herramientas de audio que funcionan completamente en tu navegador. '
  'Sin subidas ni cuentas, con total privacidad.</textarea>'),
 ('</span> / 10,000 characters</div>', '</span> / 10 000 caracteres</div>'),
 ('<label>Voice</label>', '<label>Voz</label>'),
 ('<option>Loading voices...</option>', '<option>Cargando voces…</option>'),
 ('<label>Language</label>', '<label>Idioma</label>'),
 ('<option value="">All Languages</option>', '<option value="">Todos los idiomas</option>'),
 ('<label>Speed</label>', '<label>Velocidad</label>'),
 ('<label>Pitch</label>', '<label>Tono</label>'),
 ('<label>Volume</label>', '<label>Volumen</label>'),
 ('onclick="speak()">Speak</button>', 'onclick="speak()">Leer en voz alta</button>'),
 ('style="display:none;">Pause</button>', 'style="display:none;">Pausar</button>'),
 ('style="display:none;">Stop</button>', 'style="display:none;">Detener</button>'),
 ("pauseBtn.textContent = 'Pause';", "pauseBtn.textContent = 'Pausar';"),
 ("pauseBtn.textContent = 'Resume';", "pauseBtn.textContent = 'Reanudar';"),
 ("setStatus('Speaking…', 'speaking');", "setStatus('Leyendo…', 'speaking');"),
 ("setStatus('Paused', 'speaking');", "setStatus('En pausa', 'speaking');"),
 ("setStatus('Error: ' + e.error, 'error');", "setStatus('Error: ' + e.error, 'error');"),
 ("setStatus('Your browser does not support Speech Synthesis. Try Chrome, Edge, or Safari.', 'error');",
  "setStatus('Tu navegador no admite la síntesis de voz. Prueba Chrome, Edge o Safari.', 'error');"),
 ('<h2>Free online text to speech converter</h2>', '<h2>Conversor de texto a voz online gratuito</h2>'),
 ('<p>AudioTools Text to Speech converts any written text into natural-sounding speech directly in your browser. It uses the <strong>Web Speech '
  'Synthesis API</strong> — a built-in browser technology that provides voices in dozens of languages. AudioTools.dev itself has no server: your '
  "text goes only to your browser's speech engine.</p>",
  '<p>AudioTools Texto a voz convierte cualquier texto escrito en voz natural directamente en tu navegador. Usa la <strong>Web Speech Synthesis '
  'API</strong>, una tecnología integrada que ofrece voces en decenas de idiomas. AudioTools.dev no tiene servidor: tu texto solo llega al motor de '
  'voz de tu navegador.</p>'),
 ('<h3>How it works</h3>', '<h3>Cómo funciona</h3>'),
 ('<p>Type or paste your text, select a voice and language, adjust speed and pitch, then click "Speak". The browser\'s speech engine processes your '
  'text locally and plays it through your speakers. Your text is never sent to AudioTools.dev. Most voices run on your device; voices marked '
  "“online” in the list (for example Chrome's “Google” voices) are processed by the browser vendor.</p>",
  '<p>Escribe o pega el texto, selecciona una voz y un idioma, ajusta la velocidad y el tono y haz clic en «Leer en voz alta». El motor de voz del '
  'navegador procesa el texto y lo reproduce por los altavoces. Tu texto nunca se envía a AudioTools.dev. La mayoría de las voces funcionan en tu '
  'dispositivo; las marcadas como «online» en la lista (por ejemplo, las voces «Google» de Chrome) las procesa el proveedor del navegador.</p>'),
 ('<h3>Supported languages</h3>', '<h3>Idiomas compatibles</h3>'),
 ('<p>Available voices depend on your browser and operating system. Most modern browsers provide 50+ voices covering major world languages including '
  'English (US, UK, Australian), Spanish, French, German, Italian, Portuguese, Russian, Japanese, Chinese (Mandarin, Cantonese), Korean, Hindi, '
  'Arabic, and many more.</p>',
  '<p>Las voces disponibles dependen del navegador y del sistema operativo. La mayoría de los navegadores modernos ofrecen más de 50 voces en los '
  'principales idiomas, como inglés (de Estados Unidos, Reino Unido y Australia), español, francés, alemán, italiano, portugués, ruso, japonés, '
  'chino (mandarín y cantonés), coreano, hindi y árabe, entre muchos otros.</p>'),
 ('<h3>Use cases</h3>', '<h3>Usos habituales</h3>'),
 ('<li>Proofreading — hear your writing to catch errors your eyes miss</li>',
  '<li>Corrección: escucha tus textos para detectar errores que pasan inadvertidos al leer</li>'),
 ('<li>Language learning — listen to proper pronunciation in any language</li>',
  '<li>Aprendizaje de idiomas: escucha la pronunciación correcta en cualquier idioma</li>'),
 ('<li>Accessibility — convert articles and documents to audio</li>', '<li>Accesibilidad: escucha artículos y documentos en lugar de leerlos</li>'),
 ('<li>Content creation — preview voiceover scripts before recording</li>',
  '<li>Creación de contenido: revisa guiones de locución antes de grabarlos</li>'),
 ('<li>Multitasking — listen to text while doing other work</li>', '<li>Multitarea: escucha textos mientras haces otras tareas</li>'),
 ('<h3>Privacy & security</h3>', '<h3>Privacidad y seguridad</h3>'),
 ('<p>All text-to-speech processing happens in your browser using the Web Speech Synthesis API. Your text is never sent to AudioTools.dev servers — '
  'there is no backend and nothing is stored. This is the same technology your browser uses for its built-in read-aloud features.</p>',
  '<p>Todo el proceso de texto a voz ocurre en tu navegador mediante la Web Speech Synthesis API. Tu texto nunca se envía a los servidores de '
  'AudioTools.dev: no hay backend y no se almacena nada. Es la misma tecnología que usa el navegador para sus funciones integradas de lectura en voz '
  'alta.</p>'),
 ('<p>Looking for the reverse? Try our <a href="/voice-to-text/">Voice to Text</a> tool for speech-to-text transcription, or <a '
  'href="/converter/">Audio Converter</a> for format conversion.</p>',
  '<p>¿Buscas lo contrario? Prueba <a href="/voice-to-text/">Voz a texto</a> para transcribir voz, o el <a href="/converter/">conversor de audio</a> '
  'para cambiar de formato.</p>'),
 ('<div class="faq-q">Is this text-to-speech tool free?</div>', '<div class="faq-q">¿Esta herramienta de texto a voz es gratuita?</div>'),
 ('<div class="faq-a">Yes, completely free with no limits. It uses your browser\'s built-in Speech Synthesis API, so there are no server costs and '
  'no restrictions on usage.</div>',
  '<div class="faq-a">Sí, es completamente gratuita y no tiene límites. Usa la API de síntesis de voz integrada en tu navegador, por lo que no '
  'genera costes de servidor ni restricciones de uso.</div>'),
 ('<div class="faq-q">Can I download the speech as an audio file?</div>', '<div class="faq-q">¿Puedo descargar la voz como archivo de audio?</div>'),
 ('<div class="faq-a">Not on this page: the Web Speech Synthesis API plays audio straight through your speakers. Use the <a href="/text-to-mp3/">Text to '
  'MP3</a> page to generate English speech and download it as a WAV or MP3 file in your browser.</div>',
  '<div class="faq-a">En esta página no: la Web Speech Synthesis API reproduce la voz directamente por los altavoces. Usa la página <a href="/text-to-mp3/">'
  'Texto a MP3</a> (en inglés) para generar voz en inglés y descargarla como archivo WAV o MP3 en tu navegador.</div>'),
 ('<div class="faq-q">Which voices and languages are available?</div>', '<div class="faq-q">¿Qué voces e idiomas están disponibles?</div>'),
 ('<div class="faq-a">Available voices depend on your browser and operating system. Chrome typically offers the most voices (50+), followed by '
  'Safari and Edge. Windows, macOS, and Android each provide their own set of system voices.</div>',
  '<div class="faq-a">Las voces disponibles dependen de tu navegador y sistema operativo. Chrome suele ofrecer la mayor variedad (más de 50), '
  'seguido de Safari y Edge. Windows, macOS y Android proporcionan sus propias voces del sistema.</div>'),
 ('<div class="faq-q">Is my text sent to a server?</div>', '<div class="faq-q">¿Mi texto se envía a un servidor?</div>'),
 ('<div class="faq-a">Not to us: AudioTools.dev has no backend. System voices run on your device; voices marked “online”, such as Chrome\'s “Google” '
  'voices, are processed by the browser vendor, so pick a system voice for full privacy.</div>',
  '<div class="faq-a">No se envía a nosotros: AudioTools.dev no tiene backend. Las voces del sistema funcionan en tu dispositivo; las marcadas como '
  '«online», como las voces «Google» de Chrome, las procesa el proveedor del navegador. Elige una voz del sistema para máxima privacidad.</div>')]

TABLES['text-to-speech'] = TEXT_TO_SPEECH


HOME += [
    ('or read', 'o lee'),
    ('<h3>Audio Converter</h3>', '<h3>Conversor de audio</h3>'),
    ('<h3>Voice to Text</h3>', '<h3>Voz a texto</h3>'),
    ('<h3>Text to Speech</h3>', '<h3>Texto a voz</h3>'),
    ('<h3>Text to MP3</h3>', '<h3>Texto inglés a MP3</h3>'),
    ('<p>Generate an <a href="/text-to-mp3/">English voiceover as MP3 or WAV</a> directly in your browser, with no daily quota and nothing uploaded. One US English voice, speeds from 0.75× to 1.5× and up to 5,000 characters per file. Useful for slide presentations, short announcements and pronunciation checks.</p>',
     '<p>Genera una <a href="/text-to-mp3/">voz en inglés como MP3 o WAV</a> directamente en tu navegador, sin cuota diaria y sin subir el texto. Una voz de inglés estadounidense, velocidad de 0,75× a 1,5× y hasta 5.000 caracteres por archivo. Útil para presentaciones, anuncios cortos y comprobar la pronunciación.</p>'),
    ('Generate an English voiceover and save the file.', 'Genera una voz en inglés y guarda el archivo.'),
    ('MP3 or WAV, 0.75×–1.5× speed, no upload', 'MP3 o WAV, velocidad de 0,75× a 1,5×, sin subidas'),
    ('<h3>Audio Trimmer</h3>', '<h3>Recortar audio</h3>'),
    ('<h3>Audio Speed Changer</h3>', '<h3>Cambiador de velocidad</h3>'),
    ('<h3>Volume Booster</h3>', '<h3>Amplificador de volumen</h3>'),
    ('<h3>Audio Joiner</h3>', '<h3>Unir audio</h3>'),
    ('<h3>Audio Compressor</h3>', '<h3>Compresor de audio</h3>'),
    ('0.25× to 4×', '0,25× a 4×'),
    ('MP3 at 64–320 kbps', 'MP3 a 64–320 kbps'),
]
CONVERTER += [
    ('<button class="convert-btn" id="convertBtn" disabled>\n                Convert\n            </button>',
     '<button class="convert-btn" id="convertBtn" disabled>\n                Convertir\n            </button>'),
    ('<button class="download-btn" id="downloadBtn">\n                Download\n            </button>',
     '<button class="download-btn" id="downloadBtn">\n                Descargar\n            </button>'),
]
