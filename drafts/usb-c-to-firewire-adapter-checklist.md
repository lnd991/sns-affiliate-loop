# USB-C→FireWire変換アダプターの導入前確認

- 要約: USB-CポートしかないPCにFireWire（IEEE 1394）機器をつなぐ前に、FireWire 400/800の違い、変換の経路、対応OS、映像・音声機器との相性、給電、ケーブル形状、料金を確認する手順を整理します。
- カテゴリ: device

## Article

古い外付けHDDやDVカムコーダ、FireWire対応のオーディオインターフェースを、USB-C端子しかないPCで使うときの確認項目です。USBとFireWireは別の規格で、端子の形だけを変えるアダプターでは動きません。関連記事の[USB-C→USB-A変換アダプターの導入前確認](/sns-affiliate-loop/2026/12/12/usb-c-to-usb-a-adapter-checklist/)、[USBオーディオインターフェースの導入前確認](/sns-affiliate-loop/2026/12/12/usb-audio-interface-checklist/)、[ノートPCの端子カバーの導入前確認](/sns-affiliate-loop/2026/12/12/laptop-port-cover-checklist/)も参考にしてください。

## FireWire 400と800の違い

| 項目 | FireWire 400 | FireWire 800 |
| --- | --- | --- |
| 規格 | IEEE 1394a | IEEE 1394b |
| 速度 | 100〜400 Mbps | 最大800 Mbps |
| 端子 | 6ピン（給電あり）/4ピン（給電なし） | 9ピン |
| 互換性 | 4ピンと6ピンはデータ互換 | 400と上位互換だが9ピンへの変換ケーブルが必要 |

6ピンと9ピンは接続機器へ電源を供給できますが、4ピンは供給しません。ケーブルは1区間4.5mまで、デイジーチェーンは最大63台まで接続できる仕様です。

## 導入前の確認項目

| 確認項目 | 確認すること |
| --- | --- |
| 変換の経路 | USB-CポートがThunderbolt 3/4対応か。Thunderbolt→FireWireアダプターが必要か |
| 機器の端子 | FireWire 400か800か、4・6・9ピンのどれか |
| 対応OS | Windows・macOS・Linuxのバージョンと、ドライバーの入手先があるか |
| 映像機器 | DV・HDVカムコーダの取り込みソフトが現行OSで動くか |
| 音声機器 | オーディオインターフェースのメーカードライバーが提供されているか |
| 給電 | バスパワーで動くか、ACアダプターが必要か |
| 料金 | アダプター、ケーブル、電源、送料を含めた総額 |

### 変換の経路と対応OS

USB-Cは端子の形であり、すべてのUSB-CポートがThunderboltではありません。Thunderbolt 3以降はUSB-C形状ですが、Thunderbolt 2以前とはコネクタが違うため、FireWire 800のThunderbolt→FireWireアダプターとThunderbolt 3→2アダプターを組み合わせる経路が基本です。AppleはFireWire 800端子のアダプターを2023年まで販売していました。

WindowsのIEEE 1394ドライバースタックは2026年12月1日に非推奨とMicrosoftが発表しました。macOSでは26（Tahoe）でFireWire対応が削除されたとされています。購入前に、使うOSのバージョンとメーカーの対応表を確認してください。

### 映像・音声機器との相性

DVカムコーダの多くは4ピンのi.LINK端子で、電源を供給しません。取り込みソフトの対応OSを確認します。FireWire対応のオーディオインターフェースはドライバーの配布が終了している場合があり、LinuxではFFADOの対応機器リストが参考になります。新しく買うなら、対応OSが分かりやすいUSBオーディオインターフェースのほうが選びやすいでしょう。

### 給電・ケーブル・料金

6ピンや9ピンでも給電能力はホストと接続機器に依存するため、動作が不安定ならACアダプターを使います。ケーブルは端子の組み合わせ、ロック、長さを確認し、ループ状に接続しないようにします。料金は変換が2段になる場合はその分も含め、ケーブル、電源、ソフト、送料の総額で比較してください。

## 購入後の確認

システム情報やデバイスマネージャーで認識を確認し、外付けストレージは小さいファイル、映像は短いクリップ、音声は短い録音で試します。認識しないときは、ハブを外す、ケーブルを替える、ドライバーを入れ直す、別のPCで機器を試す、の順に切り分けます。発熱や接続の切断が続く場合は使用をやめてください。

## まとめ

- 機器側のFireWire規格と端子、USB-C側のThunderbolt対応を書き出す
- OS、ドライバー、映像・音声ソフトの対応をメーカーの情報で確認する
- 給電と総額を確認し、届いたら小さいデータで試してから作業に使う

## 参考資料

- Wikipedia「IEEE 1394」: [ページ](https://ja.wikipedia.org/wiki/IEEE_1394) (確認日: 2026-12-13)
- Wikipedia「FireWire」: [ページ](https://en.wikipedia.org/wiki/FireWire) (確認日: 2026-12-13)
- Wikipedia「Thunderbolt」: [ページ](https://ja.wikipedia.org/wiki/Thunderbolt) (確認日: 2026-12-13)
- Microsoft Learn「Deprecated features in the Windows client」: [ページ](https://learn.microsoft.com/en-us/windows/whats-new/deprecated-features) (確認日: 2026-12-13)
- FFADO「Free Firewire Audio Drivers for Linux」: [ページ](https://www.ffado.org/) (確認日: 2026-12-13)
