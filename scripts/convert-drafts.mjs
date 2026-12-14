import fs from 'fs';
import path from 'path';

function convertDraft(draftPath) {
  const content = fs.readFileSync(draftPath, 'utf8');
  const lines = content.split('\n');
  
  // Extract title
  const titleLine = lines.find(l => l.startsWith('# '));
  const title = titleLine ? titleLine.replace('# ', '').trim() : path.basename(draftPath, '.md');
  
  // Extract description
  const descLine = lines.find(l => l.match(/^- (要約|説明):/));
  let description = descLine ? descLine.replace(/^- (要約|説明):\s*/, '').trim() : title;
  
  // Extract category
  const catLine = lines.find(l => l.match(/^- カテゴリ:/));
  const category = catLine ? catLine.replace(/^- カテゴリ:\s*/, '').trim() : 'desk';
  
  // Extract body (from ## Article)
  let inArticle = false;
  let bodyLines = [];
  for (const line of lines) {
    if (line.match(/^## Article\s*$/)) {
      inArticle = true;
      continue;
    }
    if (inArticle && line.match(/^## /)) {
      // Stop at next ## section (but include it in body if it's not Review)
      if (!line.match(/^## Review/)) {
        bodyLines.push(line);
      }
      continue;
    }
    if (inArticle) {
      bodyLines.push(line);
    }
  }
  
  // If no ## Article, try ## Draft
  if (bodyLines.length === 0) {
    let inDraft = false;
    for (const line of lines) {
      if (line.match(/^## Draft/)) {
        inDraft = true;
        continue;
      }
      if (inDraft && line.match(/^## /)) {
        inDraft = false;
        continue;
      }
      if (inDraft && line.match(/^\s*本文:/)) {
        bodyLines.push(line.replace(/^\s*本文:\s*/, '').replace(/^「/, '').replace(/」$/, ''));
      }
    }
  }
  
  const body = bodyLines.join('\n').trim();
  
  // Build post
  const now = new Date();
  const pad = n => String(n).padStart(2, '0');
  const dateOnly = `${now.getFullYear()}-${pad(now.getMonth() + 1)}-${pad(now.getDate())}`;
  const date = `${dateOnly} 00:00:00 +0900`;
  const slug = path.basename(draftPath, '.md').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
  const postFile = `docs/_posts/${dateOnly}-${slug}.md`;
  
  const frontMatter = `---
layout: post
title: "${title.replace(/"/g, '\\"')}"
description: "${description.replace(/"/g, '\\"')}"
category: ${category}
date: ${date}
translation_key: ${slug}
---

`;
  
  const postContent = frontMatter + body + '\n';
  
  fs.writeFileSync(postFile, postContent);
  console.log(`Created: ${postFile}`);
  return postFile;
}

const drafts = process.argv.slice(2);
if (drafts.length === 0) {
  console.error('Usage: node convert-drafts.mjs <draft.md> [...]');
  process.exit(1);
}

for (const d of drafts) {
  convertDraft(d);
}