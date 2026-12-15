"""Upload a Reel to Instagram with the Meta Graph API (Content Publishing).

One-command equivalent of upload_to_youtube.py for Instagram:

  python upload_to_instagram.py --file short.mp4 --caption "..."

Primary path: Facebook Login + resumable upload from a local file
(no public hosting needed):
  container (upload_type=resumable, media_type=REELS)
  -> rupload.facebook.com binary upload
  -> poll status_code=FINISHED
  -> media_publish

Setup (one time):
  1. developers.facebook.com -> create Meta app, add Instagram product.
  2. Professional IG account linked to a Facebook Page.
  3. Save app_id/app_secret to ~/.config/social-upload/instagram_client.json
     ({"app_id": ..., "app_secret": ..., "ig_user_id": ..., "page_id": ...})
  4. python upload_to_instagram.py --auth-url
     python upload_to_instagram.py --exchange-code <code>
     (exchanges for a short-lived token, then a long-lived ~60-day token;
      store in ~/.config/social-upload/instagram_token.json)

Publishing to accounts other than the app's own assets requires
Advanced Access (app review). Rate limit: 100 API posts / 24h.
Never commit or share the config directory.
"""

import argparse
import json
import time
from pathlib import Path

import requests

CONFIG_DIR = Path.home() / ".config" / "social-upload"
CLIENT_FILE = CONFIG_DIR / "instagram_client.json"
TOKEN_FILE = CONFIG_DIR / "instagram_token.json"
GRAPH = "https://graph.facebook.com/v21.0"
SCOPES = "business_management,instagram_basic,instagram_content_publish,pages_show_list,pages_read_engagement"


def load_json(path: Path) -> dict:
    if not path.exists():
        raise SystemExit(f"Missing {path} (see module docstring for setup)")
    return json.loads(path.read_text(encoding="utf-8"))


def save_json(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")


def _check(r, path: str) -> dict:
    # Never raise_for_status(): its message embeds the request URL, which
    # contains the access_token query parameter.
    if not r.ok:
        raise SystemExit(f"Graph {path} failed status={r.status_code} body={r.text[:1000]}")
    return r.json()


def graph_get(path: str, token: str, params: dict | None = None) -> dict:
    r = requests.get(f"{GRAPH}/{path}", params={"access_token": token, **(params or {})}, timeout=60)
    return _check(r, path)


def graph_post(path: str, token: str, data: dict) -> dict:
    r = requests.post(f"{GRAPH}/{path}", data={"access_token": token, **data}, timeout=120)
    return _check(r, path)


def get_page_token() -> str:
    """Facebook Page access token for the linked Page.

    The Instagram API with Facebook Login expects a Page access token
    (docs: Content Publishing, token table). The long-lived *user* token
    from OAuth is exchanged here per run via the page's access_token
    field; /me/accounts no longer lists the Page after it was moved
    under a business portfolio, but the direct field query works.
    """
    client = load_json(CLIENT_FILE)
    user_token = get_token()
    page = graph_get(client["page_id"], user_token, {"fields": "access_token"})
    token = page.get("access_token")
    if not token:
        raise SystemExit("Could not obtain Page access token (page_id/access mismatch?)")
    return token


def auth_url(client: dict) -> str:
    return (
        "https://www.facebook.com/v21.0/dialog/oauth"
        f"?client_id={client['app_id']}&redirect_uri={client['redirect_uri']}"
        f"&scope={SCOPES}&response_type=code"
    )


def exchange_code(code: str) -> None:
    client = load_json(CLIENT_FILE)
    r = requests.get(
        f"{GRAPH}/oauth/access_token",
        params={
            "client_id": client["app_id"],
            "client_secret": client["app_secret"],
            "redirect_uri": client["redirect_uri"],
            "code": code,
        },
        timeout=60,
    )
    r.raise_for_status()
    short = r.json()["access_token"]
    r = requests.get(
        f"{GRAPH}/oauth/access_token",
        params={
            "grant_type": "fb_exchange_token",
            "client_id": client["app_id"],
            "client_secret": client["app_secret"],
            "fb_exchange_token": short,
        },
        timeout=60,
    )
    r.raise_for_status()
    long_lived = r.json()
    token = long_lived["access_token"]
    save_json(
        TOKEN_FILE,
        {
            "access_token": token,
            "expires_at_epoch": int(time.time()) + int(long_lived.get("expires_in", 5184000)),
        },
    )
    print(f"Saved long-lived token to {TOKEN_FILE}")


def get_token() -> str:
    tok = load_json(TOKEN_FILE)
    if tok.get("expires_at_epoch", 0) > time.time() + 86400 * 7:
        return tok["access_token"]
    client = load_json(CLIENT_FILE)
    r = requests.get(
        f"{GRAPH}/oauth/access_token",
        params={
            "grant_type": "fb_exchange_token",
            "client_id": client["app_id"],
            "client_secret": client["app_secret"],
            "fb_exchange_token": tok["access_token"],
        },
        timeout=60,
    )
    r.raise_for_status()
    long_lived = r.json()
    tok["access_token"] = long_lived["access_token"]
    tok["expires_at_epoch"] = int(time.time()) + int(long_lived.get("expires_in", 5184000))
    save_json(TOKEN_FILE, tok)
    print("Refreshed Instagram long-lived token")
    return tok["access_token"]


def upload_reel(file: Path, caption: str, dry_run: bool) -> None:
    if dry_run:
        print(f"[dry-run] would publish Reel: {file} caption={caption[:80]!r}")
        return
    client = load_json(CLIENT_FILE)
    ig_id = client["ig_user_id"]
    # Meta's sample app uses the (long-lived) user token for container
    # creation, rupload and publishing; the Page token obtained via
    # get_page_token() is kept only as a diagnostic fallback.
    token = get_token()

    container = graph_post(
        f"{ig_id}/media",
        token,
        {
            "media_type": "REELS",
            "upload_type": "resumable",
            "caption": caption,
            "share_to_feed": "true",
        },
    )
    creation_id = container["id"]
    # The container response carries the exact rupload URI to use
    # (its API version may differ from GRAPH's; do not hand-build it).
    upload_uri = container.get("uri") or f"https://rupload.facebook.com/ig-api-upload/v21.0/{creation_id}"
    print(f"container={creation_id} upload_uri={upload_uri.split('?')[0]}")

    size = file.stat().st_size
    with open(file, "rb") as f:
        data = f.read()
    r = requests.post(
        upload_uri,
        headers={
            "Authorization": f"OAuth {token}",
            "offset": "0",
            "file_size": str(size),
        },
        data=data,
        timeout=1800,
    )
    if not r.ok:
        print(f"upload failed status={r.status_code} body={r.text[:2000]}")
    r.raise_for_status()
    print(f"upload response: {r.json()}")

    deadline = time.time() + 900
    while time.time() < deadline:
        st = graph_get(creation_id, token, {"fields": "status_code"})
        code = st.get("status_code")
        print(f"container status: {code}")
        if code == "FINISHED":
            break
        if code in ("ERROR", "EXPIRED"):
            raise SystemExit(f"Container failed: {st}")
        time.sleep(20)
    else:
        raise SystemExit("Timed out waiting for container FINISHED")

    published = graph_post(f"{ig_id}/media_publish", token, {"creation_id": creation_id})
    print(f"Published. media_id={published.get('id')}")


def main() -> None:
    ap = argparse.ArgumentParser(description="Upload a Reel to Instagram (Meta Graph API)")
    ap.add_argument("--file", help="MP4 file to upload")
    ap.add_argument("--caption", help="Caption text")
    ap.add_argument("--auth-url", action="store_true", help="Print the Facebook Login URL and exit")
    ap.add_argument("--exchange-code", help="Exchange an OAuth code for a long-lived token and exit")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    if args.auth_url:
        print(auth_url(load_json(CLIENT_FILE)))
        return
    if args.exchange_code:
        exchange_code(args.exchange_code)
        return
    if not args.file or not args.caption:
        ap.error("--file and --caption are required")
    upload_reel(Path(args.file), args.caption, args.dry_run)


if __name__ == "__main__":
    main()
