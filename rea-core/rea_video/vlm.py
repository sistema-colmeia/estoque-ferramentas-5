"""REDUCED CORE STUB — VLM physically removed (rule C04: paid, sends frames out).

Every public name the local modules import from the original vlm.py exists here,
but no client can ever be constructed: make_client/make_video_reader return None,
so every VLM branch in the pipeline takes its built-in "not configured" path.
No network, no API keys, no subprocess.
"""
from __future__ import annotations

import json


class TruncatedAnswer(Exception):
    pass


class VLMConfig:
    def __init__(self, *a, **k):
        raise RuntimeError("VLM disabled in reduced core")


SHOT_PROMPT = ""
WHOLE_PROMPT = ""
SILENT_NOTE = ""
SOUND_NOTE = ""
TAKE_NOTE = ""
WHOLE_FRAMES_NOTE = ""
WHOLE_MAX_SHEETS = 0
WHOLE_SOUND_KEYS = ()


def make_client(*a, **k):
    return None


def make_video_reader(*a, **k):
    return None


def parse_json(text):
    try:
        return json.loads(text)
    except Exception:
        return {}


def normalize_shot_result(raw, *a, **k):
    return raw if isinstance(raw, dict) else {}


def normalize_whole(raw, *a, **k):
    return raw if isinstance(raw, dict) else {}


def prompt_lang_note(*a, **k):
    return ""


def shot_hints(*a, **k):
    return []


def take_results(*a, **k):
    return []


def vlm_note(*a, **k):
    return ""


def max_tokens_ceiling(*a, **k):
    return 0


def _sec(x):
    try:
        return float(x)
    except Exception:
        return 0.0
