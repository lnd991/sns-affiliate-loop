"""Build 3 blog-article explainer videos (props + narration), free/local only.

Narration: repo PiperTTS tool (ja_JP-hi_fi_captain-medium).
Video:   Remotion Explainer composition props -> render_demo.py renders them.
"""

import json
import shutil
import sys
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from tools.audio.piper_tts import PiperTTS  # noqa: E402

PROJECTS = ROOT / "projects" / "blog-videos"
PUBLIC = ROOT / "remotion-composer" / "public"
PROPS_DIR = PUBLIC / "demo-props"
BG = "#0F172A"
FG = "#F8FAFC"
GAP = 0.5
TAIL = 1.2

VIDEOS = [
    {
        "slug": "external-ssd-checklist",
        "article": "C:/Users/chi/Downloads/loop/docs/_posts/2026-12-11-external-ssd-checklist.md",
        "article_title": "外付けSSDの導入前確認 — 接続端子と保存範囲の確認",
        "accent": "#22D3EE",
        "segments": [
            "外付けSSDを買う前に確認したい六つの項目を、記事の要点で紹介します。まずは接続する端子と、保存するデータの範囲です。",
            "接続する機器の端子の種類と位置が分かるか確認しましょう。端子が合わないと、せっかくのSSDが使えません。",
            "次に、保存するデータの範囲とおおよその大きさを確認し、不足しない容量かどうか案内で確かめます。",
            "導入前には、置き場所とケーブルの取り回し、料金条件も確認します。ケーブルが作業の邪魔にならないかも見ます。",
            "導入後は、接続する機器で使えるかと、保存するデータが入るかを確認します。容量が足りなければ、保存範囲を見直します。",
            "置き場所が合わない場合は保管方法を調整します。買ってから悩む前に、置き場所とケーブルを先に決めておくのが大切です。",
            "六項目を確認してから購入すれば、設置場所に困るSSDにはなりません。詳しくはブログ記事をご覧ください。",
        ],
        "scenes": [
            {"type": "hero_title", "text": "外付けSSD導入前確認", "subtitle": "接続端子と保存範囲の6項目チェック"},
            {"type": "callout", "callout_type": "info", "title": "接続する端子", "text": "機器の端子の種類と位置が分かるか確認する"},
            {"type": "callout", "callout_type": "tip", "title": "保存データと容量", "text": "データの範囲と大きさ、不足しない容量か案内で確認"},
            {"type": "comparison", "title": "確認するのは前と後で違う", "leftLabel": "購入前の確認", "leftValue": "端子・容量・置き場所・料金", "rightLabel": "購入後の確認", "rightValue": "使えるか・データが入るか"},
            {"type": "stat_card", "stat": "6項目", "subtitle": "端子／データ範囲／容量／置き場所／ケーブル／料金条件"},
            {"type": "callout", "callout_type": "warning", "title": "合わないときは調整", "text": "容量不足なら保存範囲を見直し、置き場所が合わなければ保管方法を調整"},
            {"type": "text_card", "text": "買う前に6項目を確認"},
        ],
    },
    {
        "slug": "home-wifi-security",
        "article": "C:/Users/chi/Downloads/loop/docs/_posts/2026-12-09-iteration-073-home-wifi-security.md",
        "article_title": "自宅Wi-Fiのセキュリティを設定する — 5つの対策ポイント",
        "accent": "#34D399",
        "segments": [
            "自宅Wi-Fiを安全に使うための五つの対策を、総務省のガイドラインをもとに紹介します。無線は傍受される危険があるため、設定確認が大切です。",
            "一つ目は暗号化です。セキュリティ方式はWPA2またはWPA3を選び、短時間で解読されるWEPは使わないでください。",
            "二つ目はパスワードです。第三者に推測されにくいものに設定しましょう。分かりやすい文字列は避けます。",
            "三つ目と四つ目は、サポート期限内のルーターを使い、ファームウェアを最新に更新することです。古い機器のままでは危険が残ります。",
            "五つ目は設定の定期確認です。ルーターの設定画面で、方式・パスワード・期限・更新状態を順に確認します。",
            "外出先の公衆Wi-Fiでは、正しいURLでHTTPS通信かを確認し、ファイル共有機能を解除しておくことも大切です。",
            "自宅Wi-Fiは、設定して終わりではありません。定期的な確認までが対策です。詳しくはブログ記事をご覧ください。",
        ],
        "scenes": [
            {"type": "hero_title", "text": "自宅Wi-Fiのセキュリティ", "subtitle": "総務省ガイドラインの5つの対策ポイント"},
            {"type": "callout", "callout_type": "info", "title": "対策1：暗号化方式", "text": "WPA2またはWPA3を選ぶ。WEPは使わない"},
            {"type": "callout", "callout_type": "tip", "title": "対策2：パスワード", "text": "第三者に推測されにくいパスワードにする"},
            {"type": "comparison", "title": "期限と更新も対策の一部", "leftLabel": "WEP", "leftValue": "解読されるため使わない", "rightLabel": "WPA2 / WPA3", "rightValue": "期限内のルーター＋最新FW"},
            {"type": "stat_card", "stat": "5対策", "subtitle": "暗号化／パスワード／期限内ルーター／FW更新／定期確認"},
            {"type": "callout", "callout_type": "warning", "title": "公衆Wi-Fiでは", "text": "正しいURLでHTTPS確認＋ファイル共有を解除"},
            {"type": "text_card", "text": "設定して終わりじゃない。定期確認までが対策"},
        ],
    },
    {
        "slug": "earphone-checklist",
        "article": "C:/Users/chi/Downloads/loop/docs/_posts/2026-12-11-earphone-checklist.md",
        "article_title": "イヤホンの導入前確認 — 装着のしやすさと保管の確認",
        "accent": "#A78BFA",
        "segments": [
            "イヤホンを買う前に確認したい六つの項目を、記事の要点で紹介します。長時間使うものだからこそ、耳に合うかどうかが大切です。",
            "一つ目は装着のしやすさです。耳に入れたときに痛くないか、長時間の会議や動画視聴に耐えられるかを確認します。",
            "二つ目と三つ目は、ケーブルか無線かという接続方法と、イヤーピースの替えの大きさが付いているかどうかです。",
            "接続方法は端子の形と合わせて確認します。マイクの有無も、通話に使うかどうかで先に決めておきましょう。",
            "導入後はしばらく付けて試し、耳が痛くならないかと、ケーブルが引っ張られないかを見ます。痛いときはイヤーピースを変えます。",
            "保管方法と料金条件も購入前に確認します。ケースにしまう方法が分かるか、実際の支払総額も確かめておきましょう。",
            "六項目を確認してから買えば、耳に合わないイヤホンを避けやすくなります。詳しくはブログ記事をご覧ください。",
        ],
        "scenes": [
            {"type": "hero_title", "text": "イヤホン導入前確認", "subtitle": "装着のしやすさと保管の6項目チェック"},
            {"type": "callout", "callout_type": "info", "title": "装着のしやすさ", "text": "耳に入れたときに痛くないかを確認する"},
            {"type": "callout", "callout_type": "tip", "title": "接続方法とイヤーピース", "text": "ケーブルか無線か。替えの大きさは付いているか"},
            {"type": "comparison", "title": "接続方法は使い方で決める", "leftLabel": "ケーブル", "leftValue": "端子の形と接続を確認", "rightLabel": "無線", "rightValue": "接続方法とマイクの有無を確認"},
            {"type": "stat_card", "stat": "6項目", "subtitle": "装着感／接続方法／イヤーピース／マイク／保管／料金"},
            {"type": "callout", "callout_type": "warning", "title": "付けて試す", "text": "しばらく試して耳の痛みとケーブルの張りを見る。痛いときはイヤーピース交換"},
            {"type": "text_card", "text": "買う前に6項目を確認"},
        ],
    },
]


def _synthesize_edge(text: str, voice_name: str, rate: str, out: Path) -> None:
    """One Edge TTS segment (free, no API key) converted to the same
    22050 Hz mono s16 WAV format the Piper segments use."""
    import asyncio
    import subprocess

    import edge_tts

    tmp_mp3 = out.with_suffix(".edge.mp3")
    asyncio.run(edge_tts.Communicate(text, voice_name, rate=rate).save(str(tmp_mp3)))
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-i", str(tmp_mp3), "-ar", "22050", "-ac", "1", "-sample_fmt", "s16", str(out)],
        check=True,
    )
    tmp_mp3.unlink(missing_ok=True)


def synthesize(tool: PiperTTS, video: dict, assets: Path) -> dict:
    durations = []
    for i, text in enumerate(video["segments"], start=1):
        out = assets / f"seg{i}.wav"
        if video.get("backend", "piper") == "edge":
            _synthesize_edge(text, video["edge_voice"], video.get("rate") or "+10%", out)
        else:
            result = tool.execute(
                {
                    "text": text,
                    "model": "ja_JP-hi_fi_captain-medium",
                    "speaker_id": video.get("speaker_id", 0),
                    "length_scale": video.get("length_scale", 0.88),
                    "output_path": str(out),
                }
            )
            if not result.success:
                raise SystemExit(f"{video['slug']} seg{i} failed: {result.error}")
        with wave.open(str(out), "rb") as w:
            durations.append(w.getnframes() / w.getframerate())
        print(f"{video['slug']} seg{i}: {durations[-1]:.2f}s")

    with wave.open(str(assets / "seg1.wav"), "rb") as w:
        rate, channels, width = w.getframerate(), w.getnchannels(), w.getsampwidth()
    silence = b"\x00" * int(rate * GAP) * channels * width
    narration = assets / "narration-ja.wav"
    with wave.open(str(narration), "wb") as out:
        out.setparams((channels, width, rate, 0, "NONE", "not compressed"))
        for i in range(1, len(durations) + 1):
            if i > 1:
                out.writeframes(silence)
            with wave.open(str(assets / f"seg{i}.wav"), "rb") as w:
                out.writeframes(w.readframes(w.getnframes()))

    starts, t = [], 0.0
    for d in durations:
        starts.append(round(t, 3))
        t = round(t + d + GAP, 3)
    total = round(starts[-1] + durations[-1] + TAIL, 3)
    return {"durations": [round(d, 3) for d in durations], "starts": starts, "total": total}


def build_props(video: dict, timing: dict) -> dict:
    cuts = []
    starts = timing["starts"]
    for idx, scene in enumerate(video["scenes"]):
        cut = {
            "id": f"{video['slug']}-{idx + 1}",
            "source": "",
            "in_seconds": starts[idx],
            "out_seconds": starts[idx + 1] if idx + 1 < len(starts) else timing["total"],
            "backgroundColor": BG,
        }
        cut.update(scene)
        if scene["type"] in ("callout", "comparison", "stat_card"):
            cut.setdefault("accentColor", video["accent"])
        if scene["type"] in ("callout", "comparison", "text_card"):
            cut.setdefault("color", FG)
        cuts.append(cut)
    return {
        "theme": "flat-motion-graphics",
        "cuts": cuts,
        "overlays": [],
        "captions": [],
        "audio": {"narration": {"src": f"{video['slug']}-narration.wav", "volume": 1.0}},
    }


def main() -> None:
    tool = PiperTTS()
    print("piper status:", tool.get_status())
    if str(tool.get_status()) != "ToolStatus.AVAILABLE":
        raise SystemExit("PiperTTS unavailable")

    for video in VIDEOS:
        slug = video["slug"]
        proj = PROJECTS / slug
        assets = proj / "assets"
        assets.mkdir(parents=True, exist_ok=True)

        timing = synthesize(tool, video, assets)
        shutil.copy2(assets / "narration-ja.wav", PUBLIC / f"{slug}-narration.wav")

        props = build_props(video, timing)
        props_path = PROPS_DIR / f"{slug}.json"
        props_path.write_text(
            json.dumps(props, ensure_ascii=False, indent=2), encoding="utf-8"
        )

        meta = {
            "slug": slug,
            "article": video["article"],
            "article_title": video["article_title"],
            "segments": video["segments"],
            **timing,
        }
        (proj / "meta.json").write_text(
            json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        print(f"{slug}: total={timing['total']}s props={props_path}")


if __name__ == "__main__":
    main()
