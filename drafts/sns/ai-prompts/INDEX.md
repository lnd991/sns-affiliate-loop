# AI Generation Prompts Index

Generated: 2026-12-14
Models: Runway Gen-3, Pika 1.5, Sora, Midjourney v6.1, FLUX.1, Luma Dream Machine, Kling AI

---

## Pilot Articles (5 articles × 11-14 shots × 7 models = ~400 prompt sets)

| Article | Category | Shots | Folder |
|---|---|---|---|
| iteration-066-used-pc-windows11 | device (PC・機器) | 12 | `iteration-066-used-pc-windows11/` |
| iteration-067-home-desk-checklist | desk (デスク環境) | 14 | `iteration-067-home-desk-checklist/` |
| iteration-068-home-internet-line | network (回線・通信) | 14 | `iteration-068-home-internet-line/` |
| iteration-069-video-school-checklist | learn (学び・スキル) | 12 | `iteration-069-video-school-checklist/` |
| iteration-070-home-office-expenses | business (実務・事業) | 11 | `iteration-070-home-office-expenses/` |

---

## Shot Types & Recommended Models

| Shot Type | Purpose | Best Video Models | Best Image Models |
|---|---|---|---|
| `hero` | デスク全景・環境確立 | Runway, Sora, Luma, Kling | Midjourney, FLUX |
| `checklist-*` | チェックリスト実演・手元クローズアップ | Runway, Pika | Midjourney, FLUX |
| `steps-*` | 手順実演・画面操作 | Runway, Sora | Midjourney, FLUX |
| `compare-*` | 比較・判断軸可視化（分割画面） | Runway, Pika | Midjourney, FLUX |
| `gear-*` | ギア・機器マクロ撮影 | Runway, Pika | Midjourney, FLUX |
| `screen-*` | 画面収録・設定画面 | (実写推奨) | Midjourney, FLUX |
| `broll-*` | 汎用Bロール・雰囲気 | Luma, Kling, Runway | Midjourney, FLUX |

---

## Model Quick Reference

| Model | Access | Strength | Max Duration | Aspect Ratio |
|---|---|---|---|---|
| **Runway Gen-3 Alpha** | runwayml.com | Cinematic quality, camera control | 10s | 16:9, 9:16 |
| **Pika 1.5** | pika.art | Character consistency, effects | 5s | 16:9, 9:16, 1:1 |
| **Sora** | sora.com (waitlist) | Long duration, complex scenes | 20s | 16:9, 9:16 |
| **Midjourney v6.1** | Discord/Web | Photorealistic stills, style control | N/A (image) | Any |
| **FLUX.1** | Replicate/HuggingFace | Open-source, prompt adherence | N/A (image) | Any |
| **Luma Dream Machine** | lumalabs.ai | Fast, smooth motion | 5s | 16:9, 9:16 |
| **Kling AI** | klingai.com | Long duration, physics | 10s | 16:9, 9:16 |

---

## Workflow: From Prompt to Published Asset

### For Video (Short-form: TikTok/Reels/Shorts)
1. **Select shots** from shotlist (priority: High → Medium)
2. **Choose model** based on shot type (see table above)
3. **Copy prompt** from corresponding `.md` file
4. **Generate** 2-3 variations per shot
5. **Download** best outputs (MP4, 9:16, 30fps)
6. **Edit** in CapCut/Premiere: add captions, category color bar (4px), CTA overlay
7. **Export** final 9:16 video

### For Images (Carousel/Thumbnail)
1. **Select shots** suitable for stills (hero, gear, compare, checklist)
2. **Use Midjourney/FLUX** prompts
3. **Generate** 4 variations per shot
4. **Upscale** best (2x or 4x)
5. **Design** in Canva/Figma: apply template, add text overlays, category badge
6. **Export** 1080x1080 (carousel) or 1280x720 (thumbnail)

---

## Category Color Codes (apply to all assets)

| Category | Hex | RGB | Use For |
|---|---|---|---|
| desk | `#3b82f6` | 59, 130, 246 | Top/bottom bar, badge, accent |
| device | `#a855f7` | 168, 85, 247 | Top/bottom bar, badge, accent |
| network | `#f97316` | 249, 115, 22 | Top/bottom bar, badge, accent |
| learn | `#22c55e` | 34, 197, 94 | Top/bottom bar, badge, accent |
| business | `#ef4444` | 239, 68, 68 | Top/bottom bar, badge, accent |
| ai | `#06b6d4` | 6, 182, 212 | Top/bottom bar, badge, accent |

---

## File Naming Convention

```
drafts/sns/ai-prompts/{slug}/{shot-id}-prompts.md
```

Example: `drafts/sns/ai-prompts/iteration-066-used-pc-windows11/hero-prompts.md`

Each file contains prompts for all 7 models.

---

## Batch Generation Commands

```bash
# All models for one article
node scripts/generate-ai-prompts.js --slug=iteration-066-used-pc-windows11 --model=all

# Specific model for all pilot articles
node scripts/generate-ai-prompts.js --model=runway

# Specific model for specific article
node scripts/generate-ai-prompts.js --slug=iteration-067-home-desk-checklist --model=midjourney

# All pilot articles, all models
node scripts/generate-ai-prompts.js --model=all
```

---

## Next Steps

1. **Review prompts** in each `.md` file, adjust if needed
2. **Generate test batches** (2-3 per shot) on preferred models
3. **Curate best outputs** into `drafts/sns/assets/{slug}/`
4. **Begin editing** per shotlist priority order
5. **Track progress** in `docs/SNS_PRODUCTION_TRACKER.csv`

---

## Related Files

- Shotlists: `drafts/sns/shotlists/shotlist-{slug}.md`
- Scripts: `drafts/sns/scripts/short|long|carousel-{slug}.md`
- Schedule: `docs/SNS_SCHEDULE_TEMPLATE.csv`
- Tracker: `docs/SNS_PRODUCTION_TRACKER.csv`