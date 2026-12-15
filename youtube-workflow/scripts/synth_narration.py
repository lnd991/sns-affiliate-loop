"""Synthesize per-scene Japanese narration with OpenMontage's PiperTTS tool."""

import json
import sys
import wave
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from tools.audio.piper_tts import PiperTTS

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)

SEGMENTS = [
    "なぜ、空は青いのでしょうか。答えは、光の散らばり方にあります。",
    "太陽の光は、赤から紫まで、さまざまな色が混ざったものです。",
    "空気の分子にぶつかると、波長の短い青い光ほど強く四方へ散らばります。これをレイリー散乱と言います。",
    "波長が短いほど散らばりやすいため、青い光は赤い光のおよそ四倍も散らばる計算になります。",
    "私たちの目に届く青い光が増えるため、空は青く見えるのです。",
]

tool = PiperTTS()
print("status:", tool.get_status())

durations = []
for i, text in enumerate(SEGMENTS, start=1):
    out = ASSETS / f"seg{i}.wav"
    result = tool.execute(
        {
            "text": text,
            "model": "ja_JP-hi_fi_captain-medium",
            "output_path": str(out),
        }
    )
    if not result.success:
        raise SystemExit(f"segment {i} failed: {result.error}")
    with wave.open(str(out), "rb") as w:
        dur = w.getnframes() / w.getframerate()
        params = (w.getframerate(), w.getnchannels(), w.getsampwidth())
    durations.append(round(dur, 3))
    print(f"seg{i}: {dur:.2f}s params={params} text={text}")

# Concatenate with 0.5s silence between segments (same format assumed).
with wave.open(str(ASSETS / "seg1.wav"), "rb") as w:
    rate, channels, width = w.getframerate(), w.getnchannels(), w.getsampwidth()

gap_frames = int(rate * 0.5)
silence = b"\x00" * gap_frames * channels * width

with wave.open(str(ASSETS / "narration-ja.wav"), "wb") as out:
    out.setparams((channels, width, rate, 0, "NONE", "not compressed"))
    for i in range(1, len(SEGMENTS) + 1):
        if i > 1:
            out.writeframes(silence)
        with wave.open(str(ASSETS / f"seg{i}.wav"), "rb") as w:
            out.writeframes(w.readframes(w.getnframes()))

starts = []
t = 0.0
for d in durations:
    starts.append(round(t, 3))
    t = round(t + d + 0.5, 3)

meta = {"segments": SEGMENTS, "durations": durations, "starts": starts, "total": t}
(ROOT / "narration_meta.json").write_text(
    json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8"
)
print(json.dumps(meta, ensure_ascii=False, indent=2))
