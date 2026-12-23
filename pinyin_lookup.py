"""Offline, phrase-first Pinyin hints for the Chinese text already visible to the user.

No Android-specific service or downloaded packages are required. Read the bundled
lexicon lazily, prefer authored Pinyin when supplied, preserve unknown characters
rather than silently dropping them. Readings are hints, not pronunciation scoring.
"""
from functools import lru_cache
from pathlib import Path
import re
import json

HAN = r'\u3400-\u9fff\uf900-\ufaff\U00020000-\U000323af'
HAN_RE = re.compile(f'[{HAN}]')
RUNS = re.compile(f'[{HAN}]+|[^{HAN}]+')

def has_hanzi(text):
    return bool(HAN_RE.search(str(text or '')))

@lru_cache(maxsize=1)
def _lexicon():
    path = Path(__file__).resolve().parent / 'assets' / 'pinyin.json'
    try:
        data = json.loads(path.read_text(encoding='utf-8'))
        chars, phrases = data['chars'], data['phrases']
        from polyphonic_data import context_phrases
        for word, reading in context_phrases().items():
            phrases.setdefault(word, reading)
        return chars, phrases, max(map(len, phrases), default=1)
    except (OSError, ValueError, KeyError, TypeError):
        # If an APK was packaged without the asset, do not crash the lesson.
        return {}, {}, 1

def _han_run(run, chars, phrases, max_length):
    result = []
    i = 0
    while i < len(run):
        for n in range(min(max_length, len(run)-i), 1, -1):
            phrase = run[i:i+n]
            if phrase in phrases:
                result.append(phrases[phrase])
                i += n
                break
        else:
            c = run[i]
            result.append(chars.get(c, '['+c+']'))
            i += 1
    return ' '.join(result)

def to_pinyin(text, known=None):
    """Convert visible Chinese lines, using authored Pinyin or longest phrase match.

    Non-Chinese lines (e.g. Vietnamese translation under a fill-in-the-blank
    question) are excluded; punctuation and blanks remain intact. Unknown Han
    are enclosed in [] and clearly indicate no mapping. Tone sandhi and ambiguous
    readings are not always resolved; a user-provided Pinyin is authoritative.
    """
    text = str(text or '')
    if known and str(known).strip():
        return str(known).strip()
    if not has_hanzi(text):
        return ''
    chars, phrases, max_length = _lexicon()
    lines = []
    for line in text.splitlines():
        if not has_hanzi(line):
            continue
        pieces = []
        for run in RUNS.findall(line):
            is_han = bool(HAN_RE.match(run))
            value = _han_run(run, chars, phrases, max_length) if is_han else run
            if pieces and value and (pieces[-1][-1:].isalnum() or pieces[-1].endswith(']')) and (value[:1].isalnum() or value.startswith('[')):
                pieces.append(' ')
            pieces.append(value)
        lines.append(''.join(pieces).strip())
    return '\n'.join(lines)
