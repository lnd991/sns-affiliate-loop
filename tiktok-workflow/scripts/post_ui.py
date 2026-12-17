#!/usr/bin/env python3
"""Minimal local "Post to TikTok" UI for the Content Posting API.

Implements the UX requirements from TikTok's Content Sharing Guidelines:
creator info (nickname/avatar), title, manual privacy selection, interaction
toggles (off by default), commercial content disclosure, video preview and an
explicit consent declaration before posting. Used for the Direct Post audit
demo.

Run:
  py -3 tiktok-workflow\\scripts\\post_ui.py
Then open http://127.0.0.1:3460/ in the browser.
"""

import json
import mimetypes
import os
import shutil
import subprocess
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

import requests

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))

from upload_to_tiktok import api_post, get_access_token  # noqa: E402

REPO = SCRIPT_DIR.parents[1]
DEFAULT_VIDEO = (
    REPO
    / "sns-ops"
    / "inbox"
    / "loop"
    / "out"
    / "loop-short-001-wrist-rest"
    / "loop-short-001-wrist-rest--A-edge-nanami.mp4"
)
VIDEO = Path(os.environ.get("TIKTOK_DEMO_VIDEO", DEFAULT_VIDEO))
PORT = int(os.environ.get("TIKTOK_UI_PORT", "3460"))


def video_duration_seconds(path: Path) -> float | None:
    exe = shutil.which("ffprobe")
    if not exe:
        for cand in ("ffprobe.exe", "ffprobe"):
            p = Path("C:/ffmpeg-9.1/bin") / cand
            if p.exists():
                exe = str(p)
                break
    if not exe or not path.exists():
        return None
    try:
        out = subprocess.run(
            [exe, "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(path)],
            capture_output=True,
            text=True,
            timeout=30,
        )
        return float(out.stdout.strip())
    except Exception:
        return None


PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Post to TikTok - Loop Blog</title>
<style>
  :root { color-scheme: light; }
  body { font-family: system-ui, "Segoe UI", sans-serif; margin: 0; background: #f6f7f9; color: #111827; }
  header { background: #111827; color: #fff; padding: 14px 22px; font-weight: 600; }
  main { max-width: 1060px; margin: 22px auto; padding: 0 18px; display: grid; grid-template-columns: 1.1fr 1fr; gap: 22px; }
  section { background: #fff; border: 1px solid #e5e7eb; border-radius: 10px; padding: 18px; }
  h2 { font-size: 15px; margin: 0 0 12px; }
  .creator { display: flex; align-items: center; gap: 10px; margin-bottom: 8px; }
  .creator img { width: 40px; height: 40px; border-radius: 50%; background: #eee; }
  .muted { color: #6b7280; font-size: 12px; }
  .error { color: #b91c1c; font-size: 13px; }
  video { width: 100%; max-height: 420px; background: #000; border-radius: 8px; }
  textarea, select, input[type=text] { width: 100%; box-sizing: border-box; padding: 9px; border: 1px solid #d1d5db; border-radius: 7px; font: inherit; }
  textarea { min-height: 74px; resize: vertical; }
  label.row { display: block; margin: 12px 0 4px; font-size: 13px; font-weight: 600; }
  .checks label { display: block; font-size: 13px; margin: 6px 0; }
  .note { background: #fffbeb; border: 1px solid #fde68a; border-radius: 7px; padding: 8px 10px; font-size: 12px; margin: 8px 0; }
  .consent { font-size: 12px; color: #374151; border-top: 1px solid #e5e7eb; padding-top: 12px; margin-top: 14px; }
  button.post { width: 100%; margin-top: 12px; padding: 11px; border: 0; border-radius: 8px; background: #fe2c55; color: #fff; font-weight: 700; font-size: 14px; cursor: pointer; }
  button.post:disabled { background: #f3a6b5; cursor: not-allowed; }
  #status { margin-top: 10px; font-size: 13px; white-space: pre-wrap; }
  .hint { font-size: 12px; color: #6b7280; margin-top: 6px; }
</style>
</head>
<body>
<header>Loop Blog - Post to TikTok</header>
<main>
  <section>
    <h2>Preview</h2>
    <video id="preview" controls src="/video"></video>
    <div class="hint" id="durationHint"></div>
  </section>
  <section>
    <h2>Account</h2>
    <div class="creator">
      <img id="avatar" alt="">
      <div>
        <div id="nickname" style="font-weight:600">Loading creator info...</div>
        <div class="muted" id="username"></div>
      </div>
    </div>
    <div class="error" id="creatorError"></div>

    <label class="row" for="title">Title *</label>
    <textarea id="title" maxlength="2200" placeholder="Describe your video"></textarea>

    <label class="row" for="privacy">Privacy *</label>
    <select id="privacy"><option value="">Select privacy</option></select>

    <label class="row">Interactions</label>
    <div class="checks">
      <label><input type="checkbox" id="allow_comment"> Allow comments</label>
      <label><input type="checkbox" id="allow_duet"> Allow Duet</label>
      <label><input type="checkbox" id="allow_stitch"> Allow Stitch</label>
    </div>

    <label class="row"><input type="checkbox" id="commercial"> Commercial content disclosure</label>
    <div id="commercialBox" style="display:none">
      <div class="checks">
        <label><input type="checkbox" id="your_brand"> Your brand (promoting yourself or your own business)</label>
        <label><input type="checkbox" id="branded"> Branded content (promoting another brand or a third party)</label>
      </div>
      <div class="note" id="commercialNote"></div>
    </div>

    <div class="consent">
      <span id="consentPolicy">By posting, you agree to TikTok's
      <a href="https://www.tiktok.com/legal/page/global/music-usage-confirmation/en" target="_blank" rel="noopener">Music Usage Confirmation</a>.</span>
      <label style="display:block;margin-top:8px"><input type="checkbox" id="consent"> I have reviewed the preview and agree to post this video.</label>
    </div>

    <button class="post" id="postBtn" disabled>Post to TikTok</button>
    <div id="status"></div>
  </section>
</main>
<script>
let creator = null;
let videoOk = false;

async function loadCreator() {
  const res = await fetch('/api/creator');
  const data = await res.json();
  if (!data.ok) {
    document.getElementById('creatorError').textContent = data.error || 'Creator info failed';
    return;
  }
  creator = data.creator;
  videoOk = data.video_ok;
  document.getElementById('nickname').textContent = creator.creator_nickname || creator.creator_username || '';
  document.getElementById('username').textContent = '@' + (creator.creator_username || '');
  if (creator.creator_avatar_url) document.getElementById('avatar').src = creator.creator_avatar_url;
  const sel = document.getElementById('privacy');
  for (const opt of (creator.privacy_level_options || [])) {
    const o = document.createElement('option');
    o.value = opt; o.textContent = opt;
    sel.appendChild(o);
  }
  const maxDur = creator.max_video_post_duration_sec;
  document.getElementById('durationHint').textContent =
    'Video duration: ' + data.video_duration + 's / max ' + maxDur + 's' + (videoOk ? '' : ' - too long to post');
  document.getElementById('allow_comment').disabled = !!creator.comment_disabled;
  document.getElementById('allow_duet').disabled = !!creator.duet_disabled;
  document.getElementById('allow_stitch').disabled = !!creator.stitch_disabled;
  update();
}

function update() {
  const privacy = document.getElementById('privacy').value;
  const commercial = document.getElementById('commercial').checked;
  const yourBrand = document.getElementById('your_brand').checked;
  const branded = document.getElementById('branded').checked;
  document.getElementById('commercialBox').style.display = commercial ? 'block' : 'none';
  const note = document.getElementById('commercialNote');
  const consent = document.getElementById('consentPolicy');
  if (branded && privacy === 'SELF_ONLY') {
    note.textContent = 'Branded content visibility cannot be private. Select another privacy option.';
  } else if (branded) {
    note.textContent = "Your video will be labeled as 'Paid partnership'.";
  } else if (yourBrand) {
    note.textContent = "Your video will be labeled as 'Promotional content'.";
  } else if (commercial) {
    note.textContent = 'You need to indicate if your content promotes yourself, a third party, or both.';
  } else {
    note.textContent = '';
  }
  if (branded) {
    consent.innerHTML = 'By posting, you agree to TikTok\\'s <a href="https://www.tiktok.com/legal/page/global/bc-policy/en" target="_blank" rel="noopener">Branded Content Policy</a> and <a href="https://www.tiktok.com/legal/page/global/music-usage-confirmation/en" target="_blank" rel="noopener">Music Usage Confirmation</a>.';
  } else {
    consent.innerHTML = 'By posting, you agree to TikTok\\'s <a href="https://www.tiktok.com/legal/page/global/music-usage-confirmation/en" target="_blank" rel="noopener">Music Usage Confirmation</a>.';
  }
  const ok = videoOk &&
    document.getElementById('title').value.trim().length > 0 &&
    privacy &&
    document.getElementById('consent').checked &&
    (!commercial || yourBrand || branded) &&
    !(branded && privacy === 'SELF_ONLY');
  document.getElementById('postBtn').disabled = !ok;
}

async function post() {
  const btn = document.getElementById('postBtn');
  btn.disabled = true;
  document.getElementById('status').textContent = 'Uploading...';
  const body = {
    title: document.getElementById('title').value,
    privacy: document.getElementById('privacy').value,
    allow_comment: document.getElementById('allow_comment').checked,
    allow_duet: document.getElementById('allow_duet').checked,
    allow_stitch: document.getElementById('allow_stitch').checked,
    commercial: document.getElementById('commercial').checked,
    your_brand: document.getElementById('your_brand').checked,
    branded: document.getElementById('branded').checked,
    consent: document.getElementById('consent').checked,
  };
  const res = await fetch('/api/post', { method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(body) });
  const data = await res.json();
  if (!data.ok) {
    document.getElementById('status').textContent = 'Error: ' + (data.error || 'post failed');
    btn.disabled = false;
    return;
  }
  const pid = data.publish_id;
  document.getElementById('status').textContent = 'publish_id: ' + pid + '\\n';
  poll(pid, 0);
}

async function poll(pid, n) {
  const res = await fetch('/api/status?publish_id=' + encodeURIComponent(pid));
  const data = await res.json();
  const st = data.status || ('error: ' + data.error);
  document.getElementById('status').textContent = 'publish_id: ' + pid + '\\nstatus: ' + st;
  if (st === 'PUBLISH_COMPLETE' || st === 'FAILED' || st === 'PUBLISH_FAILED' || n > 40) return;
  setTimeout(() => poll(pid, n + 1), 4000);
}

for (const id of ['title', 'privacy', 'allow_comment', 'allow_duet', 'allow_stitch', 'commercial', 'your_brand', 'branded', 'consent']) {
  document.addEventListener('input', e => { if (e.target.id === id) update(); });
  document.addEventListener('change', e => { if (e.target.id === id) update(); });
}
document.getElementById('postBtn').addEventListener('click', post);
loadCreator();
</script>
</body>
</html>
"""


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def _json(self, data, code=200):
        body = json.dumps(data).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        url = urlparse(self.path)
        if url.path == "/":
            body = PAGE.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        elif url.path == "/video":
            self.serve_video()
        elif url.path == "/api/creator":
            self.api_creator()
        elif url.path == "/api/status":
            pid = parse_qs(url.query).get("publish_id", [""])[0]
            try:
                data = api_post("/v2/post/publish/status/fetch/", get_access_token(), {"publish_id": pid})
                self._json({"ok": True, "status": data.get("status")})
            except SystemExit as exc:
                self._json({"ok": False, "error": str(exc)}, 500)
        else:
            self._json({"ok": False, "error": "not found"}, 404)

    def serve_video(self):
        if not VIDEO.exists():
            self._json({"ok": False, "error": "video missing"}, 404)
            return
        size = VIDEO.stat().st_size
        ctype = mimetypes.guess_type(VIDEO.name)[0] or "video/mp4"
        start, end = 0, size - 1
        rng = self.headers.get("Range")
        code = 200
        if rng and rng.startswith("bytes="):
            part = rng[6:].split(",")[0].strip()
            a, _, b = part.partition("-")
            if a:
                start = int(a)
            if b:
                end = min(int(b), size - 1)
            code = 206
        length = end - start + 1
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(length))
        self.send_header("Accept-Ranges", "bytes")
        if code == 206:
            self.send_header("Content-Range", f"bytes {start}-{end}/{size}")
        self.end_headers()
        with open(VIDEO, "rb") as f:
            f.seek(start)
            remaining = length
            while remaining > 0:
                chunk = f.read(min(65536, remaining))
                if not chunk:
                    break
                self.wfile.write(chunk)
                remaining -= len(chunk)

    def api_creator(self):
        try:
            token = get_access_token()
            info = api_post("/v2/post/publish/creator_info/query/", token, {})
        except SystemExit as exc:
            self._json({"ok": False, "error": str(exc)}, 500)
            return
        dur = video_duration_seconds(VIDEO)
        max_dur = info.get("max_video_post_duration_sec")
        ok = dur is not None and (max_dur is None or dur <= float(max_dur))
        self._json({
            "ok": True,
            "creator": info,
            "video_duration": round(dur, 1) if dur else "unknown",
            "video_ok": ok,
        })

    def do_POST(self):
        url = urlparse(self.path)
        if url.path != "/api/post":
            self._json({"ok": False, "error": "not found"}, 404)
            return
        length = int(self.headers.get("Content-Length", "0"))
        try:
            body = json.loads(self.rfile.read(length) or b"{}")
        except Exception:
            self._json({"ok": False, "error": "invalid JSON"}, 400)
            return
        try:
            result = self.api_post(body)
            self._json({"ok": True, **result})
        except SystemExit as exc:
            self._json({"ok": False, "error": str(exc)}, 500)
        except requests.RequestException as exc:
            self._json({"ok": False, "error": str(exc)}, 500)

    def api_post(self, body):
        token = get_access_token()
        info = api_post("/v2/post/publish/creator_info/query/", token, {})
        options = info.get("privacy_level_options") or []
        title = (body.get("title") or "").strip()
        privacy = body.get("privacy") or ""
        if not title:
            raise SystemExit("title is required")
        if privacy not in options:
            raise SystemExit("privacy must be one of the creator's options")
        if not body.get("consent"):
            raise SystemExit("consent is required")
        branded = bool(body.get("branded"))
        your_brand = bool(body.get("your_brand"))
        commercial = bool(body.get("commercial"))
        if commercial and not (branded or your_brand):
            raise SystemExit("select your brand, branded content, or both")
        if branded and privacy == "SELF_ONLY":
            raise SystemExit("branded content cannot be private")
        if not VIDEO.exists():
            raise SystemExit("video file missing")
        size = VIDEO.stat().st_size
        if size > 4 * 1024 * 1024 * 1024:
            raise SystemExit("video too large")

        post_info = {
            "title": title[:2200],
            "privacy_level": privacy,
            "disable_comment": not bool(body.get("allow_comment")),
            "disable_duet": not bool(body.get("allow_duet")),
            "disable_stitch": not bool(body.get("allow_stitch")),
        }
        if branded:
            post_info["brand_content_toggle"] = True
        if your_brand:
            post_info["brand_organic_toggle"] = True

        chunk_size = size if size <= 64 * 1024 * 1024 else 10 * 1024 * 1024
        total_chunks = (size + chunk_size - 1) // chunk_size
        data = api_post(
            "/v2/post/publish/video/init/",
            token,
            {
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
        with open(VIDEO, "rb") as f:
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
        return {"publish_id": publish_id}


def main():
    server = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    print(f"Post UI: http://127.0.0.1:{PORT}/  (video: {VIDEO.name})")
    server.serve_forever()


if __name__ == "__main__":
    main()
