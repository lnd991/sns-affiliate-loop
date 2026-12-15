---
layout: post
title: "キーボードの接続が切れるときの切り分け — 有線・無線・省電力の順に確認する"
description: "キーボードが途中で切れる・つながったり切れたりするときに、症状の記録、有線の接続と給電、USBの省電力設定、無線の電池と電波干渉、ドライバーの順で切り分ける手順を整理します。"
category: device
translation_key: keyboard-connection-drops
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52007.svg
---

作業中にキーボードの反応が急に止まり、数秒後に戻る。しばらくするとまた切れる。こうした「つながったり切れたりする」症状は、まったく認識されない場合とは原因の見当が違います。Microsoftのサポート情報でも、接続・電池・電波・省電力・ドライバーを順に確認する手順が案内されています。ここでは、切れ方を記録しながら、負担の少ない順に切り分ける方法を整理します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="キーボードの接続が切れるときは症状の記録、接続と給電、省電力設定、電波とドライバーの順に確認する">
<defs><marker id="arrKeyboardConnectionDrops" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 症状を記録</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrKeyboardConnectionDrops)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 接続・給電</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrKeyboardConnectionDrops)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 省電力設定</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrKeyboardConnectionDrops)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. 電波・ドライバー</text>
</svg>
<figcaption>一度に一つだけ条件を変え、切れ方がどう変わるかを記録しながら進めます。</figcaption>
</figure>

## まず「切れ方」を分けて記録する

同じ「切れる」でも、戻り方で疑う場所が変わります。次の表を目安に、症状を一言でメモしておくと、再現したときに比較しやすくなります。

| 症状 | 疑う場所 | 最初に確認すること |
| --- | --- | --- |
| 有線で時々切れ、抜き差しで戻る | ケーブル・USBポート・ハブ | 別のポートに直接つなぐ |
| 無線で時々切れ、電池を替えると安定する | 電池・レシーバー | 電池の残量、レシーバーの差し直し |
| スリープ復帰の直後だけ切れる | 省電力の設定 | デバイスの電源管理 |
| 特定の作業中や、機器を増やしたときだけ切れる | 負荷・電波干渉 | 近くのUSB 3.0機器やBluetooth機器 |

## 有線キーボードは接続と給電から確認する

Microsoftのサポートでは、USBケーブルを抜いてしばらく待ち、Windowsがドライバーを解放してから挿し直すこと、別のUSBポートを試すことが案内されています。USBハブを使っている場合はハブに給電があるかを確認し、直らなければハブを外してPCに直接つなぎます。ケーブルの傷みやコネクタの緩みも見ておきます。

キーの隙間に汚れが詰まり、一部のキーだけ反応しない場合は接続の問題とは別です。電源を切ってから確認します。ハブ経由だけで切れるときの詳しい手順は[USBハブ経由で機器が切れるときの確認](/sns-affiliate-loop/2026/12/15/usb-hub-device-drop/)にまとめています。

## USBの省電力設定を見直す

Windowsには、使っていないUSBポートを一時停止する「USBセレクティブサスペンド」という仕組みがあります。Microsoftのドライバー向け解説では、これは既定で有効になっており、無効化は強く推奨されないとされています。そのため省電力機能をまとめて切るのではなく、問題が出ている機器の設定を見ます。

デバイスマネージャーで該当のキーボードやBluetoothアダプターを開き、「電源の管理」タブにある「電力節約のために、コンピューターでこのデバイスをオフにできるようにする」のチェックを外して様子を見ます。あわせて、タスクバーから省電力モード（エナジーセーバー）がオンになっていないかも確認します。切れるのがスリープ復帰の直後だけなら、この確認が効きやすい場面です。

## ワイヤレスは電池と電波を確認する

ワイヤレスキーボードは、電池が弱ると途切れやすくなります。充電式なら充電し、電池式なら新しいものに替えて比べます。USBレシーバーを使うタイプは、レシーバーを約10秒抜いてから挿し直すと接続がやり直されます。底面やレシーバーにリセットボタンがある機種は、リセットでも接続がやり直されます。

Bluetoothの場合は、Microsoftのサポートで、近くのUSB 3.0ポートに挿したシールドされていないUSB機器がBluetoothに干渉することがあると説明されています。キーボードをPCに近づける、近くのUSB機器や他のBluetooth機器をいったん外す、機内モードを短時間オンにして戻す、といった確認をします。改善しない場合は、設定でデバイスを一度削除してからペアリングし直します。

## ドライバーを更新して再現条件を残す

最後にドライバーを確認します。デバイスマネージャーで警告マークがないかを見て、Windows Updateか「ドライバーの更新」から更新します。Bluetoothアダプター側のドライバーが原因のこともあるため、PCメーカーの公式サイトにある最新版も確認します。

それでも直らないときは、次の情報をメモしてメーカーのサポートに相談します。

- 切れる頻度と、戻るまでの時間
- 有線か無線か、キーボードの機種名
- 切れた直前にした操作（スリープ復帰、周辺機器の抜き差しなど）
- 別のUSBポートや別のPCで試した結果

別のPCでも切れるならキーボード側、今のPCだけで切れるならPCや接続環境側を疑います。まったく認識されない場合の手順は[キーボードが認識されないときの確認順](/sns-affiliate-loop/2026/12/15/keyboard-not-detected/)にまとめています。キーボード自体の選び方は[在宅ワークのマウスとキーボード](/sns-affiliate-loop/2026/12/09/iteration-088-home-office-input-devices/)も参考にしてください。

## まとめ

- 切れ方を記録し、有線・無線・復帰のタイミングで分ける
- 有線はポート・ケーブル・ハブを一つずつ変えて比べる
- 省電力は全体を切らず、個別デバイスの電源管理と省電力モードを見る
- 無線は電池、レシーバーの差し直し、電波干渉を確認する
- ドライバーを更新し、再現条件をメモしてサポートに相談する

## 参考資料

- Microsoft サポート「Mouse and keyboard problems in Windows」: [ページ](https://support.microsoft.com/en-us/windows/hardware/input-devices/mouse-and-keyboard-problems-in-windows) (確認日: 2026-12-15)
- Microsoft サポート「Bluetooth keeps disconnecting in Windows」: [ページ](https://support.microsoft.com/en-us/windows/hardware/bluetooth/bluetooth-keeps-disconnecting-in-windows) (確認日: 2026-12-15)
- Microsoft サポート「Fix Bluetooth problems in Windows」: [ページ](https://support.microsoft.com/en-us/topic/723e092f-03fa-858b-5c80-131ec3fba75c) (確認日: 2026-12-15)
- Microsoft Learn「USB Selective Suspend」: [ページ](https://learn.microsoft.com/en-us/windows-hardware/drivers/usbcon/usb-selective-suspend) (確認日: 2026-12-15)
