"""Generate distinctive vertical Shorts thumbnails (1080x1920).

The old thumbnails were raw 5s frames, so the rotating light
backgrounds made every tile look alike in the channel grid. These are
designed tiles: a per-slug background from the light pool, a category
chip, a big title panel (Zen Maru Gothic Black on white) and a number
badge. Text is placed in the center safe area so it survives cropping.
"""

from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BG_DIR = ROOT / "remotion-composer" / "public" / "bg"
FONTS = ROOT / "remotion-composer" / "src" / "fonts"
OUT_DIR = Path(r"C:\Users\chi\Downloads\blog-videos\thumbs")

BG_POOL = ["light-sky.jpg", "light-desk.jpg", "light-connector.jpg", "light-shelf.jpg"]

# slug -> (category chip, title lines, badge text)
THUMBS = {
    "external-ssd-short": ("PC・機器", ["外付けSSD", "導入前チェック"], "6項目"),
    "home-wifi-security-short": ("回線・通信", ["自宅Wi-Fi", "セキュリティ対策"], "5対策"),
    "earphone-checklist-short": ("PC・機器", ["イヤホン", "導入前確認"], "6項目"),
    "home-desk-checklist-short": ("デスク環境", ["デスク環境", "チェックリスト"], "6項目"),
    "video-school-checklist-short": ("学び・スキル", ["動画編集スクール", "申込み前確認"], "5項目"),
    "home-office-expenses-short": ("実務・事業", ["在宅ワークの経費", "どこまで計上？"], "経費"),
    "home-internet-line-short": ("回線・通信", ["光回線を申し込む前に", "確認する4点"], "4点"),
    "video-edit-pc-short": ("PC・機器", ["動画編集PC", "要件確認"], "要件"),
    "used-pc-windows11-short": ("PC・機器", ["中古PCを業務に", "使う前に確認"], "6手順"),
    "telework-work-hours-short": ("実務・事業", ["テレワーク労働時間", "どう把握する？"], "4手順"),
    "ai-prompt-basics-short": ("AI活用", ["プロンプトを書く前の", "6項目チェック"], "6項目"),
    "ai-chat-safety-short": ("AI活用", ["AIチャット安全確認", "4ステップ"], "4点"),
    "ai-fact-checking-short": ("AI活用", ["AI出力の", "事実確認"], "5点"),
    "ai-prompt-library-short": ("AI活用", ["プロンプトを", "型にする"], "5点"),
    "wifi-slow-speed-short": ("回線・通信", ["Wi-Fiが遅いときの", "切り分け4ステップ"], "4手順"),
    "ai-source-verification-short": ("AI活用", ["AIの出典確認", "4ステップ"], "4点"),
    "wifi-slow-at-night-short": ("回線・通信", ["夜だけWi-Fiが遅いときの", "確認順序"], "4手順"),
    "ai-article-writing-short": ("実務・事業", ["AI記事作成の", "公開前確認6項目"], "6項目"),
    "ai-writing-revision-short": ("AI活用", ["AIで文章を推敲する", "5つの確認"], "5点"),
    "proofreading-writing-short": ("実務・事業", ["文章の推敲と校正", "確認の手順"], "6項目"),
    "cloud-storage-sharing-short": ("PC・機器", ["ファイル共有の", "確認6項目"], "6項目"),
    "audiobook-learning-short": ("学び・スキル", ["オーディオブックで", "学ぶ工夫"], "5項目"),
    "mesh-wifi-short": ("回線・通信", ["メッシュWi-Fiの", "導入前確認"], "6項目"),
    "desk-light-short": ("デスク環境", ["デスクライトの", "導入前確認"], "6項目"),
    "keyboard-checklist-short": ("PC・機器", ["キーボードの", "導入前確認"], "6項目"),
    "monitor-light-bar-short": ("デスク環境", ["モニターライトバーの", "導入前確認"], "6項目"),
    "online-course-keep-going-short": ("学び・スキル", ["オンライン講座を", "続けるコツ"], "5ステップ"),
    "wireless-keyboard-short": ("PC・機器", ["ワイヤレスキーボードの", "導入前確認"], "6項目"),
    "desk-mat-short": ("デスク環境", ["デスクマットの", "導入前確認"], "6項目"),
}

W, H = 1080, 1920


def slug_seed(slug: str) -> int:
    return sum((i + 1) * b for i, b in enumerate(slug.encode("utf-8")))


def cover(bg: Image.Image) -> Image.Image:
    scale = max(W / bg.width, H / bg.height)
    bg = bg.resize((round(bg.width * scale), round(bg.height * scale)), Image.LANCZOS)
    x0 = (bg.width - W) // 2
    y0 = (bg.height - H) // 2
    return bg.crop((x0, y0, x0 + W, y0 + H)).convert("RGBA")


def fit_font(draw, text, font_path, max_width, start_size):
    size = start_size
    while size > 30:
        f = ImageFont.truetype(str(font_path), size)
        if draw.textlength(text, font=f) <= max_width:
            return f
        size -= 4
    return ImageFont.truetype(str(font_path), size)


def make_thumb(slug: str, chip: str, lines: list[str], badge: str, accent: str, bg_name: str) -> Path:
    bg = cover(Image.open(BG_DIR / bg_name))
    draw = ImageDraw.Draw(bg, "RGBA")
    accent_rgb = tuple(int(accent[i:i + 2], 16) for i in (1, 3, 5))

    # Category chip (top-left)
    chip_font = ImageFont.truetype(str(FONTS / "MPLUSRounded1c-Bold.ttf"), 44)
    cw = draw.textlength(chip, font=chip_font) + 64
    draw.rounded_rectangle([48, 48, 48 + cw, 130], radius=41, fill=(255, 255, 255, 240))
    draw.text((80, 64), chip, font=chip_font, fill=accent_rgb + (255,))

    # Center title panel
    px0, py0, px1, py1 = 64, 560, W - 64, 560 + 170 * len(lines) + 190
    draw.rounded_rectangle([px0, py0, px1, py1], radius=56, fill=(255, 255, 255, 238))
    draw.rounded_rectangle([px0, py0, px1, py1], radius=56, outline=accent_rgb + (255,), width=8)

    # Number badge overlapping panel top-right
    badge_font = ImageFont.truetype(str(FONTS / "ZenMaruGothic-Bold.ttf"), 54)
    bw = draw.textlength(badge, font=badge_font) + 72
    bx1 = px1 - 36
    bx0 = bx1 - bw
    by0, by1 = py0 - 52, py0 + 52
    draw.rounded_rectangle([bx0, by0, bx1, by1], radius=52, fill=accent_rgb + (255,))
    draw.text(((bx0 + bx1) / 2 - draw.textlength(badge, font=badge_font) / 2, by0 + 22),
              badge, font=badge_font, fill=(255, 255, 255, 255))

    y = py0 + 86
    for line in lines:
        f = fit_font(draw, line, FONTS / "ZenMaruGothic-Black.ttf", (px1 - px0) - 120, 104)
        tw = draw.textlength(line, font=f)
        draw.text(((W - tw) / 2, y), line, font=f, fill=(31, 41, 55, 255))
        y += 158
    draw.rounded_rectangle([W // 2 - 150, y + 6, W // 2 + 150, y + 24], radius=9, fill=accent_rgb + (255,))

    # Bottom band
    draw.rectangle([0, H - 210, W, H], fill=accent_rgb + (238,))
    band_font = ImageFont.truetype(str(FONTS / "ZenMaruGothic-Bold.ttf"), 58)
    band = "Loop Blog｜在宅ワーク"
    bw2 = draw.textlength(band, font=band_font)
    draw.text(((W - bw2) / 2, H - 148), band, font=band_font, fill=(255, 255, 255, 255))

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out = OUT_DIR / f"{slug}.png"
    bg.convert("RGB").save(out, quality=90)
    return out


def main() -> None:
    import sys
    sys.path.insert(0, str(HERE))
    import variation as vr

    paths = []
    for i, (slug, (chip, lines, badge)) in enumerate(THUMBS.items()):
        # Rotate background and accent by list position so neighbouring
        # videos in the channel grid never share the same look.
        accent = vr.ACCENTS[i % len(vr.ACCENTS)]
        bg_name = BG_POOL[i % len(BG_POOL)]
        paths.append(make_thumb(slug, chip, lines, badge, accent, bg_name))
        print("wrote", paths[-1].name, "accent", accent, "bg", bg_name)

    # Contact sheet (4 cols x 4 rows at 270x480 each)
    sheet = Image.new("RGB", (270 * 4, 480 * 4), "black")
    for i, p in enumerate(paths):
        im = Image.open(p).resize((270, 480))
        sheet.paste(im, ((i % 4) * 270, (i // 4) * 480))
    sheet_path = OUT_DIR / "thumbs-contact-sheet.png"
    sheet.save(sheet_path)
    print("sheet:", sheet_path)


if __name__ == "__main__":
    main()
