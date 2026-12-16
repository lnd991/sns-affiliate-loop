"""Build a YouTube description/metadata following the blog ad rule:

1. Article has affiliate_link  -> put that direct link in the description
   (with advertiser disclosure; Amazon gets the Associates disclosure line).
2. No affiliate_link           -> fall back to the category sponsor link
   (same mapping as docs/_layouts/post.html in the loop blog).

Usage:
  python build_description.py --article <post.md> --meta <meta.json> \
      --props <props.json> --title "..." --out <prefix>
Outputs <prefix>-description.txt and <prefix>-metadata.json.
"""

import argparse
import json
import re
import sys
from pathlib import Path

SITE_URL = "https://lnd991.github.io"
BASEURL = "/sns-affiliate-loop"
BLOG_TOP = f"{SITE_URL}{BASEURL}/"

# Mirrors docs/_layouts/post.html category sponsor strip (A8).
CATEGORY_SPONSORS = {
    "desk": ("オフィスコム", "https://px.a8.net/svt/ejp?a8mat=4BIGBC+FHV6LU+53JI+BXQOH"),
    "device": ("PC WRAP", "https://px.a8.net/svt/ejp?a8mat=4BIGBC+DXB04Y+4U56+5ZMCH"),
    "network": ("フレッツ光", "https://px.a8.net/svt/ejp?a8mat=4BIND2+8V4D0Y+1MWA+1TP6LT"),
    "learn": ("CJ School", "https://px.a8.net/svt/ejp?a8mat=4BIGBC+EQH8S2+4LJQ+5ZMCH"),
    "business": ("EasyFactor", "https://px.a8.net/svt/ejp?a8mat=4BIND2+AAX2NM+4EKW+HXKQP"),
}


# External BGM credits (CC BY requires attribution in the description).
MUSIC_CREDITS = {
    "pop1": "Carefree by Kevin MacLeod (incompetech.com), licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/)",
    "pop2": "Local Forecast by Kevin MacLeod (incompetech.com), licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/)",
}


def parse_frontmatter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    m = re.search(r"^---\n(.*?)\n---", text, re.S)
    fm = m.group(1) if m else ""
    out = {}
    for key in ("title", "description", "category", "affiliate_link", "affiliate_advertiser", "translation_key"):
        mm = re.search(rf'^{key}:\s*"?([^"\n]+)"?\s*$', fm, re.M)
        out[key] = mm.group(1).strip() if mm else ""
    return out


def article_url(article_path: Path, fm: dict) -> str:
    name = article_path.stem  # YYYY-MM-DD-slug
    m = re.match(r"(\d{4}-\d{2}-\d{2})-(.+)", name)
    date, slug = (m.group(1), m.group(2)) if m else ("", fm.get("translation_key") or name)
    y, mo, d = date.split("-") if date else ("2026", "12", "11")
    return f"{SITE_URL}{BASEURL}/{y}/{mo}/{d}/{slug}/"


def fmt_ts(sec: float) -> str:
    s = int(round(sec))
    return f"{s // 60}:{s % 60:02d}"


def build_chapters(meta: dict, props: dict) -> list[str]:
    cuts = props.get("cuts", [])
    starts = meta.get("starts", [])
    lines, last = [], -999.0
    for i, cut in enumerate(cuts):
        if cut.get("type") == "pr_endcard":
            label = "PR・記事リンク"
        else:
            label = cut.get("title") or cut.get("text") or cut.get("stat") or f"シーン{i + 1}"
        label = str(label).strip()
        if len(label) > 34:
            label = label[:34] + "…"
        start = starts[i] if i < len(starts) else cut.get("in_seconds", 0)
        if i > 0 and start - last < 10:  # YouTube chapters need >=10s gaps
            continue
        lines.append(f"{fmt_ts(start)} {label}")
        last = start
    return lines


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--article", required=True)
    ap.add_argument("--meta")
    ap.add_argument("--props")
    ap.add_argument("--title", required=True)
    ap.add_argument("--summary", default="")
    ap.add_argument("--tags", default="外付けSSD,SSD,導入前確認,接続端子,容量,バックアップ,ガジェット,テレワーク,選び方")
    ap.add_argument("--out", required=True, help="output prefix (without extension)")
    ap.add_argument("--shortmap", default=str(Path(__file__).resolve().parent / "shortlinks.json"),
                    help="JSON map of long affiliate URL -> short URL (default: shortlinks.json beside this script)")
    args = ap.parse_args()

    shortmap = {}
    sm_path = Path(args.shortmap)
    if sm_path.exists():
        try:
            shortmap = json.loads(sm_path.read_text(encoding="utf-8"))
        except Exception:
            shortmap = {}

    article_path = Path(args.article)
    fm = parse_frontmatter(article_path)
    url = article_url(article_path, fm)

    affiliate_link = fm.get("affiliate_link", "")
    advertiser = fm.get("affiliate_advertiser", "")
    sponsor = None
    if not affiliate_link:
        sponsor = CATEGORY_SPONSORS.get(fm.get("category", ""))
    # Articles with neither an affiliate link nor a category sponsor
    # (e.g. most "ai" category posts) carry no advertising: omit the
    # PR disclosure header entirely instead of claiming one.
    has_affiliate = bool(affiliate_link or sponsor)

    parts = []
    if has_affiliate:
        parts += ["【広告・PR】", "この動画にはアフィリエイト広告を含みます。", ""]
    parts += ["■ 元記事", url, ""]

    if affiliate_link:
        parts += [f"■ 記事で紹介している商品（{advertiser}）", shortmap.get(affiliate_link, affiliate_link)]
        if advertiser.lower() == "amazon":
            parts.append("※Amazonアソシエイトとして、適格販売により収入を得ています。表示価格や在庫は変動する場合があります。")
    elif sponsor:
        name, href = sponsor
        parts += [f"■ スポンサー（PR）：{name}", shortmap.get(href, href)]
    parts.append("")

    summary = args.summary or fm.get("description", "")
    if summary:
        parts += ["■ 動画の内容", summary, ""]

    if args.meta and args.props:
        meta = json.loads(Path(args.meta).read_text(encoding="utf-8"))
        props = json.loads(Path(args.props).read_text(encoding="utf-8"))
        chapters = build_chapters(meta, props)
        if len(chapters) >= 3:
            parts += ["■ チャプター"] + chapters + [""]
        credit = MUSIC_CREDITS.get((meta.get("variation") or {}).get("music_name", ""))
        if credit:
            parts += ["■ BGM", credit, ""]

    parts += ["■ ブログ", f"Loop Blog: {BLOG_TOP}"]
    description = "\n".join(parts) + "\n"

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    (out.with_name(out.name + "-description.txt")).write_text(description, encoding="utf-8")
    metadata = {
        "title": args.title,
        "description": description,
        "tags": [t.strip() for t in args.tags.split(",") if t.strip()],
        "categoryId": "28",
        "article_url": url,
        "affiliate_link": affiliate_link,
        "affiliate_advertiser": advertiser,
        "category": fm.get("category", ""),
    }
    (out.with_name(out.name + "-metadata.json")).write_text(
        json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(description)
    print("saved:", out.with_name(out.name + "-description.txt"))


if __name__ == "__main__":
    main()
