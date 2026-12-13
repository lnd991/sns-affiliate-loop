# AI Generation Prompts: broll-typing

**Original Visual**: 横顔・手元・キーボード・思考する表情・コーヒーを飲む・伸びをする
**Duration**: 2-3s each
**Priority**: low
**Section**: 共通
**Notes**: 複数バリエーション撮影してストック化。どの記事でも冒頭・つなぎに使える

---

## runway

**Prompt**:
```
横顔・手元・キーボード・思考する表情・コーヒーを飲む・伸びをする. slow drift, gentle parallax. cinematic, clean, minimal, ergonomic, soft natural light, warm accent, color palette: #3b82f6, 4k, high detail. Duration: 3s.
```

**Negative Prompt**:
```
blurry, low quality, distorted, watermark, text, logo, ugly, deformed, noise, grain, oversaturated, bad composition
```

**Settings**:
```json
{
  "duration": 3,
  "motion_bucket_id": 30,
  "fps": 24,
  "seed": -1
}
```

---

## pika

**Prompt**:
```
横顔・手元・キーボード・思考する表情・コーヒーを飲む・伸びをする, clean, minimal, ergonomic, soft natural light, warm accent, #3b82f6 color grading, cinematic lighting, 8k, photorealistic, steadycam, slow
```

**Negative Prompt**:
```
blurry, lowres, bad anatomy, text, watermark, signature, logo, ugly, duplicate, morbid, mutilated, extra fingers, mutated hands, poorly drawn hands, poorly drawn face, mutation, deformed, bad proportions
```

**Settings**:
```json
{
  "duration": 3,
  "aspect_ratio": "9:16",
  "motion": 3,
  "seed": -1
}
```

---

## sora

**Prompt**:
```
A atmosphere shot: 横顔・手元・キーボード・思考する表情・コーヒーを飲む・伸びをする. gentle floating, atmospheric perspective. Cinematic style, clean, minimal, ergonomic, soft natural light, warm accent. Dominant color: #3b82f6. High fidelity, 4k resolution, 3 seconds.
```

**Settings**:
```json
{
  "duration": 3,
  "resolution": "1080p",
  "aspect_ratio": "9:16",
  "style": "cinematic"
}
```

---

## midjourney

**Prompt**:
```
横顔・手元・キーボード・思考する表情・コーヒーを飲む・伸びをする, atmospheric shot, 50mm, 50mm f/1.8, clean, minimal, ergonomic, soft natural light, warm accent, color palette #3b82f6 --ar 9:16 --v 6.1 --stylize 750 --quality 2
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
横顔・手元・キーボード・思考する表情・コーヒーを飲む・伸びをする. atmospheric perspective, 50mm equivalent. clean, minimal, ergonomic. soft natural light, warm accent. Color grading: #3b82f6. Photorealistic, 8k, highly detailed, cinematic composition.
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
横顔・手元・キーボード・思考する表情・コーヒーを飲む・伸びをする. clean, minimal, ergonomic, soft natural light, warm accent, #3b82f6 accents. Cinematic, 3s, smooth camera movement.
```

**Settings**:
```json
{
  "duration": 3,
  "aspect_ratio": "9:16",
  "loop": false
}
```

---

## kling

**Prompt**:
```
横顔・手元・キーボード・思考する表情・コーヒーを飲む・伸びをする. clean, minimal, ergonomic, soft natural light, warm accent, #3b82f6 color theme. Professional cinematography, 3s.
```

**Negative Prompt**:
```
blurry, low quality, watermark, text, logo, distortion, bad composition
```

**Settings**:
```json
{
  "duration": 3,
  "aspect_ratio": "9:16",
  "cfg_scale": 0.5
}
```

---
