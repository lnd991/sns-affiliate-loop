"""Append a creator-produced PR end card (disclosure + article URL + QR)
to the external-ssd character video. No third-party ad footage is embedded;
the card itself carries the advertising disclosure."""

import json
import shutil
import sys
import wave
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))

import build_character_one as bc  # noqa: E402
import qrcode  # noqa: E402

from tools.audio.piper_tts import PiperTTS  # noqa: E402

BASE = ROOT / "projects" / "blog-videos" / "external-ssd-checklist"
PUBLIC = ROOT / "remotion-composer" / "public"
ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/11/external-ssd-checklist/"
PR_TEXT = (
    "最後に、広告のお知らせです。この動画の元になったブログ記事では、"
    "おすすめの外付けエスエスディーも紹介しています。"
    "画面のURLか、QRコードから記事をご覧ください。"
)
GAP = 0.5
TAIL = 1.2


def concat_wavs(parts: list[Path], out: Path) -> None:
    with wave.open(str(parts[0]), "rb") as w:
        rate, channels, width = w.getframerate(), w.getnchannels(), w.getsampwidth()
    silence = b"\x00" * int(rate * GAP) * channels * width
    with wave.open(str(out), "wb") as dest:
        dest.setparams((channels, width, rate, 0, "NONE", "not compressed"))
        for i, p in enumerate(parts):
            if i > 0:
                dest.writeframes(silence)
            with wave.open(str(p), "rb") as w:
                dest.writeframes(w.readframes(w.getnframes()))


def main() -> None:
    assets = BASE / "assets"
    meta = json.loads((BASE / "meta.json").read_text(encoding="utf-8"))

    # 1) Synthesize the PR segment narration with the repo Piper tool.
    seg8 = assets / "seg8-pr.wav"
    tool = PiperTTS()
    result = tool.execute(
        {
            "text": PR_TEXT,
            "model": "ja_JP-hi_fi_captain-medium",
            "length_scale": 0.88,
            "output_path": str(seg8),
        }
    )
    if not result.success:
        raise SystemExit(f"PR narration failed: {result.error}")
    with wave.open(str(seg8), "rb") as w:
        dur8 = w.getnframes() / w.getframerate()
    print(f"seg8-pr: {dur8:.2f}s")

    starts, durations = meta["starts"], meta["durations"]
    seg8_start = round(starts[-1] + durations[-1] + GAP, 3)
    total_new = round(seg8_start + dur8 + TAIL, 3)
    print(f"seg8 start={seg8_start} total={total_new}")

    # 2) New narration = existing 7 segments + PR segment.
    narration_new = assets / "narration-pr.wav"
    concat_wavs([assets / "narration-ja.wav", seg8], narration_new)
    shutil.copy2(narration_new, PUBLIC / "external-ssd-character-narration.wav")

    # 3) QR code for the article URL.
    qr_dir = PUBLIC / "qr"
    qr_dir.mkdir(parents=True, exist_ok=True)
    qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=14, border=2)
    qr.add_data(ARTICLE_URL)
    qr.make(fit=True)
    qr.make_image(fill_color="black", back_color="white").save(qr_dir / "ssd-article.png")
    print("QR:", ARTICLE_URL)

    # 4) Background for the PR scene + props update.
    bc.make_background(7, (42, 24, 0), (146, 64, 14))
    props_path = PUBLIC / "demo-props" / "external-ssd-character.json"
    props = json.loads(props_path.read_text(encoding="utf-8"))
    props["cuts"][6]["out_seconds"] = seg8_start
    props["cuts"].append(
        {
            "id": "ssd-pr-end",
            "source": "",
            "type": "pr_endcard",
            "in_seconds": seg8_start,
            "out_seconds": total_new,
            "backgroundColor": "#0F172A",
            "backgroundImage": "bg/ssd-scene8.jpg",
            "backgroundOverlay": 0.35,
            "title": "ブログ記事で詳しく解説",
            "subtitle": "外付けSSD導入前確認の6項目と、記事で紹介しているおすすめSSDをまとめています",
            "url": ARTICLE_URL,
            "qrImage": "qr/ssd-article.png",
            "disclosure": "※この動画にはアフィリエイト広告を含みます。商品リンクは記事と概要欄に掲載しています。",
            "accentColor": bc.ACCENT,
            "color": "#F8FAFC",
        }
    )

    # 5) Recompute lip-sync envelope over the new narration.
    envelope = bc.compute_envelope(narration_new, total_new)
    for overlay in props["overlays"]:
        if overlay["type"] == "presenter":
            overlay["envelope"] = envelope

    props_path.write_text(json.dumps(props, ensure_ascii=False, indent=2), encoding="utf-8")
    meta_pr = {
        "article_url": ARTICLE_URL,
        "pr_text": PR_TEXT,
        "seg8_duration": round(dur8, 3),
        "seg8_start": seg8_start,
        "total": total_new,
    }
    (BASE / "meta-pr.json").write_text(
        json.dumps(meta_pr, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print("props updated:", props_path)
    print(json.dumps(meta_pr, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
