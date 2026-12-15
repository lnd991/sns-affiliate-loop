"""Generate a procedural, royalty-free background music loop.

A soft pad (Am7 - Fmaj7 - Cmaj7 - G) plus a gentle decaying arpeggio,
synthesized with plain sine waves (no assets, no licensing). The loop
length is an exact multiple of every note period, so it repeats
seamlessly. Intended to sit under narration at low volume.
"""

import math
import struct
import wave
from pathlib import Path

SR = 44100
CHORD_SECONDS = 5.0  # 4 chords -> 20s loop
CHORDS = [
    [110.00, 164.81, 220.00, 261.63],  # Am7: A2 E3 A3 C4
    [87.31, 130.81, 174.61, 220.00],   # Fmaj7: F2 C3 F3 A3
    [98.00, 146.83, 196.00, 246.94],   # Cmaj7: G2 D3 G3 B3 (voiced low)
    [130.81, 164.81, 196.00, 293.66],  # Gadd: C3 E3 G3 D4
]
ARP_INTERVAL = 0.625  # 8th-note-ish plucks, 8 per chord, 32 per loop


def generate(path: Path, loop_repeats: int = 3) -> None:
    total_seconds = CHORD_SECONDS * len(CHORDS) * loop_repeats
    n = int(total_seconds * SR)
    samples = [0.0] * n

    def add_tone(freq, start, dur, amp, decay=None):
        s0 = int(start * SR)
        count = int(dur * SR)
        for i in range(count):
            idx = s0 + i
            if idx >= n:
                break
            t = i / SR
            env = math.exp(-t * decay) if decay else 1.0
            # gentle attack/release for pad tones handled by caller envelope
            samples[idx] += amp * env * math.sin(2 * math.pi * freq * t)

    loop_seconds = CHORD_SECONDS * len(CHORDS)
    for rep in range(loop_repeats):
        base = rep * loop_seconds
        for ci, chord in enumerate(CHORDS):
            chord_start = base + ci * CHORD_SECONDS
            # Pad: root + chord tones, triangular envelope within the chord
            for fi, freq in enumerate(chord):
                amp = 0.16 if fi == 0 else 0.09
                s0 = int(chord_start * SR)
                count = int(CHORD_SECONDS * SR)
                attack = int(1.2 * SR)
                release = int(1.2 * SR)
                for i in range(count):
                    idx = s0 + i
                    t = i / SR
                    if i < attack:
                        env = i / attack
                    elif i > count - release:
                        env = (count - i) / release
                    else:
                        env = 1.0
                    # slow beating between partials keeps it from sounding static
                    wobble = 0.85 + 0.15 * math.sin(2 * math.pi * 0.25 * t + fi)
                    samples[idx] += amp * env * wobble * math.sin(2 * math.pi * freq * t)
                    samples[idx] += (amp * 0.3) * env * wobble * math.sin(4 * math.pi * freq * t)
            # Arpeggio plucks: chord tones up two octaves, soft decay
            arp_notes = chord + [chord[1] * 2, chord[2] * 2]
            for step in range(8):
                freq = arp_notes[step % len(arp_notes)] * 2
                add_tone(freq, chord_start + step * ARP_INTERVAL, 0.6, 0.05, decay=6.0)
                add_tone(freq * 2, chord_start + step * ARP_INTERVAL, 0.4, 0.012, decay=10.0)

    # Normalize to a safe ceiling; narration mix happens in Remotion (volume ~0.12)
    peak = max(abs(s) for s in samples) or 1.0
    gain = 0.8 / peak
    # Stereo: identical channels (mono source widened) keeps file small/simple
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        frames = bytearray()
        for s in samples:
            v = int(max(-1.0, min(1.0, s * gain)) * 32767)
            frames += struct.pack("<hh", v, v)
        w.writeframes(bytes(frames))
    print(f"bgm: {path} ({total_seconds:.0f}s, peak normalized gain={gain:.2f})")


if __name__ == "__main__":
    out = Path(__file__).resolve().parents[2] / "remotion-composer" / "public" / "bgm-loop.wav"
    generate(out)
