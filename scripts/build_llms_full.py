#!/usr/bin/env python3
"""Write /llms-full.txt: the full text an assistant needs about each English tool page, as plain text.

For every tool: its heading and address, the lead under the heading, the Key facts block (scripts/key_facts.py) and
the whole visible FAQ. The pages are the source, so the file cannot say something the pages do not.

    python3 scripts/build_llms_full.py   # also run by seo_sync.py; seo_sync.py --check fails when the file is stale
"""
import re
from pathlib import Path
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent.parent
SITE = 'https://audiotools.dev'
OUT = ROOT / 'llms-full.txt'
TOOLS = ['vocal-remover', 'converter', 'voice-to-text', 'text-to-speech', 'text-to-mp3', 'audio-speed-changer', 'slowed-reverb',
         'audio-trimmer', 'audio-joiner', 'audio-mixer', 'audio-compressor', 'volume-booster']   # the order of llms.txt

HEAD = f"""# AudioTools.dev — full text of the tool pages

> Free, MIT-licensed audio tools that run in the browser: nothing is uploaded, no sign-up, no usage limits.
> This file is generated from the pages by scripts/build_llms_full.py. The short index is {SITE}/llms.txt.
"""


def text(el):
    """The element's words as written: inline tags add no spaces, so ".txt" stays ".txt"."""
    return re.sub(r'\s+', ' ', el.get_text()).strip()


def faq(soup):
    """[(question, answer)] from .faq-item blocks, or from h3 + paragraphs under the FAQ h2 (Voice to Text)."""
    items = soup.select('.faq-item')
    if items:
        return [(text(i.select_one('.faq-q')), text(i.select_one('.faq-a'))) for i in items]
    h2 = next((h for h in soup.find_all('h2') if text(h).lower() == 'frequently asked questions'), None)
    out = []
    for el in h2.find_next_siblings() if h2 else []:
        if el.name in ('h2', 'section'):
            break
        if el.name == 'h3':
            out.append([text(el), ''])
        elif el.name == 'p' and out:
            out[-1][1] = (out[-1][1] + ' ' + text(el)).strip()
    return out


def section(tool):
    soup = BeautifulSoup((ROOT / tool / 'index.html').read_text(encoding='utf-8'), 'html.parser')
    hero = soup.select_one('.hero')
    lines = [f'## {text(hero.find("h1"))}', '', f'{SITE}/{tool}/', '', text(hero.find('p')), '']
    facts = soup.select('.key-facts dl > div')
    if facts:
        lines += ['Key facts:'] + [f'- {text(d.find("dt"))}: {text(d.find("dd"))}' for d in facts] + ['']
    qa = faq(soup)
    if qa:
        lines += ['Frequently asked questions:', '']
        for q, a in qa:
            lines += [f'Q: {q}', f'A: {a}', '']
    return '\n'.join(lines)


def build():
    return HEAD + '\n' + '\n'.join(section(t) for t in TOOLS).rstrip() + '\n'


def sync(check):
    """Write the file, or with check=True only say whether it is out of date. Returns True when it differed."""
    new, old = build(), OUT.read_text(encoding='utf-8') if OUT.exists() else ''
    if new != old and not check:
        OUT.write_text(new, encoding='utf-8')
    return new != old


if __name__ == '__main__':
    print('llms-full.txt', 'updated' if sync(False) else 'unchanged')
