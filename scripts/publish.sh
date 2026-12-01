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

# Mock mode: zero-cost dry-run (ON by default until real publish API credentials are configured)
if [ "${PUBLISH_MOCK:-true}" = "true" ]; then
  echo "[MOCK][Publish] mode=${MODE} draft=${DRAFT} -> skipped actual publish (PUBLISH_MOCK=true)"
  exit 0
fi

# Real publish via content API (Blog / SEO型 — SNS不使用ルート)
PUBLISH_API_URL="${PUBLISH_API_URL:-}"
PUBLISH_API_TOKEN="${PUBLISH_API_TOKEN:-}"
if [ -z "${PUBLISH_API_URL}" ]; then
  echo "Error: PUBLISH_API_URL is not set. Set PUBLISH_MOCK=false and configure publish API." >&2
  exit 1
fi
if [ -z "${PUBLISH_API_TOKEN}" ]; then
  echo "Error: PUBLISH_API_TOKEN is not set." >&2
  exit 1
fi

# --- Content extraction -------------------------------------------------
BODY=$(grep -oP '本文: .*' "${DRAFT}" | head -n1 | sed 's/^.*本文: //') || true
if [ -z "${BODY}" ]; then
  echo "Error: no draft text found ('本文: ' line) in ${DRAFT}" >&2
  exit 1
fi

TITLE=$(grep -m1 '^# ' "${DRAFT}" | sed 's/^# //') || true
TITLE="${TITLE:-$(basename "${DRAFT}" .md)}"

# --- Safety guard: refuse to publish unresolved placeholders ------------
if printf '%s' "${BODY}" | grep -qE '\[[^]]*プレースホルダー[^]]*\]|TODO|TBD'; then
  if [ "${ALLOW_PLACEHOLDER:-false}" != "true" ]; then
    echo "Error: draft still contains placeholders (affiliate link / TODO)." >&2
    echo "       Fix the draft, or set ALLOW_PLACEHOLDER=true to override." >&2
    exit 1
  fi
  echo "Warning: publishing draft with unresolved placeholders (ALLOW_PLACEHOLDER=true)." >&2
fi

# --- Build payload ------------------------------------------------------
# Real mode publishes live by default; override with PUBLISH_STATUS=draft for staging.
STATUS="${PUBLISH_STATUS:-publish}"
if ! command -v jq >/dev/null 2>&1; then
  echo "Error: jq is required." >&2
  exit 1
fi

PAYLOAD=$(jq -n --arg title "${TITLE}" --arg content "${BODY}" --arg status "${STATUS}" \
  '{title: $title, content: $content, status: $status}')

# --- Send ----------------------------------------------------------------
HTTP_CODE=$(curl -sS -o /tmp/publish-response.json -w '%{http_code}' \
  -X POST "${PUBLISH_API_URL}" \
  -H "Authorization: Bearer ${PUBLISH_API_TOKEN}" \
  -H "Content-Type: application/json" \
  -d "${PAYLOAD}") || {
    echo "Error: curl failed while calling publish API." >&2
    exit 1
  }

echo "Publish status=${STATUS} mode=${MODE} http=${HTTP_CODE}"
cat /tmp/publish-response.json
echo

case "${HTTP_CODE}" in
  2??) echo "Publish OK." ;;
  *)   echo "Error: publish API returned HTTP ${HTTP_CODE}." >&2; exit 1 ;;
esac
