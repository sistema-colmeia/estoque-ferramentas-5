"""Reduced-core driver: local-only decompose of one video.

VLM off (stubbed out), stems/ASR/speakers off (need downloaded ONNX models),
OCR off (needs downloaded models), survey/moments/packaging off.
What runs: shot detection, transitions, per-shot features, camera/motion,
numpy audio analysis, deterministic classification, report/breakdown.json.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from rea_video.pipeline import decompose  # noqa: E402

video = sys.argv[1]
out = Path(sys.argv[2])
b = decompose(
    video,
    out,
    use_vlm=False,
    whole_vlm=False,
    ocr=False,
    workers=1,
    engine=None,
    stems=False,
    packaging=False,
    lang="en",
    asr=False,
    speakers=False,
    survey=False,
    moments=False,
)
print(json.dumps(
    {"out": str(out), "summary": b.get("summary"), "shots": len(b.get("shots", []))},
    ensure_ascii=False, indent=2, default=str))
