# AI Generation Prompts: compare-2

**Original Visual**: 2-3アイテムを並べて比較（実物またはスライド）。左「before/ダメ例」右「after/良い例」
**Duration**: 4-6s
**Priority**: medium
**Section**: 要請ノードマルチキャストとMLDの関係
**Notes**: テキストテロップで「確認ポイント」を重ねる

---

## runway

**Prompt**:
```
2-3アイテムを並べて比較（実物またはスライド）。左「before/ダメ例」右「after/良い例」. slow drift, gentle parallax. cinematic, clean, minimal, ergonomic, soft natural light, warm accent, color palette: #3b82f6, 4k, high detail. Duration: 5s.
```

**Negative Prompt**:
```
blurry, low quality, distorted, watermark, text, logo, ugly, deformed, noise, grain, oversaturated, bad composition
```

**Settings**:
```json
{
  "duration": 5,
  "motion_bucket_id": 30,
  "fps": 24,
  "seed": -1
}
```

---

## pika

**Prompt**:
```
2-3アイテムを並べて比較（実物またはスライド）。左「before/ダメ例」右「after/良い例」, clean, minimal, ergonomic, soft natural light, warm accent, #3b82f6 color grading, cinematic lighting, 8k, photorealistic, steadycam, slow
```

**Negative Prompt**:
```
blurry, lowres, bad anatomy, text, watermark, signature, logo, ugly, duplicate, morbid, mutilated, extra fingers, mutated hands, poorly drawn hands, poorly drawn face, mutation, deformed, bad proportions
```

**Settings**:
```json
{
  "duration": 5,
  "aspect_ratio": "9:16",
  "motion": 3,
  "seed": -1
}
```

---

## sora

**Prompt**:
```
A atmosphere shot: 2-3アイテムを並べて比較（実物またはスライド）。左「before/ダメ例」右「after/良い例」. gentle floating, atmospheric perspective. Cinematic style, clean, minimal, ergonomic, soft natural light, warm accent. Dominant color: #3b82f6. High fidelity, 4k resolution, 5 seconds.
```

**Settings**:
```json
{
  "duration": 5,
  "resolution": "1080p",
  "aspect_ratio": "9:16",
  "style": "cinematic"
}
```

---

## midjourney

**Prompt**:
```
2-3アイテムを並べて比較（実物またはスライド）。左「before/ダメ例」右「after/良い例」, atmospheric shot, 50mm, 50mm f/1.8, clean, minimal, ergonomic, soft natural light, warm accent, color palette #3b82f6 --ar 9:16 --v 6.1 --stylize 750 --quality 2
```

**Negative Prompt**:
```
--no blurry, low quality, text, watermark, logo, signature, ugly, deformed, noise, grain, bad composition, oversaturated
```

**Settings**:
```json
{
  "aspect_ratio": "9:16",
  "version": "6.1",
  "stylize": 750,
  "quality": 2
}
```

---

## flux

**Prompt**:
```
2-3アイテムを並べて比較（実物またはスライド）。左「before/ダメ例」右「after/良い例」. atmospheric perspective, 50mm equivalent. clean, minimal, ergonomic. soft natural light, warm accent. Color grading: #3b82f6. Photorealistic, 8k, highly detailed, cinematic composition.
```

**Negative Prompt**:
```
blurry, low quality, distorted, watermark, text, logo, ugly, deformed, noise, grain, oversaturated, bad anatomy
```

**Settings**:
```json
{
  "width": 576,
  "height": 1024,
  "steps": 28,
  "guidance_scale": 3.5,
  "seed": -1
}
```

---

## luma

**Prompt**:
```
2-3アイテムを並べて比較（実物またはスライド）。左「before/ダメ例」右「after/良い例」. clean, minimal, ergonomic, soft natural light, warm accent, #3b82f6 accents. Cinematic, 5s, smooth camera movement.
```

**Settings**:
```json
{
  "duration": 5,
  "aspect_ratio": "9:16",
  "loop": false
}
```

---

## kling

**Prompt**:
```
2-3アイテムを並べて比較（実物またはスライド）。左「before/ダメ例」右「after/良い例」. clean, minimal, ergonomic, soft natural light, warm accent, #3b82f6 color theme. Professional cinematography, 5s.
```

**Negative Prompt**:
```
blurry, low quality, watermark, text, logo, distortion, bad composition
```

**Settings**:
```json
{
  "duration": 5,
  "aspect_ratio": "9:16",
  "cfg_scale": 0.5
}
```

---
