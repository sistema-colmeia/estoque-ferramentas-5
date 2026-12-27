#!/usr/bin/env python3
"""
Transcribe a video to word-level caption data using faster-whisper (runs locally).

Output: transcripts/<video-name>.json  -- the EDITABLE caption layer.
You can open that JSON and fix typos, retime words, or re-split lines before rendering.

Usage:
    python transcribe.py path/to/video.mp4
    python transcribe.py video.mp4 --model small --max-words 4 --lang en
"""

import argparse
import json
import math
import os
import shutil
import subprocess
import sys
from pathlib import Path

# ---- tunables for how words get grouped into on-screen caption lines ----
DEFAULT_MAX_WORDS = 4        # max words shown on screen at once
DEFAULT_MAX_LINE_SECONDS = 2.5   # force a new line if one runs longer than this
GAP_BREAK_SECONDS = 0.5     # a silence longer than this starts a new line
SENTENCE_ENDERS = (".", "!", "?")

DEFAULT_MODEL = "large-v3"  # most accurate; slower on CPU but worth it

# Biases Whisper toward the vocabulary you actually use, so brand names and
# product names are transcribed correctly instead of similar-sounding words.
# Set your own with --prompt, e.g.:
#   --prompt "Acme, Acme Cloud, Kubernetes, gRPC, PostgreSQL"
DEFAULT_PROMPT = ""


def probe_video(path: str) -> dict:
    """Read width/height/fps/duration with ffprobe."""
    cmd = [
        "ffprobe", "-v", "error",
        "-select_streams", "v:0",
        "-show_entries", "stream=width,height,r_frame_rate:format=duration",
        "-of", "json", path,
    ]
    out = subprocess.run(cmd, capture_output=True, text=True, check=True).stdout
    data = json.loads(out)
    stream = data["streams"][0]
    num, den = stream["r_frame_rate"].split("/")
    fps = float(num) / float(den) if float(den) else 30.0
    return {
        "width": int(stream["width"]),
        "height": int(stream["height"]),
        "fps": round(fps, 3),
        "duration": float(data["format"]["duration"]),
    }


def group_words(words, max_words, max_seconds):
    """Group a flat list of timed words into short caption lines."""
    lines = []
    cur = []

    def flush():
        if cur:
            lines.append({
                "start": round(cur[0]["start"], 3),
                "end": round(cur[-1]["end"], 3),
                "words": [dict(w) for w in cur],
            })
            cur.clear()

    for w in words:
        if cur:
            gap = w["start"] - cur[-1]["end"]
            span = w["end"] - cur[0]["start"]
            if (len(cur) >= max_words
                    or gap > GAP_BREAK_SECONDS
                    or span > max_seconds
                    or cur[-1]["text"].rstrip().endswith(SENTENCE_ENDERS)):
                flush()
        cur.append(w)
    flush()
    return lines


def transcribe(video_path, model_size, language, prompt):
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        sys.exit(
            "faster-whisper is not installed.\n"
            "Run:  pip install -r requirements.txt   (or ./setup.sh / setup.ps1)"
        )

    print(f"[1/3] Loading whisper model '{model_size}' (first run downloads it)...")
    model = WhisperModel(model_size, device="cpu", compute_type="int8")

    print("[2/3] Transcribing (word-level timestamps)...")
    if prompt:
        print(f"      vocabulary prompt: {prompt}")
    segments, info = model.transcribe(
        video_path,
        language=language,
        word_timestamps=True,
        vad_filter=True,
        beam_size=5,
        initial_prompt=prompt or None,
        hotwords=prompt or None,
    )

    words = []
    for seg in segments:
        for w in (seg.words or []):
            text = w.word.strip()
            if not text:
                continue
            words.append({
                "text": text,
                "start": round(w.start, 3),
                "end": round(w.end, 3),
            })
    print(f"      detected language: {info.language} | {len(words)} words")
    return words


def main():
    ap = argparse.ArgumentParser(description="Transcribe a video to editable caption JSON.")
    ap.add_argument("video", help="Path to the input video")
    ap.add_argument("--model", default=DEFAULT_MODEL,
                    help=f"whisper model: tiny|base|small|medium|distil-large-v3|large-v3-turbo|large-v3 (default: {DEFAULT_MODEL})")
    ap.add_argument("--lang", default=None, help="Language code, e.g. en (default: auto-detect)")
    ap.add_argument("--prompt", default=DEFAULT_PROMPT,
                    help="Vocabulary hint to improve proper nouns; pass \"\" to disable")
    ap.add_argument("--max-words", type=int, default=DEFAULT_MAX_WORDS,
                    help=f"Max words per caption line (default: {DEFAULT_MAX_WORDS})")
    ap.add_argument("--max-seconds", type=float, default=DEFAULT_MAX_LINE_SECONDS,
                    help=f"Max seconds per caption line (default: {DEFAULT_MAX_LINE_SECONDS})")
    ap.add_argument("--out", default=None, help="Output JSON path (default: transcripts/<name>.json)")
    args = ap.parse_args()

    if not shutil.which("ffprobe") or not shutil.which("ffmpeg"):
        sys.exit(
            "FFmpeg not found on your PATH.\n"
            "Install it from https://ffmpeg.org/download.html and try again."
        )

    video_path = os.path.abspath(args.video)
    if not os.path.isfile(video_path):
        sys.exit(f"Video not found: {video_path}")

    meta = probe_video(video_path)
    words = transcribe(video_path, args.model, args.lang, args.prompt)
    if not words:
        sys.exit("No speech detected.")

    lines = group_words(words, args.max_words, args.max_seconds)

    name = Path(video_path).stem
    out_dir = Path(__file__).parent / "transcripts"
    out_dir.mkdir(exist_ok=True)
    out_path = Path(args.out) if args.out else out_dir / f"{name}.json"

    transcript = {
        "video": os.path.basename(video_path),
        "videoPath": video_path,
        "width": meta["width"],
        "height": meta["height"],
        "fps": meta["fps"],
        "duration": round(meta["duration"], 3),
        "durationInFrames": math.ceil(meta["duration"] * meta["fps"]),
        "lines": lines,
    }

    print(f"[3/3] Writing {out_path}")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(transcript, f, indent=2, ensure_ascii=False)

    print(f"\nDone. {len(lines)} caption lines.")
    print(f"Edit text/timing in: {out_path}")
    print(f"Then render with:    node render.mjs \"{video_path}\" --style karaoke")


if __name__ == "__main__":
    main()
