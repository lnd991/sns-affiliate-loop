const fs = require('fs');

// Read the original links page
const raw = fs.readFileSync('docs/links/index.html', 'utf8');
const lines = raw.split(/\r?\n/);

// Strip the front matter (lines starting with --- up to the closing ---)
let start = 0;
if (lines[0].trim() === '---') {
  for (let i = 1; i < lines.length; i++) {
    if (lines[i].trim() === '---') { start = i + 1; break; }
  }
}
let body = lines.slice(start).join('\n');

// Fix incorrect permalink URLs (.html suffixes are the real permalinks)
body = body
  .replace(/\/sns-affiliate-loop\/search\/\?/g, '/sns-affiliate-loop/search.html?')
  .replace(/\/sns-affiliate-loop\/search\/'/g, "/sns-affiliate-loop/search.html'")
  .replace(/\/sns-affiliate-loop\/guide\/'/g, "/sns-affiliate-loop/guide.html'")
  .replace(/\/sns-affiliate-loop\/privacy\/'/g, "/sns-affiliate-loop/privacy.html'")
  .replace(/\/sns-affiliate-loop\/about\/'/g, "/sns-affiliate-loop/about.html'");

const head = `---
layout: null
title: Loop Blog Links
description: 在宅ワーク・副業のデスク環境と学び - 記事・カテゴリ・SNSへのリンク集
permalink: /links/
lang: ja
noindex: true
lastmod: 2026-12-14
---
<!DOCTYPE html>
<html lang="ja">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#1e40af">
  <title>Loop Blog Links</title>
  <meta name="description" content="在宅ワーク・副業のデスク環境と学び - 記事・カテゴリ・SNSへのリンク集">
  <meta name="robots" content="noindex,follow">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="ja_JP">
  <meta property="og:site_name" content="{{ site.title }}">
  <meta property="og:title" content="Loop Blog Links">
  <meta property="og:description" content="在宅ワーク・副業のデスク環境と学び - 記事・カテゴリ・SNSへのリンク集">
  <meta property="og:url" content="{{ page.url | absolute_url }}">
  <meta property="og:image" content="{{ '/assets/img/og-default.jpg' | absolute_url }}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <link rel="canonical" href="{{ page.url | absolute_url }}">
  <link rel="icon" href="{{ '/assets/img/favicon.svg' | relative_url }}" type="image/svg+xml">
  <link rel="stylesheet" href="{{ '/assets/style.css' | relative_url }}">
  {% include language-head.html %}
  {% include analytics.html %}
</head>
<body>
  <main>
`;

const foot = `
  </main>
</body>
</html>
`;

fs.writeFileSync('docs/links/index.html', head + body + foot, 'utf8');
console.log('written. total lines:', (head + body + foot).split(/\r?\n/).length);
