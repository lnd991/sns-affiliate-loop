# React 基本メモ（2026-12-21）

## 基本

- コンポーネント = 部品
- props（外から渡す）
- state（中で変わる）
- 条件付き描画とリスト

## 書き方

```tsx
const Hello: React.FC<{ name: string }> = ({ name }) => (
  <p>こんにちは、{name}さん</p>
);
```

## 注意

- key をリストに付ける
- state は直接変えない（setX）
- コンポーネントは小さく分ける

## Remotion との関係

- フレーム（useCurrentFrame）でアニメーション
- コンポーネントを組み合わせて動画を作る
