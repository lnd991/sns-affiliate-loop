#!/usr/bin/env python3
"""Upload a video to YouTube with the YouTube Data API v3 (one command).

Adapted from Google's official upload_video.py sample (resumable upload with
retry/backoff). Extensions for OpenMontage:
  - credentials searched in $YOUTUBE_CLIENT_SECRETS, then
    ~/.config/openmontage-youtube/client_secrets.json, then ./client_secrets.json;
    the OAuth token cache (token.json) lives next to the secrets file.
  - --export-dir reads an export_bundle directory (video/output.mp4 +
    metadata/metadata.json) so packaging -> upload is a single command.
  - --channel-id verifies the authenticated channel matches the expectation.
  - --publish-after-upload flips privacy private -> public once processing
    completes (verified via videos.list).
  - --dry-run prints the request body without authenticating.

One-time setup:
  1. Google Cloud Console: create/select a project, enable "YouTube Data API v3".
  2. APIs & Services > Credentials > Create OAuth client ID (Desktop app),
     download JSON and save it as client_secrets.json (see search paths above).
     NEVER commit client_secrets.json / token.json.
  3. pip install google-api-python-client google-auth-oauthlib google-auth-httplib2
  4. First run opens a browser for consent; the token is cached afterwards.

Note: the Data API cannot set YouTube Studio's "paid promotion" declaration.
If the video contains branded/affiliate promotion, set it in Studio
(Content > video > Show more > paid promotion) after upload.
"""

from __future__ import annotations

import argparse
import http.client
import json
import os
import random
import sys
import time
from pathlib import Path
from typing import Any, Optional

try:
    import httplib2
    from google.auth.transport import requests as google_requests
    from google.oauth2 import credentials as oauth2_credentials
    from google_auth_oauthlib import flow as oauth_flow
    from googleapiclient import discovery, errors, http as media_http
except ImportError as exc:  # pragma: no cover - import guard
    sys.exit(
        "Missing YouTube upload dependencies. Install with:\n"
        "  pip install google-api-python-client google-auth-oauthlib google-auth-httplib2\n"
        f"(import error: {exc})"
    )

httplib2.RETRIES = 1
MAX_RETRIES = 10
RETRIABLE_EXCEPTIONS = (
    httplib2.HttpLib2Error,
    OSError,
    http.client.NotConnected,
    http.client.IncompleteRead,
    http.client.ImproperConnectionState,
    http.client.CannotSendRequest,
    http.client.CannotSendHeader,
    http.client.ResponseNotReady,
    http.client.BadStatusLine,
)
RETRIABLE_STATUS_CODES = (500, 502, 503, 504)
# Full manage scope: youtube.upload alone cannot call channels.list /
# videos.list / videos.update / thumbnails.set (403 insufficient scopes).
YOUTUBE_SCOPES = ["https://www.googleapis.com/auth/youtube"]
VALID_PRIVACY_STATUSES = ("public", "private", "unlisted")
DEFAULT_CATEGORY = "28"  # Science & Technology


def find_client_secrets() -> Path:
    candidates: list[Path] = []
    env = os.environ.get("YOUTUBE_CLIENT_SECRETS")
    if env:
        candidates.append(Path(env))
    candidates.append(Path.home() / ".config" / "openmontage-youtube" / "client_secrets.json")
    candidates.append(Path.cwd() / "client_secrets.json")
    candidates.append(Path(__file__).resolve().parent / "client_secrets.json")
    for c in candidates:
        if c.is_file():
            return c
    raise SystemExit(
        "client_secrets.json not found. Looked in:\n"
        + "\n".join(f"  {c}" for c in candidates)
        + "\nCreate an OAuth 2.0 Desktop app client in Google Cloud Console "
        "(YouTube Data API v3 enabled) and save the JSON to one of these paths."
    )


def get_authenticated_service(secrets_path: Path) -> Any:
    token_path = secrets_path.with_name("token.json")
    creds = None
    if token_path.is_file():
        # Granted scopes are recorded in token.json itself; comparing
        # Credentials.scopes is unreliable because loading with the requested
        # scopes masks a narrower previously-granted token.
        try:
            stored = json.loads(token_path.read_text(encoding="utf-8"))
            # google-auth token files use "scopes" (list); older ones "scope" (string).
            raw_scopes = stored.get("scopes") or stored.get("scope") or []
            granted = (
                set(raw_scopes)
                if isinstance(raw_scopes, list)
                else set(str(raw_scopes).split())
            )
        except Exception:
            granted = set()
        if granted == set(YOUTUBE_SCOPES):
            creds = oauth2_credentials.Credentials.from_authorized_user_file(
                str(token_path), YOUTUBE_SCOPES
            )
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(google_requests.Request())
        else:
            app_flow = oauth_flow.InstalledAppFlow.from_client_secrets_file(
                str(secrets_path), YOUTUBE_SCOPES
            )
            creds = app_flow.run_local_server(port=0)
        token_path.write_text(creds.to_json(), encoding="utf-8")
    return discovery.build("youtube", "v3", credentials=creds)


def verify_channel(youtube: Any, expected_id: Optional[str]) -> str:
    resp = youtube.channels().list(part="id,snippet", mine=True).execute()
    items = resp.get("items") or []
    if not items:
        raise SystemExit("Authenticated, but no channel was returned for this account.")
    channel_id = items[0]["id"]
    title = (items[0].get("snippet") or {}).get("title", "")
    print(f"Authenticated channel: {title} ({channel_id})")
    if expected_id and expected_id != channel_id:
        raise SystemExit(
            f"Channel mismatch: expected {expected_id}, authenticated as {channel_id}. "
            "Re-run consent and select the intended channel/Brand Account."
        )
    return channel_id


def resumable_upload(insert_request: Any) -> str:
    upload_response = None
    retry = 0
    while upload_response is None:
        error_message = None
        try:
            print("Uploading file...")
            _, upload_response = insert_request.next_chunk()
            if upload_response is not None:
                if "id" in upload_response:
                    video_id = upload_response["id"]
                    print(f"Video id '{video_id}' was successfully uploaded.")
                    return video_id
                sys.exit(f"Upload failed with unexpected response: {upload_response}")
        except errors.HttpError as err:
            if err.resp.status in RETRIABLE_STATUS_CODES:
                error_message = f"Retriable HTTP error {err.resp.status}:\n{err.content}"
            else:
                raise
        except RETRIABLE_EXCEPTIONS as err:
            error_message = f"Retriable error: {err}"
        if error_message is not None:
            print(error_message)
            retry += 1
            if retry > MAX_RETRIES:
                sys.exit("No longer attempting to retry.")
            sleep_seconds = random.random() * (2**retry)
            print(f"Sleeping {sleep_seconds:.1f}s and retrying...")
            time.sleep(sleep_seconds)
    raise RuntimeError("unreachable")


def wait_processed_and_publish(youtube: Any, video_id: str, timeout_sec: int = 600) -> None:
    deadline = time.time() + timeout_sec
    while time.time() < deadline:
        resp = youtube.videos().list(part="status", id=video_id).execute()
        items = resp.get("items") or []
        if items:
            status = (items[0].get("status") or {}).get("uploadStatus")
            print(f"Upload status: {status}")
            if status == "processed":
                break
            if status in ("failed", "rejected"):
                raise SystemExit(f"Video processing ended with status: {status}")
        time.sleep(15)
    else:
        raise SystemExit("Timed out waiting for processing; video remains private.")

    resp = youtube.videos().list(part="snippet,status", id=video_id).execute()
    video = resp["items"][0]
    body = {"id": video_id, "snippet": video["snippet"], "status": video["status"]}
    body["status"]["privacyStatus"] = "public"
    youtube.videos().update(part="snippet,status", body=body).execute()
    print(f"Published: https://youtu.be/{video_id}")


def resolve_inputs(args: argparse.Namespace) -> tuple[Path, dict]:
    """Resolve video file + metadata from explicit args or an export bundle."""
    file_path = Path(args.file) if args.file else None
    meta: dict[str, Any] = {}
    if args.export_dir:
        export_dir = Path(args.export_dir)
        meta_path = export_dir / "metadata" / "metadata.json"
        if meta_path.is_file():
            meta = json.loads(meta_path.read_text(encoding="utf-8"))
        if file_path is None:
            file_path = export_dir / "video" / "output.mp4"
    if file_path is None:
        raise SystemExit("Specify --file or --export-dir (with video/output.mp4).")
    if not file_path.is_file():
        raise SystemExit(f"Video file not found: {file_path}")
    tags = args.keywords.split(",") if args.keywords else meta.get("tags") or None
    body = {
        "snippet": {
            "title": args.title or meta.get("title") or file_path.stem,
            "description": args.description
            or meta_file_description(args)
            or meta.get("description", ""),
            "tags": tags,
            "categoryId": args.category,
        },
        "status": {"privacyStatus": args.privacy_status, "selfDeclaredMadeForKids": False},
    }
    if args.thumbnail:
        body["snippet"]["thumbnails"] = {"standard": {"url": args.thumbnail}}
    return file_path, body


def meta_file_description(args: argparse.Namespace) -> Optional[str]:
    return None


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Upload a video to YouTube (Data API v3).")
    p.add_argument("--file", help="Video file path (default: from --export-dir).")
    p.add_argument("--export-dir", help="export_bundle directory (video/output.mp4 + metadata/).")
    p.add_argument("--title")
    p.add_argument("--description")
    p.add_argument("--keywords", default="", help="Comma-separated tags.")
    p.add_argument("--category", default=DEFAULT_CATEGORY, help="Numeric categoryId (28=Science & Tech).")
    p.add_argument("--privacy-status", choices=VALID_PRIVACY_STATUSES, default="private")
    p.add_argument("--thumbnail", help="Optional thumbnail image path (thumbnails.set after upload).")
    p.add_argument("--channel-id", help="Expected channel ID (UC...); verifies the authenticated channel.")
    p.add_argument("--publish-after-upload", action="store_true",
                   help="After processing completes, flip privacy to public (videos.update).")
    p.add_argument("--dry-run", action="store_true", help="Print request body and exit (no auth/upload).")
    return p.parse_args()


def main() -> None:
    args = parse_args()
    file_path, body = resolve_inputs(args)

    if args.dry_run:
        print(f"file: {file_path} ({file_path.stat().st_size / 1e6:.1f} MB)")
        print(json.dumps(body, ensure_ascii=False, indent=2))
        return

    secrets_path = find_client_secrets()
    youtube = get_authenticated_service(secrets_path)
    verify_channel(youtube, args.channel_id)

    insert_request = youtube.videos().insert(
        part="snippet,status",
        body=body,
        media_body=media_http.MediaFileUpload(file_path, chunksize=-1, resumable=True),
    )
    video_id = resumable_upload(insert_request)
    print(f"Watch (when public): https://youtu.be/{video_id}")

    if args.thumbnail:
        try:
            youtube.thumbnails().set(videoId=video_id, media_body=media_http.MediaFileUpload(args.thumbnail)).execute()
            print("Thumbnail set.")
        except errors.HttpError as err:
            print(f"Thumbnail failed (channel verification may be required): {err.content}")

    if args.publish_after_upload:
        wait_processed_and_publish(youtube, video_id)

    print(
        "Reminder: if this video contains branded/affiliate promotion, set "
        "\"paid promotion\" in YouTube Studio (Content > video > Show more). "
        "The Data API cannot set that declaration."
    )


if __name__ == "__main__":
    main()
