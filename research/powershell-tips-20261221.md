# PowerShell 小技メモ（2026-12-21）

## よく使う

- Get-ChildItem（ls）
- Select-String（grep）
- Measure-Object
- Get-Content -Tail 20
- Get-Date -Format "yyyy-MM-dd HH:mm:ss"

## 文字化け対策

- ファイルは UTF-8
- コンソール出力が化けるときは [Console]::OutputEncoding = [Text.Encoding]::UTF8
- Python は sys.stdout.reconfigure(encoding="utf-8")

## 注意

- バッククォートはエスケープ（`a → 制御文字になることがある）
- 長いコマンドはスクリプトファイルにする
- git は index.lock に注意
