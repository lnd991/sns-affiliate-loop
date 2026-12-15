"""Probe TikTok draft-upload init endpoints with the sandbox token.

Tries candidate paths/payloads for init only (no file upload yet) and
prints HTTP status + TikTok error code per candidate.
"""

import json
from pathlib import Path

import requests

tok = json.loads(Path(r"C:\Users\chi\.config\social-upload\tiktok_sandbox_token.json").read_text(encoding="utf-8"))
token = tok["access_token"]
size = Path(r"C:\Users\chi\Downloads\blog-videos\home-desk-checklist-short.mp4").stat().st_size
source = {"source": "FILE_UPLOAD", "video_size": size, "chunk_size": size, "total_chunk_count": 1}

candidates = [
    ("/v2/post/publish/inbox/video/init/", {"post_info": {"title": "probe"}, "source_info": source}),
    ("/v2/post/publish/content/init/", {"post_info": {"title": "probe"}, "source_info": source, "post_mode": "MEDIA_UPLOAD", "media_type": "VIDEO"}),
    ("/v2/post/publish/content/init/", {"post_info": {"title": "probe"}, "source_info": source, "post_mode": "UPLOAD_TO_INBOX", "media_type": "VIDEO"}),
    ("/v2/post/publish/draft/init/", {"post_info": {"title": "probe"}, "source_info": source}),
]

for path, payload in candidates:
    r = requests.post(
        f"https://open.tiktokapis.com{path}",
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json; charset=UTF-8"},
        json=payload,
        timeout=30,
    )
    try:
        body = r.json()
        err = body.get("error", {})
        print(path, payload.get("post_mode", "-"), "HTTP", r.status_code, "code:", err.get("code"), "|", str(err.get("message"))[:120])
        if r.status_code < 400:
            print("  SUCCESS data keys:", list(body.get("data", {}).keys()))
    except Exception as e:
        print(path, "HTTP", r.status_code, "non-json", r.text[:120])
