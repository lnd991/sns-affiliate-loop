"""Upload a video to TikTok with the Content Posting API (Direct Post).

One-command equivalent of upload_to_youtube.py for TikTok:

  python upload_to_tiktok.py --file short.mp4 --title "..." [--privacy SELF_ONLY]

Setup (one time):
  1. developers.tiktok.com -> create app, add Content Posting API product,
     enable Direct Post, request the video.publish scope.
  2. Save client_key/client_secret to ~/.config/social-upload/tiktok_client.json
  3. python upload_to_tiktok.py --auth-url   (open URL, consent, copy code)
     python upload_to_tiktok.py --exchange-code <code from redirect URL>

Until the app passes TikTok's audit, direct posts are restricted to
private viewing (SELF_ONLY). After audit pass, --privacy PUBLIC_TO_EVERYONE
posts publicly. Tokens live in ~/.config/social-upload/tiktok_token.json
(refreshed automatically). Never commit or share the config directory.
"""

import argparse
import json
import sys
import time
from pathlib import Path

import requests

import os

CONFIG_DIR = Path.home() / ".config" / "social-upload"
CLIENT_FILE = Path(os.environ.get("TIKTOK_CLIENT_FILE", CONFIG_DIR / "tiktok_client.json"))
TOKEN_FILE = Path(os.environ.get("TIKTOK_TOKEN_FILE", CONFIG_DIR / "tiktok_token.json"))
API = "https://open.tiktokapis.com"


def load_json(path: Path) -> dict:
    if not path.exists():
        raise SystemExit(f"Missing {path} (see module docstring for setup)")
    return json.loads(path.read_text(encoding="utf-8"))


def save_json(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")


PKCE_FILE = CONFIG_DIR / "tiktok_pkce.json"


def gen_pkce() -> tuple[str, str]:
    import base64
    import hashlib
    import secrets

    import string

    alphabet = string.ascii_letters + string.digits + "-._~"
    verifier = "".join(secrets.choice(alphabet) for _ in range(128))
    # TikTok Desktop PKCE quirk: challenge is the HEX encoding of
    # SHA256(verifier), not the RFC7636 base64url form (official docs:
    # "use hex encoding of SHA256 to generate the code challenge").
    challenge = hashlib.sha256(verifier.encode()).hexdigest()
    return verifier, challenge


def auth_url(client: dict, verifier: str | None = None) -> str:
    if os.environ.get("TIKTOK_NO_PKCE"):
        return (
            f"https://www.tiktok.com/v2/auth/authorize/?client_key={client['client_key']}"
            f"&scope=user.info.basic,video.publish,video.upload&response_type=code"
            f"&redirect_uri={client['redirect_uri']}&state=loopblog-upload"
        )
    method = os.environ.get("TIKTOK_PKCE_METHOD", "S256")
    if verifier is None:
        verifier, s256_challenge = gen_pkce()
        save_json(PKCE_FILE, {"verifier": verifier})
    else:
        import base64
        import hashlib

        s256_challenge = hashlib.sha256(verifier.encode()).hexdigest()
    challenge = verifier if method.lower() == "plain" else s256_challenge
    params = (
        f"client_key={client['client_key']}"
        f"&scope=user.info.basic,video.publish,video.upload"
        f"&response_type=code"
        f"&redirect_uri={client['redirect_uri']}"
        f"&state=loopblog-upload"
        f"&code_challenge={os.environ.get('TIKTOK_PKCE_PADDED') and challenge.replace('=', '%3D') or challenge}"
        f"&code_challenge_method={method}"
    )
    return f"https://www.tiktok.com/v2/auth/authorize/?{params}"


def auth_local(timeout_seconds: int = 600) -> None:
    """Run a localhost redirect server, open the consent URL, capture code."""
    import threading
    import webbrowser
    from http.server import BaseHTTPRequestHandler, HTTPServer
    from urllib.parse import parse_qs, urlparse

    client = load_json(CLIENT_FILE)
    captured: dict = {}

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            qs = parse_qs(urlparse(self.path).query)
            if "code" in qs:
                captured["code"] = qs["code"][0]
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(b"<html><body><h2>Authorization received.</h2><p>You can close this tab and return to the terminal.</p></body></html>")

        def log_message(self, *args):
            pass

    server = HTTPServer(("127.0.0.1", 3455), Handler)
    server.timeout = 1
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    url = auth_url(client)
    print("Open this URL in your browser and consent:\n" + url)
    import os

    if os.environ.get("LOOP_ALLOW_BROWSER_OPEN"):
        try:
            webbrowser.open(url)
        except Exception:
            pass
    deadline = time.time() + timeout_seconds
    while time.time() < deadline and "code" not in captured:
        server.handle_request()
    server.shutdown()
    if "code" not in captured:
        raise SystemExit("Timed out waiting for OAuth code on http://127.0.0.1:3455/callback/")
    exchange_code(captured["code"])


def exchange_code(code: str) -> None:
    client = load_json(CLIENT_FILE)
    verifier = None
    if PKCE_FILE.exists() and not os.environ.get("TIKTOK_NO_PKCE"):
        try:
            verifier = json.loads(PKCE_FILE.read_text(encoding="utf-8"))["verifier"]
        except Exception:
            verifier = None
    base = {
        "client_key": client["client_key"],
        "client_secret": client["client_secret"],
        "code": code,
        "grant_type": "authorization_code",
        "redirect_uri": client["redirect_uri"],
    }
    # TikTok has been observed to reject some verifier encodings; try the
    # documented form-encoded request first, then JSON, then without the
    # verifier, all with the same (possibly still-valid) code.
    variants = []
    if verifier:
        variants.append(("form+verifier", {**base, "code_verifier": verifier}, "form"))
        variants.append(("json+verifier", {**base, "code_verifier": verifier}, "json"))
    variants.append(("form-no-verifier", dict(base), "form"))
    variants.append(("json-no-verifier", dict(base), "json"))

    tok = None
    last: dict | None = None
    for name, payload, encoding in variants:
        try:
            if encoding == "form":
                r = requests.post(f"{API}/v2/oauth/token/", data=payload, timeout=30)
            else:
                r = requests.post(f"{API}/v2/oauth/token/", json=payload, timeout=30)
            body = r.json()
        except Exception as exc:
            print(f"exchange variant {name}: request error {exc}")
            continue
        if "access_token" in body:
            print(f"exchange succeeded with variant: {name}")
            tok = body
            break
        last = body
        print(f"exchange variant {name}: {body.get('error')} {body.get('error_description', '')}")
    if tok is None:
        raise SystemExit(f"Token exchange failed all variants: {last}")
    tok["expires_at_epoch"] = int(time.time()) + int(tok.get("expires_in", 86400))
    tok["refresh_expires_at_epoch"] = int(time.time()) + int(tok.get("refresh_expires_in", 31536000))
    save_json(TOKEN_FILE, tok)
    print(f"Saved tokens to {TOKEN_FILE} (open_id={tok.get('open_id')})")


def get_access_token() -> str:
    tok = load_json(TOKEN_FILE)
    if tok.get("expires_at_epoch", 0) > time.time() + 300:
        return tok["access_token"]
    client = load_json(CLIENT_FILE)
    r = requests.post(
        f"{API}/v2/oauth/token/",
        data={
            "client_key": client["client_key"],
            "client_secret": client["client_secret"],
            "grant_type": "refresh_token",
            "refresh_token": tok["refresh_token"],
        },
        timeout=30,
    )
    r.raise_for_status()
    new = r.json()
    if "access_token" not in new:
        raise SystemExit(f"Token refresh failed: {new}")
    new["expires_at_epoch"] = int(time.time()) + int(new.get("expires_in", 86400))
    new["refresh_expires_at_epoch"] = int(time.time()) + int(new.get("refresh_expires_in", 31536000))
    save_json(TOKEN_FILE, new)
    print("Refreshed TikTok access token")
    return new["access_token"]


def api_post(path: str, token: str, payload: dict) -> dict:
    r = requests.post(
        f"{API}{path}",
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json; charset=UTF-8"},
        json=payload,
        timeout=60,
    )
    if r.status_code >= 400:
        raise SystemExit(f"TikTok API HTTP {r.status_code} on {path}: {r.text[:500]}")
    body = r.json()
    if body.get("error", {}).get("code") not in (None, "ok"):
        raise SystemExit(f"TikTok API error on {path}: {body['error']}")
    return body.get("data", {})


def upload_video(file: Path, title: str, privacy: str, dry_run: bool, draft: bool = False) -> None:
    if dry_run:
        print(f"[dry-run] would post {file} title={title!r} privacy={privacy}")
        return
    size = file.stat().st_size
    token = get_access_token()
    info = api_post("/v2/post/publish/creator_info/query/", token, {})
    print(f"Creator: @{info.get('creator_username')} privacy options={info.get('privacy_level_options')}")
    max_dur = info.get("max_video_post_duration_sec")
    print(f"max_video_post_duration_sec={max_dur}")
    if privacy not in (info.get("privacy_level_options") or [privacy]):
        print(f"WARNING: requested privacy {privacy} not in creator options; TikTok may reject or downgrade")

    chunk_size = size if size <= 64 * 1024 * 1024 else 10 * 1024 * 1024
    total_chunks = (size + chunk_size - 1) // chunk_size
    extra_top = {}
    if draft:
        # Upload-as-draft endpoint (requires video.upload scope).
        init_path = "/v2/post/publish/inbox/video/init/"
        post_info = {"title": title[:2200]}
    else:
        init_path = "/v2/post/publish/video/init/"
        post_info = {
            "title": title[:2200],
            "privacy_level": privacy,
            "disable_duet": False,
            "disable_comment": False,
            "disable_stitch": False,
        }
    data = api_post(
        init_path,
        token,
        {
            **extra_top,
            "post_info": post_info,
            "source_info": {
                "source": "FILE_UPLOAD",
                "video_size": size,
                "chunk_size": chunk_size,
                "total_chunk_count": total_chunks,
            },
        },
    )
    publish_id = data["publish_id"]
    upload_url = data["upload_url"]
    print(f"publish_id={publish_id} chunks={total_chunks}")

    with open(file, "rb") as f:
        for i in range(total_chunks):
            chunk = f.read(chunk_size)
            start = i * chunk_size
            end = start + len(chunk)
            r = requests.put(
                upload_url,
                data=chunk,
                headers={
                    "Content-Type": "video/mp4",
                    "Content-Length": str(len(chunk)),
                    "Content-Range": f"bytes {start}-{end - 1}/{size}",
                },
                timeout=600,
            )
            r.raise_for_status()
            print(f"chunk {i + 1}/{total_chunks} sent ({end}/{size})")

    deadline = time.time() + 600
    while time.time() < deadline:
        st = api_post("/v2/post/publish/status/fetch/", token, {"publish_id": publish_id})
        status = st.get("status")
        print(f"status: {status}")
        if status == "PUBLISH_COMPLETE":
            print(f"Posted. publish_id={publish_id}")
            return
        if draft and status == "SEND_TO_USER_INBOX":
            # Draft uploads terminate at the inbox-delivery stage (measured
            # 2026-12-15 on sandbox: status stayed SEND_TO_USER_INBOX).
            print(f"Draft delivered to TikTok inbox. publish_id={publish_id}")
            return
        if status in ("FAILED", "PUBLISH_FAILED"):
            raise SystemExit(f"TikTok publish failed: {st}")
        time.sleep(15)
    raise SystemExit("Timed out waiting for TikTok publish status")


def main() -> None:
    ap = argparse.ArgumentParser(description="Upload a video to TikTok (Content Posting API, Direct Post)")
    ap.add_argument("--file", help="MP4 file to upload")
    ap.add_argument("--title", help="Caption/title text")
    ap.add_argument("--privacy", default="SELF_ONLY", choices=["SELF_ONLY", "PUBLIC_TO_EVERYONE", "MUTUAL_FOLLOW_FRIENDS"])
    ap.add_argument("--draft", action="store_true", help="Upload as draft (inbox) instead of direct post")
    ap.add_argument("--auth-url", action="store_true", help="Print the OAuth authorize URL and exit")
    ap.add_argument("--exchange-code", help="Exchange an OAuth code for tokens and exit")
    ap.add_argument("--auth-local", action="store_true", help="Run localhost redirect server (127.0.0.1:3455), capture code, exchange")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    if args.auth_url:
        print(auth_url(load_json(CLIENT_FILE)))
        return
    if args.exchange_code:
        exchange_code(args.exchange_code)
        return
    if args.auth_local:
        auth_local()
        return
    if not args.file or not args.title:
        ap.error("--file and --title are required")
    upload_video(Path(args.file), args.title, args.privacy, args.dry_run, draft=args.draft)


if __name__ == "__main__":
    main()
