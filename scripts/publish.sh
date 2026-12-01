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

# --- Config: WordPress REST API (Blog / SEO型 — SNS不使用ルート) ----------
PUBLISH_API_URL="${PUBLISH_API_URL:-}"
PUBLISH_API_TOKEN="${PUBLISH_API_TOKEN:-}"   # WordPress application password
PUBLISH_API_USER="${PUBLISH_API_USER:-}"     # WordPress login name

if [ -z "${PUBLISH_API_URL}" ]; then
  echo "Error: PUBLISH_API_URL is not set (e.g. https://example.com)." >&2
  exit 1
fi
if [ -z "${PUBLISH_API_TOKEN}" ]; then
  echo "Error: PUBLISH_API_TOKEN (application password) is not set." >&2
  exit 1
fi

# Normalize: accept site root or full posts endpoint
case "${PUBLISH_API_URL}" in
  */wp-json/wp/v2/posts) ENDPOINT="${PUBLISH_API_URL}" ;;
  */) ENDPOINT="${PUBLISH_API_URL}wp-json/wp/v2/posts" ;;
  *)  ENDPOINT="${PUBLISH_API_URL}/wp-json/wp/v2/posts" ;;
esac

# --- Content extraction -------------------------------------------------
# Prefer the "## Draft" section; fall back to a "本文: " line.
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

# --- Safety guard: refuse to publish unresolved placeholders ------------
if printf '%s' "${BODY}" | grep -qE '\[[^]]*(プレースホルダー|placeholder)[^]]*\]|TODO|TBD'; then
  if [ "${ALLOW_PLACEHOLDER:-false}" != "true" ]; then
    echo "Error: draft still contains placeholders (affiliate link / TODO)." >&2
    echo "       Fix the draft, or set ALLOW_PLACEHOLDER=true to override." >&2
    exit 1
  fi
  echo "Warning: publishing draft with unresolved placeholders (ALLOW_PLACEHOLDER=true)." >&2
fi

# --- Build payload ------------------------------------------------------
STATUS="${PUBLISH_STATUS:-publish}"
if ! command -v jq >/dev/null 2>&1; then
  echo "Error: jq is required." >&2
  exit 1
fi

# Plain text -> minimal HTML paragraphs
HTML=$(printf '%s\n' "${BODY}" | jq -Rs 'split("\n") | map(select(length>0) | "<p>" + . + "</p>") | join("")')

PAYLOAD=$(jq -n --arg title "${TITLE}" --arg content "${HTML}" --arg status "${STATUS}" \
  '{title: $title, content: $content, status: $status}')

# --- Auth header ---------------------------------------------------------
if [ -n "${PUBLISH_API_USER}" ]; then
  AUTH_HEADER="Authorization: Basic $(printf '%s:%s' "${PUBLISH_API_USER}" "${PUBLISH_API_TOKEN}" | base64 | tr -d '\n')"
else
  AUTH_HEADER="Authorization: Bearer ${PUBLISH_API_TOKEN}"
fi

# --- Send ----------------------------------------------------------------
HTTP_CODE=$(curl -sS -o /tmp/publish-response.json -w '%{http_code}' \
  -X POST "${ENDPOINT}" \
  -H "${AUTH_HEADER}" \
  -H "Content-Type: application/json" \
  -d "${PAYLOAD}") || {
    echo "Error: curl failed while calling publish API." >&2
    exit 1
  }

echo "Publish status=${STATUS} mode=${MODE} http=${HTTP_CODE} endpoint=${ENDPOINT}"
cat /tmp/publish-response.json
echo

case "${HTTP_CODE}" in
  2??) echo "Publish OK." ;;
  401|403) echo "Error: WordPress auth failed (${HTTP_CODE}). Check PUBLISH_API_USER / PUBLISH_API_TOKEN." >&2; exit 1 ;;
  404) echo "Error: endpoint not found (404). Check PUBLISH_API_URL." >&2; exit 1 ;;
  *)   echo "Error: publish API returned HTTP ${HTTP_CODE}." >&2; exit 1 ;;
esac
