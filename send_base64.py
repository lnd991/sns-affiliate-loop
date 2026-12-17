#!/usr/bin/env python3
"""test_post.jpg の base64 を小さなピースに分割してJSコード生成"""

import json

with open('test_post_b64.txt', 'r') as f:
    b64 = f.read().strip()

print(f"Total length: {len(b64)} chars")

# 1000文字ずつに分割
piece_size = 1000
pieces = [b64[i:i+piece_size] for i in range(0, len(b64), piece_size)]
print(f"Pieces: {len(pieces)}")

# JSコード生成
js = """const tab = await tools.browse.navigate({url: "https://www.instagram.com/", browser: "loopsite"});
await tools.browse.wait_for({tab: tab.tab, ms: 3000});

// 投稿ボタン
await tools.browse.eval({tab: tab.tab, expression: `
  var el = document.querySelector('svg[aria-label="投稿"]').closest('[role="button"], button, a, [tabindex]');
  if (el) el.click();
`});
await tools.browse.wait_for({tab: tab.tab, ms: 2000});

// base64をピースごとに送信
await tools.browse.eval({tab: tab.tab, expression: "window.__uploadBuf = '';"});
"""

for i, piece in enumerate(pieces):
    escaped = json.dumps(piece)
    js += f'await tools.browse.eval({{tab: tab.tab, expression: "window.__uploadBuf += " + {escaped} + ";"}});\n'
    if (i + 1) % 10 == 0:
        js += f'console.log("Sent piece {i+1}/{len(pieces)}");\n'

js += """
// ファイル作成＆アップロード
const uploadJs = `
  var b64 = window.__uploadBuf; window.__uploadBuf = '';
  var bin = atob(b64);
  var arr = new Uint8Array(bin.length);
  for (var i = 0; i < bin.length; i++) arr[i] = bin.charCodeAt(i);
  var blob = new Blob([arr], {type: "image/jpeg"});
  var file = new File([blob], "test_post.jpg", {type: "image/jpeg"});
  var input = document.querySelector('input[type="file"]');
  if (!input) return 'no-input';
  var dt = new DataTransfer(); dt.items.add(file);
  input.files = dt.files;
  input.dispatchEvent(new Event('change', {bubbles: true}));
  return 'set:' + input.files.length + ':' + blob.size;
`;

const result = await tools.browse.eval({tab: tab.tab, expression: uploadJs});
console.log("Upload result:", result);

await tools.browse.wait_for({tab: tab.tab, ms: 3000});

// 次へ ×2
for (let i = 0; i < 2; i++) {
  await tools.browse.eval({tab: tab.tab, expression: `
    var els = document.querySelectorAll('button, div[role="button"]');
    for (var e of els) if (e.textContent.trim() === "次へ") { e.click(); break; }
  `});
  await tools.browse.wait_for({tab: tab.tab, ms: 3000});
}

// キャプション
await tools.browse.eval({tab: tab.tab, expression: `
  var el = document.querySelector('[aria-label="キャプションを追加"]');
  if (el) { el.focus(); el.textContent = "テスト投稿 from Final版 🤖 #instagram #automation"; el.dispatchEvent(new Event('input', {bubbles: true})); }
`});
await tools.browse.wait_for({tab: tab.tab, ms: 1000});

// シェア
await tools.browse.eval({tab: tab.tab, expression: `
  var els = document.querySelectorAll('button, div[role="button"]');
  for (var e of els) if (e.textContent.trim() === "シェア") { e.click(); break; }
`});
await tools.browse.wait_for({tab: tab.tab, ms: 30000});

// 結果確認
const success = await tools.browse.eval({tab: tab.tab, expression: `return document.body.innerText.includes("投稿をシェアしました");`});
console.log("Success:", success);

if (success) {
  await tools.browse.eval({tab: tab.tab, expression: `
    var els = document.querySelectorAll('button, div[role="button"]');
    for (var e of els) if (e.textContent.trim() === "完了") { e.click(); break; }
  `});
}

await tools.browse.snapshot({tab: tab.tab});
"""

with open('ig_upload.js', 'w', encoding='utf-8') as f:
    f.write(js)

print(f"Generated ig_upload.js ({len(js)} chars)")