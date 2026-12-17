#!/usr/bin/env python3
"""
LoopSite + pywinauto でファイルアップロードテスト
"""
import asyncio
import pywinauto
from pywinauto import Desktop
import time
import threading
from tools.browse import click, eval as browse_eval, snapshot, navigate

async def main():
    # 1. Instagram 投稿ダイアログを開く
    tab = await navigate({"url": "https://www.instagram.com/", "browser": "loopsite"})
    await asyncio.sleep(2)
    
    # 投稿ボタンクリック
    await browse_eval({"tab": tab, "expression": "document.querySelector('svg[aria-label=\"投稿\"]').closest('[role=\"button\"], button, a, [tabindex]').click()"})
    await asyncio.sleep(2)
    
    # 2. pywinauto でファイルダイアログを監視するスレッド開始
    dialog_found = threading.Event()
    dialog_result = {"handle": None}
    
    def watch_dialog():
        app = Desktop(backend='uia')
        for _ in range(100):  # 10秒待機
            for w in app.windows():
                title = w.window_text()
                if any(kw in title for kw in ['開く', 'ファイル', 'Open', '選択', 'アップロード']):
                    if w.class_name() == '#32770' or 'Dialog' in w.class_name():
                        print(f"[watcher] Found dialog: {title} | {w.class_name()}")
                        dialog_result["handle"] = w
                        dialog_found.set()
                        return
            time.sleep(0.1)
    
    watcher = threading.Thread(target=watch_dialog)
    watcher.start()
    
    # 3. 「コンピューターから選択」ボタンをクリック
    snap = await snapshot({"tab": tab})
    # ref を動的に取得
    await browse_eval({"tab": tab, "expression": "document.querySelector('button:has-text(\"コンピューターから選択\"), button:contains(\"コンピューターから選択\")')?.click() || document.querySelectorAll('button').forEach(b => { if(b.textContent.includes('コンピューター')) b.click() })}"})
    
    # 4. ダイアログ検出を待機
    if dialog_found.wait(timeout=5):
        dlg = dialog_result["handle"]
        try:
            # ファイル名入力欄
            edit = dlg.child_window(title='ファイル名:', control_type='Edit')
            if edit.exists():
                edit.set_edit_text(r'C:\Users\chi\Pictures\test.jpg')
                print("[watcher] Set file path")
                # 開くボタン
                btn = dlg.child_window(title='開く(O)', control_type='Button')
                if btn.exists():
                    btn.click()
                    print("[watcher] Clicked Open")
        except Exception as e:
            print(f"[watcher] Error: {e}")
    else:
        print("[watcher] Dialog not found")
    
    watcher.join()
    
    # 結果確認
    await asyncio.sleep(2)
    snap = await snapshot({"tab": tab})
    print("Final snapshot:", str(snap)[:500])

if __name__ == "__main__":
    asyncio.run(main())