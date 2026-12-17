#!/usr/bin/env python3
import sqlite3
import shutil
import os
import json
from pathlib import Path
from Crypto.Cipher import AES
import win32crypt
import base64

BRAVE_ROOT = Path(os.environ['LOCALAPPDATA']) / 'BraveSoftware' / 'Brave-Browser' / 'User Data'
COOKIE_DB = BRAVE_ROOT / 'Default' / 'Network' / 'Cookies'
LOCAL_STATE = BRAVE_ROOT / 'Local State'
COPY_DB = Path('./brave_cookies_copy.db')
shutil.copy2(COOKIE_DB, COPY_DB)

with open(LOCAL_STATE, 'r') as f:
    encrypted_key = base64.b64decode(json.load(f)['os_crypt']['encrypted_key'])
key = win32crypt.CryptUnprotectData(encrypted_key[5:], None, None, None, 0)[1]

def decrypt(val):
    if val[:3] not in (b'v10', b'v11'):
        try: return win32crypt.CryptUnprotectData(val, None, None, None, 0)[1].decode()
        except: return ''
    nonce = val[3:15]
    ct = val[15:-16]
    tag = val[-16:]
    return AES.new(key, AES.MODE_GCM, nonce=nonce).decrypt_and_verify(ct, tag).decode()

conn = sqlite3.connect(str(COPY_DB))
cursor = conn.cursor()

print("=== TikTok Session Cookies ===")
cursor.execute("SELECT host_key, name, encrypted_value FROM cookies WHERE host_key LIKE '%tiktok.com%' AND (name LIKE '%session%' OR name LIKE '%sessionid%' OR name LIKE '%msToken%')")
for row in cursor.fetchall():
    try:
        dec = decrypt(row[2])
        print(f'{row[0]} | {row[1]} = {dec[:80]}')
    except: 
        print(f'{row[0]} | {row[1]} = DECRYPT FAILED')

print("\n=== Instagram Session Cookies ===")
cursor.execute("SELECT host_key, name, encrypted_value FROM cookies WHERE host_key LIKE '%instagram.com%' AND (name LIKE '%session%' OR name LIKE '%sessionid%' OR name='ds_user_id')")
for row in cursor.fetchall():
    try:
        dec = decrypt(row[2])
        print(f'{row[0]} | {row[1]} = {dec[:80]}')
    except: 
        print(f'{row[0]} | {row[1]} = DECRYPT FAILED')

conn.close()
COPY_DB.unlink()