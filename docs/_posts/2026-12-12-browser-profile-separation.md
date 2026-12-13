---
layout: post
title: 仕事用と個人用でブラウザを分ける
description: 仕事と個人のブラウザを同じにすると、アカウントの取り違えや通知・拡張機能・同期の混線が起きます。Chrome・Edge・Firefoxのプロファイル作成、同期とパスワードのルール、ブックマーク整理、削除前のバックアップを整理します。
category: business
date: "2026-12-12 00:00:00 +0900"
image: /assets/img/post-841.svg
translation_key: browser-profile-separation
sponsor_unit: easyfactor300
affiliate: true
affiliate_link: "https://rpx.a8.net/xxxxxxxx"
affiliate_advertiser: EasyFactor
affiliate_variant: easyfactor300
affiliate_label: 経理・請求の見積もりを依頼する
head_cta_text: 詳細・申し込みはこちら →
head_cta_variant: variant_a
---




在宅の仕事と私用を同じブラウザで使うと、ログインの取り違えや拡張機能・同期の混線が起きます。プロファイルを分けると、ブックマーク・履歴・パスワードを用途別に保てます。

## 分ける理由

分ける主な理由は、仕事と個人のアカウントの取り違え、通知の混線、拡張機能の干渉、同期によるデータの流出、顧客情報が私用の履歴や自動入力に残ることを防ぐためです。

## 作る前に決める

仕事用と個人用のアカウントを決め、同じアカウントを両方に使わないこと。仕事用は会社の管理アカウントか、規程に沿った専用アカウントにします。同期する項目も先に決めます。

## プロファイルを作る

**Chrome**: 右上のプロファイルアイコン →「Chrome プロファイルを追加」で名前・写真・色を設定。「起動時に表示する」をオンにすると選び忘れを防げます。

**Edge**: プロフィール画像から「Set up a new profile」を選んでサインイン。同期は「設定 → Profiles → Sync」で調整します。

**Firefox**: 起動中は `about:profiles`、閉じているときは `firefox.exe -P` でプロファイルマネージャーを開き、「新しいプロファイルを作成」します。

## 名前とアイコン

「仕事: 会社名」「個人」のように短く、用途が分かる名前にします。写真とテーマカラーも変え、同じ見た目を避けます。

## 同期・拡張機能・パスワード

Chrome はブックマーク、パスワード、拡張機能、設定などを、Edge もお気に入り、パスワード、履歴、拡張機能、タブ、支払い情報などを同期します。仕事用は仕事のアカウントだけ、個人用は個人のアカウントだけをサインインし、同期項目は一覧で見直します。拡張機能も同期されるので、仕事用は承認済みのものだけにします。パスワードはプロファイルごとに分かれますが、外部の管理アプリを使う場合は、保管庫を分けるか共有範囲を決めます。エクスポートした CSV は使い終わったら削除します。

## ブックマーク

仕事用は「顧客」「請求」「業務ツール」、個人用は「買い物」「趣味」など、ルートを分けます。個人用を仕事用にインポートしないようにし、バックアップはプロファイル名と日付を付けて共有フォルダに置きません。

## 切り替えの習慣

仕事用ウィンドウを開いて始め、終わったら閉じます。機密情報の入力前に右上のアイコンで確認し、同じウィンドウでタブを混ぜません。共有の PC では使い終わりにサインアウトします。画面共有では別プロファイルのタブも映るため、[画面共有の安全確認](/sns-affiliate-loop/2026/12/12/screen-sharing-safety-checklist/)の手順も合わせます。

## やってはいけないこと

1つの OS アカウントを共有し、ブラウザのプロファイルだけで分けたつもりになること。Chrome の公式ヘルプも、端末を使える人は他のプロファイルに切り替えられると注意しています。OS のアカウントか端末を分けます。仕事と個人を同じアカウントにサインインするのも避けます。

## 削除前の準備

Chrome のプロファイル削除は、ブックマーク・履歴・パスワードを PC から消します。先にブックマークを HTML に、パスワードを公式手順でエクスポートし、同期先も確認します。Firefox は「登録のみ削除」ならデータが残り、「ファイルもすべて削除」は取り消せません。端末を返すときは[在宅ワークの情報の安全な廃棄と共有解除](/sns-affiliate-loop/2026/12/12/secure-disposal-for-remote-work/)も参考にしてください。

## まとめ

- アカウントとプロファイルを用途別にする
- 名前・色・同期項目を分ける
- 共有の PC は OS アカウントも分ける
- 削除前にエクスポートする

## 参考資料

- Google Chrome ヘルプ「複数のプロファイルを使用して Chrome を管理する」: [ページ](https://support.google.com/chrome/answer/2364824?hl=ja) (確認日: 2026-12-12)
- Google Chrome ヘルプ「すべてのデバイスで同じブックマーク、パスワード、その他の設定を利用する」: [ページ](https://support.google.com/chrome/answer/165139?hl=ja) (確認日: 2026-12-12)
- Google Chrome ヘルプ「Chrome のブックマークと設定をインポートする」: [ページ](https://support.google.com/chrome/answer/96816?hl=ja) (確認日: 2026-12-12)
- Google Chrome ヘルプ「Google パスワード マネージャーでパスワードとパスキーをインポートまたはエクスポートする」: [ページ](https://support.google.com/chrome/answer/13068232?hl=ja) (確認日: 2026-12-12)
- Microsoft Edge サポート「Sign in to sync Microsoft Edge across devices」: [ページ](https://support.microsoft.com/en-us/edge/sign-in-to-sync-microsoft-edge-across-devices) (確認日: 2026-12-12)
- Mozilla Support「プロファイルマネージャーを使用して、Firefox のプロファイルを作成または削除する」: [ページ](https://support.mozilla.org/ja/kb/profile-manager-create-remove-switch-firefox-profiles) (確認日: 2026-12-12)
