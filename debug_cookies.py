#!/usr/bin/env python3
import sqlite3
import shutil
import os
from pathlib import Path

BRAVE_COOKIE_DB = Path(os.environ['LOCALAPPDATA']) / 'BraveSoftware' / 'Brave-Browser' / 'User Data' / 'Default' / 'Network' / 'Cookies'
COPY_DB = Path('./brave_cookies_copy.db')
shutil.copy2(BRAVE_COOKIE_DB, COPY_DB)

conn = sqlite3.connect(str(COPY_DB))
cursor = conn.cursor()

cursor.execute('PRAGMA table_info(cookies)')
print('Schema:', cursor.fetchall())

cursor.execute('SELECT host_key, name, value, encrypted_value, is_secure, is_httponly FROM cookies WHERE host_key LIKE ? LIMIT 5', ('%tiktok.com%',))
rows = cursor.fetchall()
for row in rows:
    print('host=%s, name=%s, value_len=%d, enc_len=%d' % (row[0], row[1], len(row[2]) if row[2] else 0, len(row[3]) if row[3] else 0))

cursor.execute('SELECT name, value FROM cookies WHERE host_key LIKE ? AND value IS NOT NULL AND value != "" LIMIT 5', ('%tiktok.com%',))
rows = cursor.fetchall()
for row in rows:
    print('PLAIN: %s = %s' % (row[0], row[1][:40]))

cursor.execute('SELECT name, encrypted_value FROM cookies WHERE host_key LIKE ? AND encrypted_value IS NOT NULL AND length(encrypted_value) > 0 LIMIT 5', ('%tiktok.com%',))
rows = cursor.fetchall()
for row in rows:
    print('ENC: %s = %d bytes' % (row[0], len(row[1])))

# Also check Instagram
cursor.execute('SELECT name, value FROM cookies WHERE host_key LIKE ? AND value IS NOT NULL AND value != "" LIMIT 5', ('%instagram.com%',))
rows = cursor.fetchall()
for row in rows:
    print('IG PLAIN: %s = %s' % (row[0], row[1][:40]))

conn.close()
COPY_DB.unlink()