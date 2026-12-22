# VoiceStudio 評価メモ（2026-12-23）

- リポジトリ: https://github.com/debpalash/VoiceStudio
- 結論: **導入は保留**（2026-12-23 ユーザー判断）。情報のみ記録。
- 取り扱いルール: 元サイトの文章はコピーせず要点をアレンジ。出典を明記（AGENTS.md 2026-12-21）。

## 概要

完全ローカルで動くオープンソース音声スタジオ（Electron デスクトップ＋Python バックエンド）。
音声クローニング・音声デザイン・動画ダビング・ディクテーション・文字起こし・オーディオブック作成に対応。
132.4k スター / 14.9k フォーク / 9,094 コミット時点で確認。最新リリース v0.6.2（2026-12-22）。

## 評価

**良い点**
- ローカル完結（音声データをクラウドに出さない）
- 無料・アカウント不要（Pro/Cloud は任意）
- エンジンが豊富（既定 OmniVoice＝k2-fsa、ほか数十のエンジン）
- CUDA / MLX / Vulkan（GGUF系）/ ROCm（実験的）対応。CPU でも動く
- 開発が非常に活発。API・MCP・CLI あり

**注意点**
- アプリは AGPL-3.0。**モデルの重みは別ライセンス**で、既定の OmniVoice は **CC-BY-NC（非商用）** → 商用利用前に要確認
- 声のクローンは本人の許諾が必須（規約でも禁止。パブリシティ権等の法務リスク）
- 「646言語」はエンジン依存で、品質はモデルごとに差がある
- 重い（GPU 推奨・モデルも大きい）・更新が速く仕様が変わりやすい
- 2026-12-23 時点の確認で、Windows インストーラーは未署名（SmartScreen 警告あり）。v0.6.2 で ONNX Runtime の利用統計送信のプライバシー修正あり

## 容量（公式ドキュメントより）

| 項目 | 容量 |
|---|---|
| インストーラー（Windows x64 v0.6.2） | 約169MB |
| アプリ＋Python環境＋モデル（目安） | 約10GB |
| NVIDIA GPU なし（CPU版PyTorch） | 約5GiB |
| 追加エンジン（sidecar） | 各数GB |
| OmniVoice GGUF | Q4_K_M 約659MB / Q8_0 約945MB |
| audio.cpp dots.tts（Q8） | 約3GB |
| VoxCPM2 | モデルだけで8GB級（VRAM注意） |

- 正確な数値はアプリ内 Model Catalogue がインストール前に表示する
- エンジン環境は `OMNIVOICE_ENGINES_DIR` で別ドライブへ移せる

## エンジン一覧（要点）

**TTS**: OmniVoice（既定・クローン/デザイン/反応タグ）、OmniVoice GGUF（低VRAM・CPU）、VoxCPM2（クローン＋デザイン）、CosyVoice 3（感情指示）、IndexTTS 2.5（ワンクリックsidecar・感情制御）、MOSS-TTS-v1.5（8B・sidecar）、dots.tts（2B・audio.cpp）、KittenTTS / Supertonic-3 / PocketTTS（軽量CPU・プリセット中心）、Sherpa-ONNX、Qwen3-TTS（CUDA専用）など

**ASR**: WhisperX（既定・ダビング向け）、Faster-Whisper、PyTorch Whisper（ROCm向け）、whisper.cpp（AMD/CPU）、Parakeet TDT（25言語・高速）、Moonshine（低電力）、FunASR（50+言語）、Cohere Transcribe 2 Nano（14言語）、Sherpa-ONNX（リアルタイム入力）

**効果音**: MOSS-SoundEffect v2.0（NVIDIA CUDA のみ）

## この環境（GTX 1660 Ti 6GB VRAM）でのおすすめ（導入する場合）

1. まず OmniVoice（既定）で品質確認
2. 6GB 向け本命は **OmniVoice GGUF**（量子化自動選択）
3. VoxCPM2 は避ける（CPUパスのみ）
4. ASR は Faster-Whisper の small/medium or Parakeet TDT
5. 最初は「OmniVoice GGUF＋Faster-Whisper」だけ入れて数GBで試す

## 現在の音声作成との比較（Edge TTS）

| 項目 | Edge TTS（現行） | 軽量ローカル（OmniVoice GGUF 等） |
|---|---|---|
| 日本語の自然さ | 高品質 | 未検証（エンジン次第） |
| 速度 | ほぼ瞬時 | CPUは遅い・GPUで実用 |
| 手軽さ | インストール不要 | 要ダウンロード・設定 |
| オフライン | 不可 | 可能 |
| 声の自由度 | プリセットのみ | クローン・デザイン可 |
| プライバシー | テキストが外部送信 | ローカル完結 |

- 現行構成: Edge TTS（`ja-JP-NanamiNeural` / `ja-JP-KeitaNeural`）＋コード合成BGM＋ffmpeg
- 軽量ローカルが勝るのは「オフライン・カスタマイズ・プライバシー」。日本語品質・速度・手軽さは Edge TTS が優位の見込み

## 未確認事項

- 各軽量エンジンの日本語品質（実際に聴き比べる必要あり）
- 各エンジンの正確な個別容量（Model Catalogue で確認）
- 日本語音声のライセンス（モデルごとに異なる）

## 再開するときの手順

1. Windows インストーラー（未署名・SmartScreen 注意）を C: に導入
2. 軽量エンジンだけ選択
3. 同じ日本語文章を Edge TTS と合成し聴き比べ
4. 商用利用する場合はモデルのライセンスを確認
