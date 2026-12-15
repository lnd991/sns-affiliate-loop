"""Build a ~5 minute long-form version of the external-ssd-checklist blog
article: expanded narration, varied scene types, presenter mascot with
audio-envelope lip-sync, per-scene generated backgrounds, PR end card."""

import json
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))

import build_character_one as bc  # noqa: E402
import make_videos as mv  # noqa: E402

from tools.audio.piper_tts import PiperTTS  # noqa: E402

SLUG = "external-ssd-longform"
ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/11/external-ssd-checklist/"
ACCENT = "#22D3EE"
BG = "#0F172A"
FG = "#F8FAFC"

PALETTES = [
    ((11, 16, 38), (19, 78, 94)),
    ((16, 27, 60), (30, 58, 138)),
    ((36, 16, 64), (76, 29, 149)),
    ((15, 46, 46), (17, 94, 89)),
    ((42, 18, 0), (124, 45, 18)),
    ((48, 16, 43), (131, 24, 67)),
    ((11, 16, 38), (21, 94, 117)),
    ((20, 40, 20), (54, 96, 48)),
]
PR_PALETTE = ((42, 24, 0), (146, 64, 14))

# (scene fields, narration segment, presenter label or None to hide character)
ITEMS = [
    (
        {"type": "hero_title", "text": "外付けSSD導入前確認", "subtitle": "買ってから後悔しないための詳しい手順"},
        "外付けSSDの導入前確認、詳しく解説します。買ってから後悔しないために、接続端子から容量の見積もり、置き場所まで順番に確認していきましょう。",
        "こんにちは！詳しく解説します",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "まず接続端子を確認", "text": "機器の端子の種類と位置を先に確かめる"},
        "まず接続する端子の確認です。今お使いのパソコンや機器に、USBの端子がどこにあるか、種類は何かを先に確かめます。",
        "まずは端子の確認です",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "端子の種類と形", "text": "USB-CとUSB-A、変換が必要かを見ておく"},
        "最近の機器はUSB-Cが主流ですが、USB-Aしかない古い機器もあります。変換アダプタでつなげる場合も多いので、端子の形を控えておくと安心です。",
        "端子の形を控えておきます",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "ハブ経由の注意", "text": "最初は本体の端子に直接つないで確認"},
        "USBハブを経由すると転送が遅くなることがあります。最初はパソコン本体の端子に直接つないで確認するのが確実です。",
        "直接つなぐのが確実です",
    ),
    (
        {"type": "comparison", "title": "接続は付属ケーブルから", "leftLabel": "付属ケーブル", "leftValue": "まずこれを使う", "rightLabel": "長いケーブル", "rightValue": "邪魔になりやすい"},
        "形が合っても転送速度はケーブルと規格で変わります。長いケーブルは避け、まずは製品に付属するケーブルを使うのが基本です。",
        None,
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "保存する範囲を決める", "text": "仕事ファイルか写真かで必要な容量は変わる"},
        "次に、保存するデータの範囲を決めます。仕事のファイルを全部入れるのか、写真だけかで、必要な容量は大きく変わります。",
        "保存範囲を決めます",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "入れる前に整理する", "text": "古いバックアップや重複ファイルを見直す"},
        "保存する前に、古いバックアップや重複ファイルを整理しておくと、必要な容量が見えてきます。全部入れる前提にしないことも大切です。",
        "先に整理すると見えてきます",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "容量の見積もり方", "text": "今のデータ量＋将来の増加分に余裕を持たせる"},
        "容量の目安は、今のデータ量を調べることです。フォルダの容量を確認し、将来増える分を見越して数割の余裕を持たせます。",
        "今の量から見積もりましょう",
    ),
    (
        {"type": "bar_chart", "title": "容量試算の例（合計550GB）", "chartData": [{"label": "写真 200GB", "value": 200}, {"label": "動画 300GB", "value": 300}, {"label": "文書 50GB", "value": 50}], "chartColors": ["#22D3EE", "#A78BFA", "#F59E0B"], "showGrid": True, "showValues": True},
        "例として、写真に二百ギガ、動画に三百ギガ、文書に五十ギガなら、合計は五百五十ギガです。この場合は一テラバイトの製品に余裕が出ます。",
        None,
    ),
    (
        {"type": "text_card", "text": "ファイル形式も確認しておく"},
        "パソコンを買い替える予定があるなら、ファイル形式も確認しておきましょう。",
        "形式も確認しておきます",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "WindowsとMacの形式", "text": "両方で使うならexFAT。FAT32は4GB超が保存不可"},
        "WindowsではNTFS、MacではAPFSが標準ですが、両方で使うならexFATが無難です。古いFAT32は、4ギガを超えるファイルが保存できません。",
        "両方使うならexFATです",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "置き場所を決める", "text": "接続したまま置く場所と保管場所を確保"},
        "置き場所も導入前に決めておきます。接続したまま作業する場所と、使わないときの保管場所を確保しておくと、ケーブルが散らかりません。",
        "置き場所を先に決めます",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "保管のしかた", "text": "ほこりや衝撃の少ない場所にしまう"},
        "使わないときは、ほこりや衝撃の少ない場所に保管します。机の上に置きっぱなしにすると、誤って引っかける心配もあります。",
        "保管場所も大切です",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "熱と転送速度", "text": "通気のよい場所に置き、熱すぎる場合は見直す"},
        "外付けSSDは使っていると熱を持ちます。通気のよい場所に置き、長時間のコピー中に異常に熱い場合は、置き場所と通気を見直します。",
        "熱いときは通気を見直します",
    ),
    (
        {"type": "comparison", "title": "ケーブルの取り回し", "leftLabel": "短めの配線", "leftValue": "作業の邪魔になりにくい", "rightLabel": "長い配線", "rightValue": "引っかけに注意"},
        "ケーブルは、作業の邪魔にならない長さが理想です。机の上を何度も横切るような配線は、引っかけて落とす事故にもつながります。",
        None,
    ),
    (
        {"type": "stat_card", "stat": "総額で確認", "subtitle": "表示価格だけでなく、送料込みの支払総額を見る"},
        "料金条件は、表示価格だけで判断せず、送料込みの支払総額を確認します。セール価格の場合は、期間と条件も見ておきます。",
        "料金は総額で見ます",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "同じ容量で比べる", "text": "容量が半分では安くても買い直しに"},
        "価格を比べるときは、同じ容量同士で比べることが大切です。安くても容量が半分では、結局買い直しになることがあります。",
        "同じ容量で比べましょう",
    ),
    (
        {"type": "text_card", "text": "買ったら、導入後の確認も"},
        "買ったら終わりではありません。導入直後に、接続と保存の確認をします。",
        "導入後の確認も忘れずに",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "接続のテスト", "text": "認識されるか、小さなファイルをコピーして確認"},
        "まず接続する機器で認識されるか確認します。次に小さなファイルをコピーして、途中で止まらないかを見ます。",
        "まず認識されるか確認",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "容量のテスト", "text": "保存予定のデータが実際に入るか確認"},
        "次に、保存予定のデータが実際に入るか確認します。容量が足りない場合は、保存するデータの範囲を見直すのが記事のすすめです。",
        "実際に入るか確認します",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "代表ファイルで試す", "text": "大きな動画ファイルも一度試しておく"},
        "確認のコピーは、保存予定データの代表的なファイルを選びます。写真だけでなく、大きな動画ファイルも一度試しておくと安心です。",
        "大きなファイルも試します",
    ),
    (
        {"type": "comparison", "title": "困ったときの調整", "leftLabel": "容量が足りない", "leftValue": "保存範囲を見直す", "rightLabel": "置き場所が合わない", "rightValue": "保管方法を調整"},
        "問題があれば、無理に押し込まず調整します。容量不足なら保存範囲を見直し、置き場所が合わなければ保管方法を調整します。",
        None,
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "バックアップの考え方", "text": "大切なデータはコピーを複数持ち、別の場所にも"},
        "外付けSSDはバックアップ用としても使えます。大切なデータは、コピーを複数持ち、別の場所にも保存する考え方が安心です。",
        "コピーを複数持つ安心感",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "定期コピーの習慣", "text": "差分だけを追加すれば手間も減る"},
        "定期的にコピーする習慣も大切です。差分だけを追加する運用なら、毎回全部をコピーし直す手間が省けます。",
        "定期コピーで最新に保ちます",
    ),
    (
        {"type": "stat_card", "stat": "6項目", "subtitle": "端子／保存範囲と容量／置き場所／ケーブル／料金条件／導入後の確認"},
        "まとめです。導入前に接続端子、保存範囲、容量の目安、置き場所、ケーブル、料金条件を確認し、導入後は使えるかと入るかを確認します。",
        "まとめは6項目です",
    ),
    (
        {"type": "text_card", "text": "買う前に確認すれば失敗は減らせる"},
        "この六項目を確認してから選べば、設置場所に困るSSDや、つながらないSSDを避けやすくなります。",
        "買う前の確認が大切です",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "記事で詳しく確認", "text": "確認項目を表にまとめた記事も用意しています"},
        "記事では、この確認項目を表にまとめています。動画のあとに紹介するリンクから、ぜひ記事もご覧ください。",
        "記事もぜひご覧ください",
    ),
    (
        {"type": "pr_endcard", "title": "ブログ記事で詳しく解説", "subtitle": "外付けSSD導入前確認の6項目と、記事で紹介しているおすすめSSDをまとめています", "url": ARTICLE_URL, "qrImage": "qr/ssd-article.png", "disclosure": "※この動画にはアフィリエイト広告を含みます。商品リンクは記事と概要欄に掲載しています。"},
        "最後に、広告のお知らせです。この動画の元になったブログ記事では、おすすめの外付けエスエスディーも紹介しています。画面のURLか、QRコードから記事をご覧ください。",
        None,
    ),
]


def main() -> None:
    proj = ROOT / "projects" / "blog-videos" / SLUG
    assets = proj / "assets"
    assets.mkdir(parents=True, exist_ok=True)

    tool = PiperTTS()
    print("piper status:", tool.get_status())
    video = {"slug": SLUG, "segments": [seg for _, seg, _ in ITEMS]}
    timing = mv.synthesize(tool, video, assets)
    # synthesize() passes length_scale default 1.0 via tool defaults? No:
    # mv.synthesize uses tool.execute({...}) without length_scale (1.0).
    print("timing:", timing)

    starts, total = timing["starts"], timing["total"]
    cuts, overlays = [], []
    for i, (scene, _seg, label) in enumerate(ITEMS):
        palette = PR_PALETTE if scene["type"] == "pr_endcard" else PALETTES[i % len(PALETTES)]
        bc.make_background(i, *palette)
        cut = {
            "id": f"{SLUG}-{i + 1}",
            "source": "",
            "in_seconds": starts[i],
            "out_seconds": starts[i + 1] if i + 1 < len(starts) else total,
            "backgroundColor": BG,
            "backgroundImage": f"bg/ssd-scene{i + 1}.jpg",
            "backgroundOverlay": 0.32 if i == 0 else 0.4,
        }
        cut.update(scene)
        if scene["type"] in ("callout", "comparison", "stat_card", "pr_endcard"):
            cut.setdefault("accentColor", ACCENT)
        if scene["type"] in ("callout", "comparison", "text_card", "pr_endcard"):
            cut.setdefault("color", FG)
        cuts.append(cut)

        if label:
            overlays.append(
                {
                    "type": "presenter",
                    "in_seconds": round(starts[i] + 0.3, 3),
                    "out_seconds": round(starts[i + 1], 3) if i + 1 < len(starts) else total,
                    "text": label,
                    "accentColor": ACCENT,
                    "position": "bottom-left",
                    "scale": 1.38 if scene["type"] in ("hero_title", "stat_card", "text_card") else 1.18,
                }
            )

    # Lip-sync envelope over the full narration.
    envelope = bc.compute_envelope(assets / "narration-ja.wav", total)
    for ov in overlays:
        ov["envelope"] = envelope
        ov["startFrame"] = round(ov["in_seconds"] * 30)
    print(f"envelope frames={len(envelope)} max={max(envelope):.2f}")

    shutil.copy2(assets / "narration-ja.wav", ROOT / "remotion-composer" / "public" / f"{SLUG}-narration.wav")
    props = {
        "theme": "flat-motion-graphics",
        "cuts": cuts,
        "overlays": overlays,
        "captions": [],
        "audio": {"narration": {"src": f"{SLUG}-narration.wav", "volume": 1.0}},
    }
    props_path = ROOT / "remotion-composer" / "public" / "demo-props" / f"{SLUG}.json"
    props_path.write_text(json.dumps(props, ensure_ascii=False, indent=2), encoding="utf-8")

    meta = {
        "slug": SLUG,
        "article": "C:/Users/chi/Downloads/loop/docs/_posts/2026-12-11-external-ssd-checklist.md",
        "article_url": ARTICLE_URL,
        "segments": video["segments"],
        **timing,
    }
    (proj / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    print("props:", props_path)
    print(f"total={total}s ({total / 60:.2f} min), scenes={len(cuts)}")


if __name__ == "__main__":
    main()
