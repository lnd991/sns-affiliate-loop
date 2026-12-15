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

CONFIG_DIR = Path.home() / ".config" / "social-upload"
CLIENT_FILE = CONFIG_DIR / "tiktok_client.json"
TOKEN_FILE = CONFIG_DIR / "tiktok_token.json"
API = "https://open.tiktokapis.com"


def load_json(path: Path) -> dict:
    if not path.exists():
        raise SystemExit(f"Missing {path} (see module docstring for setup)")
    return json.loads(path.read_text(encoding="utf-8"))


def save_json(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")


def auth_url(client: dict) -> str:
    params = (
        f"client_key={client['client_key']}"
        f"&scope=user.info.basic,video.publish"
        f"&response_type=code"
        f"&redirect_uri={client['redirect_uri']}"
        f"&state=loopblog-upload"
    )
    return f"https://www.tiktok.com/v2/auth/authorize/?{params}"


def exchange_code(code: str) -> None:
    client = load_json(CLIENT_FILE)
    r = requests.post(
        f"{API}/v2/oauth/token/",
        data={
            "client_key": client["client_key"],
            "client_secret": client["client_secret"],
            "code": code,
            "grant_type": "authorization_code",
            "redirect_uri": client["redirect_uri"],
        },
        timeout=30,
    )
    r.raise_for_status()
    tok = r.json()
    if "access_token" not in tok:
        raise SystemExit(f"Token exchange failed: {tok}")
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
    r.raise_for_status()
    body = r.json()
    if body.get("error", {}).get("code") not in (None, "ok"):
        raise SystemExit(f"TikTok API error on {path}: {body['error']}")
    return body.get("data", {})


def upload_video(file: Path, title: str, privacy: str, dry_run: bool) -> None:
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
    data = api_post(
        "/v2/post/publish/video/init/",
        token,
        {
            "post_info": {
                "title": title[:2200],
                "privacy_level": privacy,
                "disable_duet": False,
                "disable_comment": False,
                "disable_stitch": False,
            },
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
        if status in ("FAILED", "PUBLISH_FAILED"):
            raise SystemExit(f"TikTok publish failed: {st}")
        time.sleep(15)
    raise SystemExit("Timed out waiting for TikTok publish status")


def main() -> None:
    ap = argparse.ArgumentParser(description="Upload a video to TikTok (Content Posting API, Direct Post)")
    ap.add_argument("--file", help="MP4 file to upload")
    ap.add_argument("--title", help="Caption/title text")
    ap.add_argument("--privacy", default="SELF_ONLY", choices=["SELF_ONLY", "PUBLIC_TO_EVERYONE", "MUTUAL_FOLLOW_FRIENDS"])
    ap.add_argument("--auth-url", action="store_true", help="Print the OAuth authorize URL and exit")
    ap.add_argument("--exchange-code", help="Exchange an OAuth code for tokens and exit")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    if args.auth_url:
        print(auth_url(load_json(CLIENT_FILE)))
        return
    if args.exchange_code:
        exchange_code(args.exchange_code)
        return
    if not args.file or not args.title:
        ap.error("--file and --title are required")
    upload_video(Path(args.file), args.title, args.privacy, args.dry_run)


if __name__ == "__main__":
    main()
