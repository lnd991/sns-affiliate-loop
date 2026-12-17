const fs = require('fs');
const path = require('path');

// 自分が追加した「## 関連記事」ブロック（ASCIIスラグ見出しのリンク）だけを除去する
const MY_BULLET = /^- \[[a-z0-9 ]+\]\(\/2026\/12\/15\/[a-z0-9-]+\)$/;

const postsDir = path.join(__dirname, '..', 'docs', '_posts');
const files = fs.readdirSync(postsDir).filter(f => f.endsWith('.md'));
let changed = 0;

for (const file of files) {
  const p = path.join(postsDir, file);
  const lines = fs.readFileSync(p, 'utf8').split('\n');
  const kept = lines.filter(l => !MY_BULLET.test(l.trim()));
  if (kept.length === lines.length) continue;

  // 空になった「## 関連記事」見出しを削除
  const out = [];
  for (let i = 0; i < kept.length; i++) {
    if (kept[i].trim() === '## 関連記事') {
      // 次の非空行が別見出しか末尾なら見出しごと捨てる
      let j = i + 1;
      while (j < kept.length && kept[j].trim() === '') j++;
      if (j >= kept.length || kept[j].startsWith('## ')) { i = j - 1; continue; }
    }
    out.push(kept[i]);
  }
  // ファイル末尾の余分な空行を整理
  while (out.length && out[out.length - 1].trim() === '') out.pop();
  fs.writeFileSync(p, out.join('\n') + '\n');
  changed++;
}
console.log(`reverted: ${changed} files`);
