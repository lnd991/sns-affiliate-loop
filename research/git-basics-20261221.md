# Git 基本メモ（2026-12-21）

## 基本

- git status
- git add -- <ファイル>
- git commit -m "メッセージ"
- git push

## 並行作業の注意

- git add -A は禁止（他人の未コミット変更を巻き込む）
- 明示ファイルだけを add
- index.lock があるときは git 実行中かもしれない → 30秒待って確認、それでも古ければ削除

## ブランチ

- main は共有
- 試すときはブランチ

## 取り込み

- git fetch
- git pull --rebase（未コミットがあると失敗）

## 困ったら

- git log -3
- git diff
- git stash（一時退避）
