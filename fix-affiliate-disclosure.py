# fix-affiliate-disclosure.py  ※リポジトリルートで実行
#   py fix-affiliate-disclosure.py            → ドライラン（件数・対象表示のみ）
#   py fix-affiliate-disclosure.py --apply    → 実書き込み
#   py fix-affiliate-disclosure.py --apply --task-strings
#       → ru/id にタスク指定文（продукты/mengandung）を使用し、既存B198件×2言語の開示文も統一置換
import re, glob, sys, collections

APPLY = "--apply" in sys.argv
TASK  = "--task-strings" in sys.argv
LANGS = {
 "ru": {"canon": "В этой статье есть партнёрская реклама (ссылки на товары).",
        "task":  "В этой статье есть партнёрская реклама (ссылки на продукты).",
        "notes": ["В этой русской версии нет партнёрской ссылки из японской версии."]},
 "it": {"canon": "Questo articolo contiene pubblicità di affiliazione (link a prodotti).",
        "task":  "Questo articolo contiene pubblicità di affiliazione (link a prodotti).",
        "notes": []},
 "am": {"canon": "ይህ ጽሑፍ የአፊሊየት ማስታወቂያ (የምርት አገናኞች) ይዟል።",
        "task":  "ይህ ጽሑፍ የአፊሊየት ማስታወቂያ (የምርት አገናኞች) ይዟል።",
        "notes": ["ይህ የአማርኛ እትም የጃፓን እትሙን የአፊሊየት አገናኝ አልያዘም።",
                  "ይህ እትም የጃፓን እትም ያለውን የአፊሊየት አገናኝ አያካትትም።"]},
 "id": {"canon": "Artikel ini berisi iklan afiliasi (tautan produk).",
        "task":  "Artikel ini mengandung iklan afiliasi (tautan produk).",
        "notes": ["Edisi bahasa Indonesia ini tidak menyertakan tautan afiliasi dari edisi bahasa Jepang.",
                  "Edisi ini tidak menyertakan tautan afiliasi yang ada pada edisi Jepang."]},
}
FIELDS = ["affiliate", "affiliate_link", "affiliate_advertiser"]
BOM = b"\xef\xbb\xbf"

def jp_field_lines(lang, fp):  # JP版から3行をバイト列でそのまま取得
    raw = open(fp[: -len(f"-{lang}.md")] + ".md", "rb").read()
    if raw.startswith(BOM): raw = raw[3:]
    m = re.match(rb"\A---\r?\n(.*?)\r?\n---\r?\n", raw, re.S)
    fm = m.group(1) if m else b""
    out = {}
    for k in FIELDS:
        mm = re.search(rf"(?m)^{k}:.*$".encode(), fm)
        out[k] = mm.group(0) if mm else None
    return out

stats = collections.Counter()
for lang, cfg in LANGS.items():
    std = (cfg["task"] if TASK else cfg["canon"]).encode("utf-8")
    if TASK:  # 既存の標準文も指定文へ統一
        old = cfg["canon"].encode("utf-8")
    for fp in sorted(glob.glob(f"docs/_posts/*-{lang}.md")):
        raw = open(fp, "rb").read()
        had_bom = raw.startswith(BOM)
        if had_bom: raw = raw[3:]
        m = re.match(rb"\A---\r?\n(.*?)\r?\n---(\r?\n)", raw, re.S)
        if not m: stats[(lang, "ERROR_no_frontmatter")] += 1; continue
        eol = b"\r\n" if m.group(2) == b"\r\n" else b"\n"
        fm, rest = m.group(1), raw[m.end():]
        changed = False
        # (1) FM 3フィールドをJP版から補完（末尾追加=既存Bと同じ配置）
        lines = jp_field_lines(lang, fp)
        add = b""
        for k in FIELDS:
            if not re.search(rf"(?m)^{k}:".encode(), fm):
                if lines[k] is None: stats[(lang, "ERROR_jp_field_missing")] += 1; break
                add += eol + lines[k]; changed = True
        else:
            if add: fm = fm + add
            # (2) 本文: 注記→標準文置換 / なければ本文冒頭へ独立段落で挿入
            note_hit = None
            for n in cfg["notes"]:
                nb = n.encode("utf-8")
                if nb in rest: note_hit = nb; break
            if note_hit is not None:
                rest = rest.replace(note_hit, std, 1); changed = True
                stats[(lang, "A_note_replaced")] += 1
            elif std not in rest:
                rest = eol + std + eol + eol + rest.lstrip(b"\r\n"); changed = True
                stats[(lang, "C_std_inserted")] += 1
            else:
                stats[(lang, "B_std_kept")] += 1
            if TASK and old in rest and old != std:
                rest = rest.replace(old, std); changed = True
            if had_bom: changed = True; stats[(lang, "bom_stripped")] += 1
            if changed and APPLY:
                open(fp, "wb").write(b"---" + eol + fm + eol + b"---" + eol + rest)
for lang in LANGS:
    print(lang, {k[1]: v for k, v in stats.items() if k[0] == lang})
print("APPLY =", APPLY)