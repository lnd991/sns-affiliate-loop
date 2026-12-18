#!/usr/bin/env python3
"""
LoopSite (browse MCP) 経由の SNS ブラウザ自動投稿
- Instagram Feed / Reels, TikTok, YouTube 対応
- 既存の Brave ログインセッションをそのまま使用
- ファイルは JS DataTransfer 経由で input[type=file] に直接セット（OSダイアログ不要）
"""
from dataclasses import dataclass, asdict
from typing import Optional
from pathlib import Path
import asyncio
import json
import time
import base64


@dataclass
class PostResult:
    platform: str
    success: bool
    url: Optional[str] = None
    error: Optional[str] = None

    def to_json(self):
        return json.dumps(asdict(self), ensure_ascii=False, indent=2)


class BrowserPoster:
    """LoopSite経由で実ブラウザを操作してSNS投稿"""

    def __init__(self, browser_id: str = "loopsite"):
        self.browser_id = browser_id
        self.tab = None

    # ===== browse MCP ツール取得 =====

    def _t(self, name: str):
        return getattr(__import__("tools").browse, name)

    def nav(self, url: str):
        result = self._t("navigate")({"url": url, "browser": self.browser_id})
        self.tab = result["tab"]
        return self.tab

    def snap(self, tab=None):
        return self._t("snapshot")({"tab": tab or self.tab})

    def click(self, ref: str, tab=None):
        return self._t("click")({"tab": tab or self.tab, "ref": ref})

    def eval_js(self, expression: str, tab=None):
        return self._t("eval")({"tab": tab or self.tab, "expression": expression})

    def sleep(self, seconds: float):
        time.sleep(seconds)

    # ===== 共通ヘルパー =====

    def find_and_click(self, keywords: list, tag: str = "div[role='button'], button", scope_dialog: int = 0):
        """dialog内のテキスト一致ボタンを探してクリック"""
        js = f"""
        var scope = document.querySelectorAll('[role="dialog"]')[{scope_dialog}] || document;
        var els = scope.querySelectorAll('{tag}');
        var keywords = {json.dumps(keywords, ensure_ascii=False)};
        for (var e of els) {{
            var t = e.textContent.trim();
            for (var k of keywords) {{
                if (t === k) {{ e.click(); return 'clicked:' + k; }}
            }}
        }}
        for (var e of els) {{
            var t = e.textContent.trim();
            for (var k of keywords) {{
                if (t.includes(k)) {{ e.click(); return 'clicked-partial:' + k; }}
            }}
        }}
        return 'not-found'
        """
        return self.eval_js(js)

    def set_file_input(self, file_path: str, mime_type: str = None):
        """
        input[type=file] にファイルをセット（JS DataTransfer 経由）
        実ファイルを読み取り base64 で JS に渡す → File → DataTransfer → input.files
        """
        p = Path(file_path)
        if not p.exists():
            return f"file-not-found:{file_path}"

        ext = p.suffix.lower()
        if mime_type is None:
            mime_map = {
                ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png",
                ".gif": "image/gif", ".webp": "image/webp",
                ".mp4": "video/mp4", ".mov": "video/quicktime", ".webm": "video/webm",
            }
            mime_type = mime_map.get(ext, "application/octet-stream")

        data = base64.b64encode(p.read_bytes()).decode()
        # 大きいファイルはチャンク分割で渡す（eval の引数長制限対策）
        chunk_size = 2 * 1024 * 1024  # 2MB per chunk
        chunks = [data[i:i + chunk_size] for i in range(0, len(data), chunk_size)]

        # バッファに蓄積
        self.eval_js(f"window.__uploadBuf = '';")
        for i, chunk in enumerate(chunks):
            self.eval_js(f"window.__uploadBuf += {json.dumps(chunk)};")

        js = f"""
        var b64 = window.__uploadBuf;
        window.__uploadBuf = '';
        var bin = atob(b64);
        var arr = new Uint8Array(bin.length);
        for (var i = 0; i < bin.length; i++) arr[i] = bin.charCodeAt(i);
        var blob = new Blob([arr], {{type: {json.dumps(mime_type)}}});
        var file = new File([blob], {json.dumps(p.name)}, {{type: {json.dumps(mime_type)}}});
        var input = document.querySelector('input[type="file"]');
        if (!input) return 'no-input';
        var dt = new DataTransfer();
        dt.items.add(file);
        input.files = dt.files;
        input.dispatchEvent(new Event('change', {{bubbles: true}}));
        return 'set:' + input.files.length + ':' + blob.size;
        """
        return self.eval_js(js)

    def fill_contenteditable(self, selector: str, text: str, is_caption: bool = True):
        """contenteditable / textarea にテキスト入力"""
        js = f"""
        var el = document.querySelector({json.dumps(selector)});
        if (!el) return 'not-found';
        el.focus();
        if (el.contentEditable === 'true') {{
            el.textContent = {json.dumps(text)};
        }} else {{
            el.value = {json.dumps(text)};
        }}
        el.dispatchEvent(new Event('input', {{bubbles: true}}));
        el.dispatchEvent(new Event('change', {{bubbles: true}}));
        return 'filled';
        """
        return self.eval_js(js)

    def wait_for_text(self, text: str, timeout: float = 30, interval: float = 1.0) -> bool:
        """指定テキストがページに出現するまで待機"""
        deadline = time.time() + timeout
        while time.time() < deadline:
            result = self.eval_js(f"return document.body.innerText.includes({json.dumps(text)});")
            if result is True:
                return True
            time.sleep(interval)
        return False

    # ===== Instagram =====

    def open_instagram_create_dialog(self) -> bool:
        """Instagram投稿作成ダイアログを開く"""
        self.nav("https://www.instagram.com/")
        self.sleep(3)
        self.eval_js(
            "var el = document.querySelector('svg[aria-label=\"投稿\"]').closest('[role=\"button\"], button, a, [tabindex]');"
            "el ? el.click() : null"
        )
        self.sleep(2)
        # ダイアログ確認
        result = self.eval_js("return !!document.querySelector('[role=\"dialog\"]');")
        return result is True

    def post_instagram_feed(self, image_path: str, caption: str) -> PostResult:
        """Instagram フィード投稿（画像）"""
        try:
            if not self.open_instagram_create_dialog():
                return PostResult("instagram_feed", False, error="create-dialog-not-opened")

            # 画像セット
            r = self.set_file_input(image_path)
            if "set:" not in str(r):
                return PostResult("instagram_feed", False, error=f"file-set-failed:{r}")
            self.sleep(3)  # トリミング画面ロード待ち

            # 「次へ」×2（トリミング → 編集）
            for _ in range(2):
                self.find_and_click(["次へ"], tag="div[role='button'], button")
                self.sleep(3)

            # キャプション入力
            self.fill_contenteditable('[aria-label="キャプションを追加"]', caption)
            self.sleep(1)

            # シェア
            self.find_and_click(["シェア"], tag="div[role='button'], button")
            self.sleep(3)

            # 完了確認
            if self.wait_for_text("投稿をシェアしました", timeout=30):
                self.find_and_click(["完了"], tag="div[role='button'], button")
                return PostResult("instagram_feed", True, url="https://www.instagram.com/kaze.tami010203tuho/")
            return PostResult("instagram_feed", False, error="share-timeout")

        except Exception as e:
            return PostResult("instagram_feed", False, error=str(e))

    def post_instagram_reels(self, video_path: str, caption: str) -> PostResult:
        """Instagram Reels 投稿（動画） - フィード投稿と同一フローで動画ファイルをセット"""
        try:
            if not self.open_instagram_create_dialog():
                return PostResult("instagram_reels", False, error="create-dialog-not-opened")

            r = self.set_file_input(video_path)
            if "set:" not in str(r):
                return PostResult("instagram_reels", False, error=f"file-set-failed:{r}")
            self.sleep(5)  # 動画処理は時間かかる

            # 次へ（トリミング/編集は動画ではスキップされる場合あり、押せるだけ押す）
            for _ in range(3):
                r = self.find_and_click(["次へ"], tag="div[role='button'], button")
                self.sleep(3)
                if r == "not-found":
                    break

            self.fill_contenteditable('[aria-label="キャプションを追加"]', caption)
            self.sleep(1)

            self.find_and_click(["シェア"], tag="div[role='button'], button")
            self.sleep(5)

            if self.wait_for_text("投稿をシェアしました", timeout=60):
                self.find_and_click(["完了"], tag="div[role='button'], button")
                return PostResult("instagram_reels", True)
            return PostResult("instagram_reels", False, error="share-timeout")

        except Exception as e:
            return PostResult("instagram_reels", False, error=str(e))

    # ===== TikTok =====

    def post_tiktok(self, video_path: str, caption: str, privacy: str = "誰でも") -> PostResult:
        """TikTok 動画投稿"""
        try:
            self.nav("https://www.tiktok.com/tiktokstudio/upload")
            self.sleep(5)

            # チュートリアルポップアップがあれば閉じる
            self.eval_js(
                "var d = document.querySelector('[role=\"alertdialog\"] button');"
                "if (d) d.click();"
            )
            self.sleep(1)

            # 動画ファイルセット
            r = self.set_file_input(video_path)
            if "set:" not in str(r):
                return PostResult("tiktok", False, error=f"file-set-failed:{r}")
            self.sleep(8)  # アップロード処理待ち

            # キャプション入力（combobox / contenteditable）
            caption_js = f"""
            var el = document.querySelector('[contenteditable="true"][data-placeholder*="キャプション"],'
                + ' [role="combobox"][aria-label*="キャプション"],'
                + ' div[contenteditable="true"]');
            if (!el) return 'no-caption';
            el.focus();
            el.textContent = {json.dumps(caption)};
            el.dispatchEvent(new Event('input', {{bubbles: true}}));
            return 'filled';
            """
            r = self.eval_js(caption_js)
            if r != "filled":
                return PostResult("tiktok", False, error=f"caption-failed:{r}")
            self.sleep(2)

            # アップロード完了確認（「再試行」があれば失敗）
            retry = self.eval_js("return document.body.innerText.includes('再試行');")
            if retry is True:
                return PostResult("tiktok", False, error="upload-failed-retry-required")

            # 投稿ボタンクリック
            r = self.find_and_click(["投稿"], tag="button", scope_dialog=None)
            self.sleep(5)

            # 投稿完了確認
            if self.wait_for_text("投稿が公開されました", timeout=60) or self.wait_for_text("動画を管理", timeout=10):
                return PostResult("tiktok", True, url="https://www.tiktok.com/@ai.money.history")
            return PostResult("tiktok", False, error="post-timeout")

        except Exception as e:
            return PostResult("tiktok", False, error=str(e))

    # ===== YouTube =====

    def post_youtube(self, video_path: str, title: str, description: str = "",
                     visibility: str = "公開") -> PostResult:
        """YouTube 動画/Shorts 投稿"""
        try:
            self.nav("https://studio.youtube.com/")
            self.sleep(5)

            # 「動画をアップロード」クリック
            r = self.find_and_click(["動画をアップロード"], tag="button", scope_dialog=None)
            self.sleep(2)

            # 「ファイルを選択」クリック
            r = self.find_and_click(["ファイルを選択"], tag="button", scope_dialog=None)
            self.sleep(2)

            # 動画セット
            r = self.set_file_input(video_path)
            if "set:" not in str(r):
                return PostResult("youtube", False, error=f"file-set-failed:{r}")
            self.sleep(10)  # アップロード処理待ち

            # タイトル入力（詳細タブ）
            self.fill_contenteditable(
                'ytcp-social-suggestions-textbox[id="textbox"] input, '
                '#textbox input, input[aria-label*="タイトル"]',
                title
            )
            self.sleep(1)

            # 説明入力
            self.fill_contenteditable(
                '#textbox.description-textbox, '
                'ytcp-video-description textarea, '
                'textarea[aria-label*="説明"]',
                description
            )
            self.sleep(1)

            # 子ども向け設定: 「いいえ、子ども向けではありません」
            self.eval_js("""
            var radios = document.querySelectorAll('tp-yt-paper-radio-button');
            for (var r of radios) {
                if (r.textContent.includes('いいえ、子ども向けではありません')) { r.click(); break; }
            }
            """)
            self.sleep(2)

            # 「公開設定」タブへ
            self.eval_js("""
            var tabs = document.querySelectorAll('tp-yt-paper-tab, [role="tab"]');
            for (var t of tabs) {
                if (t.textContent.includes('公開設定')) { t.click(); break; }
            }
            """)
            self.sleep(2)

            # 公開範囲選択
            vis_map = {"公開": "PUBLIC", "限定公開": "UNLISTED", "非公開": "PRIVATE"}
            target = vis_map.get(visibility, "PUBLIC")
            self.eval_js(f"""
            var radios = document.querySelectorAll('tp-yt-paper-radio-button');
            for (var r of radios) {{
                if (r.getAttribute('name') === {json.dumps(target)}) {{ r.click(); break; }}
            }}
            """)
            self.sleep(2)

            # 「保存」or「公開」ボタンクリック
            r = self.find_and_click(["保存", "公開"], tag="button", scope_dialog=None)
            self.sleep(5)

            # 完了確認
            if self.wait_for_text("保存されました", timeout=60) or self.wait_for_text("公開されました", timeout=10):
                # 動画URL取得
                url_result = self.eval_js(
                    "var a = document.querySelector('a[href*=\"youtu.be\"]');"
                    "a ? a.href : null"
                )
                return PostResult("youtube", True, url=url_result)
            return PostResult("youtube", False, error="save-timeout")

        except Exception as e:
            return PostResult("youtube", False, error=str(e))

    # ===== note =====

    def post_note(self, file_path: str, title: str = "", body: str = "",
                  is_paid: bool = False) -> PostResult:
        """
        note へ記事を投稿。
        ブラウザで note の記事作成ページを開き、タイトル・本文を入力して投稿。
        """
        try:
            self.nav("https://note.com/")
            self.sleep(3)

            # 「記事を書く」または作成ボタンを探してクリック（UI変更に備えて部分一致）
            r = self.find_and_click(["記事を書く", "新規作成", "投稿"], tag="div[role='button'], button, a")
            self.sleep(3)

            # タイトル入力
            if title:
                self.fill_contenteditable('input[aria-label*="タイトル"], input[name="title"], input[placeholder*="タイトル"]', title)
                self.sleep(1)

            # 本文入力（ファイルがあれば読み込み、なければ body 引数を使用）
            if not body and Path(file_path).exists():
                body = Path(file_path).read_text(encoding="utf-8")

            if body:
                self.fill_contenteditable('[data-testid="editor"], textarea[aria-label*="本本文"], div[contenteditable="true"]', body)
                self.sleep(2)

            # 有料設定（必要なら）
            if is_paid:
                self.find_and_click(["有料", "マガジン"], tag="div[role='button'], button")
                self.sleep(1)

            # 投稿ボタン
            self.find_and_click(["投稿", "公開", "保存"], tag="button")
            self.sleep(3)

            posted = self.eval_js("return document.body.innerText.includes('投稿しました') || document.body.innerText.includes('公開しました');")
            if posted is True:
                return PostResult("note", True, url="https://note.com/")
            return PostResult("note", False, error="post-not-confirmed")

        except Exception as e:
            return PostResult("note", False, error=str(e))

    # ===== Substack =====

    def post_substack(self, file_path: str, title: str = "", body: str = "") -> PostResult:
        """
        Substack へニュースレター記事を投稿。
        ブラウザで Substack の投稿作成ページを開き、タイトル・本文を入力して投稿。
        """
        try:
            self.nav("https://substack.com/")
            self.sleep(3)

            # 「New post」または作成ボタンをクリック
            r = self.find_and_click(["New post", "新規投稿", "投稿を作成"], tag="div[role='button'], button, a")
            self.sleep(3)

            # タイトル入力
            if title:
                self.fill_contenteditable('input[aria-label*="title"], input[name="title"], input[placeholder*="title"]', title)
                self.sleep(1)

            # 本文入力
            if not body and Path(file_path).exists():
                body = Path(file_path).read_text(encoding="utf-8")

            if body:
                self.fill_contenteditable('[data-testid="editor"], textarea[aria-label*="body"], div[contenteditable="true"]', body)
                self.sleep(2)

            # 投稿ボタン
            self.find_and_click(["Publish", "公開", "投稿"], tag="button")
            self.sleep(3)

            posted = self.eval_js("return document.body.innerText.includes('published') || document.body.innerText.includes('公開しました');")
            if posted is True:
                return PostResult("substack", True, url="https://substack.com/")
            return PostResult("substack", False, error="post-not-confirmed")

        except Exception as e:
            return PostResult("substack", False, error=str(e))

    # ===== クリーンアップ =====

    def close_tab(self):
        if self.tab:
            try:
                self._t("tabs")({"action": "close", "tab": self.tab})
            except Exception:
                pass
            self.tab = None


# ===== CLI =====

def main():
    import argparse
    parser = argparse.ArgumentParser(description="LoopSite SNS自動投稿（6プラットフォーム対応）")
    parser.add_argument("platform", choices=[
        "ig-feed", "ig-reels", "tiktok", "youtube",
        "note", "substack"
    ])
    parser.add_argument("file", help="画像/動画/Markdownファイルパス")
    parser.add_argument("--caption", default="", help="キャプション/タイトル")
    parser.add_argument("--description", default="", help="YouTube説明文 / 記事本文")
    parser.add_argument("--title", default="", help="YouTubeタイトル / 記事タイトル")
    parser.add_argument("--date", default="", help="loopblog 用日付 (YYYY-MM-DD)")
    parser.add_argument("--category", default="", help="loopblog 用カテゴリ")
    parser.add_argument("--slug", default="", help="loopblog 用スラッグ")
    parser.add_argument("--privacy", default="公開", help="公開範囲")
    parser.add_argument("--browser", default="loopsite", help="ブラウザID")
    args = parser.parse_args()

    poster = BrowserPoster(browser_id=args.browser)

    try:
        if args.platform == "ig-feed":
            result = poster.post_instagram_feed(args.file, args.caption)
        elif args.platform == "ig-reels":
            result = poster.post_instagram_reels(args.file, args.caption)
        elif args.platform == "tiktok":
            result = poster.post_tiktok(args.file, args.caption)
        elif args.platform == "youtube":
            result = poster.post_youtube(args.file, args.title or args.caption, args.description, args.privacy)
        elif args.platform == "note":
            result = poster.post_note(args.file, title=args.title or args.caption, body=args.description)
        elif args.platform == "substack":
            result = poster.post_substack(args.file, title=args.title or args.caption, body=args.description)
    finally:
        poster.close_tab()

    print(result.to_json())


if __name__ == "__main__":
    main()
