#!/usr/bin/env python3
"""
SNS 認証セットアップヘルパー
- TikTok Cookie 取得支援
- YouTube OAuth2 設定支援
- Instagram 設定確認
"""

import json
import os
from pathlib import Path


def setup_tiktok_cookies():
    """TikTok Cookie 取得ガイド"""
    print("=" * 60)
    print("🍪 TikTok Cookie 取得手順")
    print("=" * 60)
    print("""
1. ブラウザで https://www.tiktok.com にログイン
2. F12 → DevTools → Application/Application タブ
3. 左メニュー: Storage → Cookies → https://www.tiktok.com
4. 以下の Cookie をコピー（名前と値）:
   - sessionid
   - sessionid_ss
   - s_v_web_id
   - tt_webid
   - tt_webid_v2
   - msToken (あれば)
5. 下記形式で JSON 保存: tiktok_cookies.json
""")

    # テンプレート作成
    template = {
        "sessionid": "YOUR_SESSIONID_HERE",
        "sessionid_ss": "YOUR_SESSIONID_SS_HERE",
        "s_v_web_id": "YOUR_S_V_WEB_ID_HERE",
        "tt_webid": "YOUR_TT_WEBID_HERE",
        "tt_webid_v2": "YOUR_TT_WEBID_V2_HERE",
        "msToken": "YOUR_MSTOKEN_HERE"
    }

    path = Path("./tiktok_cookies.json")
    if not path.exists():
        with open(path, "w") as f:
            json.dump(template, f, indent=2)
        print(f"📝 テンプレート作成: {path}")
        print("   値を埋めて保存してください")
    else:
        print(f"✅ 既存: {path}")


def setup_youtube_oauth():
    """YouTube OAuth2 設定ガイド"""
    print("\n" + "=" * 60)
    print("📺 YouTube OAuth2 設定手順")
    print("=" * 60)
    print("""
1. Google Cloud Console: https://console.cloud.google.com/
2. プロジェクト作成/選択
3. APIs & Services → Library → "YouTube Data API v3" 有効化
4. Credentials → Create Credentials → OAuth client ID
   - Application type: Desktop app
   - Name: "SNS Auto Poster"
5. 作成された JSON をダウンロード → youtube_client_secret.json として保存
6. OAuth consent screen → Test users に自分のメール追加
""")

    path = Path("./youtube_client_secret.json")
    if path.exists():
        print(f"✅ 既存: {path}")
    else:
        print(f"📝 未作成: {path}")


def setup_instagram():
    """Instagram 設定確認"""
    print("\n" + "=" * 60)
    print("📸 Instagram 設定")
    print("=" * 60)
    print("""
social_config.json の instagram セクションに記入:

{
  "instagram": {
    "username": "your_username",
    "password": "your_password"
  }
}

注意:
- 2FA有効時は初回ログイン時に --2fa でコード指定
- アプリパスワード使用推奨
- セッションは insta_session.json に保存される
""")

    config_path = Path("./social_config.json")
    if config_path.exists():
        with open(config_path) as f:
            cfg = json.load(f)
        ig = cfg.get("instagram", {})
        if ig.get("username") and ig["username"] != "your_instagram_username":
            print(f"✅ 設定済み: @{ig['username']}")
        else:
            print("⚠️ 未設定")


def test_imports():
    """ライブラリ動作確認"""
    print("\n" + "=" * 60)
    print("🔧 ライブラリ確認")
    print("=" * 60)

    try:
        from instagrapi import Client
        print("✅ instagrapi")
    except Exception as e:
        print(f"❌ instagrapi: {e}")

    try:
        from tiktok_uploader.upload import upload_video
        print("✅ tiktok-uploader")
    except Exception as e:
        print(f"❌ tiktok-uploader: {e}")

    try:
        from googleapiclient.discovery import build
        print("✅ google-api-python-client")
    except Exception as e:
        print(f"❌ google-api-python-client: {e}")

    try:
        from free_ai import FreeAIClient
        print("✅ free_ai (ローカル)")
    except Exception as e:
        print(f"❌ free_ai: {e}")


def main():
    print("🚀 SNS Auto Poster セットアップ")
    test_imports()
    setup_tiktok_cookies()
    setup_youtube_oauth()
    setup_instagram()

    print("\n" + "=" * 60)
    print("📋 次のステップ")
    print("=" * 60)
    print("""
1. tiktok_cookies.json に Cookie 値を記入
2. youtube_client_secret.json を配置
3. social_config.json の Instagram 情報を記入
4. 認証テスト:
   py social_poster.py insta-login "user" "pass"
   py social_poster.py youtube-auth
   py social_poster.py tiktok-setup
5. 投稿テスト:
   py social_poster.py gen-post-image "cyberpunk city sunset"
   py social_poster.py gen-post-video "cat walking on beach" --seconds 10
   py social_poster.py gen-post-all "AI News Daily"
""")


if __name__ == "__main__":
    main()