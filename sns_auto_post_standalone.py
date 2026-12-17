#!/usr/bin/env python3
"""
SNS統合自動投稿 - スタンドアロン版
Playwright + CDP で既存のBraveブラウザ（LoopSite）を操作
実ファイルアップロード対応、executeツールの制限なし
"""

import asyncio
import json
import base64
import os
import sys
import time
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Optional, List
from playwright.async_api import async_playwright, Browser, Page, BrowserContext

# ===== 設定 =====
CDP_ENDPOINT = "http://127.0.0.1:19988"  # LoopSite CDPエンドポイント
BROWSER_ID = "loopsite"

# ===== データクラス =====
@dataclass
class PostResult:
    platform: str
    success: bool
    url: Optional[str] = None
    error: Optional[str] = None

# ===== ブラウザ操作クラス =====
class BrowserPoster:
    def __init__(self, cdp_endpoint: str = CDP_ENDPOINT):
        self.cdp_endpoint = cdp_endpoint
        self.playwright = None
        self.browser: Optional[Browser] = None
        self.context: Optional[BrowserContext] = None
        self.page: Optional[Page] = None

    async def connect(self):
        """既存のBraveブラウザにCDP接続"""
        self.playwright = await async_playwright().start()
        self.browser = await self.playwright.chromium.connect_over_cdp(self.cdp_endpoint)
        
        # 既存のコンテキストを使用
        if self.browser.contexts:
            self.context = self.browser.contexts[0]
        else:
            self.context = await self.browser.new_context()
        
        # 既存のページを使用、なければ新規作成
        if self.context.pages:
            self.page = self.context.pages[0]
        else:
            self.page = await self.context.new_page()
        
        print(f"✓ Connected to Brave via CDP ({len(self.context.pages)} pages)")

    async def close(self):
        if self.playwright:
            await self.playwright.stop()

    async def wait_for_selector(self, selector: str, timeout: float = 30) -> bool:
        try:
            await self.page.wait_for_selector(selector, timeout=timeout * 1000)
            return True
        except:
            return False

    async def click_by_text(self, texts: List[str], scope: str = None, timeout: float = 5) -> bool:
        """指定テキストを含むボタン/要素をクリック"""
        for text in texts:
            try:
                if scope:
                    locator = self.page.locator(scope).locator(f'button:has-text("{text}"), div[role="button"]:has-text("{text}"), a:has-text("{text}")').first
                else:
                    locator = self.page.locator(f'button:has-text("{text}"), div[role="button"]:has-text("{text}"), a:has-text("{text}")').first
                
                if await locator.count() > 0:
                    await locator.click(timeout=timeout * 1000)
                    await self.page.wait_for_timeout(500)
                    return True
            except:
                continue
        return False

    async def fill_editable(self, selector: str, text: str) -> bool:
        """contenteditableまたはinput/textareaにテキスト入力"""
        try:
            el = await self.page.query_selector(selector)
            if not el:
                return False
            
            await el.focus()
            # contenteditableの場合
            is_editable = await el.get_attribute("contenteditable")
            if is_editable == "true":
                await el.evaluate(f"el => el.textContent = `{text}`")
            else:
                await el.fill(text)
            await el.dispatch_event("input")
            await el.dispatch_event("change")
            await self.page.wait_for_timeout(300)
            return True
        except Exception as e:
            print(f"  fill error: {e}")
            return False

    async def wait_for_text(self, text: str, timeout: float = 30) -> bool:
        """ページ内にテキストが出現するまで待機"""
        deadline = time.time() + timeout
        while time.time() < deadline:
            content = await self.page.content()
            if text in content:
                return True
            await asyncio.sleep(0.5)
        return False

    # ===== Instagram =====
    async def open_ig_create(self) -> bool:
        await self.page.goto("https://www.instagram.com/", wait_until="networkidle")
        await self.page.wait_for_timeout(3000)
        
        # 投稿ボタン (SVG aria-label="投稿")
        try:
            btn = await self.page.query_selector('svg[aria-label="投稿"]')
            if btn:
                parent = await btn.evaluate_handle("el => el.closest('[role=\"button\"], button, a, [tabindex]')")
                await parent.click()
                await self.page.wait_for_timeout(2000)
                return True
        except:
            pass
        
        # フォールバック: テキストで検索
        return await self.click_by_text(["投稿", "作成", "新規投稿"])

    async def post_ig_feed(self, img_path: str, caption: str) -> PostResult:
        try:
            print(f"📸 Instagram Feed投稿: {img_path}")
            
            if not await self.open_ig_create():
                return PostResult("instagram_feed", False, error="create-dialog-failed")
            
            # ファイル選択 input[type=file]
            file_input = await self.page.query_selector('input[type="file"]')
            if not file_input:
                return PostResult("instagram_feed", False, error="no-file-input")
            
            await file_input.set_input_files(img_path)
            await self.page.wait_for_timeout(3000)
            
            # 次へ ×2
            for _ in range(2):
                if not await self.click_by_text(["次へ"]):
                    break
                await self.page.wait_for_timeout(3000)
            
            # キャプション入力
            await self.fill_editable('[aria-label="キャプションを追加"]', caption)
            await self.page.wait_for_timeout(1000)
            
            # シェア
            if not await self.click_by_text(["シェア"]):
                return PostResult("instagram_feed", False, error="share-button-not-found")
            
            await self.page.wait_for_timeout(3000)
            
            # 完了待機
            if await self.wait_for_text("投稿をシェアしました", 30):
                await self.click_by_text(["完了"])
                return PostResult("instagram_feed", True, url="https://www.instagram.com/")
            
            return PostResult("instagram_feed", False, error="share-timeout")
            
        except Exception as e:
            return PostResult("instagram_feed", False, error=str(e))

    async def post_ig_reels(self, vid_path: str, caption: str) -> PostResult:
        try:
            print(f"🎬 Instagram Reels投稿: {vid_path}")
            
            if not await self.open_ig_create():
                return PostResult("instagram_reels", False, error="create-dialog-failed")
            
            file_input = await self.page.query_selector('input[type="file"]')
            if not file_input:
                return PostResult("instagram_reels", False, error="no-file-input")
            
            await file_input.set_input_files(vid_path)
            await self.page.wait_for_timeout(5000)  # 動画は長め
            
            # 次へ ×3
            for _ in range(3):
                if not await self.click_by_text(["次へ"]):
                    break
                await self.page.wait_for_timeout(3000)
            
            await self.fill_editable('[aria-label="キャプションを追加"]', caption)
            await self.page.wait_for_timeout(1000)
            
            if not await self.click_by_text(["シェア"]):
                return PostResult("instagram_reels", False, error="share-button-not-found")
            
            await self.page.wait_for_timeout(5000)
            
            if await self.wait_for_text("投稿をシェアしました", 60):
                await self.click_by_text(["完了"])
                return PostResult("instagram_reels", True)
            
            return PostResult("instagram_reels", False, error="share-timeout")
            
        except Exception as e:
            return PostResult("instagram_reels", False, error=str(e))

    # ===== TikTok =====
    async def post_tiktok(self, vid_path: str, caption: str) -> PostResult:
        try:
            print(f"🎵 TikTok投稿: {vid_path}")
            
            await self.page.goto("https://www.tiktok.com/tiktokstudio/upload", wait_until="networkidle")
            await self.page.wait_for_timeout(5000)
            
            # チュートリアル閉じる
            await self.click_by_text(["閉じる", "スキップ", "続行", "OK"])
            await self.page.wait_for_timeout(1000)
            
            # ファイル選択
            file_input = await self.page.query_selector('input[type="file"]')
            if not file_input:
                return PostResult("tiktok", False, error="no-file-input")
            
            await file_input.set_input_files(vid_path)
            await self.page.wait_for_timeout(10000)  # アップロード待機
            
            # キャプション入力
            caption_selectors = [
                '[contenteditable="true"][data-placeholder*="キャプション"]',
                '[role="combobox"][aria-label*="キャプション"]',
                'div[contenteditable="true"]',
                '[data-e2e="post-video-desc"]'
            ]
            
            for sel in caption_selectors:
                if await self.fill_editable(sel, caption):
                    break
            else:
                return PostResult("tiktok", False, error="caption-input-not-found")
            
            await self.page.wait_for_timeout(2000)
            
            # 投稿ボタン
            if not await self.click_by_text(["投稿", "ポスト", "Post"]):
                return PostResult("tiktok", False, error="post-button-not-found")
            
            await self.page.wait_for_timeout(10000)
            
            # 成功判定
            if await self.wait_for_text("投稿が公開されました", 60) or \
               await self.wait_for_text("動画を管理", 10) or \
               await self.wait_for_text("公開されました", 10):
                return PostResult("tiktok", True, url="https://www.tiktok.com/")
            
            return PostResult("tiktok", False, error="post-timeout")
            
        except Exception as e:
            return PostResult("tiktok", False, error=str(e))

    # ===== YouTube =====
    async def post_youtube(self, vid_path: str, title: str, description: str = "", 
                           visibility: str = "公開", is_short: bool = False) -> PostResult:
        try:
            print(f"📺 YouTube{' Shorts' if is_short else ''}投稿: {vid_path}")
            
            await self.page.goto("https://studio.youtube.com/", wait_until="networkidle")
            await self.page.wait_for_timeout(5000)
            
            # 動画をアップロード
            if not await self.click_by_text(["動画をアップロード", "アップロード"]):
                return PostResult("youtube", False, error="upload-button-not-found")
            
            await self.page.wait_for_timeout(2000)
            
            # ファイルを選択
            if not await self.click_by_text(["ファイルを選択", "ファイル選択"]):
                return PostResult("youtube", False, error="file-select-not-found")
            
            await self.page.wait_for_timeout(2000)
            
            # ファイル入力
            file_input = await self.page.query_selector('input[type="file"]')
            if not file_input:
                return PostResult("youtube", False, error="no-file-input")
            
            await file_input.set_input_files(vid_path)
            await self.page.wait_for_timeout(15000)  # アップロード待機
            
            # タイトル入力
            title_filled = False
            for sel in ['input[aria-label*="タイトル"]', '#textbox input', 'ytcp-video-title input']:
                if await self.fill_editable(sel, title):
                    title_filled = True
                    break
            
            if not title_filled:
                return PostResult("youtube", False, error="title-input-not-found")
            
            await self.page.wait_for_timeout(1000)
            
            # 説明入力
            await self.fill_editable('textarea[aria-label*="説明"]', description)
            await self.page.wait_for_timeout(1000)
            
            # 子ども向け: いいえ
            await self.click_by_text(["いいえ、子ども向けではありません", "いいえ"])
            await self.page.wait_for_timeout(1000)
            
            # 次へ（詳細設定へ進む）
            await self.click_by_text(["次へ"])
            await self.page.wait_for_timeout(2000)
            
            # 公開設定タブ
            await self.click_by_text(["公開設定", "公開"])
            await self.page.wait_for_timeout(2000)
            
            # 公開設定選択
            vis_map = {"公開": "PUBLIC", "限定公開": "UNLISTED", "非公開": "PRIVATE"}
            vis_value = vis_map.get(visibility, "PUBLIC")
            
            # ラジオボタンで選択
            try:
                radio = await self.page.query_selector(f'tp-yt-paper-radio-button[name="{vis_value}"]')
                if radio:
                    await radio.click()
                    await self.page.wait_for_timeout(1000)
            except:
                # テキストで検索
                await self.click_by_text([visibility])
            
            await self.page.wait_for_timeout(2000)
            
            # 保存/公開
            if not await self.click_by_text(["保存", "公開", "Save", "Publish"]):
                return PostResult("youtube", False, error="save-button-not-found")
            
            await self.page.wait_for_timeout(10000)
            
            # 成功判定
            if await self.wait_for_text("保存されました", 60) or \
               await self.wait_for_text("公開されました", 10) or \
               await self.wait_for_text("動画が公開されました", 10):
                
                # URL取得試行
                url = None
                try:
                    link = await self.page.query_selector('a[href*="youtu.be"]')
                    if link:
                        url = await link.get_attribute("href")
                except:
                    pass
                
                return PostResult("youtube", True, url=url)
            
            return PostResult("youtube", False, error="save-timeout")
            
        except Exception as e:
            return PostResult("youtube", False, error=str(e))


# ===== メイン実行関数 =====
async def run_post(platform: str, file_path: str, caption: str = "", 
                   title: str = "", description: str = "") -> PostResult:
    poster = BrowserPoster()
    
    try:
        await poster.connect()
        
        if platform == "ig-feed":
            result = await poster.post_ig_feed(file_path, caption)
        elif platform == "ig-reels":
            result = await poster.post_ig_reels(file_path, caption)
        elif platform == "tiktok":
            result = await poster.post_tiktok(file_path, caption)
        elif platform in ("youtube", "youtube-shorts"):
            result = await poster.post_youtube(file_path, title or caption, description, is_short=(platform == "youtube-shorts"))
        else:
            result = PostResult(platform, False, error=f"Unknown platform: {platform}")
        
    finally:
        await poster.close()
    
    return result


# ===== CLI =====
async def main():
    if len(sys.argv) < 4:
        print("Usage: python sns_auto_post_standalone.py <platform> <file> <caption> [title] [description]")
        print("Platforms: ig-feed, ig-reels, tiktok, youtube, youtube-shorts")
        sys.exit(1)
    
    platform = sys.argv[1]
    file_path = sys.argv[2]
    caption = sys.argv[3]
    title = sys.argv[4] if len(sys.argv) > 4 else ""
    description = sys.argv[5] if len(sys.argv) > 5 else ""
    
    if not os.path.exists(file_path):
        print(f"File not found: {file_path}")
        sys.exit(1)
    
    print(f"🚀 投稿開始: {platform} <- {file_path}")
    result = await run_post(platform, file_path, caption, title, description)
    
    print(json.dumps(asdict(result), ensure_ascii=False, indent=2))
    
    if result.success:
        print("✅ 投稿成功!")
        sys.exit(0)
    else:
        print(f"❌ 投稿失敗: {result.error}")
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())