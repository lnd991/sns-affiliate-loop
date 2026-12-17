import re, pathlib
root = pathlib.Path(r"C:/Users/chi/Downloads/loop/docs/_posts")
n = 0
for f in root.glob("*.md"):
    m = re.search(r"-(zh|bn)\.md$", f.name)
    if not m: continue
    raw = f.read_bytes().decode("utf-8")
    if re.search(r'^affiliate_link:\s*"https://(?:www\.amazon\.co\.jp|px\.a8\.net|hb\.afl\.rakuten\.co\.jp)', raw, re.M):
        n += 1
        print("STILL HAS JP:", f.name)
print("Remaining JP affiliate links:", n)