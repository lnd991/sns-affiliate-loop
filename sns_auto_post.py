#!/usr/bin/env python3
"""
SNS統合自動投稿 - Code Mode 実行版
LoopSite (browse MCP) 経由で Instagram/TikTok/YouTube に投稿
`execute` ツールで実行:  py -c "$(cat sns_auto_post.py)"
"""
import json
import time
import base64
from pathlib import Path
from dataclasses import dataclass, asdict
from typing import Optional, List


@dataclass
class PostResult:
    platform: str
    success: bool
    url: Optional[str] = None
    error: Optional[str] = None


class BrowserPoster:
    """LoopSite経由で実ブラウザを操作"""

    def __init__(self, browser_id: str = "loopsite"):
        self.browser_id = browser_id
        self.tab = None

    # browse MCP ツール呼び出し
    def _call(self, tool: str, args: dict):
        return tools.browse[tool](args)

    def nav(self, url: str) -> int:
        r = self._call("navigate", {"url": url, "browser": self.browser_id})
        self.tab = r["tab"]
        return self.tab

    def snap(self):
        return self._call("snapshot", {"tab": self.tab})

    def click(self, ref: str):
        return self._call("click", {"tab": self.tab, "ref": ref})

    def eval_js(self, expression: str):
        return self._call("eval", {"tab": self.tab, "expression": expression})

    def sleep(self, s: float):
        time.sleep(s)

    # 共通ヘルパー
    def find_and_click(self, keywords: list, scope_dialog: int = 0):
        kw_json = json.dumps(keywords, ensure_ascii=False)
        js = f"""
        var scope = document.querySelectorAll('[role="dialog"]')[{scope_dialog}] || document;
        var els = scope.querySelectorAll('div[role="button"], button');
        var keywords = {kw_json};
        for (var e of els) {{
            var t = e.textContent.trim();
            for (var k of keywords) if (t === k) {{ e.click(); return 'clicked:' + k; }}
        }}
        for (var e of els) {{
            var t = e.textContent.trim();
            for (var k of keywords) if (t.includes(k)) {{ e.click(); return 'clicked-partial:' + k; }}
        }}
        return 'not-found';
        """
        return self.eval_js(js)

    def set_file_input(self, file_path: str, mime_type: str = None):
        p = Path(file_path)
        if not p.exists():
            return f"file-not-found:{file_path}"

        if mime_type is None:
            mime_map = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png",
                        ".gif": "image/gif", ".webp": "image/webp",
                        ".mp4": "video/mp4", ".mov": "video/quicktime", ".webm": "video/webm"}
            mime_type = mime_map.get(p.suffix.lower(), "application/octet-stream")

        data = base64.b64encode(p.read_bytes()).decode()
        chunk_size = 2 * 1024 * 1024
        chunks = [data[i:i + chunk_size] for i in range(0, len(data), chunk_size)]

        self.eval_js("window.__uploadBuf = '';")
        for chunk in chunks:
            self.eval_js(f"window.__uploadBuf += {json.dumps(chunk)};")

        js = f"""
        var b64 = window.__uploadBuf; window.__uploadBuf = '';
        var bin = atob(b64);
        var arr = new Uint8Array(bin.length);
        for (var i = 0; i < bin.length; i++) arr[i] = bin.charCodeAt(i);
        var blob = new Blob([arr], {{type: {json.dumps(mime_type)}}});
        var file = new File([blob], {json.dumps(p.name)}, {{type: {json.dumps(mime_type)}}});
        var input = document.querySelector('input[type="file"]');
        if (!input) return 'no-input';
        var dt = new DataTransfer(); dt.items.add(file);
        input.files = dt.files;
        input.dispatchEvent(new Event('change', {{bubbles: true}}));
        return 'set:' + input.files.length + ':' + blob.size;
        """
        return self.eval_js(js)

    def fill_ce(self, selector: str, text: str):
        js = f"""
        var el = document.querySelector({json.dumps(selector)});
        if (!el) return 'not-found';
        el.focus();
        if (el.contentEditable === 'true') el.textContent = {json.dumps(text)};
        else el.value = {json.dumps(text)};
        el.dispatchEvent(new Event('input', {{bubbles: true}}));
        el.dispatchEvent(new Event('change', {{bubbles: true}}));
        return 'filled';
        """
        return self.eval_js(js)

    def wait_for_text(self, text: str, timeout: float = 30, interval: float = 1.0) -> bool:
        deadline = time.time() + timeout
        while time.time() < deadline:
            r = self.eval_js(f"return document.body.innerText.includes({json.dumps(text)});")
            if r is True:
                return True
            time.sleep(interval)
        return False

    # ===== Instagram =====
    def open_ig_create(self) -> bool:
        self.nav("https://www.instagram.com/")
        self.sleep(3)
        self.eval_js(
            "var el = document.querySelector('svg[aria-label=\"投稿\"]').closest('[role=\"button\"], button, a, [tabindex]');"
            "el ? el.click() : null"
        )
        self.sleep(2)
        return self.eval_js("return !!document.querySelector('[role=\"dialog\"]');") is True

    def post_ig_feed(self, img_path: str, caption: str) -> PostResult:
        try:
            if not self.open_ig_create():
                return PostResult("instagram_feed", False, error="create-dialog-failed")

            r = self.set_file_input(img_path)
            if "set:" not in str(r):
                return PostResult("instagram_feed", False, error=f"file-set:{r}")
            self.sleep(3)

            for _ in range(2):
                self.find_and_click(["次へ"])
                self.sleep(3)

            self.fill_ce('[aria-label="キャプションを追加"]', caption)
            self.sleep(1)

            self.find_and_click(["シェア"])
            self.sleep(3)

            if self.wait_for_text("投稿をシェアしました", 30):
                self.find_and_click(["完了"])
                return PostResult("instagram_feed", True, url="https://www.instagram.com/")
            return PostResult("instagram_feed", False, error="share-timeout")

        except Exception as e:
            return PostResult("instagram_feed", False, error=str(e))

    def post_ig_reels(self, vid_path: str, caption: str) -> PostResult:
        try:
            if not self.open_ig_create():
                return PostResult("instagram_reels", False, error="create-dialog-failed")

            r = self.set_file_input(vid_path)
            if "set:" not in str(r):
                return PostResult("instagram_reels", False, error=f"file-set:{r}")
            self.sleep(5)

            for _ in range(3):
                r = self.find_and_click(["次へ"])
                self.sleep(3)
                if r == "not-found":
                    break

            self.fill_ce('[aria-label="キャプションを追加"]', caption)
            self.sleep(1)

            self.find_and_click(["シェア"])
            self.sleep(5)

            if self.wait_for_text("投稿をシェアしました", 60):
                self.find_and_click(["完了"])
                return PostResult("instagram_reels", True)
            return PostResult("instagram_reels", False, error="share-timeout")

        except Exception as e:
            return PostResult("instagram_reels", False, error=str(e))

    # ===== TikTok =====
    def post_tiktok(self, vid_path: str, caption: str) -> PostResult:
        try:
            self.nav("https://www.tiktok.com/tiktokstudio/upload")
            self.sleep(5)

            # チュートリアル閉じる
            self.eval_js("var d = document.querySelector('[role=\"alertdialog\"] button'); if (d) d.click();")
            self.sleep(1)

            r = self.set_file_input(vid_path)
            if "set:" not in str(r):
                return PostResult("tiktok", False, error=f"file-set:{r}")
            self.sleep(8)

            # キャプション
            cap_js = f"""
            var el = document.querySelector('[contenteditable="true"][data-placeholder*="キャプション"],'
                + ' [role="combobox"][aria-label*="キャプション"], div[contenteditable="true"]');
            if (!el) return 'no-caption';
            el.focus(); el.textContent = {json.dumps(caption)};
            el.dispatchEvent(new Event('input', {{bubbles: true}}));
            return 'filled';
            """
            r = self.eval_js(cap_js)
            if r != "filled":
                return PostResult("tiktok", False, error=f"caption-failed:{r}")
            self.sleep(2)

            # 投稿ボタン
            self.find_and_click(["投稿"])
            self.sleep(5)

            if self.wait_for_text("投稿が公開されました", 60) or self.wait_for_text("動画を管理", 10):
                return PostResult("tiktok", True, url="https://www.tiktok.com/")
            return PostResult("tiktok", False, error="post-timeout")

        except Exception as e:
            return PostResult("tiktok", False, error=str(e))

    # ===== YouTube =====
    def post_youtube(self, vid_path: str, title: str, description: str = "", visibility: str = "公開") -> PostResult:
        try:
            self.nav("https://studio.youtube.com/")
            self.sleep(5)

            self.find_and_click(["動画をアップロード"])
            self.sleep(2)
            self.find_and_click(["ファイルを選択"])
            self.sleep(2)

            r = self.set_file_input(vid_path)
            if "set:" not in str(r):
                return PostResult("youtube", False, error=f"file-set:{r}")
            self.sleep(10)

            # タイトル
            self.fill_ce('input[aria-label*="タイトル"], #textbox input', title)
            self.sleep(1)

            # 説明
            self.fill_ce('textarea[aria-label*="説明"], ytcp-video-description textarea', description)
            self.sleep(1)

            # 子ども向け: いいえ
            self.eval_js("""
            var radios = document.querySelectorAll('tp-yt-paper-radio-button');
            for (var r of radios) if (r.textContent.includes('いいえ、子ども向けではありません')) { r.click(); break; }
            """)
            self.sleep(2)

            # 公開設定タブ
            self.eval_js("""
            var tabs = document.querySelectorAll('tp-yt-paper-tab, [role="tab"]');
            for (var t of tabs) if (t.textContent.includes('公開設定')) { t.click(); break; }
            """)
            self.sleep(2)

            vis_map = {"公開": "PUBLIC", "限定公開": "UNLISTED", "非公開": "PRIVATE"}
            self.eval_js(f"""
            var radios = document.querySelectorAll('tp-yt-paper-radio-button');
            for (var r of radios) if (r.getAttribute('name') === {json.dumps(vis_map.get(visibility, "PUBLIC"))}) {{ r.click(); break; }}
            """)
            self.sleep(2)

            self.find_and_click(["保存", "公開"])
            self.sleep(5)

            if self.wait_for_text("保存されました", 60) or self.wait_for_text("公開されました", 10):
                url = self.eval_js("var a = document.querySelector('a[href*=\"youtu.be\"]'); a ? a.href : null")
                return PostResult("youtube", True, url=url)
            return PostResult("youtube", False, error="save-timeout")

        except Exception as e:
            return PostResult("youtube", False, error=str(e))

    def close(self):
        if self.tab:
            try:
                self._call("tabs", {"action": "close", "tab": self.tab})
            except:
                pass


# ===== 実行関数 =====

async def run_post(platform: str, file_path: str, caption: str = "", title: str = "", description: str = "") -> PostResult:
    poster = BrowserPoster()

    if platform == "ig-feed":
        result = poster.post_ig_feed(file_path, caption)
    elif platform == "ig-reels":
        result = poster.post_ig_reels(file_path, caption)
    elif platform == "tiktok":
        result = poster.post_tiktok(file_path, caption)
    elif platform in ("youtube", "youtube-shorts"):
        result = poster.post_youtube(file_path, title or caption, description)
    else:
        result = PostResult(platform, False, error=f"Unknown: {platform}")

    poster.close()
    return result


# ===== メイン実行 =====
# この部分は execute 呼び出し時に置き換える

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 4:
        print("Usage: py sns_auto_post.py <platform> <file> <caption> [title] [description]")
        sys.exit(1)

    platform, file_path, caption = sys.argv[1:4]
    title = sys.argv[4] if len(sys.argv) > 4 else ""
    description = sys.argv[5] if len(sys.argv) > 5 else ""

    result = asyncio.run(run_post(platform, file_path, caption, title, description))
    print(json.dumps(asdict(result), ensure_ascii=False, indent=2))