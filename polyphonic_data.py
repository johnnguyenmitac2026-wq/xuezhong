"""Offline supplementary Mandarin readings and context examples.

The entries are a curated learning reference, not an exhaustive dictionary.
A missing entry never proves that a Hanzi has only one pronunciation.
"""
import json
from functools import lru_cache
from pathlib import Path


@lru_cache(maxsize=1)
def _data():
    p = Path(__file__).resolve().parent / 'assets' / 'polyphonic.json'
    try:
        obj = json.loads(p.read_text(encoding='utf-8'))
        return obj['characters'], obj['phrases']
    except (OSError, ValueError, KeyError, TypeError):
        return {}, {}


def context_phrases():
    """New context entries supplement, rather than overwrite, the base lexicon."""
    return _data()[1]


def readings_for(char):
    return tuple(_data()[0].get(char, ()))


@lru_cache(maxsize=1)
def additional_syllables():
    return frozenset(entry['pinyin'] for entries in _data()[0].values() for entry in entries)


def popup_readings(char, current):
    """Place the actual current reading first, never replace it in the UI."""
    entries = readings_for(char)
    return tuple(sorted(entries, key=lambda e: e['pinyin'] != current))


class HoldGesture:
    """Small UI-independent gesture state; long-press/drag cannot toggle Pinyin."""
    def __init__(self):
        self.reset()

    def reset(self):
        self.held = False
        self.cancelled = False
        self.active = True

    def cancel(self):
        self.cancelled = True

    def hold(self):
        if not self.active or self.cancelled or self.held:
            return False
        self.held = True
        return True

    def release(self):
        toggle = self.active and not self.held and not self.cancelled
        self.active = False
        return toggle
