#!/usr/bin/env bash
set -euo pipefail

DRAFT=""
MODE="human"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --draft) DRAFT="${2:-}"; shift 2 ;;
    --mode) MODE="${2:-}"; shift 2 ;;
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

# --- Extract content -----------------------------------------------------
BODY=""
if grep -q '^## Draft' "${DRAFT}"; then
  BODY=$(awk '/^## Draft/{f=1;next} /^## /{f=0} f' "${DRAFT}" \
    | grep '本文:' \
    | sed -e 's/^.*本文: *//' -e 's/^「//' -e 's/」$//') || true
fi
if [ -z "${BODY}" ]; then
  BODY=$(grep -oP '本文: .*' "${DRAFT}" | head -n1 | sed 's/^.*本文: //') || true
fi
if [ -z "${BODY}" ]; then
  echo "Error: no draft text found ('本文:') in ${DRAFT}" >&2
  exit 1
fi

TITLE=$(grep -m1 '^# ' "${DRAFT}" | sed 's/^# //') || true
TITLE="${TITLE:-$(basename "${DRAFT}" .md)}"
DESCRIPTION=$(printf '%s\n' "${BODY}" | sed 's/<[^>]*>//g' | awk 'NF{print;exit}' | sed 's/^「//' | sed 's/」$//' | sed 's/"/\\"/g')
DESCRIPTION="${DESCRIPTION:-${TITLE}}"

CATEGORY="choice"
case "${TITLE}" in
  *収納*|*保管*|*ポケット*|*荷造り*) CATEGORY="storage" ;;
  *洗浄*|*手入れ*|*匂い*|*撥水*|*防水*|*ファスナー*) CATEGORY="care" ;;
  *旅行*|*雨*|*持ち出し*|*背負い*|*通勤*|*初心者*) CATEGORY="carry" ;;
esac

# Optional affiliate link line: "- アフィリエイトリンク: <url>"
LINK=$(awk '/^## Draft/{f=1;next} /^## /{f=0} f' "${DRAFT}" \
  | grep 'アフィリエイトリンク:' \
  | sed -e 's/^.*アフィリエイトリンク: *//' -e 's/^`//' -e 's/`$//') || true
if printf '%s' "${LINK}" | grep -qE 'プレースホルダー|placeholder|^$'; then
  LINK=""
fi

# Optional hero image: "- 画像: /assets/img/post-011.svg"
IMAGE=$(grep -m1 '画像:' "${DRAFT}" | sed -e 's/^.*画像: *//') || true
if [ -n "${IMAGE}" ] && [ ! -f "${PUBLISH_STATIC_DIR:-docs}${IMAGE}" ]; then
  echo "Warning: image not found: ${PUBLISH_STATIC_DIR:-docs}${IMAGE} (front matter skipped)" >&2
  IMAGE=""
fi

# --- Safety guard: refuse to publish unresolved placeholders ------------
if printf '%s' "${BODY}${LINK}" | grep -qE '\[[^]]*(プレースホルダー|placeholder)[^]]*\]|TODO|TBD'; then
  if [ "${ALLOW_PLACEHOLDER:-false}" != "true" ]; then
    echo "Error: draft still contains placeholders (affiliate link / TODO)." >&2
    echo "       Fix the draft, or set ALLOW_PLACEHOLDER=true to override." >&2
    exit 1
  fi
  echo "Warning: publishing draft with unresolved placeholders (ALLOW_PLACEHOLDER=true)." >&2
fi

# --- Build post ----------------------------------------------------------
SITE_DIR="${PUBLISH_STATIC_DIR:-docs}"
POSTS_DIR="${SITE_DIR}/_posts"
DATE="${PUBLISH_DATE:-$(date -u +%F)}"
SLUG=$(basename "${DRAFT}" .md | tr '[:upper:]' '[:lower:]' | sed -e 's/[^a-z0-9]\+/-/g' -e 's/^-//' -e 's/-$//')
POST_FILE="${POSTS_DIR}/${DATE}-${SLUG}.md"

HTML=$(printf '%s\n' "${BODY}" | awk 'NF' | sed -e 's/&/\&amp;/g' -e 's/</\&lt;/g' -e 's/>/\&gt;/g' -e 's/^/<p>/' -e 's/$/<\/p>/')

SAFE_TITLE=$(printf '%s' "${TITLE}" | sed 's/"/\\"/g')

if [ "${PUBLISH_MOCK:-true}" = "true" ]; then
  echo "[MOCK][Publish] mode=${MODE} draft=${DRAFT} -> would write ${POST_FILE} (PUBLISH_MOCK=true)"
  echo "--- title: ${TITLE}"
  echo "--- body ---"
  printf '%s\n' "${HTML}"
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

cat > "${POST_FILE}" <<EOF
---
layout: post
title: "${SAFE_TITLE}"
description: "${DESCRIPTION}"
category: ${CATEGORY}
date: ${DATE} 09:00:00 +0000
${IMAGE_LINE}
${AFFILIATE_FLAG}
${AFFILIATE_LINK_LINE}
---

${HTML}
EOF

echo "Wrote ${POST_FILE}"

# --- Commit & push (static hosting via GitHub Pages) ---------------------
git config user.name "loop-agent"
git config user.email "loop-agent@users.noreply.github.com"
git add "${POST_FILE}"
if git diff --cached --quiet; then
  echo "No changes to publish (post already up to date)."
  exit 0
fi
git commit -m "publish: ${SLUG} (${DATE})"
git pull --rebase --autostash origin "$(git rev-parse --abbrev-ref HEAD)" >/dev/null 2>&1 || true
git push
echo "Publish OK. GitHub Pages will rebuild from ${SITE_DIR}/."
