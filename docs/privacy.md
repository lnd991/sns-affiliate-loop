---
layout: null
title: プライバシーポリシー
permalink: /privacy.html
---
<!DOCTYPE html>
<html lang="ja">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#1e40af">
  <title>プライバシーポリシー | {{ site.title }}</title>
  <meta name="description" content="Loop Blog のプライバシーポリシー">
  <meta name="robots" content="noindex,follow">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="ja_JP">
  <meta property="og:title" content="プライバシーポリシー | {{ site.title }}">
  <meta property="og:description" content="Loop Blog のプライバシーポリシー">
  <link rel="icon" href="{{ '/assets/img/favicon.svg' | relative_url }}" type="image/svg+xml">
  <link rel="stylesheet" href="{{ '/assets/style.css' | relative_url }}">
  {% include analytics.html %}
</head>
<body>
  <a class="skip-link" href="#main">本文へスキップ</a>
  <header class="site">
    <div class="inner">
      <a class="brand" href="{{ site.baseurl }}/"><svg class="brand-mark" viewBox="0 0 64 64" aria-hidden="true" focusable="false"><defs><linearGradient id="brandGrad" x1="0" y1="0" x2="64" y2="64"><stop stop-color="#3b82f6"/><stop offset="1" stop-color="#1e40af"/></linearGradient></defs><rect width="64" height="64" rx="16" fill="url(#brandGrad)"/><g fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round"><path d="M20 34a12 12 0 1 1 6 10"/><path d="M18 28v6h6"/></g></svg>{{ site.title }}</a>
      <nav><a href="{{ site.baseurl }}/">記事一覧</a></nav>
    </div>
  </header>
  <main id="main">
    <div class="hero">
      <h1>プライバシーポリシー</h1>
    </div>

    <h2>アクセス解析・イベント計測</h2>
    <p>当サイトでは、利用状況の把握と記事改善のために Google Analytics 4 (GA4) を使用しています。GA4 は Cookie や類似技術を利用し、閲覧したページ、参照元、ブラウザー・端末に関する情報などを収集する場合があります。個人を特定する情報を当サイトからGA4へ送信しないように運用していますが、収集・処理の詳細は Google のサービス設定やポリシーにも依存します。</p>
    <p>当サイトでは、広告リンクのクリック (affiliate_click)、ページのスクロール到達度 (scroll_depth)、サイト内検索 (site_search) などのイベントを計測します。これらはサイト上の操作を示すもので、商品購入や申込みの成果を意味しません。成果は各アフィリエイト事業者の管理画面で別途確認します。</p>
    <p>ブラウザーの設定で Cookie を削除・制限できます。設定によってはアクセス解析が正しく記録されない場合があります。GA4 によるデータの取扱いについては、Google のプライバシー関連情報もご確認ください。</p>

    <h2>アフィリエイトプログラム</h2>
    <p>当サイトには、A8.net などのアフィリエイト広告リンクや広告計測用画像が含まれる場合があります。広告リンクを開くと、リンク先の事業者やアフィリエイト事業者に遷移し、クリック・成果計測のためにアクセス情報が送信されることがあります。各事業者による情報の取扱いは、それぞれのプライバシーポリシーをご確認ください。</p>
    <p>広告リンク経由で購入・申込みが行われた場合、当サイトに紹介料が支払われることがあります。広告を含む記事では、その旨を記事内に表示します。広告のクリック計測と購入・申込みの成果計測は別のものです。</p>

    <h2>免責事項</h2>
    <p>当サイトの情報は正確性の確保に努めていますが、内容の完全性や最新性を保証するものではありません。商品の仕様・価格・在庫・販売条件はリンク先でご確認ください。購入・利用に関する判断は利用者ご自身の責任で行ってください。</p>

    <h2>お問い合わせ</h2>
    <p>お問い合わせはリポジトリの Issue よりご連絡ください。Issue は公開されるため、住所・電話番号などの個人情報を投稿しないでください。</p>

    <p class="back"><a href="{{ site.baseurl }}/">← 記事一覧</a></p>
  </main>
  <footer class="site">
    <div class="inner">
      <p class="footer-brand">{{ site.title }}</p>
      <nav class="footer-nav" aria-label="フッターメニュー">
        <a href="{{ site.baseurl }}/">記事一覧</a>
        <a href="{{ '/search.html' | relative_url }}">記事検索</a>
        <a href="{{ site.baseurl }}/privacy.html">プライバシーポリシー</a>
        <a href="{{ '/feed.xml' | relative_url }}">RSS</a>
      </nav>
    </div>
  </footer>
</body>
</html>
