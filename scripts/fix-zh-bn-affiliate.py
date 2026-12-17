import re, pathlib

targets = {"zh": ("https://www.jd.com/", "京东 (JD.com)"),
           "bn": ("https://www.daraz.com.bd/", "Daraz Bangladesh")}
root = pathlib.Path(r"C:/Users/chi/Downloads/loop/docs/_posts")
n = {"zh": 0, "bn": 0}

for f in root.glob("*.md"):
    m = re.search(r"-(zh|bn)\.md$", f.name)
    if not m: continue
    lang = m.group(1)
    raw = f.read_bytes().decode("utf-8")  # BOMなしUTF-8をそのまま
    # affiliate_link が JPドメインのものだけ対象
    if not re.search(r'^affiliate_link:\s*"https://(?:www\.amazon\.co\.jp|px\.a8\.net|hb\.afl\.rakuten\.co\.jp)', raw, re.M):
        continue  # affiliateなし68本は対象外
    raw = re.sub(r'^affiliate_link:\s*"[^"]*"', f'affiliate_link: "{targets[lang][0]}"', raw, count=1, flags=re.M)
    raw = re.sub(r'^affiliate_advertiser:\s*"[^"]*"', f'affiliate_advertiser: "{targets[lang][1]}"', raw, count=1, flags=re.M)
    f.write_bytes(raw.encode("utf-8")); n[lang] += 1

print(n)