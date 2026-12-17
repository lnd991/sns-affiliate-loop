#!/usr/bin/env python3
"""
Free AI Unified Client - 画像/動画/音声/テキストを統一インターフェースで利用
Usage:
    python free_ai.py chat "question"          # テキストチャット
    python free_ai.py image "prompt"           # 画像生成
    python free_ai.py transcribe audio.mp3     # 音声文字起こし
    python free_ai.py vision image.png         # 画像理解
    python free_ai.py tts "text"               # 音声合成
    python free_ai.py video "prompt"           # 動画生成 (NovAIのみ)
    python free_ai.py models                   # モデル一覧
    python free_ai.py usage                    # 使用回数
"""

import os
import sys
import json
import base64
import time
import argparse
from pathlib import Path
from typing import Optional, List, Dict, Any, Tuple

import requests
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(override=True)

OUTPUT_BASE = Path("./outputs")


def _b64_data_url(path_or_url: str) -> str:
    """画像ファイル/URLを data URL (base64) に変換"""
    if path_or_url.startswith(("http://", "https://")):
        headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
        r = requests.get(path_or_url, headers=headers, timeout=30)
        if r.status_code != 200:
            raise RuntimeError(f"画像ダウンロード失敗: HTTP {r.status_code}")
        data = r.content
        mime = r.headers.get("Content-Type", "image/png")
        if ";" in mime:
            mime = mime.split(";")[0]
    else:
        p = Path(path_or_url)
        if not p.exists():
            raise FileNotFoundError(f"画像が見つかりません: {path_or_url}")
        data = p.read_bytes()
        ext = p.suffix.lower().lstrip(".") or "png"
        mime = "image/jpeg" if ext in ("jpg", "jpeg") else f"image/{ext}"
    b64 = base64.b64encode(data).decode()
    return f"data:{mime};base64,{b64}"


class FreeAIClient:
    """無料AI API統一クライアント（動作確認済みプロバイダーのみ実装）"""

    def __init__(self):
        self._usage: Dict[str, int] = {}
        self._init_clients()

    def _init_clients(self):
        # Groq - 高速チャット・Whisper文字起こし（動作確認済み）
        self.groq = None
        if os.getenv("GROQ_API_KEY"):
            self.groq = OpenAI(
                base_url="https://api.groq.com/openai/v1",
                api_key=os.getenv("GROQ_API_KEY"),
                timeout=60.0,
            )

        # Google AI Studio - Gemini（チャット・画像理解 動作確認済み）
        self.google = None
        if os.getenv("GOOGLE_API_KEY"):
            self.google = OpenAI(
                base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
                api_key=os.getenv("GOOGLE_API_KEY"),
                timeout=60.0,
            )

        # OpenRouter - チャットフォールバック（動作確認済み）
        self.openrouter = None
        if os.getenv("OPENROUTER_API_KEY"):
            self.openrouter = OpenAI(
                base_url="https://openrouter.ai/api/v1",
                api_key=os.getenv("OPENROUTER_API_KEY"),
                timeout=60.0,
                default_headers={"HTTP-Referer": "https://localhost", "X-Title": "free-ai-cli"},
            )

        # NovAI - モデル一覧のみ動作（生成は401）
        self.novai = None
        if os.getenv("NOVAI_API_KEY"):
            self.novai = OpenAI(
                base_url="https://aiapi-pro.com/v1",
                api_key=os.getenv("NOVAI_API_KEY"),
                timeout=120.0,
            )

        # Z.AI - GLM系列（OpenAI互換は403、Anthropic互換で動作）
        self.zai = None
        if os.getenv("ZAI_API_KEY"):
            self.zai = OpenAI(
                base_url="https://api.z.ai/api/v1",
                api_key=os.getenv("ZAI_API_KEY"),
                timeout=60.0,
            )
            # Anthropic互換エンドポイント用
            self.zai_anthropic_url = "https://api.z.ai/api/anthropic/v1/messages"

        # Cloudflare Workers AI - Token無効、取得し次第有効化
        self.cloudflare = None
        if os.getenv("CLOUDFLARE_API_KEY") and os.getenv("CLOUDFLARE_ACCOUNT_ID"):
            self.cloudflare = OpenAI(
                base_url=f"https://api.cloudflare.com/client/v4/accounts/{os.getenv('CLOUDFLARE_ACCOUNT_ID')}/ai/v1",
                api_key=os.getenv("CLOUDFLARE_API_KEY"),
                timeout=120.0,
            )

        # Agnes AI - 動画・画像・チャット（動作確認済み）
        self.agnes = None
        if os.getenv("AGNES_API_KEY"):
            self.agnes = OpenAI(
                base_url="https://apihub.agnes-ai.com/v1",
                api_key=os.getenv("AGNES_API_KEY"),
                timeout=120.0,
            )

        # NVIDIA NIM - hosted NIM API (OpenAI互換, base_url=https://integrate.api.nvidia.com/v1)
        self.nim = None
        if os.getenv("NVIDIA_API_KEY"):
            self.nim = OpenAI(
                base_url="https://integrate.api.nvidia.com/v1",
                api_key=os.getenv("NVIDIA_API_KEY"),
                timeout=120.0,
            )

        # キーレスプロバイダー
        self.pollinations_key = os.getenv("POLLINATIONS_API_KEY", "")
        self.aihorde_key = os.getenv("AI_HORDE_API_KEY", "")
        self.aihorde_base = "https://aihorde.net/api/v2"

    KNOWN_PROVIDERS = {
        "groq", "google", "agnes", "openrouter", "zai",
        "novai", "nim", "cloudflare", "pollinations", "aihorde",
    }

    @classmethod
    def _resolve_model(cls, model: Optional[str], chain_def: List[Tuple[str, str]]) -> List[Tuple[str, str]]:
        """model指定を (provider, model_id) のチェーンに変換する。

        受け付ける形式（上から優先）:
          - None / "auto"            : 既定チェーン全体
          - プロバイダー名            : そのプロバイダーの既定モデル
          - チェーン内のモデルID      : そのモデルのプロバイダー
          - "provider:model_id"      : 明示指定（形式自由・最優先）
          - "provider/model_id"      : 先頭が既知プロバイダーなら明示指定
          - "vendor/model_id"（未知） : NIM (NVIDIA hosted catalog) とみなす
        例:
          "nim:moonshotai/kimi-k3.1-pro"
          "openrouter:z-ai/glm-4.5-air:free"
          "moonshotai/kimi-k3.1-pro"   -> NIM
        """
        if model is None or model == "auto":
            return list(chain_def)

        model_map = dict(chain_def)
        # 1) プロバイダー名 -> その既定モデル
        if model in model_map:
            return [(model, model_map[model])]
        # 2) チェーン内のモデルID
        for provider, mid in chain_def:
            if model == mid:
                return [(provider, mid)]
        # 3) "provider:model_id" 明示指定（最初の : で分割）
        if ":" in model:
            head, rest = model.split(":", 1)
            if head in cls.KNOWN_PROVIDERS and rest:
                return [(head, rest)]
        # 4) "provider/model_id"（先頭が既知プロバイダー）
        if "/" in model:
            head, rest = model.split("/", 1)
            if head in cls.KNOWN_PROVIDERS and rest:
                return [(head, rest)]
            # 5) 未知の "vendor/model_id" は NIM のカタログとみなす
            return [("nim", model)]

        raise ValueError(
            f"不明なモデル指定: {model}（'provider:model_id' 形式でも指定できます）"
        )

    # ===================== チャット =====================

    CHAT_CHAIN = [
        ("groq", "openai/gpt-oss-20b"),
        ("google", "gemini-3.8-flash"),
        ("agnes", "agnes-2.5-flash"),
        ("openrouter", "z-ai/glm-4.5-air:free"),
        ("zai", "glm-4.5-flash"),
        ("nim", "minimaxai/minimax-m3.1-flash"),
    ]

    def chat(
        self,
        message: str,
        model: str = "auto",
        system: Optional[str] = None,
        temperature: float = 0.7,
        max_tokens: int = 4096,
    ) -> str:
        """テキストチャット（Groq → Google → OpenRouter → Z.AI → NIM の順でフォールバック）"""
        messages = []
        if system:
            messages.append({"role": "system", "content": system})
        messages.append({"role": "user", "content": message})

        chain = self._resolve_model(model, self.CHAT_CHAIN)

        last_error = None
        for provider, model_id in chain:
            client = getattr(self, provider, None)
            if not client:
                continue
            try:
                print(f"💬 [{provider}] {model_id} で応答中...")
                if provider == "zai" and hasattr(self, 'zai_anthropic_url'):
                    # Z.AI は Anthropic互換エンドポイントで動作
                    resp = self._chat_zai_anthropic(model_id, messages, temperature, max_tokens)
                else:
                    resp = client.chat.completions.create(
                        model=model_id,
                        messages=messages,
                        temperature=temperature,
                        max_tokens=max_tokens,
                    )
                    resp = resp.choices[0].message.content
                self._bump(provider)
                return resp
            except Exception as e:
                last_error = e
                print(f"⚠️  {provider} 失敗: {str(e)[:120]}")
                continue
        raise RuntimeError(f"すべてのチャットプロバイダーで失敗: {last_error}")

    def _chat_zai_anthropic(self, model_id: str, messages: List[Dict], temperature: float, max_tokens: int) -> str:
        """Z.AI Anthropic互換エンドポイントでチャット"""
        zai_key = os.getenv("ZAI_API_KEY")
        # systemメッセージを抽出
        system_prompt = None
        user_messages = []
        for m in messages:
            if m["role"] == "system":
                system_prompt = m["content"]
            else:
                user_messages.append(m)

        payload = {
            "model": model_id,
            "max_tokens": max_tokens,
            "temperature": temperature,
            "messages": user_messages,
        }
        if system_prompt:
            payload["system"] = system_prompt

        r = requests.post(
            self.zai_anthropic_url,
            headers={
                "Authorization": f"Bearer {zai_key}",
                "Content-Type": "application/json",
                "anthropic-version": "2023-06-01"
            },
            json=payload,
            timeout=60,
        )
        if r.status_code != 200:
            raise RuntimeError(f"Z.AI Anthropic chat失敗: HTTP {r.status_code} {r.text[:200]}")
        data = r.json()
        # content は thinking / text など複数ブロックの配列。text ブロックだけを連結する
        text = "".join(
            b.get("text", "") for b in data.get("content", []) if b.get("type") == "text"
        )
        if not text:
            raise RuntimeError(f"Z.AI 応答に text ブロックなし: {str(data)[:200]}")
        self._bump("zai")
        return text

    def chat_stream(self, message: str, model: str = "auto", system: Optional[str] = None) -> str:
        """ストリーミングチャット（Groq → Google → OpenRouter）"""
        messages = []
        if system:
            messages.append({"role": "system", "content": system})
        messages.append({"role": "user", "content": message})

        chain = self._resolve_model(model, self.CHAT_CHAIN)

        last_error = None
        for provider, model_id in chain:
            client = getattr(self, provider, None)
            if not client:
                continue
            try:
                print(f"💬 [{provider}] {model_id} ストリーミング...")
                stream = client.chat.completions.create(
                    model=model_id,
                    messages=messages,
                    temperature=0.7,
                    max_tokens=4096,
                    stream=True,
                )
                full = ""
                for chunk in stream:
                    if chunk.choices and chunk.choices[0].delta.content:
                        c = chunk.choices[0].delta.content
                        print(c, end="", flush=True)
                        full += c
                print()
                self._bump(provider)
                return full
            except Exception as e:
                last_error = e
                print(f"\n⚠️  {provider} 失敗: {str(e)[:120]}")
                continue
        raise RuntimeError(f"すべてのチャットプロバイダーで失敗: {last_error}")

    # ===================== 画像生成 =====================

    def generate_image(
        self,
        prompt: str,
        size: str = "1024x1024",
        model: str = "auto",
        n: int = 1,
        save_dir: str = "./outputs/images",
    ) -> List[str]:
        """
        画像生成（Pollinations.ai → AI Horde → Cloudflare → NovAI の順でフォールバック）
        Returns: 保存したファイルパスのリスト
        """
        out_dir = Path(save_dir)
        out_dir.mkdir(parents=True, exist_ok=True)
        w, h = map(int, size.split("x"))

        providers = []
        if model in ("auto", "pollinations"):
            providers.append("pollinations")
        if model in ("auto", "agnes") and self.agnes:
            providers.append("agnes")
        if model in ("auto", "cloudflare") and self.cloudflare:
            providers.append("cloudflare")
        if model in ("auto", "aihorde") and self.aihorde_key:
            providers.append("aihorde")
        if model in ("auto", "novai") and self.novai:
            providers.append("novai")
        if not providers:
            providers = ["pollinations"]

        last_error = None
        for provider in providers:
            try:
                print(f"🎨 [{provider}] 生成中...")
                if provider == "pollinations":
                    paths = self._image_pollinations(prompt, w, h, n, out_dir)
                elif provider == "agnes":
                    paths = self._image_agnes(prompt, size, n, out_dir)
                elif provider == "cloudflare":
                    paths = self._image_cloudflare(prompt, w, h, n, out_dir)
                elif provider == "aihorde":
                    paths = self._image_aihorde(prompt, w, h, n, out_dir)
                elif provider == "novai":
                    paths = self._image_novai(prompt, size, n, out_dir)
                else:
                    continue
                self._bump(provider)
                print(f"✅ 完了: {paths[0]}")
                return paths
            except Exception as e:
                last_error = e
                print(f"⚠️  {provider} 失敗: {str(e)[:150]}")
                continue
        raise RuntimeError(f"すべての画像生成プロバイダーで失敗: {last_error}")

    def _image_pollinations(self, prompt: str, w: int, h: int, n: int, out_dir: Path) -> List[str]:
        """Pollinations.ai - キー不要・FLUX品質（無料枠: 1枚/45秒 per IP）"""
        paths = []
        for i in range(n):
            url = (
                "https://image.pollinations.ai/prompt/"
                + requests.utils.quote(prompt)
                + f"?width={w}&height={h}&model=flux&nologo=true"
            )
            if self.pollinations_key:
                url += f"&token={self.pollinations_key}"
            r = requests.get(url, timeout=90)
            if r.status_code != 200:
                raise RuntimeError(f"HTTP {r.status_code}: {r.text[:120]}")
            path = out_dir / f"pollinations_{int(time.time())}_{i}.jpg"
            path.write_bytes(r.content)
            paths.append(str(path))
            if i < n - 1:
                time.sleep(45)  # 無料レート制限
        return paths

    def _image_aihorde(self, prompt: str, w: int, h: int, n: int, out_dir: Path) -> List[str]:
        """AI Horde - SD/SDXL（kudos節約: 最大512x512・1枚）"""
        # kudos要求を避けるため解像度制限
        if w > 512 or h > 512:
            w = h = 512
        payload = {
            "prompt": prompt,
            "params": {
                "width": w, "height": h,
                "n": 1, "steps": 25, "cfg_scale": 7,
                "sampler_name": "k_euler_a",
            },
        }
        headers = {"apikey": self.aihorde_key, "Content-Type": "application/json",
                   "Client-Agent": "free-ai-cli:1.0:unknown"}
        r = requests.post(f"{self.aihorde_base}/generate/async",
                          headers=headers, json=payload, timeout=30)
        if r.status_code not in (200, 202):
            raise RuntimeError(f"HTTP {r.status_code}: {r.text[:150]}")
        job_id = r.json()["id"]
        print(f"   キュー投入: {job_id} - 完了待機中（最大3分）...")

        deadline = time.time() + 180
        while time.time() < deadline:
            time.sleep(5)
            c = requests.get(f"{self.aihorde_base}/generate/check/{job_id}",
                             headers=headers, timeout=10)
            if c.status_code == 404:
                raise RuntimeError("ジョブが見つかりません（フォールトした可能性）")
            if c.status_code != 200:
                continue
            if c.json().get("done"):
                break
        else:
            raise RuntimeError("タイムアウト: キューが混み合っています")

        s = requests.get(f"{self.aihorde_base}/generate/status/{job_id}",
                         headers=headers, timeout=15)
        if s.status_code != 200:
            raise RuntimeError(f"結果取得失敗: HTTP {s.status_code}")
        gens = s.json().get("generations", [])
        if not gens:
            raise RuntimeError("生成結果が空です（censored/フォールトの可能性）")

        paths = []
        for i, gen in enumerate(gens):
            img = gen.get("img") or ""
            img_data: Optional[bytes] = None
            if img.startswith("data:"):  # base64埋め込み
                img_data = base64.b64decode(img.split(",", 1)[1])
            elif img.startswith(("http://", "https://")):
                ir = requests.get(img, timeout=30)
                if ir.status_code == 200:
                    img_data = ir.content
            if img_data:
                path = out_dir / f"aihorde_{job_id[:8]}_{i}.webp"
                path.write_bytes(img_data)
                paths.append(str(path))
        if not paths:
            raise RuntimeError("画像データ取得失敗")
        return paths

    def _image_cloudflare(self, prompt: str, w: int, h: int, n: int, out_dir: Path) -> List[str]:
        """Cloudflare Workers AI - FLUX（Token有効時のみ）"""
        resp = self.cloudflare.images.generate(
            model="@cf/black-forest-labs/flux-2-dev",
            prompt=prompt, size=f"{w}x{h}", n=n, response_format="url",
        )
        paths = []
        for i, d in enumerate(resp.data):
            r = requests.get(d.url, timeout=60)
            if r.status_code != 200:
                continue
            path = out_dir / f"cloudflare_{int(time.time())}_{i}.png"
            path.write_bytes(r.content)
            paths.append(str(path))
        if not paths:
            raise RuntimeError("画像ダウンロード失敗")
        return paths

    def _image_novai(self, prompt: str, size: str, n: int, out_dir: Path) -> List[str]:
        """NovAI - CogView-3-Flash（有料プラン必要、通常401）"""
        resp = self.novai.images.generate(
            model="cogview-3-flash", prompt=prompt, size=size,
            n=n, response_format="url",
        )
        paths = []
        for i, d in enumerate(resp.data):
            r = requests.get(d.url, timeout=60)
            if r.status_code != 200:
                continue
            path = out_dir / f"novai_{int(time.time())}_{i}.png"
            path.write_bytes(r.content)
            paths.append(str(path))
        if not paths:
            raise RuntimeError("画像ダウンロード失敗")
        return paths

    def _image_agnes(self, prompt: str, size: str, n: int, out_dir: Path) -> List[str]:
        """Agnes AI - 高品質画像生成"""
        paths = []
        for i in range(n):
            resp = self.agnes.images.generate(
                model="agnes-image-2.1-flash",
                prompt=prompt,
                size=size,
                n=1,
                response_format="url",
            )
            url = resp.data[0].url
            r = requests.get(url, timeout=60)
            if r.status_code != 200:
                continue
            path = out_dir / f"agnes_{int(time.time())}_{i}.png"
            path.write_bytes(r.content)
            paths.append(str(path))
        if not paths:
            raise RuntimeError("画像ダウンロード失敗")
        return paths

    # ===================== 動画生成 =====================

    def generate_video(
        self,
        prompt: str,
        model: str = "auto",
        save_dir: str = "./outputs/videos",
        seconds: int = 5,
    ) -> str:
        """
        動画生成（Agnes AI / NovAI - 自動フォールバック）
        Agnes: 非同期タスク作成 → ポーリング → ダウンロード
        """
        out_dir = Path(save_dir)
        out_dir.mkdir(parents=True, exist_ok=True)

        providers = []
        if model in ("auto", "agnes") and self.agnes:
            providers.append("agnes")
        if model in ("auto", "novai") and self.novai:
            providers.append("novai")
        if not providers:
            raise RuntimeError("動画生成プロバイダーが利用できません (Agnes/NovAI キー必要)")

        last_error = None
        for provider in providers:
            try:
                if provider == "agnes":
                    return self._video_agnes(prompt, seconds, out_dir)
                elif provider == "novai":
                    return self._video_novai(prompt, out_dir)
            except Exception as e:
                last_error = e
                print(f"⚠️  {provider} 失敗: {str(e)[:150]}")
                continue
        raise RuntimeError(f"すべての動画生成プロバイダーで失敗: {last_error}")

    def _video_agnes(self, prompt: str, seconds: int, out_dir: Path, max_retries: int = 3) -> str:
        """Agnes AI - 非同期動画生成（キュー待ち・リトライ対応）"""
        agnes_key = os.getenv("AGNES_API_KEY")
        headers = {"Authorization": f"Bearer {agnes_key}", "Content-Type": "application/json"}

        for attempt in range(max_retries):
            if attempt > 0:
                wait_time = min(30 * (2 ** (attempt - 1)), 120)  # 指数バックオフ: 30s, 60s, 120s
                print(f"   ⏳ キュー混雑のため {wait_time}秒待機後、リトライ ({attempt + 1}/{max_retries})...")
                time.sleep(wait_time)

            print(f"🎬 [agnes] agnes-video-2.5-flash で動画生成中... ({seconds}秒)")
            # タスク作成
            r = requests.post(
                "https://apihub.agnes-ai.com/v1/videos",
                headers=headers,
                json={
                    "model": "agnes-video-2.5-flash",
                    "prompt": prompt,
                    "mode": "text",
                    "seconds": seconds,
                },
                timeout=30,
            )
            if r.status_code == 503:
                if attempt < max_retries - 1:
                    print(f"⚠️  キュー満杯 (503) - リトライします")
                    continue
                raise RuntimeError(f"キューが満杯です (503): {r.text[:200]}")
            if r.status_code != 200:
                raise RuntimeError(f"タスク作成失敗: HTTP {r.status_code} {r.text[:200]}")

            task_data = r.json()
            video_id = task_data.get("video_id") or task_data.get("id") or task_data.get("task_id")
            if not video_id:
                raise RuntimeError(f"video_id が取得できません: {task_data}")

            print(f"   タスク作成: {video_id} - 完了待機中（最大10分）...")

            # ポーリング
            deadline = time.time() + 600
            while time.time() < deadline:
                time.sleep(5)
                pr = requests.get(
                    f"https://apihub.agnes-ai.com/agnesapi",
                    params={"video_id": video_id},
                    headers={"Authorization": f"Bearer {agnes_key}"},
                    timeout=15,
                )
                if pr.status_code != 200:
                    continue
                pdata = pr.json()
                status = pdata.get("status") or pdata.get("state")
                if status in ("completed", "finished", "success"):
                    video_url = pdata.get("video_url") or pdata.get("url") or pdata.get("download_url")
                    if not video_url:
                        raise RuntimeError(f"動画URLが見つかりません: {pdata}")
                    break
                elif status in ("failed", "error"):
                    err = pdata.get('error', 'unknown')
                    if "queue" in str(err).lower() and attempt < max_retries - 1:
                        print(f"⚠️  生成失敗 (queue関連) - リトライします: {err}")
                        break  # 外側のリトループへ
                    raise RuntimeError(f"動画生成失敗: {err}")
                print(f"   状態: {status} - 待機中...")
            else:
                raise RuntimeError("タイムアウト: 動画生成キューが混み合っています")

            # 動画ダウンロード
            print(f"   動画ダウンロード中...")
            vr = requests.get(video_url, timeout=300)
            if vr.status_code != 200:
                raise RuntimeError(f"動画ダウンロード失敗: HTTP {vr.status_code}")

            path = out_dir / f"agnes_video_{int(time.time())}.mp4"
            path.write_bytes(vr.content)
            self._bump("agnes")
            print(f"✅ 完了: {path}")
            return str(path)

        raise RuntimeError(f"最大リトライ回数 ({max_retries}) に達しました")

    def _video_novai(self, prompt: str, out_dir: Path) -> str:
        """NovAI - CogVideoX-Flash（有料プラン必要）"""
        print("🎬 [novai] cogvideox-flash で生成中...")
        resp = self.novai.images.generate(
            model="cogvideox-flash", prompt=prompt,
            size="512x512", n=1, response_format="url",
        )
        url = resp.data[0].url
        r = requests.get(url, timeout=300)
        if r.status_code != 200:
            raise RuntimeError(f"動画ダウンロード失敗: HTTP {r.status_code}")
        path = out_dir / f"novai_video_{int(time.time())}.mp4"
        path.write_bytes(r.content)
        self._bump("novai")
        print(f"✅ 完了: {path}")
        return str(path)

    # ===================== 音声文字起こし =====================

    def transcribe(
        self,
        audio_path: str,
        model: str = "whisper-large-v3-turbo",
        language: Optional[str] = None,
        response_format: str = "text",
    ):
        """音声文字起こし（Groq Whisper - 動作確認済み・最速）"""
        if not self.groq:
            raise RuntimeError("Groq APIキーが設定されていません")
        path = Path(audio_path)
        if not path.exists():
            raise FileNotFoundError(f"音声ファイルが見つかりません: {audio_path}")
        print(f"🎙️ [groq] {model} で文字起こし中... ({path.stat().st_size / 1048576:.1f} MB)")
        with open(path, "rb") as f:
            resp = self.groq.audio.transcriptions.create(
                model=model, file=f, language=language,
                response_format=response_format, temperature=0.0,
            )
        self._bump("groq")
        if response_format == "text":
            return str(resp)
        if hasattr(resp, "model_dump"):
            return resp.model_dump()
        return json.loads(str(resp))

    def save_srt(self, audio_path: str, model: str = "whisper-large-v3-turbo",
                 language: Optional[str] = None, output_path: Optional[str] = None) -> str:
        """SRT字幕ファイル作成"""
        result = self.transcribe(audio_path, model, language, response_format="verbose_json")
        segments = result.get("segments", []) if isinstance(result, dict) else []
        if not segments:
            raise RuntimeError("セグメント情報が取得できませんでした")
        if not output_path:
            output_path = str(Path(audio_path).with_suffix(".srt"))

        def fmt(t: float) -> str:
            hh = int(t // 3600)
            mm = int((t % 3600) // 60)
            ss = int(t % 60)
            ms = int((t - int(t)) * 1000)
            return f"{hh:02d}:{mm:02d}:{ss:02d},{ms:03d}"

        with open(output_path, "w", encoding="utf-8") as f:
            for i, seg in enumerate(segments, 1):
                f.write(f"{i}\n{fmt(seg['start'])} --> {fmt(seg['end'])}\n{seg['text'].strip()}\n\n")
        print(f"📝 SRT保存: {output_path}")
        return output_path

    # ===================== 画像理解 =====================

    VISION_CHAIN = [
        ("google", "gemini-3.8-flash"),      # 動作確認済み（base64 data URL対応）
        ("openrouter", "z-ai/glm-4.5-air:free"),
        ("zai", "glm-4.6v-flash"),
        ("novai", "glm-4.6v-flash"),
        ("nim", "minimaxai/minimax-m3.1-flash"),
    ]

    def vision(self, image_path_or_url: str, prompt: str = "この画像を詳しく説明してください",
               model: str = "auto") -> str:
        """画像理解（Google Gemini → OpenRouter → Z.AI (Anthropic) → NovAI → NIM）"""
        image_url = _b64_data_url(image_path_or_url)

        chain = self._resolve_model(model, self.VISION_CHAIN)

        last_error = None
        for provider, model_id in chain:
            client = getattr(self, provider, None)
            if not client:
                continue
            try:
                print(f"👁️ [{provider}] {model_id} で画像解析中...")
                if provider == "zai" and hasattr(self, 'zai_anthropic_url'):
                    # Z.AI は Anthropic互換エンドポイントでビジョン対応
                    return self._vision_zai_anthropic(model_id, prompt, image_url)
                resp = client.chat.completions.create(
                    model=model_id,
                    messages=[{
                        "role": "user",
                        "content": [
                            {"type": "text", "text": prompt},
                            {"type": "image_url", "image_url": {"url": image_url}},
                        ],
                    }],
                    max_tokens=2048,
                )
                self._bump(provider)
                return resp.choices[0].message.content
            except Exception as e:
                last_error = e
                print(f"⚠️  {provider} 失敗: {str(e)[:120]}")
                continue
        raise RuntimeError(f"すべてのビジョンプロバイダーで失敗: {last_error}")

    def _vision_zai_anthropic(self, model_id: str, prompt: str, image_url: str) -> str:
        """Z.AI Anthropic互換エンドポイントで画像理解"""
        zai_key = os.getenv("ZAI_API_KEY")
        payload = {
            "model": model_id,
            "max_tokens": 2048,
            "messages": [{
                "role": "user",
                "content": [
                    {"type": "text", "text": prompt},
                    {"type": "image", "source": {
                        "type": "base64",
                        "media_type": image_url.split(";")[0].split(":")[1],
                        "data": image_url.split(",", 1)[1]
                    }}
                ]
            }]
        }
        r = requests.post(
            self.zai_anthropic_url,
            headers={
                "Authorization": f"Bearer {zai_key}",
                "Content-Type": "application/json",
                "anthropic-version": "2023-06-01"
            },
            json=payload,
            timeout=60,
        )
        if r.status_code != 200:
            raise RuntimeError(f"Z.AI Anthropic vision失敗: HTTP {r.status_code} {r.text[:200]}")
        data = r.json()
        self._bump("zai")
        return data["content"][0]["text"]

    # ===================== 音声合成 (TTS) =====================

    def tts(self, text: str, voice: str = "alloy", save_path: Optional[str] = None) -> str:
        """音声合成（Pollinations.ai OpenAI互換API - キーで無制限化）"""
        if not save_path:
            save_path = str(OUTPUT_BASE / "audio" / f"tts_{int(time.time())}.mp3")
        Path(save_path).parent.mkdir(parents=True, exist_ok=True)

        # 1. OpenAI互換エンドポイントで試行（APIキー対応）
        if self.pollinations_key:
            try:
                print("🔊 [pollinations] TTS 生成中 (OpenAI互換)...")
                r = requests.post(
                    "https://text.pollinations.ai/openai/v1/audio/speech",
                    headers={"Authorization": f"Bearer {self.pollinations_key}",
                             "Content-Type": "application/json"},
                    json={
                        "model": "tts-1",
                        "input": text,
                        "voice": voice,
                        "response_format": "mp3"
                    },
                    timeout=60,
                )
                ct = r.headers.get("Content-Type", "")
                if r.status_code == 200 and "audio" in ct:
                    Path(save_path).write_bytes(r.content)
                    self._bump("pollinations")
                    print(f"✅ 完了: {save_path}")
                    return save_path
                elif r.status_code != 402:  # 402以外のエラーならフォールバックしない
                    print(f"⚠️  OpenAI互換TTS失敗: HTTP {r.status_code} {r.text[:120]}")
            except Exception as e:
                print(f"⚠️  OpenAI互換TTSエラー: {e}")

        # 2. フォールバック: 直接エンドポイント（レート制限あり）
        url = (
            "https://text.pollinations.ai/tts/"
            + requests.utils.quote(text)
            + f"?format=mp3&voice={voice}"
        )
        if self.pollinations_key:
            url += f"&token={self.pollinations_key}"
        print("🔊 [pollinations] TTS 生成中 (直接)...")
        r = requests.get(url, timeout=60)
        ct = r.headers.get("Content-Type", "")
        if r.status_code == 200 and "audio" in ct:
            Path(save_path).write_bytes(r.content)
            self._bump("pollinations")
            print(f"✅ 完了: {save_path}")
            return save_path
        raise RuntimeError(f"TTS失敗: HTTP {r.status_code} {r.text[:120]}")

    # ===================== ユーティリティ =====================

    def _bump(self, provider: str):
        self._usage[provider] = self._usage.get(provider, 0) + 1

    def usage(self) -> Dict[str, int]:
        return dict(self._usage)

    def reset_usage(self):
        self._usage = {}

    def list_models(self) -> Dict[str, List[str]]:
        return {
            "groq": ["openai/gpt-oss-20b", "openai/gpt-oss-120b", "qwen/qwen3.8-27b",
                     "whisper-large-v3", "whisper-large-v3-turbo"],
            "google": ["gemini-3.8-flash", "gemini-3.8-flash-lite", "gemini-3.7-flash",
                       "gemini-3.5-flash", "gemini-2.5-flash", "gemini-2.5-pro",
                       "gemma-4-31b-it", "gemma-4-26b-a4b-it"],
            "agnes": ["agnes-2.5-flash (チャット)", "agnes-image-2.1-flash (画像)",
                      "agnes-video-2.5-flash (動画)"],
            "openrouter": ["z-ai/glm-4.5-air:free", "google/gemma-4-31b-it:free",
                           "nvidia/nemotron-3-ultra-550b-a55b:free", "meta/muse-ember-1.1:free"],
            "zai": ["glm-4.7-flash", "glm-4.6v-flash", "glm-4.5-flash"],
            "novai": ["glm-4.7-flash", "cogview-3-flash", "cogvideox-flash (有料)"],
            "nim": ["minimaxai/minimax-m3.1-flash", "nvidia/nemotron-3-ultra-550b-a55b",
                    "google/gemma-3-4b-it", "mistralai/mistral-large-4-1t-a52b",
                    "moonshotai/kimi-k3.1-pro"],
            "cloudflare": ["@cf/black-forest-labs/flux-2-dev"],
            "pollinations": ["flux (画像)", "openai-fast (チャット)", "TTS (mp3)"],
            "aihorde": ["SD/SDXL 50+モデル (512x512まで kudos不要)"],
        }

    def status(self) -> Dict[str, bool]:
        """各プロバイダーの設定状態"""
        return {
            "groq": bool(self.groq),
            "google": bool(self.google),
            "agnes": bool(self.agnes),
            "openrouter": bool(self.openrouter),
            "zai": bool(self.zai),
            "novai": bool(self.novai),
            "nim": bool(self.nim),
            "cloudflare": bool(self.cloudflare),
            "pollinations": True,  # キー不要
            "aihorde": bool(self.aihorde_key),
        }


# ===================== CLI =====================

def main():
    parser = argparse.ArgumentParser(description="Free AI Unified CLI")
    subparsers = parser.add_subparsers(dest="command", required=True)

    p_chat = subparsers.add_parser("chat", help="テキストチャット")
    p_chat.add_argument("message")
    p_chat.add_argument("--system", help="システムプロンプト")
    p_chat.add_argument("--model", default="auto",
                        help="auto / プロバイダー名 / モデルID / provider:model（例 nim:moonshotai/kimi-k3.1-pro）")
    p_chat.add_argument("--stream", action="store_true")

    p_img = subparsers.add_parser("image", help="画像生成")
    p_img.add_argument("prompt")
    p_img.add_argument("--size", default="1024x1024")
    p_img.add_argument("--model", default="auto",
                       choices=["auto", "pollinations", "agnes", "cloudflare", "aihorde", "novai"])
    p_img.add_argument("-n", type=int, default=1)
    p_img.add_argument("-o", "--out", default="./outputs/images")

    p_vid = subparsers.add_parser("video", help="動画生成 (Agnes AI / NovAI)")
    p_vid.add_argument("prompt")
    p_vid.add_argument("--model", default="auto", choices=["auto", "agnes", "novai"])
    p_vid.add_argument("--seconds", type=int, default=5, help="動画長（秒）")

    p_tr = subparsers.add_parser("transcribe", help="音声文字起こし")
    p_tr.add_argument("audio")
    p_tr.add_argument("--model", default="whisper-large-v3-turbo",
                      choices=["whisper-large-v3", "whisper-large-v3-turbo"])
    p_tr.add_argument("--lang", help="言語コード (ja, en, 等)")
    p_tr.add_argument("--srt", action="store_true", help="SRT字幕も出力")

    p_vis = subparsers.add_parser("vision", help="画像理解")
    p_vis.add_argument("image")
    p_vis.add_argument("prompt", nargs="?", default="この画像を詳しく説明してください")
    p_vis.add_argument("--model", default="auto",
                       help="auto / プロバイダー名 / モデルID / provider:model（例 nim:minimaxai/minimax-m3.1-flash）")

    p_tts = subparsers.add_parser("tts", help="音声合成")
    p_tts.add_argument("text")
    p_tts.add_argument("--voice", default="alloy")
    p_tts.add_argument("-o", "--output")

    subparsers.add_parser("models", help="モデル一覧")
    subparsers.add_parser("usage", help="使用回数")
    subparsers.add_parser("status", help="プロバイダー設定状態")

    args = parser.parse_args()
    client = FreeAIClient()

    try:
        if args.command == "chat":
            if args.stream:
                client.chat_stream(args.message, args.model, args.system)
            else:
                print(client.chat(args.message, args.model, args.system))

        elif args.command == "image":
            for p in client.generate_image(args.prompt, args.size, args.model, args.n, args.out):
                print(p)

        elif args.command == "video":
            print(client.generate_video(args.prompt, args.model, seconds=args.seconds))

        elif args.command == "transcribe":
            text = client.transcribe(args.audio, args.model, args.lang)
            print(text if isinstance(text, str) else json.dumps(text, ensure_ascii=False, indent=2))
            if args.srt:
                client.save_srt(args.audio, args.model, args.lang)

        elif args.command == "vision":
            print(client.vision(args.image, args.prompt, args.model))

        elif args.command == "tts":
            print(client.tts(args.text, args.voice, args.output))

        elif args.command == "models":
            st = client.status()
            for provider, mlist in client.list_models().items():
                mark = "✅" if st.get(provider) else "❌"
                print(f"{mark} {provider}: {', '.join(mlist)}")

        elif args.command == "usage":
            print("📊 使用回数:")
            for k, v in client.usage().items():
                print(f"   {k}: {v}回")

        elif args.command == "status":
            print("🔌 プロバイダー設定状態:")
            for k, v in client.status().items():
                print(f"   {'✅' if v else '❌'} {k}")

    except Exception as e:
        print(f"❌ エラー: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
