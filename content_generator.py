#!/usr/bin/env python3
"""
コンテンツ生成モジュール: free_ai.py をラップして各SNS向けに最適化
"""
from dataclasses import dataclass
from typing import Optional, List
from pathlib import Path
import json
import subprocess
import tempfile
import os


@dataclass
class GeneratedContent:
    """生成されたコンテンツ"""
    image_path: Optional[str] = None      # 画像ファイル
    video_path: Optional[str] = None      # 動画ファイル
    caption: str = ""                     # キャプション
    hashtags: List[str] = None            # ハッシュタグ
    title: str = ""                       # YouTube用タイトル
    description: str = ""                 # YouTube用説明文

    def __post_init__(self):
        if self.hashtags is None:
            self.hashtags = []


class ContentGenerator:
    """free_ai.py を使ってトピックから各SNS向けコンテンツを生成"""

    def __init__(self, free_ai_path: str = "free_ai.py"):
        self.free_ai = free_ai_path
        self._check_free_ai()

    def _check_free_ai(self):
        if not Path(self.free_ai).exists():
            raise FileNotFoundError(f"{self.free_ai} not found")

    def _run(self, *args) -> dict:
        """free_ai.py サブコマンド実行 → JSON出力をパース"""
        cmd = ["py", self.free_ai, *args]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        if result.returncode != 0:
            raise RuntimeError(f"free_ai.py failed: {result.stderr}")
        try:
            return json.loads(result.stdout)
        except json.JSONDecodeError:
            return {"raw": result.stdout}

    # ===== 画像生成 =====

    def generate_image(self, prompt: str, provider: str = "pollinations",
                       width: int = 1024, height: int = 1024) -> str:
        """画像生成 → 一時ファイルに保存 → パス返却"""
        with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as f:
            output = f.name
        cmd = ["py", self.free_ai, "img", prompt,
               "--provider", provider,
               "--width", str(width), "--height", str(height),
               "--output", output]
        subprocess.run(cmd, timeout=120, check=True)
        return output

    # ===== 動画生成 =====

    def generate_video(self, prompt: str, provider: str = "agnes",
                       duration: int = 5) -> str:
        """動画生成（Agnes AI） → 一時ファイルに保存"""
        with tempfile.NamedTemporaryFile(suffix=".mp4", delete=False) as f:
            output = f.name
        cmd = ["py", self.free_ai, "video", prompt,
               "--provider", provider,
               "--duration", str(duration),
               "--output", output]
        subprocess.run(cmd, timeout=300, check=True)
        return output

    # ===== テキスト生成 =====

    def generate_caption(self, topic: str, platform: str, style: str = "engaging") -> dict:
        """プラットフォーム別キャプション生成"""
        prompts = {
            "instagram": f"""
{topic}について、Instagramフィード投稿用の魅力的なキャプションを日本語で作成してください。
- 絵文字を適度に使用
- ハッシュタグ 5-10個（最後にまとめて）
- ストーリーテリング形式
- コールトゥアクション（保存/シェア/コメント促進）を含める
- 文字数 300-800字
""".strip(),
            "instagram_reels": f"""
{topic}について、Instagram Reels用のキャプションを日本語で作成してください。
- 短くインパクト重視
- 最初の1行でフック
- ハッシュタグ 10-15個
- 縦型動画向けのCTA（最後まで見て/保存して）
- 文字数 100-300字
""".strip(),
            "tiktok": f"""
{topic}について、TikTok用キャプションを日本語で作成してください。
- 最初の3秒で興味を引く
- ハッシュタグ 3-8個（トレンド系含む）
- インタラクション促進（コメントで教えて/デュエット歓迎等）
- 文字数 150字以内
""".strip(),
            "youtube": f"""
{topic}について、YouTube Shorts/動画用のタイトルと説明文を作成してください。
【タイトル】
- 40-60字、検索キーワード含む、クリック率重視
【説明文】
- 最初の2行で概要
- チャンネル登録促進
- 関連動画リンク（プレースホルダー）
- ハッシュタグ 3-5個
- 文字数 200-500字
""".strip(),
        }

        prompt = prompts.get(platform, prompts["instagram"])
        result = self._run("chat", prompt, "--provider", "groq", "--model", "openai/gpt-oss-20b")

        # レスポンスからテキスト抽出
        if isinstance(result, dict) and "choices" in result:
            text = result["choices"][0]["message"]["content"]
        else:
            text = str(result)

        return self._parse_caption(text, platform)

    def _parse_caption(self, text: str, platform: str) -> dict:
        """生成テキストからキャプション/ハッシュタグ/タイトルを分離"""
        lines = text.strip().split('\n')
        hashtags = []
        caption_lines = []
        title = ""
        description = ""

        in_hashtags = False
        for line in lines:
            line = line.strip()
            if not line:
                continue
            # ハッシュタグ行検出
            if line.startswith('#') or in_hashtags:
                in_hashtags = True
                tags = [t for t in line.split() if t.startswith('#')]
                hashtags.extend(tags)
            elif platform == "youtube" and not title and len(line) > 5:
                title = line
            elif platform == "youtube" and title and not description and len(line) > 10:
                description = line
            else:
                caption_lines.append(line)

        return {
            "caption": '\n'.join(caption_lines),
            "hashtags": hashtags,
            "title": title,
            "description": description
        }

    # ===== 統合生成 =====

    def generate_for_instagram_feed(self, topic: str) -> GeneratedContent:
        """Instagramフィード用：画像 + キャプション"""
        img_prompt = f"{topic}に関する美しい情報画像、インフォグラフィック風、明るい配色、テキスト入り、高品質"
        img = self.generate_image(img_prompt, provider="pollinations", width=1080, height=1080)
        text = self.generate_caption(topic, "instagram")
        return GeneratedContent(
            image_path=img,
            caption=text["caption"] + '\n\n' + ' '.join(text["hashtags"]),
            hashtags=text["hashtags"]
        )

    def generate_for_instagram_reels(self, topic: str) -> GeneratedContent:
        """Instagram Reels用：動画 + キャプション"""
        vid = self.generate_video(f"{topic}を1分で解説、縦型動画、字幕付き、テンポ良く", provider="agnes", duration=15)
        text = self.generate_caption(topic, "instagram_reels")
        return GeneratedContent(
            video_path=vid,
            caption=text["caption"] + '\n\n' + ' '.join(text["hashtags"]),
            hashtags=text["hashtags"]
        )

    def generate_for_tiktok(self, topic: str) -> GeneratedContent:
        """TikTok用：動画 + キャプション"""
        vid = self.generate_video(f"{topic}について面白く解説、TikTok風、高速カット、字幕、BGM", provider="agnes", duration=15)
        text = self.generate_caption(topic, "tiktok")
        return GeneratedContent(
            video_path=vid,
            caption=text["caption"] + '\n' + ' '.join(text["hashtags"]),
            hashtags=text["hashtags"]
        )

    def generate_for_youtube(self, topic: str, is_shorts: bool = True) -> GeneratedContent:
        """YouTube用：動画 + タイトル/説明文"""
        dur = 60 if is_shorts else 180
        vid = self.generate_video(f"{topic}完全ガイド、YouTube向け、構造化解説、字幕、サムネイル用シーン", provider="agnes", duration=dur)
        text = self.generate_caption(topic, "youtube")
        return GeneratedContent(
            video_path=vid,
            title=text["title"] or f"{topic}を徹底解説！【完全ガイド】",
            description=text["description"] or text["caption"],
            hashtags=text["hashtags"]
        )

    def generate_for_note(self, topic: str) -> GeneratedContent:
        """note用：記事タイトル + 本文"""
        prompt = f"""
{topic}について、noteの記事を日本語で作成してください。
【タイトル】
- 30-60字、読みたくなるタイトル
【本文】
- 導入（読者の悩み・関心に寄り添う）
- 本論（具体的な手順・ノウハウ・事例）
- まとめ（今すぐできるアクション）
- 文字数 1500-3000字
- 見出しを適切に使う
""".strip()
        result = self._run("chat", prompt, "--provider", "groq", "--model", "openai/gpt-oss-20b")
        if isinstance(result, dict) and "choices" in result:
            text = result["choices"][0]["message"]["content"]
        else:
            text = str(result)
        return self._parse_note_content(text)

    def generate_for_substack(self, topic: str) -> GeneratedContent:
        """Substack用：ニュースレタータイトル + 本文"""
        prompt = f"""
{topic}について、Substackのニュースレター記事を日本語で作成してください。
【タイトル】
- 30-60字、購読者が開きたくなるタイトル
【本文】
- 挨拶・導入（今回のテーマと価値）
- 本論（深掘り解説・実践的な情報）
- 次回予告 or CTA（購読促進・コメント促進）
- 文字数 1000-2500字
- ニュースレター向けの親しみやすい文体
""".strip()
        result = self._run("chat", prompt, "--provider", "groq", "--model", "openai/gpt-oss-20b")
        if isinstance(result, dict) and "choices" in result:
            text = result["choices"][0]["message"]["content"]
        else:
            text = str(result)
        return self._parse_note_content(text)

    def _parse_note_content(self, text: str) -> GeneratedContent:
        """note/Substack用テキストからタイトルと本文を分離"""
        lines = text.strip().split('\n')
        title = ""
        body_lines = []
        in_title = False
        in_body = False
        for line in lines:
            line = line.strip()
            if not line:
                continue
            if "タイトル" in line and ("【" in line or "[" in line):
                in_title = True
                in_body = False
                continue
            if "本文" in line and ("【" in line or "[" in line):
                in_title = False
                in_body = True
                continue
            if in_title and not title:
                title = line
            elif in_body:
                body_lines.append(line)
            elif not in_title and not in_body and not title:
                # タイトルセクション指定がない場合、最初の非空行をタイトル扱い
                title = line
        body = '\n'.join(body_lines) if body_lines else text
        return GeneratedContent(
            title=title,
            description=body,  # note/Substackは description フィールドに本文を格納
            caption=title,
        )


# ===== 簡易テスト =====

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 3:
        print("Usage: py content_generator.py <platform> <topic>")
        print("Platforms: ig-feed, ig-reels, tiktok, yt, yt-shorts, note, substack")
        sys.exit(1)

    gen = ContentGenerator()
    platform = sys.argv[1]
    topic = sys.argv[2]

    if platform == "ig-feed":
        c = gen.generate_for_instagram_feed(topic)
    elif platform == "ig-reels":
        c = gen.generate_for_instagram_reels(topic)
    elif platform == "tiktok":
        c = gen.generate_for_tiktok(topic)
    elif platform == "yt":
        c = gen.generate_for_youtube(topic, is_shorts=False)
    elif platform == "yt-shorts":
        c = gen.generate_for_youtube(topic, is_shorts=True)
    elif platform == "note":
        c = gen.generate_for_note(topic)
    elif platform == "substack":
        c = gen.generate_for_substack(topic)
    else:
        print(f"Unknown: {platform}")
        sys.exit(1)

    print(f"Image: {c.image_path}")
    print(f"Video: {c.video_path}")
    print(f"Caption: {c.caption[:100]}...")
    print(f"Hashtags: {c.hashtags}")
    print(f"Title: {c.title}")
    print(f"Desc: {c.description[:100]}...")