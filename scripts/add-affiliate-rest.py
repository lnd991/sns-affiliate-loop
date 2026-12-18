import re, glob, collections

# 対象言語と標準開示文（docs/_data/ui と check-posts.js のパターンに一致）
LANGS = {
 "de": "Dieser Artikel enthält Affiliate-Werbung (Produktlinks).",
 "ko": "이 기사에는 제휴 광고(상품 링크)가 포함되어 있습니다.",
 "hi": "इस लेख में एफिलिएट विज्ञापन (उत्पाद लिंक) शामिल हैं।",
 "zh-CN": "本文包含联盟广告（产品链接）。",
 "tr": "Bu makale satış ortaklığı reklamı (ürün bağlantıları) içerir.",
 "bn": "এই নিবন্ধে অ্যাফিলিয়েট বিজ্ঞাপন (পণ্য লিঙ্ক) রয়েছে।",
 "ur": "اس مضمون میں ملحق اشتہارات (مصنوعات کے لنکس) شامل ہیں۔",
}
# ファイル接尾辞 -> 言語コード
SUFFIX = {"de": "de", "ko": "ko", "hi": "hi", "zh": "zh-CN", "tr": "tr", "bn": "bn", "ur": "ur"}

FIELDS = ["affiliate", "affiliate_link", "affiliate_advertiser"]
BOM = b"\xef\xbb\xbf"

def field_lines(src_path):
    try:
        raw = open(src_path, "rb").read()
    except FileNotFoundError:
        return {}
    if raw.startswith(BOM):
        raw = raw[3:]
    m = re.match(rb"\A---\r?\n(.*?)\r?\n---", raw, re.S)
    fm = m.group(1) if m else b""
    out = {}
    for k in FIELDS:
        mm = re.search(rf"(?m)^{k}:.*$".encode(), fm)
        out[k] = mm.group(0) if mm else None
    return out

stats = collections.Counter()
for suffix, lang in SUFFIX.items():
    disclosure = LANGS[lang].encode("utf-8")
    for fp in sorted(glob.glob(f"docs/_posts/*-{suffix}.md")):
        raw = open(fp, "rb").read()
        had_bom = raw.startswith(BOM)
        if had_bom:
            raw = raw[3:]
        m = re.match(rb"\A---\r?\n(.*?)\r?\n---(\r?\n)", raw, re.S)
        if not m:
            stats[(lang, "ERROR")] += 1
            continue
        eol = b"\r\n" if m.group(2) == b"\r\n" else b"\n"
        fm, rest = m.group(1), raw[m.end():]
        if re.search(rb"(?m)^affiliate_link:", fm):
            stats[(lang, "has_link")] += 1
            continue
        # 日本語原文（接尾辞なし）から値を取得。なければ EN 版
        base = fp[: -len(f"-{suffix}.md")]
        src = base + ".md"
        lines = field_lines(src)
        if lines.get("affiliate_link") is None:
            lines = field_lines(base + "-en.md")
        if lines.get("affiliate_link") is None:
            stats[(lang, "NO_SOURCE")] += 1
            continue
        add = b""
        for k in FIELDS:
            if lines.get(k):
                add += eol + lines[k]
        fm = fm + add
        # 開示文（バリデータパターンに一致するか簡易確認）
        if disclosure not in rest:
            rest = eol + disclosure + eol + eol + rest.lstrip(b"\r\n")
        open(fp, "wb").write(b"---" + eol + fm + eol + b"---" + eol + rest)
        stats[(lang, "added")] += 1

for k in sorted(stats):
    print(k, stats[k])