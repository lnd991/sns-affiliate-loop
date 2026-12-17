#!/usr/bin/env python3
"""
SNS統合自動投稿 CLI
- トピック指定 → AI生成 → 全SNS投稿
- 単体投稿も可能
"""
from pathlib import Path
import argparse
import json
import sys
import asyncio

# モジュール読み込み
sys.path.insert(0, str(Path(__file__).parent))

from browser_poster import BrowserPoster, PostResult
from content_generator import ContentGenerator, GeneratedContent


class SNSAutoPoster:
    """統合自動投稿オーケストレータ"""

    def __init__(self, browser_id: str = "loopsite"):
        self.browser = BrowserPoster(browser_id=browser_id)
        self.generator = ContentGenerator()
        self.results = []

    def post_all(self, topic: str, platforms: list = None) -> list:
        """トピックから全SNS用コンテンツ生成→投稿"""
        if platforms is None:
            platforms = ["ig-feed", "tiktok", "youtube-shorts"]

        print(f"\n=== 生成開始: {topic} ===")
        contents = {}

        if "ig-feed" in platforms:
            print("📸 Instagram Feed 生成中...")
            contents["ig-feed"] = self.generator.generate_for_instagram_feed(topic)

        if "ig-reels" in platforms:
            print("🎬 Instagram Reels 生成中...")
            contents["ig-reels"] = self.generator.generate_for_instagram_reels(topic)

        if "tiktok" in platforms:
            print("🎵 TikTok 生成中...")
            contents["tiktok"] = self.generator.generate_for_tiktok(topic)

        if "youtube" in platforms or "youtube-shorts" in platforms:
            is_shorts = "youtube-shorts" in platforms
            print(f"📺 YouTube {'Shorts' if is_shorts else '動画'} 生成中...")
            contents["youtube"] = self.generator.generate_for_youtube(topic, is_shorts=is_shorts)

        print("\n=== 投稿開始 ===")
        for platform, content in contents.items():
            result = self._post_one(platform, content)
            self.results.append(result)
            self._print_result(result)

        return self.results

    def post_single(self, platform: str, file_path: str, caption: str = "",
                    title: str = "", description: str = "") -> PostResult:
        """単体ファイル投稿"""
        if platform == "ig-feed":
            result = self.browser.post_instagram_feed(file_path, caption)
        elif platform == "ig-reels":
            result = self.browser.post_instagram_reels(file_path, caption)
        elif platform == "tiktok":
            result = self.browser.post_tiktok(file_path, caption)
        elif platform in ("youtube", "youtube-shorts"):
            result = self.browser.post_youtube(file_path, title or caption, description)
        else:
            result = PostResult(platform, False, error=f"Unknown platform: {platform}")

        self.results.append(result)
        self._print_result(result)
        return result

    def _post_one(self, platform: str, content: GeneratedContent) -> PostResult:
        if platform == "ig-feed":
            return self.browser.post_instagram_feed(content.image_path, content.caption)
        elif platform == "ig-reels":
            return self.browser.post_instagram_reels(content.video_path, content.caption)
        elif platform == "tiktok":
            return self.browser.post_tiktok(content.video_path, content.caption)
        elif platform == "youtube":
            return self.browser.post_youtube(content.video_path, content.title, content.description)
        return PostResult(platform, False, error="unknown")

    def _print_result(self, r: PostResult):
        status = "✅" if r.success else "❌"
        print(f"{status} {r.platform}: {'OK' if r.success else r.error}")
        if r.url:
            print(f"   URL: {r.url}")

    def save_results(self, path: str = "post_results.json"):
        with open(path, "w", encoding="utf-8") as f:
            json.dump([{
                "platform": r.platform,
                "success": r.success,
                "url": r.url,
                "error": r.error
            } for r in self.results], f, ensure_ascii=False, indent=2)

    def cleanup(self):
        self.browser.close_tab()


# ===== CLI =====

def main():
    parser = argparse.ArgumentParser(
        description="SNS統合自動投稿: トピックから全自動で生成→投稿",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用例:
  # トピックから全SNS自動生成・投稿
  py sns_auto_poster.py "AI副業の始め方" --all

  # 特定プラットフォームのみ
  py sns_auto_poster.py "Python入門" --platforms ig-feed tiktok

  # 既存ファイルで単体投稿
  py sns_auto_poster.py --file image.jpg --caption "テスト投稿" --platform ig-feed

  # 動画投稿
  py sns_auto_poster.py --file video.mp4 --caption "Reelsテスト" --platform ig-reels
"""
    )

    # メイン引数
    parser.add_argument("topic", nargs="?", help="投稿トピック（省略時は --file 必須）")
    parser.add_argument("--all", action="store_true", help="全プラットフォームに投稿")
    parser.add_argument("--platforms", nargs="+",
                        choices=["ig-feed", "ig-reels", "tiktok", "youtube", "youtube-shorts"],
                        help="対象プラットフォーム指定")

    # 単体投稿用
    parser.add_argument("--file", help="画像/動画ファイルパス")
    parser.add_argument("--caption", default="", help="キャプション/タイトル")
    parser.add_argument("--title", default="", help="YouTube用タイトル")
    parser.add_argument("--description", default="", help="YouTube用説明文")
    parser.add_argument("--platform", choices=["ig-feed", "ig-reels", "tiktok", "youtube", "youtube-shorts"],
                        help="単体投稿時のプラットフォーム")

    # オプション
    parser.add_argument("--browser", default="loopsite", help="LoopSiteブラウザID")
    parser.add_argument("--save-results", default="post_results.json", help="結果保存パス")

    args = parser.parse_args()

    poster = SNSAutoPoster(browser_id=args.browser)

    try:
        if args.file and args.platform:
            # 単体投稿モード
            poster.post_single(args.platform, args.file, args.caption, args.title, args.description)
        elif args.topic and (args.all or args.platforms):
            # トピックから全自動
            platforms = None if args.all else args.platforms
            poster.post_all(args.topic, platforms)
        else:
            parser.print_help()
            sys.exit(1)

    finally:
        poster.save_results(args.save_results)
        poster.cleanup()

    # 終了コード
    success = all(r.success for r in poster.results)
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()