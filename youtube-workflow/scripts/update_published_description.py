"""Insert the article's direct affiliate link into a published video's
description (blog rule: affiliate_link first, category sponsor fallback)."""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import build_description as bd  # noqa: E402
import upload_to_youtube as u  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--video-id", required=True)
    ap.add_argument("--article", required=True)
    args = ap.parse_args()

    article_path = Path(args.article)
    fm = bd.parse_frontmatter(article_path)
    url = bd.article_url(article_path, fm)
    affiliate_link = fm.get("affiliate_link", "")
    advertiser = fm.get("affiliate_advertiser", "")

    if affiliate_link:
        block = f"\n■ 記事で紹介している商品（{advertiser}）\n{affiliate_link}\n"
        if advertiser.lower() == "amazon":
            block += "※Amazonアソシエイトとして、適格販売により収入を得ています。表示価格や在庫は変動する場合があります。\n"
    else:
        sponsor = bd.CATEGORY_SPONSORS.get(fm.get("category", ""))
        if not sponsor:
            raise SystemExit("No affiliate_link and no category sponsor for this article.")
        block = f"\n■ スポンサー（PR）：{sponsor[0]}\n{sponsor[1]}\n"

    youtube = u.get_authenticated_service(u.find_client_secrets())
    resp = youtube.videos().list(part="snippet", id=args.video_id).execute()
    video = resp["items"][0]
    snippet = video["snippet"]
    description = snippet.get("description", "")
    link_value = affiliate_link or sponsor[1]
    if link_value in description:
        print("already present, nothing to do")
        return

    if url in description:
        idx = description.index(url) + len(url)
        new_desc = description[:idx] + "\n" + block + description[idx:]
    else:
        new_desc = description.rstrip() + "\n" + block
    snippet["description"] = new_desc
    youtube.videos().update(
        part="snippet", body={"id": args.video_id, "snippet": snippet}
    ).execute()
    print("updated:", args.video_id)

    check = youtube.videos().list(part="snippet", id=args.video_id).execute()["items"][0]
    ok = link_value in check["snippet"].get("description", "")
    print("verified affiliate link in description:", ok)


if __name__ == "__main__":
    main()
