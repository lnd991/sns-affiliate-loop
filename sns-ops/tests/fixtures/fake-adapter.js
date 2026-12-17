#!/usr/bin/env node
'use strict';

const mode = process.env.FAKE_MODE || 'success';
if (mode === 'success') {
  console.log(JSON.stringify({ success: true, posted_url: 'https://example.test/post/100' }));
  process.exit(0);
}
if (mode === 'captcha') {
  console.error('CAPTCHA detected. Please verify.');
  process.exit(1);
}
if (mode === 'fail-with-url') {
  console.error('upload failed after publish: https://example.test/post/200');
  process.exit(1);
}
console.error('upload failed');
process.exit(1);
