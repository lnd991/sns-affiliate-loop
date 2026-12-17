#!/usr/bin/env node
'use strict';

// Read-only check of the Loop inbox (sns-ops/inbox/loop).
// It validates each draft JSON and, if the video exists, probes duration,
// resolution and audio streams with ffprobe. It never edits or posts anything.

const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');

const snsRoot = path.resolve(__dirname, '..');
const inbox = path.join(snsRoot, 'inbox', 'loop');

const required = [
  'draft_id', 'status', 'video_file', 'reference_article', 'script',
  'candidate_title', 'candidate_description', 'candidate_platforms',
  'audio_plan', 'comparison_variants'
];

function probe(file) {
  const out = execFileSync('ffprobe', [
    '-v', 'error', '-show_entries',
    'format=duration:stream=codec_type,width,height',
    '-of', 'json', file
  ], { encoding: 'utf8' });
  const data = JSON.parse(out);
  const video = (data.streams || []).find((s) => s.codec_type === 'video') || {};
  const audio = (data.streams || []).filter((s) => s.codec_type === 'audio');
  return {
    duration_sec: Number.parseFloat(data.format && data.format.duration),
    width: video.width || null,
    height: video.height || null,
    audio_streams: audio.length
  };
}

const files = fs.readdirSync(inbox).filter((f) => f.endsWith('.json')).sort();
if (files.length === 0) {
  console.log('no draft JSON in sns-ops/inbox/loop');
  process.exit(0);
}

let problems = 0;
for (const name of files) {
  const full = path.join(inbox, name);
  let draft;
  try {
    draft = JSON.parse(fs.readFileSync(full, 'utf8'));
  } catch (error) {
    problems++;
    console.log(`${name}\tJSON ERROR\t${error.message}`);
    continue;
  }
  const missing = required.filter((key) => draft[key] === undefined || draft[key] === null || draft[key] === '');
  const video = draft.video_file ? path.resolve(snsRoot, '..', draft.video_file) : null;
  const exists = video && fs.existsSync(video);
  let info = 'video missing';
  if (exists) {
    try {
      const p = probe(video);
      info = `${p.duration_sec.toFixed(1)}s ${p.width}x${p.height} audio=${p.audio_streams}`;
    } catch (error) {
      info = `ffprobe error: ${error.message}`;
    }
  }
  if (missing.length) problems++;
  console.log([
    draft.draft_id || name,
    draft.status || '(no status)',
    exists ? 'video ok' : 'video missing',
    info,
    missing.length ? `missing: ${missing.join(',')}` : 'fields ok'
  ].join('\t'));
}

process.exit(problems ? 1 : 0);
