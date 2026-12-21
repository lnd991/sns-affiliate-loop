# Docker 基本メモ（2026-12-21）

## 考え方

- 環境を箱（コンテナ）にまとめる
- 「自分のPCでは動く」を防ぐ

## 基本コマンド

- docker ps
- docker build -t name .
- docker run -p 8080:80 name
- docker images
- docker compose up

## Dockerfile

- FROM（元イメージ）
- COPY（ファイル）
- RUN（インストール）
- CMD（起動）

## 注意

- イメージの容量を溜めない（prune）
- 秘密情報をイメージに入れない（環境変数）
