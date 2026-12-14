#!/usr/bin/env python3
"""Site navigation, localized tool links and the responsive language menu.

    python3 scripts/nav.py           # rewrite the navigation of every page
    python3 scripts/nav.py --check   # exit 1 if a page is out of step (CI)

The language menu contains only page versions that exist. On phones it is part of the Tools menu.
Also written here: the "Related" line above the footer of the tool pages (RELATED) and the "Popular tasks" links on
the home pages (TASKS, inside <div class="popular-tasks">).
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LANGUAGE_CODES = ('en', 'zh', 'es', 'pt', 'fr', 'fa', 'ar')
LANGUAGE_NAMES = {'en': 'English', 'zh': '中文', 'es': 'Español', 'pt': 'Português', 'fr': 'Français', 'fa': 'فارسی', 'ar': 'العربية'}
LANGUAGE_SHORT = {'en': 'EN', 'zh': '中文', 'es': 'ES', 'pt': 'PT', 'fr': 'FR', 'fa': 'FA', 'ar': 'AR'}
LANGUAGE_LABEL = {'en': 'Language', 'zh': '语言', 'es': 'Idioma', 'pt': 'Idioma', 'fr': 'Langue', 'fa': 'زبان', 'ar': 'اللغة'}

TOOLS = [
    ('converter', 'Converter', '转换器', 'Conversor'),
    ('vocal-remover', 'Vocal Remover', '人声消除', 'Quitar voz'),
    ('voice-to-text', 'Voice to Text', '语音转文字', 'Voz a texto'),
    ('text-to-speech', 'Text to Speech', '文字转语音', 'Texto a voz'),
    ('volume-booster', 'Volume Booster', '音量增强', 'Volumen'),
    ('audio-trimmer', 'Audio Trimmer', '音频剪辑', 'Recortar audio'),
    ('audio-speed-changer', 'Speed Changer', '音频变速', 'Velocidad'),
    ('slowed-reverb', 'Slowed + Reverb', '慢速混响', 'Slowed + Reverb'),
    ('audio-joiner', 'Audio Joiner', '音频合并', 'Unir audio'),
    ('audio-mixer', 'Audio Mixer', '音频混音', 'Mezclar audio'),
    ('audio-compressor', 'Audio Compressor', '音频压缩', 'Comprimir audio'),
]
IN_BAR = 4
FOOTER = [('converter', 'Converter', '转换器', 'Conversor'), ('voice-to-text', 'Voice to Text', '语音转文字', 'Voz a texto'),
          ('text-to-speech', 'Text to Speech', '文字转语音', 'Texto a voz'), ('audio-trimmer', 'Trimmer', '剪辑', 'Recorte'),
          ('audio-speed-changer', 'Speed Changer', '变速', 'Velocidad'), ('volume-booster', 'Volume Booster', '音量增强', 'Volumen'),
          ('audio-joiner', 'Joiner', '合并', 'Unir'), ('audio-mixer', 'Mixer', '混音', 'Mezclar'), ('audio-compressor', 'Compressor', '压缩', 'Compresor'),
          ('vocal-remover', 'Vocal Remover', '人声消除', 'Quitar voz'), ('slowed-reverb', 'Slowed + Reverb', '慢速混响', 'Slowed + Reverb')]
# Pages built from other ones (scripts/build_landing.py), named for the "Related" line
LANDINGS = [
    ('mp4-to-mp3', 'MP4 to MP3', 'MP4 转 MP3', 'MP4 a MP3'),
    ('video-to-mp3', 'Video to MP3', '视频转 MP3', 'Video a MP3'),
    ('mp3-to-wav', 'MP3 to WAV', 'MP3 转 WAV', 'MP3 a WAV'),
    ('wav-to-mp3', 'WAV to MP3', 'WAV 转 MP3', 'WAV a MP3'),
    ('stem-splitter', 'Stem Splitter', '音轨分离', 'Separar pistas'),
    ('drum-remover', 'Drum Remover', '去鼓伴奏', 'Quitar batería'),
    ('text-to-mp3', 'Text to MP3', '文字转 MP3', 'Texto a MP3'),
]
NAMES = {t: labels for t, *labels in TOOLS + LANDINGS}
# The "Related" line above the footer of a tool page: neighbours a visitor of that page is likely to need next.
# On a page in another language only the neighbours that exist in that language are linked.
RELATED = {
    'converter': ['audio-compressor', 'audio-trimmer', 'audio-joiner'],
    'audio-compressor': ['wav-to-mp3', 'converter', 'audio-trimmer'],
    'mp3-to-wav': ['wav-to-mp3', 'converter', 'audio-compressor'],
    'wav-to-mp3': ['mp3-to-wav', 'audio-compressor', 'converter'],
    'mp4-to-mp3': ['video-to-mp3', 'converter', 'audio-trimmer'],
    'video-to-mp3': ['mp4-to-mp3', 'converter', 'voice-to-text'],
    'audio-joiner': ['audio-mixer', 'audio-trimmer', 'audio-compressor'],
    'audio-mixer': ['audio-joiner', 'volume-booster', 'audio-trimmer'],
    'audio-trimmer': ['audio-joiner', 'audio-speed-changer', 'volume-booster'],
    'audio-speed-changer': ['slowed-reverb', 'audio-trimmer', 'vocal-remover'],
    'slowed-reverb': ['audio-speed-changer', 'vocal-remover', 'audio-trimmer'],
    'vocal-remover': ['stem-splitter', 'drum-remover', 'audio-speed-changer'],
    'stem-splitter': ['vocal-remover', 'drum-remover', 'audio-speed-changer'],
    'drum-remover': ['stem-splitter', 'vocal-remover', 'audio-trimmer'],
    'volume-booster': ['audio-compressor', 'audio-trimmer', 'converter'],
    'voice-to-text': ['text-to-speech', 'video-to-mp3', 'audio-trimmer'],
    'text-to-speech': ['text-to-mp3', 'voice-to-text', 'audio-speed-changer'],
    'text-to-mp3': ['text-to-speech', 'wav-to-mp3', 'audio-mixer'],
}
RELATED_LABEL = {'en': ('Related tools', 'Related:'), 'zh': ('相关工具', '相关工具：'), 'es': ('Herramientas relacionadas', 'Relacionadas:')}
# "Popular tasks" on the home pages: link text in the words people search with (Search Console, Dec 2026).
# None: no link in that language.
TASKS = [
    ('audio-compressor', 'Reduce audio file size', '减小音频文件大小', None),
    ('audio-joiner', 'Merge audio files', '合并音频文件', None),
    ('audio-mixer', 'Put a voice over music', '给人声配背景音乐', None),
    ('mp3-to-wav', 'Convert MP3 to WAV', 'MP3 转 WAV', None),
    ('mp4-to-mp3', 'Convert MP4 to MP3', 'MP4 转 MP3', 'Convertir MP4 a MP3'),
    ('video-to-mp3', 'Extract audio from a video', '从视频中提取音频', None),
    ('converter', None, None, 'Convertir audio a MP3, WAV o FLAC'),
    ('text-to-speech', 'Free text to speech', '免费文字转语音', 'Texto a voz gratis'),
    ('vocal-remover', 'Remove vocals from a song', '消除歌曲人声', 'Quitar la voz de una canción'),
    ('stem-splitter', 'Split drums and bass', '分离鼓和贝斯', None),
]
TASKS_TITLE = {'en': 'Popular tasks', 'zh': '常用任务', 'es': 'Tareas frecuentes'}
RELATED_RE = re.compile(r'\n    <nav class="at-related".*?</nav>', re.S)
TASKS_RE = re.compile(r'<div class="popular-tasks".*?</div>', re.S)
FOOTER_RE = re.compile(r'<nav class="at-footer-tools"[^>]*>.*?</nav>', re.S)
NAV_RE = re.compile(r'<div class="at-nav-links">.*?</div>', re.S)
MENU_RE = re.compile(r'\s*<details class="at-menu".*?</details>', re.S)
TOGGLE = ("if(this.open){var d=this;setTimeout(function(){document.addEventListener('click',function c(e){"
          "if(!d.contains(e.target))d.open=false;document.removeEventListener('click',c)})})}")
ESCAPE = "if(event.key==='Escape'){this.open=false;this.querySelector('summary').focus()}"
ICON = ('<svg width="18" height="14" viewBox="0 0 18 14" aria-hidden="true"><path d="M1 1h16M1 7h16M1 13h16" '
        'stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>')


def localized_file(tool, lang):
    if tool == 'home':
        return ROOT / 'index.html' if lang == 'en' else ROOT / lang / 'index.html'
    return ROOT / tool / 'index.html' if lang == 'en' else ROOT / lang / tool / 'index.html'


def href(tool, lang):
    if lang != 'en' and localized_file(tool, lang).exists():
        return f'/{lang}/' if tool == 'home' else f'/{lang}/{tool}/'
    return '/' if tool == 'home' else f'/{tool}/'


def name(labels, lang):
    return labels[{'en': 0, 'zh': 1, 'es': 2}.get(lang, 0)]


def link(tool, label, lang, current):
    return f'<a href="{href(tool, lang)}"{" aria-current=\"page\"" if tool == current else ""}>{label}</a>'


def language_versions(current):
    return [] if current is None else [lang for lang in LANGUAGE_CODES if localized_file(current, lang).exists()]


def language_links(current, lang, full_names=False):
    links = []
    for code in language_versions(current):
        label = LANGUAGE_NAMES[code] if full_names else LANGUAGE_SHORT[code]
        current_attr = ' aria-current="page"' if code == lang else ''
        links.append(f'<a href="{href(current, code)}" hreflang="{code}" lang="{code}"{current_attr}>{label}</a>')
    return links


def language_menu(lang, current):
    links = language_links(current, lang, full_names=True)
    if len(links) < 2:
        return ''
    label = LANGUAGE_LABEL.get(lang, 'Language')
    items = ''.join(f'\n                        <li>{item}</li>' for item in links)
    return (f'                <details class="at-lang" ontoggle="{TOGGLE}" onkeydown="{ESCAPE}">'
            f'\n                    <summary aria-label="{label}">{LANGUAGE_SHORT.get(lang, lang.upper())}</summary>'
            f'\n                    <ul class="at-lang-list" aria-label="{label}">{items}\n                    </ul>'
            f'\n                </details>')


def bar(lang, current, lang_link=None):
    links = [link(t, name(labels, lang), lang, current) for t, *labels in TOOLS[:IN_BAR]]
    languages = language_menu(lang, current)
    return ('<div class="at-nav-links">\n' + ''.join(f'                {item}\n' for item in links)
            + languages + ('\n' if languages else '') + '            </div>')


def menu(lang, current):
    items = ''.join(f'\n                    <li>{link(t, name(labels, lang), lang, current)}</li>' for t, *labels in TOOLS)
    all_tools = {'zh': '全部工具', 'es': 'Todas las herramientas'}.get(lang, 'All tools')
    items += f'\n                    <li class="at-menu-all">{link("home", all_tools, lang, current)}</li>'
    langs = language_links(current, lang, full_names=True)
    if len(langs) >= 2:
        items += (f'\n                    <li class="at-menu-lang"><span>{LANGUAGE_LABEL.get(lang, "Language")}</span>'
                  f'<div>{"".join(langs)}</div></li>')
    label = {'zh': '工具', 'es': 'Herramientas'}.get(lang, 'Tools')
    return (f'\n            <details class="at-menu" ontoggle="{TOGGLE}" onkeydown="{ESCAPE}">'
            f'\n                <summary>{ICON}<span>{label}</span></summary>'
            f'\n                <ul class="at-menu-list" aria-label="{all_tools}">{items}\n                </ul>'
            f'\n            </details>')


def footer_tools(lang, current):
    links = ''.join(link(t, name(labels, lang), lang, current) for t, *labels in FOOTER)
    label = {'zh': '全部工具', 'es': 'Todas las herramientas'}.get(lang, 'All tools')
    return f'<nav class="at-footer-tools" aria-label="{label}">{links}</nav>'


def exists_in(tool, lang):
    return lang == 'en' or localized_file(tool, lang).exists()


def related(lang, current):
    links = [f'<a href="{href(t, lang)}">{name(NAMES[t], lang)}</a>' for t in RELATED.get(current, []) if exists_in(t, lang)]
    if not links:
        return ''
    aria, label = RELATED_LABEL.get(lang, RELATED_LABEL['en'])
    return f'\n    <nav class="at-related" aria-label="{aria}"><span>{label}</span>{"".join(links)}</nav>'


def popular_tasks(lang):
    items = ''.join(f'\n                        <li><a href="{href(t, lang)}">{name(labels, lang)}</a></li>'
                    for t, *labels in TASKS if name(labels, lang) and exists_in(t, lang))
    title = TASKS_TITLE.get(lang, TASKS_TITLE['en'])
    return (f'<div class="popular-tasks">\n                    <h3 id="popular-tasks">{title}</h3>'
            f'\n                    <ul aria-labelledby="popular-tasks">{items}\n                    </ul>\n                </div>')


def page_info(path):
    """(lang, current page slug) from the file's place in the site."""
    parts = path.relative_to(ROOT).parts
    lang = parts[0] if parts[0] in LANGUAGE_CODES[1:] else 'en'
    rest = parts[1:] if lang != 'en' else parts
    if rest == ('index.html',):
        return lang, 'home'
    return lang, rest[0] if len(rest) == 2 else None


def apply(s, lang, current):
    m = NAV_RE.search(s)
    if not m:
        return s
    s = s[:m.start()] + bar(lang, current) + s[m.end():]
    s = MENU_RE.sub('', s, count=1)
    m = NAV_RE.search(s)
    s = s[:m.end()] + menu(lang, current) + s[m.end():]
    s = FOOTER_RE.sub(lambda _: footer_tools(lang, current), s, count=1)
    s = RELATED_RE.sub('', s)
    if current in RELATED:
        s = s.replace('\n    <footer class="at-footer">', related(lang, current) + '\n    <footer class="at-footer">', 1)
    if current == 'home':
        s = TASKS_RE.sub(lambda _: popular_tasks(lang), s, count=1)
    return s


def pages():
    for p in sorted(ROOT.rglob('*.html')):
        if any(x in p.parts for x in ('vendor', 'models', 'node_modules', '.git', 'og')):
            continue
        yield p


def main(check=False):
    stale = []
    for p in pages():
        s = p.read_text(encoding='utf-8')
        if 'class="at-nav-links"' not in s:
            continue
        out = apply(s, *page_info(p))
        if out != s:
            stale.append(str(p.relative_to(ROOT)))
            if not check:
                p.write_text(out, encoding='utf-8')
    if check and stale:
        print('Navigation out of step (run scripts/nav.py):', ', '.join(stale))
        sys.exit(1)
    print(('Navigation up to date' if check else 'Navigation written') + (f': {len(stale)} changed' if stale and not check else ''))


if __name__ == '__main__':
    main(check='--check' in sys.argv)
