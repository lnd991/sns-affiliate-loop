"""Generate procedural, royalty-free background music loops (bright set).

Several moods, all synthesized from plain sine partials (no assets, no
licensing, no dark minor-key pad as the default):

  bright   -爽やかポップ   C-G-Am-F, sparkling arpeggio (default)
  sunny    -陽気            F-C-G-Em, warm and open
  playful  -弾む            fast pentatonic pluck melody over C-F-C-G
  calm     -穏やかで明るい  slow Cmaj7/Fmaj7 pad, sparse plucks
  news     -情報番組風      clean steady plucks, light pad
  mellow   -旧来の落ち着いた曲 (Am7起点。暗めなので通常は選ばれない)

Each track is an exact loop (integer number of chord cycles), intended
to sit under narration at low volume via Remotion's audio.music.
Select per video with variation.music_track().
"""

import math
import struct
import wave
from pathlib import Path

SR = 44100


def mf(midi: float) -> float:
    return 440.0 * 2 ** ((midi - 69) / 12)


# chord tables are MIDI note numbers
VARIANTS = {
    "bright": {
        "chords": [[48, 52, 55, 59], [43, 50, 55, 59], [45, 52, 57, 60], [41, 48, 53, 57]],
        "chord_seconds": 5.0,
        "arp_interval": 0.625,
        "arp_pattern": "up",
        "pad_root": 0.12, "pad_chord": 0.070,
        "arp_amp": 0.095, "arp_decay": 6.0,
        "sparkle": 0.50,
    },
    "sunny": {
        "chords": [[41, 48, 53, 57], [48, 52, 55, 59], [43, 50, 55, 62], [40, 47, 52, 55]],
        "chord_seconds": 5.0,
        "arp_interval": 0.625,
        "arp_pattern": "up",
        "pad_root": 0.15, "pad_chord": 0.085,
        "arp_amp": 0.060, "arp_decay": 5.0,
        "sparkle": 0.30,
    },
    "playful": {
        "chords": [[48, 52, 55], [41, 48, 53], [48, 52, 55], [43, 50, 55]],
        "chord_seconds": 4.0,
        "arp_interval": 0.5,
        "arp_pattern": "bounce",
        "pad_root": 0.10, "pad_chord": 0.060,
        "arp_amp": 0.090, "arp_decay": 8.0,
        "sparkle": 0.25,
    },
    "calm": {
        "chords": [[48, 52, 55, 59], [41, 48, 53, 57], [48, 52, 55, 59], [43, 50, 55, 60]],
        "chord_seconds": 6.0,
        "arp_interval": 0.75,
        "arp_pattern": "up",
        "pad_root": 0.16, "pad_chord": 0.090,
        "arp_amp": 0.045, "arp_decay": 4.0,
        "sparkle": 0.20,
    },
    "news": {
        "chords": [[48, 52, 55, 59], [41, 48, 53, 57], [48, 52, 55, 59], [43, 50, 55, 59]],
        "chord_seconds": 5.0,
        "arp_interval": 0.625,
        "arp_pattern": "pingpong",
        "pad_root": 0.09, "pad_chord": 0.050,
        "arp_amp": 0.075, "arp_decay": 4.5,
        "sparkle": 0.40,
    },
    "mellow": {
        "chords": [[45, 52, 57, 60], [41, 48, 53, 57], [43, 50, 55, 59], [48, 52, 55, 62]],
        "chord_seconds": 5.0,
        "arp_interval": 0.625,
        "arp_pattern": "up",
        "pad_root": 0.16, "pad_chord": 0.090,
        "arp_amp": 0.050, "arp_decay": 6.0,
        "sparkle": 0.30,
    },
}

# Pentatonic bounce melody (MIDI), C major
BOUNCE = [72, 76, 79, 84, 79, 76, 74, 76]


def generate(path: Path, cfg: dict, loop_repeats: int = 2) -> None:
    chords = [[mf(m) for m in chord] for chord in cfg["chords"]]
    chord_seconds = cfg["chord_seconds"]
    loop_seconds = chord_seconds * len(chords)
    total_seconds = loop_seconds * loop_repeats
    n = int(total_seconds * SR)
    samples = [0.0] * n

    def add_tone(freq, start, dur, amp, decay):
        s0 = int(start * SR)
        for i in range(int(dur * SR)):
            idx = s0 + i
            if idx >= n:
                break
            t = i / SR
            env = math.exp(-t * decay)
            samples[idx] += amp * env * math.sin(2 * math.pi * freq * t)
            samples[idx] += amp * cfg["sparkle"] * env * math.sin(4 * math.pi * freq * t)

    for rep in range(loop_repeats):
        base = rep * loop_seconds
        for ci, chord in enumerate(chords):
            chord_start = base + ci * chord_seconds
            count = int(chord_seconds * SR)
            attack = int(1.2 * SR)
            release = int(1.2 * SR)
            for fi, freq in enumerate(chord):
                amp = cfg["pad_root"] if fi == 0 else cfg["pad_chord"]
                phase0 = ci * 1.7 + fi * 0.9  # detune per chord to avoid repeats
                for i in range(count):
                    idx = int(chord_start * SR) + i
                    t = i / SR
                    if i < attack:
                        env = i / attack
                    elif i > count - release:
                        env = (count - i) / release
                    else:
                        env = 1.0
                    wobble = 0.85 + 0.15 * math.sin(2 * math.pi * 0.25 * t + phase0)
                    samples[idx] += amp * env * wobble * math.sin(2 * math.pi * freq * t)
                    samples[idx] += amp * cfg["sparkle"] * env * wobble * math.sin(4 * math.pi * freq * t)
            steps = int(chord_seconds / cfg["arp_interval"])
            for step in range(steps):
                start = chord_start + step * cfg["arp_interval"]
                if cfg["arp_pattern"] == "bounce":
                    freq = mf(BOUNCE[(step + ci * 2) % len(BOUNCE)])
                    add_tone(freq, start, 0.6, cfg["arp_amp"], cfg["arp_decay"])
                elif cfg["arp_pattern"] == "pingpong":
                    seq = chord + chord[::-1]
                    freq = seq[step % len(seq)] * 2
                    add_tone(freq, start, 0.6, cfg["arp_amp"], cfg["arp_decay"])
                else:  # up
                    seq = chord + [chord[1] * 2]
                    freq = seq[step % len(seq)] * 2
                    add_tone(freq, start, 0.6, cfg["arp_amp"], cfg["arp_decay"])

    peak = max(abs(s) for s in samples) or 1.0
    gain = 0.8 / peak
    path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        frames = bytearray()
        for s in samples:
            v = int(max(-1.0, min(1.0, s * gain)) * 32767)
            frames += struct.pack("<hh", v, v)
        w.writeframes(bytes(frames))
    print(f"bgm[{path.stem}]: {total_seconds:.0f}s loop={loop_seconds:.0f}s")


def main() -> None:
    out_dir = Path(__file__).resolve().parents[2] / "remotion-composer" / "public"
    for name, cfg in VARIANTS.items():
        generate(out_dir / f"bgm-{name}.wav", cfg)


if __name__ == "__main__":
    main()
