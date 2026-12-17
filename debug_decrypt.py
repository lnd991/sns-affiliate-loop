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

print(f"Key length: {len(key)}")

def decrypt_debug(val, name):
    print(f"\n--- Decrypting {name} ---")
    print(f"  Raw length: {len(val)}")
    print(f"  Raw prefix: {val[:20].hex()}")
    
    if len(val) < 3:
        print("  Too short")
        return ''
    
    if val[:3] not in (b'v10', b'v11'):
        print("  Not v10/v11 format, trying DPAPI")
        try: 
            result = win32crypt.CryptUnprotectData(val, None, None, None, 0)[1].decode()
            print(f"  DPAPI success: {result[:50]}")
            return result
        except Exception as e:
            print(f"  DPAPI failed: {e}")
            return ''
    
    print("  v10/v11 format detected")
    if len(val) < 3 + 12 + 16:  # prefix + nonce + tag minimum
        print("  Too short for AES-GCM")
        return ''
    
    nonce = val[3:15]
    ct = val[15:-16]
    tag = val[-16:]
    print(f"  Nonce: {nonce.hex()}")
    print(f"  Ciphertext len: {len(ct)}")
    print(f"  Tag: {tag.hex()}")
    
    try:
        cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)
        plaintext = cipher.decrypt_and_verify(ct, tag)
        result = plaintext.decode('utf-8', errors='ignore')
        print(f"  Success: {result[:80]}")
        return result
    except Exception as e:
        print(f"  AES-GCM failed: {e}")
        return ''

conn = sqlite3.connect(str(COPY_DB))
cursor = conn.cursor()

# Check TikTok sessionid raw
cursor.execute("SELECT host_key, name, encrypted_value FROM cookies WHERE host_key LIKE '%tiktok.com%' AND name='sessionid'")
for row in cursor.fetchall():
    print(f"\n=== {row[0]} | {row[1]} ===")
    print(f"Encrypted length: {len(row[2])}")
    print(f"Encrypted hex: {row[2].hex()[:100]}")
    decrypt_debug(row[2], row[1])

# Check Instagram sessionid raw
cursor.execute("SELECT host_key, name, encrypted_value FROM cookies WHERE host_key LIKE '%instagram.com%' AND name='sessionid'")
for row in cursor.fetchall():
    print(f"\n=== {row[0]} | {row[1]} ===")
    print(f"Encrypted length: {len(row[2])}")
    print(f"Encrypted hex: {row[2].hex()[:100]}")
    decrypt_debug(row[2], row[1])

# Also check a working cookie for comparison
cursor.execute("SELECT host_key, name, encrypted_value FROM cookies WHERE host_key LIKE '%tiktok.com%' AND name='delay_guest_mode_vid'")
for row in cursor.fetchall():
    print(f"\n=== WORKING: {row[0]} | {row[1]} ===")
    print(f"Encrypted length: {len(row[2])}")
    decrypt_debug(row[2], row[1])

conn.close()
COPY_DB.unlink()