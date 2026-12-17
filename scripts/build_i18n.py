#!/usr/bin/env python3
"""Build localized pages from the English ones.

    python3 scripts/build_i18n.py zh
    python3 scripts/build_i18n.py es

Translations live in scripts/i18n/<language>.py. Every English string in a page's table must still be present:
if the English copy changes, the script stops and names the string to update. Format landing pages are built
afterwards by scripts/build_landing.py; navigation and FAQ JSON-LD are synchronized at the end.
"""
import argparse
import importlib
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import nav  # noqa: E402
import key_facts  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SITE = 'https://audiotools.dev'
LANGUAGE_ORDER = ('zh', 'es', 'pt', 'fr', 'fa', 'ar')
ALT_RE = re.compile(r'    <link rel="alternate" hreflang="[^"]+" href="[^"]+">\n')
FOOTER_RE = re.compile(r'<footer class="at-footer">.*?</footer>', re.S)


def load_language(code):
    return importlib.import_module(f'i18n.{code}')


def languages():
    return [load_language(code) for code in LANGUAGE_ORDER if (ROOT / 'scripts' / 'i18n' / f'{code}.py').exists()]


def page_href(tool, code):
    if tool == 'home':
        return '/' if code == 'en' else f'/{code}/'
    return f'/{tool}/' if code == 'en' else f'/{code}/{tool}/'


def localized_footer(config, current):
    href = lambda tool: page_href(tool, config.CODE) if tool in config.PAGES else page_href(tool, 'en')
    tools = ''.join(f'<a href="{href(t)}"{" aria-current=\"page\"" if t == current else ""}>{name}</a>'
                    for t, name in config.FOOTER_ITEMS)
    meta = ''.join(f'<a href="{url}">{label}</a>' for url, label in config.FOOTER_META)
    support_href = f'/{config.CODE}/donate/' if (ROOT / config.CODE / 'donate' / 'index.html').exists() else '/donate/'
    return f'''<footer class="at-footer">
        <div class="at-footer-inner">
            <nav class="at-footer-tools" aria-label="{config.FOOTER_ARIA}">{tools}</nav>
            <p><a href="{page_href('home', config.CODE)}">AudioTools.dev</a> — {config.FOOTER_TEXT} <a href="https://github.com/formeo" rel="noopener">Roman Gordienko</a> {config.FOOTER_SUFFIX}</p>
            <p class="at-footer-meta">{meta}<a href="https://github.com/formeo" rel="noopener">GitHub</a><a href="https://www.devtoolkit.site/" rel="noopener">DevToolKit.site</a></p>
            <p><a class="at-support" href="{support_href}">{config.SUPPORT_TEXT}</a></p>
        </div>
    </footer>'''


def alternates(tool):
    links = [f'    <link rel="alternate" hreflang="en" href="{SITE}{page_href(tool, "en")}">\n']
    links += [f'    <link rel="alternate" hreflang="{config.CODE}" href="{SITE}{page_href(tool, config.CODE)}">\n'
              for config in languages()
              if tool in config.PAGES or any(hand_tool == tool for hand_tool, _ in config.HAND_MADE)]
    links.append(f'    <link rel="alternate" hreflang="x-default" href="{SITE}{page_href(tool, "en")}">\n')
    return ''.join(links)


def english_page(tool):
    """Add reciprocal hreflang links and a language switch to an English page; return its HTML."""
    path = ROOT / 'index.html' if tool == 'home' else ROOT / tool / 'index.html'
    s = path.read_text(encoding='utf-8')
    s = ALT_RE.sub('', s)
    s = re.sub(r'(<link rel="canonical" href="[^"]+">\n)', lambda m: m.group(1) + alternates(tool), s, count=1)
    path.write_text(s, encoding='utf-8')
    return s


def build(config, tool):
    table = config.TABLES[tool]
    if tool in key_facts.FACTS and config.CODE in key_facts.FACTS[tool]:
        table = table + key_facts.translations(tool, config.CODE)
    s = english_page(tool)
    missing = [en for en, _ in table if en not in s]
    if missing:
        sys.exit(f'{tool}: the English page no longer contains:\n  ' + '\n  '.join(missing))
    table = table + [(en, translated) for en, translated in config.COMMON if en in s]
    for en, translated in sorted(table, key=lambda p: -len(p[0])):
        s = s.replace(en, translated)
    s = s.replace('<html lang="en">', f'<html lang="{config.HTML_LANG}">', 1)
    s = s.replace('aria-label="Main"', f'aria-label="{config.MAIN_ARIA}"', 1)
    s = s.replace('<meta property="og:locale" content="en_US">', f'<meta property="og:locale" content="{config.OG_LOCALE}">')
    if config.OG_PREFIX and tool != 'home':
        s = s.replace(f'{SITE}/og/{tool}.png', f'{SITE}/og/{config.OG_PREFIX}{tool}.png')
    s = ALT_RE.sub('', s)
    en_url, localized_url = SITE + page_href(tool, 'en'), SITE + page_href(tool, config.CODE)
    if tool == 'home':
        for old, new in [(f'<link rel="canonical" href="{en_url}">', f'<link rel="canonical" href="{localized_url}">'),
                         (f'<meta property="og:url" content="{en_url}">', f'<meta property="og:url" content="{localized_url}">'),
                         (f'"url":"{en_url}"', f'"url":"{localized_url}"'), (f'"url": "{en_url}"', f'"url": "{localized_url}"')]:
            s = s.replace(old, new)
    else:
        s = s.replace(en_url, localized_url)               # canonical, og:url, JSON-LD url
    s = re.sub(r'(<link rel="canonical" href="[^"]+">\n)', lambda m: m.group(1) + alternates(tool), s, count=1)
    s = re.sub(r'("@type":\s*"WebApplication",)(\s*)',
               lambda m: m.group(1) + m.group(2) + f'"inLanguage": "{config.HTML_LANG}",' + (m.group(2) or ''), s, count=1)
    tool_href_re = re.compile(r'href="/(' + '|'.join(config.PAGES) + r')/"')
    s = tool_href_re.sub(lambda m: f'href="/{config.CODE}/{m.group(1)}/"', s)
    s = s.replace('href="/"', f'href="/{config.CODE}/"')
    s = nav.apply(s, config.CODE, tool)
    s = FOOTER_RE.sub(lambda m: localized_footer(config, tool), s, count=1)
    # Yandex Metrika (Voice to Text) is there for the Russian audience of the English page only.
    s = re.sub(r'\n    <!-- Yandex Metrika counter -->.*?</noscript>\n', '\n', s, flags=re.S)
    out = ROOT / config.CODE / 'index.html' if tool == 'home' else ROOT / config.CODE / tool / 'index.html'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(s, encoding='utf-8')
    leftovers(config, out, s)


def leftovers(config, path, s):
    """Report English words left in visible text, attributes and UI strings of a localized page."""
    if config.CODE != 'zh':
        print(f'{path.relative_to(ROOT)}: built')
        return
    body = re.sub(r'<svg.*?</svg>', '', s[s.index('<body'):], flags=re.S)
    body = re.sub(r'<select class="lang-select" id="langSelect".*?</select>', '', body, flags=re.S)
    code = ''.join(re.findall(r'<script>(.*?)</script>', body, re.S))
    text = re.sub(r'<[^>]+>', '\n', re.sub(r'<script.*?</script>', '', body, flags=re.S))
    text += '\n'.join(re.findall(r'(?:title|placeholder|aria-label|alt)="([^"]*)"', body))
    text += '\n'.join(re.findall(r'content:\s*"([^"]*)"', s))
    strings = [t for t in re.findall(r"'([^'\n]*)'", code) if re.search(r'[A-Za-z]{3}', t) and ' ' in t.strip() and not re.search(r'[<>={}()#]', t)]
    words = set()
    for chunk in list(text.split('\n')) + strings:
        for word in re.findall(r'[A-Za-z][A-Za-z\-’\']{3,}', chunk):
            if not any(word in allowed for allowed in config.ALLOWED):
                words.add(word)
    print(f'{path.relative_to(ROOT)}: built' + (f'; English left: {" ".join(sorted(words))}' if words else ''))


def update_hand_made(config, tool, en_href):
    """Localized navigation, footer and tool links on a hand-maintained page."""
    path = ROOT / config.CODE / 'index.html' if tool == 'home' else ROOT / config.CODE / tool / 'index.html'
    s = path.read_text(encoding='utf-8')
    body_start = s.index('<body')
    head, body = s[:body_start], s[body_start:]
    head = ALT_RE.sub('', head)
    head = re.sub(r'(<link rel="canonical" href="[^"]+">\n)', lambda m: m.group(1) + alternates(tool), head, count=1)
    tool_href_re = re.compile(r'href="/(' + '|'.join(config.PAGES) + r')/"')
    body = tool_href_re.sub(lambda m: f'href="/{config.CODE}/{m.group(1)}/"', body)
    body = nav.apply(body, config.CODE, tool)
    body = FOOTER_RE.sub(lambda m: localized_footer(config, tool), body, count=1)
    path.write_text(head + body, encoding='utf-8')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('language', choices=[config.CODE for config in languages()])
    args = parser.parse_args()
    config = load_language(args.language)
    for tool in config.BUILT:
        build(config, tool)
    for tool, en_href in config.HAND_MADE:
        if tool != 'home':
            english_page(tool)
        update_hand_made(config, tool, en_href)
    nav.main()
    subprocess.run([sys.executable, str(ROOT / 'scripts' / 'seo_sync.py')], check=True)


if __name__ == '__main__':
    main()
