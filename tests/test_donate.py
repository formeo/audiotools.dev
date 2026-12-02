"""Checks for the support dialog (/donate.js): the address, its QR, and no requests to other sites.

    pip install opencv-python-headless pytest && pytest tests/
"""
import hashlib
import json
import re
from pathlib import Path

import cv2

ROOT = Path(__file__).resolve().parent.parent
ALPHABET = '123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz'


def address():
    return json.loads((ROOT / 'donate.json').read_text())['usdt_trc20']


def b58decode(s):
    n = 0
    for c in s:
        n = n * 58 + ALPHABET.index(c)
    body = n.to_bytes((n.bit_length() + 7) // 8, 'big')
    return b'\x00' * (len(s) - len(s.lstrip('1'))) + body


def test_address_base58check():
    addr = address()
    raw = b58decode(addr)
    assert len(addr) == 34 and raw[0] == 0x41   # a TRON address
    assert hashlib.sha256(hashlib.sha256(raw[:-4]).digest()).digest()[:4] == raw[-4:]


def test_qr_matches_address():
    data, _, _ = cv2.QRCodeDetector().detectAndDecode(cv2.imread(str(ROOT / 'img' / 'usdt-trc20-qr.png')))
    assert data == address()


def test_address_only_in_config():
    """The address is written in donate.json alone: the dialog loads it from there."""
    addr = address()
    for p in ROOT.rglob('*'):
        if p.is_file() and p.suffix in ('.html', '.js', '.css', '.txt', '.md') and '.git' not in p.parts:
            assert addr not in p.read_text(encoding='utf-8', errors='ignore'), p


def test_dialog_loads_nothing_from_other_sites():
    js = (ROOT / 'donate.js').read_text()
    assert re.findall(r'https?://[^\'"\s)]+', js) == ['https://boosty.to/formeo']   # a link people click, not a request
    assert re.findall(r"fetch\('([^']+)'", js) == ['/donate.json']
    assert "img.src = '/img/usdt-trc20-qr.png'" in js


def test_every_page_has_the_dialog():
    pages = [p for p in ROOT.rglob('*.html') if 'vendor' not in p.parts and '.git' not in p.parts and 'class="at-footer"' in p.read_text()]
    assert pages
    missing = [str(p.relative_to(ROOT)) for p in pages if 'src="/donate.js"' not in p.read_text()]
    assert not missing, missing
