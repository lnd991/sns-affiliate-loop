#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT
cd "$ROOT"

mkdir -p "$TMP_DIR/site/assets/img" "$TMP_DIR/site/_data"
printf '<svg xmlns="http://www.w3.org/2000/svg"></svg>\n' > "$TMP_DIR/site/assets/img/test.svg"
cat > "$TMP_DIR/site/_data/editorial.yml" <<'EOF'
default_category: choice
categories:
  - key: choice
  - key: carry
  - key: reading-notes
EOF
cat > "$TMP_DIR/valid.md" <<'EOF'
# Test article

- 要約: A concise summary.
- カテゴリ: carry
- 画像: /assets/img/test.svg
- アフィリエイトリンク: https://rpx.a8.net/example

## Article

## A practical section

This is a test article with a clear checklist.

## Review

- 判定: **PASS**
- 理由: Test review.
- 修正案: なし
EOF

PUBLISH_MOCK=true PUBLISH_STATIC_DIR="$TMP_DIR/site" \
  bash scripts/publish.sh --draft "$TMP_DIR/valid.md" --mode human --affiliate-approved > "$TMP_DIR/pass.out"
grep -Fq 'category: carry' "$TMP_DIR/pass.out"
grep -Fq 'image: /assets/img/test.svg' "$TMP_DIR/pass.out"
grep -Fq 'affiliate_link: https://rpx.a8.net/example' "$TMP_DIR/pass.out"
grep -Fq '## A practical section' "$TMP_DIR/pass.out"

if PUBLISH_MOCK=true PUBLISH_STATIC_DIR="$TMP_DIR/site" \
  bash scripts/publish.sh --draft "$TMP_DIR/valid.md" --mode human > "$TMP_DIR/no-approval.out" 2>&1; then
  echo "Expected an affiliate link without approval to be rejected." >&2
  exit 1
fi
grep -Fq 'no approval was supplied' "$TMP_DIR/no-approval.out"

sed 's/- カテゴリ: carry/- カテゴリ: reading-notes/' "$TMP_DIR/valid.md" > "$TMP_DIR/custom-category.md"
PUBLISH_MOCK=true PUBLISH_STATIC_DIR="$TMP_DIR/site" \
  bash scripts/publish.sh --draft "$TMP_DIR/custom-category.md" --mode human --affiliate-approved > "$TMP_DIR/custom-category.out"
grep -Fq 'category: reading-notes' "$TMP_DIR/custom-category.out"

sed 's/- カテゴリ: carry/- カテゴリ: unknown/' "$TMP_DIR/valid.md" > "$TMP_DIR/unknown-category.md"
if PUBLISH_MOCK=true PUBLISH_STATIC_DIR="$TMP_DIR/site" \
  bash scripts/publish.sh --draft "$TMP_DIR/unknown-category.md" --mode human --affiliate-approved > "$TMP_DIR/unknown-category.out" 2>&1; then
  echo "Expected an unconfigured category to be rejected." >&2
  exit 1
fi

sed 's/\*\*PASS\*\*/\*\*FAIL\*\*/' "$TMP_DIR/valid.md" > "$TMP_DIR/fail.md"
if PUBLISH_MOCK=true PUBLISH_STATIC_DIR="$TMP_DIR/site" \
  bash scripts/publish.sh --draft "$TMP_DIR/fail.md" --mode human --affiliate-approved > "$TMP_DIR/fail.out" 2>&1; then
  echo "Expected a non-PASS review to be rejected." >&2
  exit 1
fi

sed 's/A concise summary\./TODO/' "$TMP_DIR/valid.md" > "$TMP_DIR/placeholder.md"
if PUBLISH_MOCK=true PUBLISH_STATIC_DIR="$TMP_DIR/site" \
  bash scripts/publish.sh --draft "$TMP_DIR/placeholder.md" --mode human --affiliate-approved > "$TMP_DIR/placeholder.out" 2>&1; then
  echo "Expected a placeholder in metadata to be rejected." >&2
  exit 1
fi

echo "publish tests passed"
