# CSS レイアウト メモ（2026-12-21）

## 基本

- ボックス（margin / padding / border）
- flexbox: 横並び・中央寄せ
- grid: 格子
- position: absolute / relative

## よく使う

```css
.center { display: flex; align-items: center; justify-content: center; }
```

## 縦型（1080×1920）

- セーフエリアを意識（下はプラットフォームUI）
- 文字は大きく
- 余白を確保

## 注意

- 幅は % か vw、最大幅で制限
- 長い日本語は overflow-wrap: anywhere
- はみ出しは overflow で確認
