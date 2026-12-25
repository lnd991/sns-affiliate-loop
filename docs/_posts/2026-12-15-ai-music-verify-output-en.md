---
layout: post
title: "Verifying AI music generation output — ears, waveform, numbers, rights"
description: "This article organizes the procedure for verifying AI music generation output in the order of the criteria for the use, checking the structure by ear, waveform and loudness, matching lyrics against the instructions, and recording rights and provenance."
category: ai
translation_key: ai-music-verify-output
lang: en
permalink: /en/2026/12/15/ai-music-verify-output/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52249.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20music%20verify%20output&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

AI music generation returns a plausible song in seconds, which makes it a tool whose mistakes rarely show up as "unpleasant sound." Even with clipping or misaligned lyrics, it still sounds like a song. Before using it as video material or background music for streaming, here is the order for checking it.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Verifying AI music proceeds in the order of use and criteria, checking by ear, waveform and numbers, matching against instructions, and rights and records">
<defs><marker id="arr-ai-music-verify-output" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="80" y="82" text-anchor="middle" fill="#ffffff" font-size="14">1. Use & criteria</text>
<path d="M152 75H163" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-music-verify-output)"/>
<rect x="165" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="235" y="82" text-anchor="middle" fill="#ffffff" font-size="14">2. Check by ear</text>
<path d="M307 75H318" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-music-verify-output)"/>
<rect x="320" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="390" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. Waveform & numbers</text>
<path d="M462 75H473" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-music-verify-output)"/>
<rect x="475" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="545" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. Match instructions</text>
<path d="M617 75H628" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-music-verify-output)"/>
<rect x="630" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="700" y="82" text-anchor="middle" fill="#ffffff" font-size="14">5. Rights & records</text>
</svg>
<figcaption>If a problem is found at an earlier stage, regenerate or fix it before moving on.</figcaption>
</figure>

## Decide the pass criteria before listening

Adopting something because it "seems fine somehow" leads later to problems with insufficient length, clashing with speech, or the loop seam. Write the use in one line and decide the pass criteria. For a video background, list length, vocals, mood, and where it will be used, like "doesn't get in the way of speech, 30-second loop, no vocals"; for a streaming opener, "10 seconds, bright, natural ending."

Audio can be downloaded as WAV, and Lyria's documentation says a lyria-002 clip is 32.8 seconds. For missing length, decide the join method and loop position first.

## Listen: beginning, end, seams, loop

First listen all the way through without editing anything. Watch for unnatural starts, the cut at the end or leftover silence, noise or tempo drift at seams, and clicks at the loop boundary. If there are vocals, check the words and pronunciation too.

Listening in the order headphones, PC speakers, smartphone reveals parts where the bass is too forward or that disappear at low volume. Low volume is also good for checking noise.

## Back it up with waveform and numbers

Check the spots that felt off against the waveform and numbers. If the top and bottom are flat, that's clipping. Also look at the head and tail and any unnatural silence in the song.

Measure loudness with a loudness meter, not a peak meter. EBU R128 recommends a program loudness of -23 LUFS, expressed with loudness range and maximum true peak level. These are broadcast targets, so if the streaming service specifies something, prefer that.

Match the format to the use too. Use 48kHz WAV for video editing, MP3 or AAC for distribution, and check with the high-frequency wall in a spectrogram whether a file was upconverted from a lower rate.

| Check item | Points to look at | Common problems |
| --- | --- | --- |
| Waveform ceiling | Whether it's flat | Clipping, distortion |
| Silence | Head, tail, mid-song | Unnatural cuts, leftover silence |
| Loudness | Average and true peak | Too loud, variation between songs |
| Format and rate | Whether it matches the use | Re-exported at a low rate |

## Match lyrics against the instructions

Save the prompt used for generation together with the output. Writing genre, mood, instruments, tempo, voice, lyrics, and exclusions separately makes matching easier. For songs with lyrics, transcribe what you hear and compare it line by line with the lyrics and instructions you gave. Check the language of the vocals too, and judge naturalness by ear.

If you gave timestamped instructions, check the order and length of the sections. If the model allows a seed, recreate under the same conditions and compare.

## Keep rights, provenance, records

Finally, confirm and record how you may handle the song. Google's SynthID is described as embedding an inaudible watermark in audio generated by Lyria, designed to withstand processing like added noise, MP3 compression, and speed changes. But not finding a watermark is not evidence that it is not AI-generated, since editing can destroy it too.

Check the terms for the conditions of use, whether commercial use is allowed, and how output is handled. The U.S. Copyright Office's AI report addresses copyrightability of AI-generated works in Part 2, so record separately the creativity you added in lyrics, editing, and performance.

Keep the prompt, model name and version, date, seed, length, source file, edits made, and license checked. Putting the use and date in the file name makes it easier to find. For images, [verifying AI image generation output](/sns-affiliate-loop/en/2026/12/15/ai-image-verify-output/) is also useful, and for text, [Verifying AI chat output](/sns-affiliate-loop/en/2026/12/15/ai-chat-verify-output/).

## Summary

- Decide the use and pass criteria in one line before listening
- Listen to the beginning, end, seams, and loop on several devices and at several volumes
- Use waveform, loudness, and format to back up what your ears found
- Match lyrics, language, and sections against the saved prompt
- Check watermarks and terms, and record the conditions you created under

Also worth reading: [Checks for choosing background music for video editing](/sns-affiliate-loop/en/2026/12/12/video-editing-music-selection-checklist/), [Verifying AI image generation output](/sns-affiliate-loop/en/2026/12/15/ai-image-verify-output/), [Verifying AI chat output](/sns-affiliate-loop/en/2026/12/15/ai-chat-verify-output/)

## References

- Google Cloud "Lyria music generation": [Page](https://cloud.google.com/vertex-ai/generative-ai/docs/music/generate-music) (checked: 2026-12-15)
- Google DeepMind "SynthID": [Page](https://deepmind.google/technologies/synthid/) (checked: 2026-12-15)
- EBU "R 128 Loudness normalisation and permitted maximum level of audio signals": [Page](https://tech.ebu.ch/publications/r128) (checked: 2026-12-15)
- U.S. Copyright Office "Copyright and Artificial Intelligence": [Page](https://www.copyright.gov/ai/) (checked: 2026-12-15)
