# -*- coding: utf-8 -*-
"""dense.py : bytes written as text more tightly than base64 does it, for the built tool.

The place the tool is published to serves text and no bare bytes, and takes 256 MiB for one tool. base64 writes 6 bits
to a letter: a quarter of every letter is lost. Here 13 bits go to two letters of 91 (6.5 bits a letter), which is
close to the most that plain text can hold (94 printable letters: 6.55 bits). The text is 7.7% shorter than base64.

The 91 letters are the printable ones of ASCII without the space, the double quote, the backslash and the smaller-than
sign: so the text can stand as it is in a JSON string and in a script of a page. A text written this way begins with
a tilde, which base64 never holds: slides/cslide_view.js reads both (bytesOf).

    the bits of the bytes are taken low bit first, 13 at a time: a number v below 8192 -> letter v % 91, letter v // 91
    what is left at the end: up to 6 bits -> one letter, 7 to 12 bits -> two letters
"""
import numpy as np

LETTERS = ''.join(chr(c) for c in range(0x21, 0x7F) if chr(c) not in '"\\<')
MARK = '~'
CLASS = r'[!#-;=-\[\]-~]'            # the 91 letters, as a regular expression's class
_TO = np.frombuffer(LETTERS.encode('ascii'), np.uint8)
_FROM = np.full(256, 255, np.uint8); _FROM[_TO] = np.arange(91, dtype=np.uint8)
assert len(LETTERS) == 91


def write(data):
    """bytes -> the text (with the tilde before it)"""
    a = np.frombuffer(bytes(data), np.uint8); n = len(a); full = n // 13; out = [MARK.encode('ascii')]
    if full:
        blk = a[:full * 13].reshape(full, 13).astype(np.uint32); pairs = np.empty((full, 16), np.uint8)
        for j in range(8):
            s = 13 * j; i = s >> 3; sh = s & 7
            w = blk[:, i] | (blk[:, i + 1] << 8)
            if sh + 13 > 16: w = w | (blk[:, i + 2] << 16)
            v = (w >> sh) & 8191
            pairs[:, 2 * j] = _TO[v % 91]; pairs[:, 2 * j + 1] = _TO[v // 91]
        out.append(pairs.tobytes())
    tail = bytes(a[full * 13:]); acc = int.from_bytes(tail, 'little'); bits = 8 * len(tail); last = bytearray()
    while bits >= 13:
        v = acc & 8191; acc >>= 13; bits -= 13; last.append(_TO[v % 91]); last.append(_TO[v // 91])
    if bits > 6: last.append(_TO[acc % 91]); last.append(_TO[acc // 91])
    elif bits > 0: last.append(_TO[acc])
    out.append(bytes(last))
    return b''.join(out).decode('ascii')


def read(text):
    """the text (with its tilde) -> bytes; ValueError if it is not such a text"""
    if isinstance(text, str): text = text.encode('ascii', 'strict') if text.isascii() else b'\x00'
    if text[:1] != MARK.encode('ascii'): raise ValueError('no tilde before the text')
    c = _FROM[np.frombuffer(text[1:], np.uint8)]
    if (c == 255).any(): raise ValueError('a letter that is not one of the 91')
    L = len(c); pairs = L // 2; v = c[0:2 * pairs:2].astype(np.uint32) + 91 * c[1:2 * pairs:2].astype(np.uint32)
    if (v > 8191).any(): raise ValueError('two letters that say more than 13 bits')
    n = (13 * pairs + 6 * (L & 1)) // 8; full = pairs // 8; out = []
    if full:
        g = v[:full * 8].reshape(full, 8); blk = np.empty((full, 13), np.uint8)
        for i in range(13):
            s = 8 * i; j = s // 13; sh = s % 13
            w = g[:, j] >> sh
            if sh > 5: w = w | (g[:, j + 1] << (13 - sh))
            blk[:, i] = w & 255
        out.append(blk.tobytes())
    acc = 0; bits = 0; last = bytearray()
    for x in v[full * 8:]:
        acc |= int(x) << bits; bits += 13
        while bits >= 8: last.append(acc & 255); acc >>= 8; bits -= 8
    if L & 1:
        acc |= int(c[-1]) << bits; bits += 6
        while bits >= 8: last.append(acc & 255); acc >>= 8; bits -= 8
    data = b''.join(out) + bytes(last)
    assert len(data) == n, (len(data), n)
    return data


def from_base64(b64):
    """a text in base64 -> the same bytes written the tight way"""
    import base64
    return write(base64.b64decode(b64))


if __name__ == '__main__':
    import os
    for n in list(range(0, 60)) + [1000, 12345, 1300000]:
        d = os.urandom(n); t = write(d)
        assert read(t) == d, n
        assert all(ch in LETTERS for ch in t[1:]) and t[0] == MARK
    print('ok: %d letters; 1300000 bytes -> %d letters (base64: %d)' % (len(LETTERS), len(write(os.urandom(1300000))), (1300000 + 2) // 3 * 4))
