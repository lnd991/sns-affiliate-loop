# 画面1枚でも散らからないウィンドウ配置 ― 用途別の型と切り替え方

- 要約: 画面が1枚しかないときは、アプリごとに場所を覚えるより、用途ごとの配置の型を決めて繰り返す方が速くなります。スナップ、仮想デスクトップ、FancyZones、キーボード操作を組み合わせ、小さい画面でも広く使う方法をまとめます。
- カテゴリ: desk

## Article

画面が1枚だと、資料・メール・チャットが重なり、ウィンドウを探す時間が増えます。アプリごとに場所を覚えるより、作業の型を決めて繰り返す方が速くなります。

## 用途ごとに型を決める

よくある作業を2つか3つに絞り、配置を決めます。

- 調査とメモ: 左にブラウザ、右にメモ帳。読む側を広く。
- メールと予定表: 左にメール、右にカレンダー。返信時だけメールを最大化。
- 請求・書類: 左にPDF、右に表計算。左右は入れ替えない。

どの型も「主役1枚＋参照1枚」まで。3枚目が必要なら別デスクトップへ移します。

## OS標準のスナップを使う

WindowsはWindowsキー＋左右矢印で左右半分にスナップし、Windowsキー＋上で最大化、Windowsキー＋下で最小化、Windowsキー＋Zでスナップレイアウトを開きます（Microsoft）。

macOSは端や角へのドラッグ、Optionキーを押しながらのドラッグ、緑のボタンやウインドウメニューでタイル配置できます（Apple）。

## 仮想デスクトップで仕事を分ける

WindowsはWindowsキー＋Tabでタスクビューを開き、Windowsキー＋Ctrl＋Dで作成、Windowsキー＋Ctrl＋左右で切り替え、Windowsキー＋Ctrl＋F4で閉じます（Microsoft）。名前と背景を変えられ、タスクバーやAlt＋Tabの表示範囲は「設定 > システム > マルチタスク」で調整できます。

macOSはMission Controlからスペースを追加し、最大16個まで作れます。Control＋左右で移動し、DockのアプリをControlクリック→「オプション > 割り当て先」でスペースに固定できます（Apple）。

1デスクトップに1つの役割だけを置きます。「調査」「連絡」「請求」に分け、迷ったウィンドウは「受信箱」へ。アプリを1つに絞れば、切り替え先で迷いません。

## FancyZonesで型を固定する

Windowsなら、PowerToysのFancyZonesで独自のゾーンを作れます。エディタはWindowsキー＋Shift＋`、レイアウトは番号を割り当てるとWindowsキー＋Ctrl＋Alt＋数字で呼び出せます。ドラッグ中は既定でShiftキーを押すとゾーンが表示され、Ctrlキーを押すと複数ゾーンにまたがります。同じゾーンのウィンドウはWindowsキー＋PageUp/PageDownで切り替えられます（Microsoft Learn）。標準スナップも上書きできます。ゾーンは増やしすぎず、1つのレイアウトを1週間試します。

## キーボードだけで切り替える

切り替えをキーボードで済ませると、配置は崩れません。WindowsはAlt＋Tabでウィンドウ、Windowsキー＋Tabでタスクビュー、Windowsキー＋数字でタスクバーのアプリを開けます。macOSはCommand＋Tabでアプリを切り替えます（Microsoft、Apple）。よく使うアプリは同じ位置に置き、番号で覚えます。覚え方は[ショートカットキーの覚え方](/sns-affiliate-loop/2026/12/12/keyboard-shortcut-learning/)を参考に。

## 画面が小さいときの工夫

- 1画面に置くのは2枚まで。3枚目は別デスクトップへ。
- ブックマークバーやサイドバーは必要なときだけ表示する。
- 表示倍率（ズーム）で読める範囲を調整する。
- 集中時は最大化や全画面で1枚を主役に。
- 解像度や表示サイズが合わないときは、[モニターの導入前確認](/sns-affiliate-loop/2026/12/11/monitor-checklist/)で確認する。

## 増やしすぎないルール

1. 新しいウィンドウは必要時だけ開き、終わったら閉じる。
2. 30分触らないウィンドウは、別デスクトップへ移すか閉じる。
3. 週末に、使っていないデスクトップとゾーンを減らす。
4. 会議前は、共有画面だけの「会議用」デスクトップを用意する。

## まとめ

- 用途ごとに「主役1枚＋参照1枚」の型を決める。
- Windowsはスナップと仮想デスクトップ、macOSはタイルとスペース。
- FancyZonesで型を固定し、キーボードで切り替える。
- 1デスクトップに1役割。増えたら減らす。

## 参考資料

- Microsoft「Keyboard shortcuts in Windows」: [ページ](https://support.microsoft.com/en-us/windows/keyboard-shortcuts-in-windows-dcc61a57-8ff0-cffe-9796-cb9706c75eec) (確認日: 2026-12-12)
- Microsoft「Configure Multiple Desktops in Windows」: [ページ](https://support.microsoft.com/en-us/windows/use-multiple-desktops-in-windows-36f52e38-5b4a-557b-2ff9-e1a60c976434) (確認日: 2026-12-12)
- Microsoft Learn「FancyZones Window Manager for Windows」: [ページ](https://learn.microsoft.com/en-us/windows/powertoys/fancyzones) (確認日: 2026-12-12)
- Apple「Tile windows on Mac」: [ページ](https://support.apple.com/guide/mac-help/tile-app-windows-mchlef287e5d/mac) (確認日: 2026-12-12)
- Apple「Move and arrange app windows on Mac」: [ページ](https://support.apple.com/guide/mac-help/work-with-app-windows-mchlp2469/mac) (確認日: 2026-12-12)
- Apple「Work in multiple spaces on Mac」: [ページ](https://support.apple.com/guide/mac-help/work-in-multiple-spaces-mh14112/mac) (確認日: 2026-12-12)

## Review

- 判定: **PASS**
- 理由: 構造（`# タイトル`／要約／カテゴリ `desk`／`## Article`／`## 参考資料`）と出典の Markdown リンク＋確認日が揃っています。Windows（Win+矢印／Win+Z／Win+Tab／Win+Ctrl+D・左右・F4／設定 > システム > マルチタスク）と macOS（端・角へのドラッグ、Option ドラッグ、緑のボタン、16 スペース、Control＋左右、Dock の Control クリック > オプション > 割り当て先、Command＋Tab）、FancyZones（エディタ Win+Shift+`、Win+Ctrl+Alt+数字、Shift でゾーン表示、Ctrl で複数ゾーン、Win+PgUp/PgDn、標準スナップの上書き）はすべて引用元と一致します。内部リンク2件は `docs/_posts/2026-12-12-keyboard-shortcut-learning.md` と `docs/_posts/2026-12-11-monitor-checklist.md` に実在し、アンカーテキストも内容に適合。日本語文字数は約1,250字（空白除く本文全体で約1,796字）で1,000〜1,800字の範囲内、editorial.yml のテーマ・範囲にも合致し、HTML・TODO・アフィリエイト表記・未確認の体験談はありません。
- 修正案: なし
