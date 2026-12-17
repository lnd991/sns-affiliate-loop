#!/usr/bin/env python3
"""BraveブラウザからCookieを抽出してSNS設定を自動生成"""

import sqlite3
import shutil
import json
import os
from pathlib import Path
from datetime import datetime, timedelta

BRAVE_COOKIE_DB = Path(os.environ['LOCALAPPDATA']) / 'BraveSoftware' / 'Brave-Browser' / 'User Data' / 'Default' / 'Network' / 'Cookies'
COPY_DB = Path('./brave_cookies_copy.db')


def extract_cookies():
    """Cookieデータベースから必要なCookieを抽出"""
    # Braveがロックしているのでコピーして読み取り
    if COPY_DB.exists():
        COPY_DB.unlink()
    shutil.copy2(BRAVE_COOKIE_DB, COPY_DB)

    conn = sqlite3.connect(str(COPY_DB))
    cursor = conn.cursor()

    # 必要なCookie名
    target_cookies = {
        'instagram.com': ['sessionid', 'ds_user_id', 'csrftoken', 'mid', 'ig_did'],
        'tiktok.com': ['sessionid', 'sessionid_ss', 's_v_web_id', 'tt_webid', 'tt_webid_v2', 'msToken'],
        'youtube.com': ['SID', 'HSID', 'SSID', 'APISID', 'SAPISID', 'LOGIN_INFO'],
        'google.com': ['SID', 'HSID', 'SSID', 'APISID', 'SAPISID'],
    }

    extracted = {}

    for domain, names in target_cookies.items():
        extracted[domain] = {}
        for name in names:
            cursor.execute('''
                SELECT host_key, name, value, path, expires_utc, is_secure, is_httponly
                FROM cookies
                WHERE host_key LIKE ? AND name = ?
            ''', (f'%{domain}%', name))
            row = cursor.fetchone()
            if row:
                # Chrome/Braveのexpires_utcは1601年1月1日からのマイクロ秒
                expires_utc = row[4]
                if expires_utc > 0:
                    # Windows FILETIME -> Unix timestamp
                    expires = (expires_utc / 1_000_000) - 11644473600
                    expires_str = datetime.fromtimestamp(expires).isoformat() if expires > 0 else "session"
                else:
                    expires_str = "session"

                extracted[domain][name] = {
                    'value': row[2],
                    'domain': row[0],
                    'path': row[3],
                    'expires': expires_str,
                    'secure': bool(row[5]),
                    'httponly': bool(row[6]),
                }
                print(f"✅ {domain} | {name} = {row[2][:30]}... (expires: {expires_str})")
            else:
                print(f"❌ {domain} | {name} - 見つかりません")

    conn.close()
    COPY_DB.unlink()
    return extracted


def generate_instagram_config(cookies):
    """Instagram設定生成"""
    ig_cookies = cookies.get('instagram.com', {})
    sessionid = ig_cookies.get('sessionid', {}).get('value')
    ds_user_id = ig_cookies.get('ds_user_id', {}).get('value')

    if sessionid and ds_user_id:
        # sessionidからusernameを推測するのは難しいので、ユーザーに確認
        print(f"\n📸 Instagram: sessionid 取得済み (user_id: {ds_user_id})")
        print("   username/password は別途必要（2FAの場合アプリパスワード推奨）")
        return {
            'username': 'FROM_BROWSER_SESSION',  # プレースホルダー
            'password': 'FROM_BROWSER_SESSION',
            'sessionid': sessionid,
            'ds_user_id': ds_user_id,
        }
    return None


def generate_tiktok_cookies_json(cookies):
    """TikTok Cookie JSON生成"""
    tk_cookies = cookies.get('tiktok.com', {})
    result = {}
    for key in ['sessionid', 'sessionid_ss', 's_v_web_id', 'tt_webid', 'tt_webid_v2', 'msToken']:
        if key in tk_cookies:
            result[key] = tk_cookies[key]['value']

    if result:
        with open('./tiktok_cookies.json', 'w') as f:
            json.dump(result, f, indent=2)
        print(f"\n✅ tiktok_cookies.json 更新完了 ({len(result)} cookies)")
        return True
    return False


def generate_youtube_oauth_note(cookies):
    """YouTube OAuth情報"""
    yt_cookies = cookies.get('youtube.com', {})
    google_cookies = cookies.get('google.com', {})

    has_yt = any(k in yt_cookies for k in ['SID', 'HSID', 'SSID', 'APISID', 'SAPISID'])
    has_google = any(k in google_cookies for k in ['SID', 'HSID', 'SSID', 'APISID', 'SAPISID'])

    if has_yt or has_google:
        print(f"\n📺 YouTube/Google: ログインCookie検出済み")
        print("   youtube_client_secret.json は別途 Google Cloud Console で作成必要")
        print("   （CookieからOAuthトークンは作れません）")
        return True
    return False


def update_social_config(instagram_data):
    """social_config.json 更新"""
    config_path = Path('./social_config.json')
    with open(config_path, 'r') as f:
        config = json.load(f)

    if instagram_data:
        config['instagram'] = {
            'username': instagram_data.get('username', 'your_instagram_username'),
            'password': instagram_data.get('password', 'your_instagram_password'),
            'sessionid': instagram_data.get('sessionid', ''),
            'ds_user_id': instagram_data.get('ds_user_id', ''),
        }

    with open(config_path, 'w') as f:
        json.dump(config, f, indent=2, ensure_ascii=False)
    print(f"✅ social_config.json 更新完了")


def main():
    print("🔍 BraveブラウザからCookie抽出中...\n")
    cookies = extract_cookies()

    print("\n" + "="*50)
    print("📋 抽出結果サマリー")
    print("="*50)

    instagram_data = generate_instagram_config(cookies)
    generate_tiktok_cookies_json(cookies)
    generate_youtube_oauth_note(cookies)
    update_social_config(instagram_data)

    print("\n" + "="*50)
    print("📝 次の手動作業")
    print("="*50)
    print("""
1. social_config.json の Instagram username/password を実際の値に書き換え
   （Cookieからパスワードは取得不可。アプリパスワード推奨）

2. youtube_client_secret.json を Google Cloud Console から取得して配置

3. 認証テスト:
   py social_poster.py insta-login "user" "pass"  # 初回のみ
   py social_poster.py youtube-auth
   py social_poster.py tiktok-setup
""")


if __name__ == '__main__':
    main()