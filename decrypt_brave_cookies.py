#!/usr/bin/env python3
"""Brave/Chrome Cookie Decryptor (Windows) - AES-GCM with Local State key"""

import os
import json
import shutil
import sqlite3
import base64
from pathlib import Path
from Crypto.Cipher import AES
from Crypto.Protocol.KDF import PBKDF2
import win32crypt

BRAVE_ROOT = Path(os.environ['LOCALAPPDATA']) / 'BraveSoftware' / 'Brave-Browser' / 'User Data'
COOKIE_DB = BRAVE_ROOT / 'Default' / 'Network' / 'Cookies'
LOCAL_STATE = BRAVE_ROOT / 'Local State'
COPY_DB = Path('./brave_cookies_copy.db')


def get_encryption_key():
    """Local State から暗号化キーを取得して復号"""
    with open(LOCAL_STATE, 'r', encoding='utf-8') as f:
        local_state = json.load(f)
    
    # os_crypt.encrypted_key は base64 エンコードされた DPAPI 暗号化データ
    encrypted_key = base64.b64decode(local_state['os_crypt']['encrypted_key'])
    # DPAPI で復号 (先頭5バイト "DPAPI" をスキップ)
    key = win32crypt.CryptUnprotectData(encrypted_key[5:], None, None, None, 0)[1]
    return key


def decrypt_aes_gcm(encrypted_value, key):
    """AES-GCM で復号 (Chrome 80+ 形式: v10, v11, v20)"""
    # 先頭3バイト "v10", "v11", "v20" をスキップ
    if encrypted_value[:3] not in (b'v10', b'v11', b'v20'):
        # 古い DPAPI 形式の可能性
        try:
            return win32crypt.CryptUnprotectData(encrypted_value, None, None, None, 0)[1].decode()
        except:
            return ''
    
    # ノンス (12バイト) + 暗号文 + タグ (16バイト)
    nonce = encrypted_value[3:15]
    ciphertext = encrypted_value[15:-16]
    tag = encrypted_value[-16:]
    
    cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)
    plaintext = cipher.decrypt_and_verify(ciphertext, tag)
    return plaintext.decode('utf-8', errors='ignore')


def extract_cookies():
    """Cookie 抽出・復号"""
    shutil.copy2(COOKIE_DB, COPY_DB)
    
    key = get_encryption_key()
    print(f"Encryption key: {key.hex()[:32]}...")
    
    conn = sqlite3.connect(str(COPY_DB))
    cursor = conn.cursor()
    
    cookies = {}
    
    for domain in ['tiktok.com', 'instagram.com', 'youtube.com', 'google.com']:
        cookies[domain] = {}
        cursor.execute(
            'SELECT name, encrypted_value FROM cookies WHERE host_key LIKE ?',
            (f'%{domain}%',)
        )
        for name, encrypted in cursor.fetchall():
            try:
                decrypted = decrypt_aes_gcm(encrypted, key)
                cookies[domain][name] = decrypted
                print(f"✅ {domain} | {name} = {decrypted[:40]}...")
            except Exception as e:
                cookies[domain][name] = ''
                print(f"❌ {domain} | {name} - 復号失敗: {e}")
    
    conn.close()
    COPY_DB.unlink()
    return cookies


def save_tiktok_cookies(cookies):
    """tiktok_cookies.json 保存"""
    tk = cookies.get('tiktok.com', {})
    needed = ['sessionid', 'sessionid_ss', 's_v_web_id', 'tt_webid', 'tt_webid_v2', 'msToken']
    result = {k: tk.get(k, '') for k in needed}
    
    with open('./tiktok_cookies.json', 'w') as f:
        json.dump(result, f, indent=2)
    print(f"✅ tiktok_cookies.json 保存: {len([v for v in result.values() if v])}/{len(result)} 個取得")
    return result


def save_instagram_cookies(cookies):
    """Instagram Cookie 保存 + social_config.json 更新"""
    ig = cookies.get('instagram.com', {})
    sessionid = ig.get('sessionid', '')
    ds_user_id = ig.get('ds_user_id', '')
    csrftoken = ig.get('csrftoken', '')
    
    print(f"Instagram sessionid: {'YES' if sessionid else 'NO'}")
    print(f"Instagram ds_user_id: {ds_user_id if ds_user_id else 'NO'}")
    
    # social_config.json 更新
    with open('./social_config.json', 'r') as f:
        config = json.load(f)
    
    config['instagram']['sessionid'] = sessionid
    config['instagram']['ds_user_id'] = ds_user_id
    config['instagram']['csrftoken'] = csrftoken
    
    with open('./social_config.json', 'w') as f:
        json.dump(config, f, indent=2, ensure_ascii=False)
    print("✅ social_config.json 更新完了")


def main():
    print("🔐 Brave Cookie 復号・抽出中...\n")
    cookies = extract_cookies()
    
    print("\n" + "="*50)
    save_tiktok_cookies(cookies)
    save_instagram_cookies(cookies)
    
    print("\n" + "="*50)
    print("📝 次の作業:")
    print("1. social_config.json の Instagram username/password を設定")
    print("2. youtube_client_secret.json を Google Cloud Console から取得")
    print("3. 認証テスト実行")


if __name__ == '__main__':
    main()