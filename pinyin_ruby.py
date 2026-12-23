"""Offline per-Hanzi Pinyin alignment; independent of Kivy.

Use the phrase lexicon and authored readings, not a naive single-character
dictionary. Compact word Pinyin is split into syllables by a constrained search
with each character's common reading as a preference. Punctuation and all
non-Hanzi text retain their original spelling and position.
"""
from functools import lru_cache
import re
import unicodedata
from pinyin_lookup import HAN_RE, _lexicon
from polyphonic_data import additional_syllables, readings_for

_TONE = frozenset('\u0304\u0301\u030c\u0300')
_SEPARATORS = re.compile(r"[\s'’·,，.。;；:：!?！？、()（）\-]+")


def _base(value):
    # Preserve umlaut (lü != lu), remove only tone accents.
    return unicodedata.normalize('NFC', ''.join(c for c in unicodedata.normalize('NFD', value.lower()) if c not in _TONE)).replace('v','ü')


@lru_cache(maxsize=1)
def _syllables():
    chars, _, _ = _lexicon()
    return frozenset(_base(v) for v in chars.values()) | frozenset(_base(v) for v in additional_syllables()) | {'m', 'n', 'ng', 'hm', 'hng', 'ê', 'r'}


def _valid_syllable(part):
    return _base(part) in _syllables() and sum(c in _TONE for c in unicodedata.normalize('NFD', part)) <= 1


@lru_cache(maxsize=8192)
def split_reading(han, reading):
    """Return exactly one syllable per Hanzi, or None if no reliable alignment."""
    if not reading or not han or len(han)>180:
        return None
    reading = unicodedata.normalize('NFC', str(reading).strip().lower()).replace('u:', 'ü')
    if '/' in reading or any(c.isdigit() for c in reading):
        return None
    parts = [p for p in _SEPARATORS.split(reading) if p]
    if not parts or any(not all(c.isalpha() and not HAN_RE.match(c) for c in p) for p in parts):
        return None
    compact = ''.join(parts)
    if len(compact) < len(han) or len(compact) > 7*len(han):
        return None
    ends = []
    count = 0
    for part in parts:
        count += len(part)
        ends.append(count)
    defaults, _, _ = _lexicon()

    @lru_cache(maxsize=None)
    def search(i, j):
        if i == len(han):
            return (0, ()) if j == len(compact) else None
        if j == len(compact) or len(compact)-j < len(han)-i:
            return None
        end = next(b for b in ends if b>j)
        preferred = defaults.get(han[i], '')
        alternatives = tuple(e['pinyin'] for e in readings_for(han[i]))
        best = None
        for k in range(j+1, min(end, j+7)+1):
            syl = compact[j:k]
            if not _valid_syllable(syl):
                continue
            base = _base(syl)
            if base == 'r' and han[i] not in '儿兒':
                continue
            # Interjection-only syllables must not be fabricated by splitting
            # an ordinary syllable's final, e.g. xíng -> xí + ng.
            if base in ('m','n','ng','hm','hng') and base != _base(preferred) and han[i] not in '嗯呣唔哼噷':
                continue
            follow = search(i+1, k)
            if follow is None:
                continue
            score = follow[0]
            score += 12 if _base(syl) == _base(preferred) else 0
            score += 2 if syl == preferred else 0
            score += 6 if syl in alternatives else 2 if any(_base(syl)==_base(a) for a in alternatives) else 0
            score += 1 if k in ends else 0
            if best is None or score > best[0]:
                best = (score, (syl,)+follow[1])
        return best
    result = search(0, 0)
    return result[1] if result is not None else None


@lru_cache(maxsize=4096)
def _run_readings(run):
    chars, phrases, max_length = _lexicon()
    out = []
    i = 0
    while i < len(run):
        for length in range(min(max_length,len(run)-i),1,-1):
            key = run[i:i+length]
            reading = phrases.get(key)
            matched = split_reading(key, reading) if reading else None
            if matched is not None:
                out.extend(matched)
                i += length
                break
        else:
            ch = run[i]
            out.append(chars.get(ch, '?'))
            i += 1
    return tuple(out)


def aligned_readings(text, known=None, source=None):
    """Return a tuple parallel to text: syllable for Hanzi, None otherwise.

    Source identifies the exact authored Chinese text if a Vietnamese caption
    was prepended. Do not let a reading supplied for hidden/other text leak.
    """
    text = str(text or '')
    result = [None]*len(text)
    i = 0
    while i < len(text):
        if not HAN_RE.match(text[i]):
            i += 1
            continue
        end = i+1
        while end < len(text) and HAN_RE.match(text[end]):
            end += 1
        result[i:end] = _run_readings(text[i:end])
        i = end
    if known:
        target = text if source is None else str(source)
        # Mixed Latin/Han source often includes e.g. "FW": never align a
        # possibly mixed-language reading by guessing where Latin tokens go.
        han = ''.join(c for c in target if HAN_RE.match(c))
        clean = all(HAN_RE.match(c) or not c.isalnum() for c in target)
        aligned = split_reading(han, str(known)) if han and clean else None
        start = text.find(target) if target else -1
        if aligned is not None and start >= 0:
            positions = [start+j for j,c in enumerate(target) if HAN_RE.match(c)]
            for pos, syllable in zip(positions, aligned):
                result[pos] = syllable
    return tuple(result)


def display_tokens(text, readings):
    """Hanzi are single independently clickable units; plain words stay whole."""
    if len(text) != len(readings):
        raise ValueError('Pinyin alignment length mismatch')
    i = 0
    while i < len(text):
        char, reading = text[i], readings[i]
        if reading is not None or char in '\r\n':
            if char != '\r':
                yield char, reading
            i += 1
            continue
        end = i+1
        whitespace = char.isspace()
        while (end<len(text) and readings[end] is None and text[end] not in '\r\n'
               and text[end].isspace() == whitespace):
            end += 1
        yield text[i:end], None
        i = end


def wrap_rows(widths, limit):
    """Wrap item widths into rows; None is an explicit line break."""
    rows = []
    row = []
    used = 0
    limit = max(1, limit)
    for i, width in enumerate(widths):
        if width is None:
            rows.append(row)
            row, used = [], 0
            continue
        if row and used+width > limit:
            rows.append(row)
            row, used = [], 0
        row.append(i)
        used += width
    rows.append(row)
    return rows
