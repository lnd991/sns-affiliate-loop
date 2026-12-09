#!/usr/bin/env bash
set -euo pipefail

DRAFT=""
MODE="human"
AFFILIATE_APPROVED="false"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --draft) DRAFT="${2:-}"; shift 2 ;;
    --mode) MODE="${2:-}"; shift 2 ;;
    --affiliate-approved) AFFILIATE_APPROVED="true"; shift ;;
    *) echo "Warning: unknown arg: $1" >&2; shift ;;
  esac
done

if [ -z "${DRAFT}" ]; then
  echo "Error: --draft is required" >&2
  exit 1
fi
if [ ! -f "${DRAFT}" ]; then
  echo "Error: draft not found: ${DRAFT}" >&2
  exit 1
fi

MODE="${MODE:-human}"
SITE_DIR="${PUBLISH_STATIC_DIR:-docs}"
EDITORIAL_CONFIG="${SITE_DIR}/_data/editorial.yml"
if [ ! -f "${EDITORIAL_CONFIG}" ]; then
  echo "Error: editorial configuration not found: ${EDITORIAL_CONFIG}" >&2
  exit 1
fi

# --- Extract content -----------------------------------------------------
BODY=""
if grep -q '^## Article[[:space:]]*$' "${DRAFT}"; then
  BODY=$(awk '
    /^## Article[[:space:]]*$/ { in_article=1; next }
    /^## Review[[:space:]]*$/ && in_article { exit }
    in_article { print }
  ' "${DRAFT}")
elif grep -q '^## Draft' "${DRAFT}"; then
  BODY=$(awk '
    /^## Draft/ { in_draft=1; next }
    /^## / { in_draft=0 }
    in_draft && /^[[:space:]]*本文:/ {
      sub(/^[[:space:]]*本文:[[:space:]]*/, "")
      sub(/^「/, "")
      sub(/」$/, "")
      print
    }
  ' "${DRAFT}")
fi
if [ -z "${BODY}" ]; then
  echo "Error: no article body found (expected '## Article' or legacy '## Draft') in ${DRAFT}" >&2
  exit 1
fi

TITLE=$(grep -m1 '^# ' "${DRAFT}" | sed 's/^# //') || true
TITLE="${TITLE:-$(basename "${DRAFT}" .md)}"
DESCRIPTION=$(grep -m1 -E '^- (要約|説明):' "${DRAFT}" | sed -E 's/^- (要約|説明):[[:space:]]*//') || true
DESCRIPTION="${DESCRIPTION:-$(printf '%s\n' "${BODY}" | awk 'NF{print;exit}')}"
DESCRIPTION="${DESCRIPTION:-${TITLE}}"
DESCRIPTION=$(printf '%s' "${DESCRIPTION}" | sed -e 's/\\/\\\\/g' -e 's/"/\\"/g')

CATEGORY=$(grep -m1 -E '^- カテゴリ:' "${DRAFT}" | sed -E 's/^- カテゴリ:[[:space:]]*//') || true
if [ -z "${CATEGORY}" ]; then
  CATEGORY=$(sed -n 's/^default_category:[[:space:]]*//p' "${EDITORIAL_CONFIG}" | head -n 1)
fi
if [[ ! "${CATEGORY}" =~ ^[a-z0-9][a-z0-9-]*$ ]]; then
  echo "Error: invalid or missing category '${CATEGORY}'." >&2
  exit 1
fi
if ! grep -Fxq -- "  - key: ${CATEGORY}" "${EDITORIAL_CONFIG}"; then
  echo "Error: category '${CATEGORY}' is not configured in ${EDITORIAL_CONFIG}." >&2
  exit 1
fi

# Optional affiliate link line: "- アフィリエイトリンク: <url>"
LINK=$(grep -m1 -E '^- アフィリエイトリンク:' "${DRAFT}" \
  | sed -E -e 's/^- アフィリエイトリンク:[[:space:]]*//' -e 's/^`//' -e 's/`$//') || true
# Optional affiliate advertiser line: "- アフィリエイト広告主: <名>"
ADVERTISER=$(grep -m1 -E '^- アフィリエイト広告主:' "${DRAFT}" \
  | sed -E -e 's/^- アフィリエイト広告主:[[:space:]]*//') || true
if printf '%s' "${LINK}" | grep -qE 'プレースホルダー|placeholder|^$'; then
  LINK=""
fi
if [ -n "${LINK}" ] && ! printf '%s' "${LINK}" | grep -qE '^https://[^[:space:]"]+$'; then
  echo "Error: affiliate link must be a single HTTPS URL." >&2
  exit 1
fi

# Affiliate links require a recorded advertiser/product/program approval.
# See ADS.md. Pass --affiliate-approved or ALLOW_AFFILIATE_LINK=true only after
# the advertiser, the linked product, and the partnership approval are confirmed.
if [ -n "${LINK}" ] \
  && [ "${AFFILIATE_APPROVED}" != "true" ] \
  && [ "${ALLOW_AFFILIATE_LINK:-false}" != "true" ]; then
  echo "Error: draft contains an affiliate link but no approval was supplied." >&2
  echo "       Confirm the advertiser, product, and program approval, record it in ADS.md," >&2
  echo "       then pass --affiliate-approved (or ALLOW_AFFILIATE_LINK=true)." >&2
  exit 1
fi

if ! grep -Fxq -- '- 判定: **PASS**' "${DRAFT}"; then
  echo "Error: draft must have an exact independent review result '- 判定: **PASS**'." >&2
  exit 1
fi
if printf '%s' "${BODY}" | grep -qE '<[^>]+>'; then
  echo "Error: raw HTML is not allowed in article content; use Markdown." >&2
  exit 1
fi

# Optional hero image: "- 画像: /assets/img/post-011.svg"
IMAGE=$(grep -m1 -E '^- 画像:' "${DRAFT}" | sed -E 's/^- 画像:[[:space:]]*//') || true
if [ -n "${IMAGE}" ]; then
  if ! printf '%s' "${IMAGE}" | grep -qE '^/assets/img/[A-Za-z0-9._-]+$'; then
    echo "Error: image must be a local path under /assets/img/." >&2
    exit 1
  fi
  if [ ! -f "${SITE_DIR}${IMAGE}" ]; then
    echo "Error: image not found: ${SITE_DIR}${IMAGE}" >&2
    exit 1
  fi
fi

# --- Safety guard: refuse to publish unresolved placeholders ------------
if grep -qE '\[[^]]*(プレースホルダー|placeholder)[^]]*\]|TODO|TBD' "${DRAFT}"; then
  if [ "${ALLOW_PLACEHOLDER:-false}" != "true" ]; then
    echo "Error: draft still contains placeholders or TODO/TBD text." >&2
    echo "       Fix the draft, or set ALLOW_PLACEHOLDER=true to override." >&2
    exit 1
  fi
  echo "Warning: publishing draft with unresolved placeholders (ALLOW_PLACEHOLDER=true)." >&2
fi

# --- Build post ----------------------------------------------------------
POSTS_DIR="${SITE_DIR}/_posts"
if [ -n "${PUBLISH_DATE:-}" ]; then
  DATE="${PUBLISH_DATE}"
elif date -u -d '+9 hours' +%F >/dev/null 2>&1; then
  # JST date without relying on TZ support (Git Bash on Windows ignores TZ).
  DATE="$(date -u -d '+9 hours' +%F)"
else
  DATE="$(date -u -v+9H +%F)"
fi
SLUG=$(basename "${DRAFT}" .md | tr '[:upper:]' '[:lower:]' | sed -e 's/[^a-z0-9]\+/-/g' -e 's/^-//' -e 's/-$//')
POST_FILE="${POSTS_DIR}/${DATE}-${SLUG}.md"

SAFE_TITLE=$(printf '%s' "${TITLE}" | sed -e 's/\\/\\\\/g' -e 's/"/\\"/g')

if [ "${PUBLISH_MOCK:-true}" = "true" ]; then
  echo "[MOCK][Publish] mode=${MODE} draft=${DRAFT} -> would write ${POST_FILE} (PUBLISH_MOCK=true)"
  echo "--- metadata ---"
  printf 'title: %s\n' "${TITLE}"
  printf 'description: %s\n' "${DESCRIPTION}"
  printf 'category: %s\n' "${CATEGORY}"
  if [ -n "${IMAGE}" ]; then printf 'image: %s\n' "${IMAGE}"; fi
  if [ -n "${LINK}" ]; then printf 'affiliate_link: %s\n' "${LINK}"; fi
  echo "--- body ---"
  printf '%s\n' "${BODY}"
  exit 0
fi

mkdir -p "${POSTS_DIR}" "${SITE_DIR}"
AFFILIATE_FLAG=""
if [ -n "${LINK}" ]; then AFFILIATE_FLAG="affiliate: true"; fi
AFFILIATE_LINK_LINE=""
if [ -n "${LINK}" ]; then
  SAFE_LINK=$(printf '%s' "${LINK}" | sed 's/"/\\"/g')
  AFFILIATE_LINK_LINE="affiliate_link: \"${SAFE_LINK}\""
fi
IMAGE_LINE=""
if [ -n "${IMAGE}" ]; then IMAGE_LINE="image: ${IMAGE}"; fi
AFFILIATE_ADVERTISER_LINE=""
if [ -n "${ADVERTISER}" ]; then
  SAFE_ADVERTISER=$(printf '%s' "${ADVERTISER}" | sed 's/"/\\"/g')
  AFFILIATE_ADVERTISER_LINE="affiliate_advertiser: \"${SAFE_ADVERTISER}\""
fi

cat > "${POST_FILE}" <<EOF
---
layout: post
title: "${SAFE_TITLE}"
description: "${DESCRIPTION}"
category: ${CATEGORY}
date: ${DATE} 00:00:00 +0900
${IMAGE_LINE}
${AFFILIATE_FLAG}
${AFFILIATE_LINK_LINE}
${AFFILIATE_ADVERTISER_LINE}
---

${BODY}
EOF

echo "Wrote ${POST_FILE}"

# --- Commit & push (static hosting via GitHub Pages) ---------------------
git config user.name "loop-agent"
git config user.email "loop-agent@users.noreply.github.com"
git add "${POST_FILE}"
if [ -n "${IMAGE}" ] && [ -f "${SITE_DIR}${IMAGE}" ]; then
  # Stage the hero image together with the post so the pushed commit is
  # immediately consistent with the static check (image must exist at HEAD).
  git add "${SITE_DIR}${IMAGE}"
fi
if git diff --cached --quiet; then
  echo "No changes to publish (post already up to date)."
  exit 0
fi
git commit -m "publish: ${SLUG} (${DATE})"
git pull --rebase --autostash origin "$(git branch --show-current)"
git push
echo "Publish OK. GitHub Pages will rebuild from ${SITE_DIR}/."
