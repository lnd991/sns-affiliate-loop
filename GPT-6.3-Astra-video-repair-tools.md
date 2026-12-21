# GPT-6.3 Astra 用AI動画「そこだけ直し」ツールリスト

保存日: 2026-12-19  
保存場所: C:\Users\chi\Downloads\loop\GPT-6.3-Astra-video-repair-tools.md

## 概要
AI動画で「最後の1秒が崩れた」「字幕がズレる」「声が小さい」「BGMが欲しい」などの部分修正を行うオープンソースツール11選。合計269,213★（12/18時点、11番目は非公開）。全部作り直さずに、崩れた部分だけを修正する。

## 【最初に入れる3つ】

| No. | 名称 | 用途 | ★数 | URL |
|-----|------|------|-----|-----|
| 1 | LosslessCut | 崩れる手前まで映像を再圧縮せずに切り出し（カット位置が少し前後することも） | 47,234 | https://github.com/mifi/lossless-cut |
| 2 | Subtitle Edit | 字幕のタイミングと誤字を修正（声より一拍遅い字幕を直す） | 15,374 | https://github.com/SubtitleEdit/subtitleedit |
| 3 | Audacity | ナレーション音量調整・ノイズ低減 | 19,363 | https://github.com/audacity/audacity |

## 【用途別にあとから足す7つ】

| No. | 名称 | 用途 | ★数 | URL |
|-----|------|------|-----|-----|
| 4 | Auto-Editor | AIナレーションの間が長すぎる無音部分をまとめてカット | 6,490 | https://github.com/WyattBlue/auto-editor |
| 5 | Whisper | 録った音声から字幕のたたき台を起こす | 115,029 | https://github.com/openai/whisper |
| 6 | Audio Separator | 曲の歌声と伴奏を分離 | 1,571 | https://github.com/nomadkaraoke/python-audio-separator |
| 7 | Robust Video Matting | 人物を切り抜いて背景だけ差し替え（人物の動きはそのまま） | 9,723 | https://github.com/PeterL1n/RobustVideoMatting |
| 8 | Video2X | 解像度の低い素材を拡大・コマ補間で動きを滑らかに | 23,155 | https://github.com/k4yt3x/video2x |
| 9 | PySceneDetect | 生成動画の場面切り替え境目を自動検出 | 5,845 | https://github.com/Breakthrough/PySceneDetect |
| 10 | HandBrake | 完成動画の画質を見ながら容量を圧縮 | 25,429 | https://github.com/HandBrake/HandBrake |
| 11 | Audio Studio MCP | 音楽・BGM生成・編集（MCP経由でAIエージェントから利用） | — | https://github.com/kanaworksai-hue/audio-studio-mcp |

## 修正フローの考え方

```
映像に問題あり → 崩れた部分だけカット（LosslessCut）
字幕がズレる   → タイミング修正（Subtitle Edit）
声が小さい     → 音量調整・ノイズ除去（Audacity）
…
せっかく当たった映像は残す。生成し直すのはどうしても使えないカットだけ。
```

## 備考
- 本ファイルはCドライブに保存済み（Rドライブはシャットダウンで消えるため）。
- 前回保存済みの `GPT-6.3-Astra-repositories.md`（25リポジトリ）と `GPT-6.3-Astra-open-source-repos.md`（19リポジトリ）と合わせて参照すること。
