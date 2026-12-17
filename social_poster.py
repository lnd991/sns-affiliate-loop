#!/usr/bin/env python3
"""
SNS Auto Poster - Instagram, TikTok, YouTube への自動投稿
free_ai.py と連携して画像/動画生成 → 投稿を一括実行
"""

import os
import json
import time
import pickle
import argparse
from pathlib import Path
from typing import Optional, List, Dict, Any
from datetime import datetime, timedelta

# Instagram
from instagrapi import Client as InstaClient
from instagrapi.exceptions import LoginRequired, TwoFactorRequired, ChallengeRequired

# TikTok
try:
    from tiktok_uploader.upload import upload_video
    from tiktok_uploader.auth import AuthBackend
    TIKTOK_AVAILABLE = True
except ImportError:
    TIKTOK_AVAILABLE = False

# YouTube
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request

# Free AI
from free_ai import FreeAIClient


class SocialPoster:
    """統一SNS投稿クライアント"""

    def __init__(self, config_path: str = "./social_config.json"):
        self.config_path = Path(config_path)
        self.config = self._load_config()
        self.ai = FreeAIClient()

        # クライアント初期化
        self.insta: Optional[InstaClient] = None
        self.youtube = None
        self.tiktok_auth: Optional[AuthBackend] = None

    def _load_config(self) -> Dict:
        if self.config_path.exists():
            with open(self.config_path, "r", encoding="utf-8") as f:
                return json.load(f)
        return {}

    def _save_config(self):
        with open(self.config_path, "w", encoding="utf-8") as f:
            json.dump(self.config, f, ensure_ascii=False, indent=2)

    # ===================== Instagram =====================

    def insta_login(self, username: str, password: str, two_factor: Optional[str] = None) -> bool:
        """Instagram ログイン（セッション永続化）"""
        self.insta = InstaClient()
        session_file = Path("./insta_session.json")

        # 既存セッション読み込み
        if session_file.exists():
            try:
                self.insta.load_settings(session_file)
                self.insta.login(username, password)
                print("✅ Instagram 既存セッションでログイン")
                return True
            except Exception:
                pass

        # 新規ログイン
        try:
            if two_factor:
                self.insta.login(username, password, verification_code=two_factor)
            else:
                self.insta.login(username, password)
            self.insta.dump_settings(session_file)
            print("✅ Instagram 新規ログイン成功")
            return True
        except TwoFactorRequired:
            print("⚠️ 2FA必要: --2fa でコード指定")
            return False
        except ChallengeRequired as e:
            print(f"⚠️ チャレンジ必要: {e}")
            return False
        except Exception as e:
            print(f"❌ Instagram ログイン失敗: {e}")
            return False

    def insta_post_image(self, image_path: str, caption: str = "") -> bool:
        """Instagram フィード投稿（画像）"""
        if not self.insta:
            print("❌ Instagram 未ログイン")
            return False
        try:
            self.insta.photo_upload(image_path, caption)
            print(f"✅ Instagram 画像投稿完了: {image_path}")
            return True
        except Exception as e:
            print(f"❌ Instagram 画像投稿失敗: {e}")
            return False

    def insta_post_reel(self, video_path: str, caption: str = "", cover_path: Optional[str] = None) -> bool:
        """Instagram Reels 投稿（動画）"""
        if not self.insta:
            print("❌ Instagram 未ログイン")
            return False
        try:
            self.insta.clip_upload(video_path, caption, extra_data={"custom_accessibility_caption": caption})
            print(f"✅ Instagram Reels投稿完了: {video_path}")
            return True
        except Exception as e:
            print(f"❌ Instagram Reels投稿失敗: {e}")
            return False

    def insta_post_story(self, media_path: str, is_video: bool = False) -> bool:
        """Instagram ストーリー投稿"""
        if not self.insta:
            print("❌ Instagram 未ログイン")
            return False
        try:
            if is_video:
                self.insta.video_upload_to_story(media_path)
            else:
                self.insta.photo_upload_to_story(media_path)
            print(f"✅ Instagram ストーリー投稿完了: {media_path}")
            return True
        except Exception as e:
            print(f"❌ Instagram ストーリー失敗: {e}")
            return False

    # ===================== TikTok =====================

    def tiktok_setup(self, cookies_path: str = "./tiktok_cookies.json") -> bool:
        """TikTok 認証設定（Cookieベース）"""
        if not TIKTOK_AVAILABLE:
            print("❌ tiktok-uploader 未インストール")
            return False

        cookie_file = Path(cookies_path)
        if not cookie_file.exists():
            print(f"⚠️ TikTok Cookie未設定: {cookies_path}")
            print("   ブラウザでTikTokログイン → Cookieエクスポート → JSON保存")
            return False

        with open(cookie_file, "r") as f:
            cookies = json.load(f)

        self.tiktok_auth = AuthBackend(cookies=cookies)
        print("✅ TikTok 認証設定完了")
        return True

    def tiktok_post_video(self, video_path: str, caption: str = "", tags: List[str] = None) -> bool:
        """TikTok 動画投稿"""
        if not self.tiktok_auth:
            print("❌ TikTok 未認証")
            return False
        try:
            tags = tags or []
            description = caption + " " + " ".join(f"#{t}" for t in tags)
            upload_video(
                video_path,
                description=description,
                auth=self.tiktok_auth,
                headless=True,
            )
            print(f"✅ TikTok 投稿完了: {video_path}")
            return True
        except Exception as e:
            print(f"❌ TikTok 投稿失敗: {e}")
            return False

    # ===================== YouTube =====================

    YOUTUBE_SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]
    YOUTUBE_TOKEN_FILE = Path("./youtube_token.pickle")
    YOUTUBE_CREDS_FILE = Path("./youtube_client_secret.json")

    def youtube_auth(self) -> bool:
        """YouTube OAuth2 認証"""
        creds = None

        if self.YOUTUBE_TOKEN_FILE.exists():
            with open(self.YOUTUBE_TOKEN_FILE, "rb") as f:
                creds = pickle.load(f)

        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                if not self.YOUTUBE_CREDS_FILE.exists():
                    print(f"⚠️ YouTube Client Secret未設定: {self.YOUTUBE_CREDS_FILE}")
                    print("   Google Cloud Console → OAuth2 クライアント作成 → JSON保存")
                    return False
                flow = InstalledAppFlow.from_client_secrets_file(
                    str(self.YOUTUBE_CREDS_FILE), self.YOUTUBE_SCOPES
                )
                creds = flow.run_local_server(port=0)
            with open(self.YOUTUBE_TOKEN_FILE, "wb") as f:
                pickle.dump(creds, f)

        self.youtube = build("youtube", "v3", credentials=creds)
        print("✅ YouTube 認証完了")
        return True

    def youtube_upload(
        self,
        video_path: str,
        title: str = "Untitled",
        description: str = "",
        tags: List[str] = None,
        category_id: str = "22",  # People & Blogs
        privacy_status: str = "private",  # private, unlisted, public
        is_short: bool = False,
    ) -> Optional[str]:
        """YouTube 動画アップロード（Shorts対応）"""
        if not self.youtube:
            print("❌ YouTube 未認証")
            return None

        body = {
            "snippet": {
                "title": title[:100],
                "description": description[:5000],
                "tags": tags or [],
                "categoryId": category_id,
            },
            "status": {
                "privacyStatus": privacy_status,
                "selfDeclaredMadeForKids": False,
            },
        }

        # Shorts判定: #Shorts タグ or 縦長動画
        if is_short or "#shorts" in (description + " " + " ".join(tags or [])).lower():
            body["snippet"]["tags"] = list(set((tags or []) + ["Shorts"]))

        try:
            media = MediaFileUpload(video_path, chunksize=-1, resumable=True, mimetype="video/mp4")
            request = self.youtube.videos().insert(part="snippet,status", body=body, media_body=media)

            response = None
            while response is None:
                status, response = request.next_chunk()
                if status:
                    print(f"   アップロード進捗: {int(status.progress() * 100)}%")

            video_id = response["id"]
            print(f"✅ YouTube アップロード完了: https://youtu.be/{video_id}")
            return video_id
        except Exception as e:
            print(f"❌ YouTube アップロード失敗: {e}")
            return None

    def youtube_upload_thumbnail(self, video_id: str, image_path: str) -> bool:
        """YouTube サムネイル設定"""
        if not self.youtube:
            return False
        try:
            self.youtube.thumbnails().set(videoId=video_id, media_body=MediaFileUpload(image_path)).execute()
            print(f"✅ サムネイル設定完了")
            return True
        except Exception as e:
            print(f"❌ サムネイル失敗: {e}")
            return False

    # ===================== 統合投稿ワークフロー =====================

    def generate_and_post_image(
        self,
        prompt: str,
        caption: str = "",
        platforms: List[str] = None,
        insta_as_story: bool = False,
    ) -> Dict[str, bool]:
        """画像生成 → 複数プラットフォーム投稿"""
        platforms = platforms or ["instagram"]
        results = {}

        # 画像生成
        print(f"🎨 画像生成中: {prompt}")
        image_paths = self.ai.generate_image(prompt, model="auto")
        image_path = image_paths[0]
        print(f"   生成完了: {image_path}")

        # 各プラットフォーム投稿
        for platform in platforms:
            if platform == "instagram":
                if insta_as_story:
                    results["instagram"] = self.insta_post_story(image_path)
                else:
                    results["instagram"] = self.insta_post_image(image_path, caption)
            elif platform == "tiktok":
                # TikTokは動画のみなのでスキップ（または画像を動画化して投稿）
                print("⚠️ TikTokは動画のみ対応、画像投稿スキップ")
                results["tiktok"] = False
            elif platform == "youtube":
                print("⚠️ YouTubeは動画のみ対応、画像投稿スキップ")
                results["youtube"] = False

        return results

    def generate_and_post_video(
        self,
        prompt: str,
        caption: str = "",
        platforms: List[str] = None,
        seconds: int = 5,
        title: str = "",
        tags: List[str] = None,
        youtube_privacy: str = "private",
    ) -> Dict[str, Any]:
        """動画生成 → 複数プラットフォーム投稿"""
        platforms = platforms or ["instagram", "tiktok", "youtube"]
        results = {}

        # 動画生成
        print(f"🎬 動画生成中: {prompt} ({seconds}秒)")
        try:
            video_path = self.ai.generate_video(prompt, model="auto", seconds=seconds)
            print(f"   生成完了: {video_path}")
        except Exception as e:
            print(f"❌ 動画生成失敗: {e}")
            return {p: False for p in platforms}

        # 各プラットフォーム投稿
        for platform in platforms:
            if platform == "instagram":
                results["instagram"] = self.insta_post_reel(video_path, caption)
            elif platform == "tiktok":
                results["tiktok"] = self.tiktok_post_video(video_path, caption, tags)
            elif platform == "youtube":
                vid = self.youtube_upload(
                    video_path,
                    title=title or caption[:100] or "AI Generated Video",
                    description=caption,
                    tags=tags,
                    privacy_status=youtube_privacy,
                    is_short=(seconds <= 60),
                )
                results["youtube"] = vid is not None
                if vid:
                    results["youtube_id"] = vid

        return results

    def generate_and_post_all(
        self,
        topic: str,
        platforms: List[str] = None,
        video_seconds: int = 15,
        image_prompt: str = None,
        video_prompt: str = None,
    ) -> Dict:
        """トピックから画像・動画両方生成 → 全プラットフォーム投稿"""
        platforms = platforms or ["instagram", "tiktok", "youtube"]
        results = {"topic": topic, "timestamp": datetime.now().isoformat()}

        # プロンプト自動生成
        if not image_prompt:
            image_prompt = f"Professional social media image about {topic}, vibrant, engaging, high quality"
        if not video_prompt:
            video_prompt = f"Cinematic short video about {topic}, dynamic, visually stunning"

        # 画像投稿
        if "instagram" in platforms:
            print("\n" + "="*50)
            print(f"📸 画像生成・投稿: {topic}")
            img_results = self.generate_and_post_image(
                prompt=image_prompt,
                caption=f"{topic}\n\n#AI #Generated #AutoPost",
                platforms=["instagram"],
            )
            results["image"] = img_results

        # 動画投稿
        print("\n" + "="*50)
        print(f"🎥 動画生成・投稿: {topic}")
        vid_results = self.generate_and_post_video(
            prompt=video_prompt,
            caption=f"{topic}\n\n#AI #Generated #Shorts #AutoPost",
            platforms=platforms,
            seconds=video_seconds,
            title=f"{topic} | AI Generated",
            tags=["AI", "Generated", "AutoPost", "Shorts"],
        )
        results["video"] = vid_results

        return results


# ===================== CLI =====================

def main():
    parser = argparse.ArgumentParser(description="SNS Auto Poster (Instagram, TikTok, YouTube)")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # Instagram
    p_insta = subparsers.add_parser("insta-login", help="Instagram ログイン")
    p_insta.add_argument("username")
    p_insta.add_argument("password")
    p_insta.add_argument("--2fa", help="2FAコード")

    p_insta_img = subparsers.add_parser("insta-image", help="Instagram 画像投稿")
    p_insta_img.add_argument("image_path")
    p_insta_img.add_argument("--caption", default="")

    p_insta_reel = subparsers.add_parser("insta-reel", help="Instagram Reels投稿")
    p_insta_reel.add_argument("video_path")
    p_insta_reel.add_argument("--caption", default="")

    p_insta_story = subparsers.add_parser("insta-story", help="Instagram ストーリー投稿")
    p_insta_story.add_argument("media_path")
    p_insta_story.add_argument("--video", action="store_true")

    # TikTok
    p_tt = subparsers.add_parser("tiktok-setup", help="TikTok 認証設定")
    p_tt.add_argument("--cookies", default="./tiktok_cookies.json")

    p_tt_post = subparsers.add_parser("tiktok-post", help="TikTok 動画投稿")
    p_tt_post.add_argument("video_path")
    p_tt_post.add_argument("--caption", default="")
    p_tt_post.add_argument("--tags", nargs="*", default=[])

    # YouTube
    subparsers.add_parser("youtube-auth", help="YouTube 認証")

    p_yt = subparsers.add_parser("youtube-upload", help="YouTube 動画アップロード")
    p_yt.add_argument("video_path")
    p_yt.add_argument("--title", default="Untitled")
    p_yt.add_argument("--desc", default="")
    p_yt.add_argument("--tags", nargs="*", default=[])
    p_yt.add_argument("--privacy", default="private", choices=["private", "unlisted", "public"])
    p_yt.add_argument("--short", action="store_true")

    p_yt_thumb = subparsers.add_parser("youtube-thumb", help="YouTube サムネイル設定")
    p_yt_thumb.add_argument("video_id")
    p_yt_thumb.add_argument("image_path")

    # 統合ワークフロー
    p_gen_img = subparsers.add_parser("gen-post-image", help="画像生成→投稿")
    p_gen_img.add_argument("prompt")
    p_gen_img.add_argument("--caption", default="")
    p_gen_img.add_argument("--platforms", nargs="*", default=["instagram"])
    p_gen_img.add_argument("--story", action="store_true")

    p_gen_vid = subparsers.add_parser("gen-post-video", help="動画生成→投稿")
    p_gen_vid.add_argument("prompt")
    p_gen_vid.add_argument("--caption", default="")
    p_gen_vid.add_argument("--platforms", nargs="*", default=["instagram", "tiktok", "youtube"])
    p_gen_vid.add_argument("--seconds", type=int, default=15)
    p_gen_vid.add_argument("--title", default="")
    p_gen_vid.add_argument("--tags", nargs="*", default=[])
    p_gen_vid.add_argument("--privacy", default="private")

    p_gen_all = subparsers.add_parser("gen-post-all", help="トピックから画像+動画生成→全投稿")
    p_gen_all.add_argument("topic")
    p_gen_all.add_argument("--platforms", nargs="*", default=["instagram", "tiktok", "youtube"])
    p_gen_all.add_argument("--seconds", type=int, default=15)
    p_gen_all.add_argument("--image-prompt")
    p_gen_all.add_argument("--video-prompt")

    args = parser.parse_args()
    poster = SocialPoster()

    try:
        if args.command == "insta-login":
            poster.insta_login(args.username, args.password, args._2fa)

        elif args.command == "insta-image":
            if poster.insta_login_from_config():
                poster.insta_post_image(args.image_path, args.caption)

        elif args.command == "insta-reel":
            if poster.insta_login_from_config():
                poster.insta_post_reel(args.video_path, args.caption)

        elif args.command == "insta-story":
            if poster.insta_login_from_config():
                poster.insta_post_story(args.media_path, args.video)

        elif args.command == "tiktok-setup":
            poster.tiktok_setup(args.cookies)

        elif args.command == "tiktok-post":
            if poster.tiktok_setup():
                poster.tiktok_post_video(args.video_path, args.caption, args.tags)

        elif args.command == "youtube-auth":
            poster.youtube_auth()

        elif args.command == "youtube-upload":
            if poster.youtube_auth():
                poster.youtube_upload(
                    args.video_path, args.title, args.desc, args.tags,
                    privacy_status=args.privacy, is_short=args.short
                )

        elif args.command == "youtube-thumb":
            if poster.youtube_auth():
                poster.youtube_upload_thumbnail(args.video_id, args.image_path)

        elif args.command == "gen-post-image":
            poster.generate_and_post_image(
                args.prompt, args.caption, args.platforms, args.story
            )

        elif args.command == "gen-post-video":
            poster.generate_and_post_video(
                args.prompt, args.caption, args.platforms, args.seconds,
                args.title, args.tags, args.privacy
            )

        elif args.command == "gen-post-all":
            poster.generate_and_post_all(
                args.topic, args.platforms, args.seconds,
                args.image_prompt, args.video_prompt
            )

    except KeyboardInterrupt:
        print("\n⏹️ 中断されました")
    except Exception as e:
        print(f"❌ エラー: {e}")
        import traceback
        traceback.print_exc()


# Instagram 設定から自動ログイン用ヘルパー
def _insta_login_from_config(self) -> bool:
    cfg = self.config.get("instagram", {})
    if not cfg.get("username") or not cfg.get("password"):
        print("⚠️ Instagram設定が social_config.json にありません")
        return False
    return self.insta_login(cfg["username"], cfg["password"])

SocialPoster.insta_login_from_config = _insta_login_from_config


if __name__ == "__main__":
    main()