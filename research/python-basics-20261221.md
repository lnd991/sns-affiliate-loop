# Python 基本メモ（2026-12-21）

## よく使う

- 文字列: replace / split / f-string
- リスト: append / 内包表記
- 辞書: get / items
- ファイル: pathlib.Path の read_text / write_text（encoding="utf-8"）
- JSON: json.loads / dumps（ensure_ascii=False）

## 注意

- Windows の標準出力は cp932 のことがある → sys.stdout.reconfigure(encoding="utf-8")
- 文字列のエスケープ: バックスラッシュと引用符
- Path の結合は / 演算子

## 小さなスクリプトの作法

- 引数は sys.argv
- 出力は print(flush=True)
- 例外はログに残す

## 実行環境

- 仮想環境の python.exe を指定する（本プロジェクトは OpenMontage の .venv）
