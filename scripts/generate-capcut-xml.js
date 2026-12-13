#!/usr/bin/env node
// Generate CapCut project XML from short script
// Usage: node scripts/generate-capcut-xml.js --slug=iteration-066-used-pc-windows11

const fs = require('fs');
const path = require('path');

const root = path.resolve(__dirname, '..');
const scriptsDir = path.join(root, 'drafts', 'sns', 'scripts');
const outputDir = path.join(root, 'drafts', 'sns', 'capcut-projects');

if (!fs.existsSync(outputDir)) {
  fs.mkdirSync(outputDir, { recursive: true });
}

const args = process.argv.slice(2);
const targetSlug = args.find(a => a.startsWith('--slug='))?.split('=')[1];

function parseShortScript(filepath) {
  const content = fs.readFileSync(filepath, 'utf8');
  const cuts = [];
  
  const cutRegex = /### Cut (\d+)\n>\s*\*\*台詞\/テキスト\*\*:\s*(.+?)\n>\s*\*\*画面\*\*:\s*(.+?)\n>/g;
  let match;
  while ((match = cutRegex.exec(content)) !== null) {
    cuts.push({
      number: parseInt(match[1]),
      dialogue: match[2].trim(),
      visual: match[3].trim()
    });
  }
  
  // Extract hook
  const hookMatch = content.match(/## Hook.*?>\s*\*\*台詞\/テキスト\*\*:\s*(.+?)\n>\s*\*\*画面\*\*:\s*(.+?)\n>/s);
  const hook = hookMatch ? { dialogue: hookMatch[1].trim(), visual: hookMatch[2].trim() } : null;
  
  // Extract CTA
  const ctaMatch = content.match(/## CTA.*?>\s*\*\*台詞\/テキスト\*\*:\s*(.+?)\n>/s);
  const cta = ctaMatch ? ctaMatch[1].trim() : '詳細はプロフィールのリンクから';
  
  // Extract category color
  const colorMatch = content.match(/\*\*Category\*\*:\s*.+?\(色:\s*(#[0-9a-fA-F]+)\)/);
  const categoryColor = colorMatch ? colorMatch[1] : '#3b82f6';
  
  return { hook, cuts, cta, categoryColor };
}

function generateCapCutXML(data, slug) {
  const { hook, cuts, cta, categoryColor } = data;
  const totalCuts = cuts.length + (hook ? 1 : 0) + 1; // +1 for CTA
  const cutDuration = 3.5; // seconds per cut average
  const totalDuration = totalCuts * cutDuration;
  
  let xml = `<?xml version="1.0" encoding="UTF-8"?>
<project version="3.0" app="CapCut" platform="desktop">
  <metadata>
    <name>${slug}_short</name>
    <duration>${(totalDuration * 1000000).toFixed(0)}</duration>
    <fps>30</fps>
    <width>1080</width>
    <height>1920</height>
    <aspect_ratio>9:16</aspect_ratio>
    <category_color>${categoryColor}</category_color>
    <created>${new Date().toISOString()}</created>
  </metadata>
  <tracks>
    <video_tracks>
      <track id="video_main" type="video" enabled="true">
        <clips>`;

  let currentTime = 0;
  const clipDuration = cutDuration * 1000000; // microseconds
  
  // Hook clip
  if (hook) {
    xml += `
          <clip id="clip_hook" track="video_main" start="${currentTime}" duration="${clipDuration}">
            <source type="placeholder" note="HOOK: ${hook.visual}"/>
            <text_overlay>
              <content>${escapeXml(hook.dialogue)}</content>
              <font>Noto Sans JP Bold</font>
              <size>64</size>
              <color>#FFFFFF</color>
              <stroke_color>#000000</stroke_color>
              <stroke_width>3</stroke_width>
              <position>center</position>
              <animation_in>fade_in</animation_in>
              <animation_out>fade_out</animation_out>
            </text_overlay>
            <color_bar>
              <position>top</position>
              <height>4</height>
              <color>${categoryColor}</color>
            </color_bar>
          </clip>`;
    currentTime += clipDuration;
  }
  
  // Body cuts
  cuts.forEach((cut, i) => {
    xml += `
          <clip id="clip_cut${i+1}" track="video_main" start="${currentTime}" duration="${clipDuration}">
            <source type="placeholder" note="CUT ${i+1}: ${cut.visual}"/>
            <text_overlay>
              <content>${escapeXml(cut.dialogue)}</content>
              <font>Noto Sans JP Bold</font>
              <size>56</size>
              <color>#FFFFFF</color>
              <stroke_color>#000000</stroke_color>
              <stroke_width>3</stroke_width>
              <position>center</position>
              <animation_in>slide_up</animation_in>
              <animation_out>slide_down</animation_out>
            </text_overlay>
            <color_bar>
              <position>bottom</position>
              <height>4</height>
              <color>${categoryColor}</color>
            </color_bar>
          </clip>`;
    currentTime += clipDuration;
  });
  
  // CTA clip
  xml += `
          <clip id="clip_cta" track="video_main" start="${currentTime}" duration="${clipDuration}">
            <source type="placeholder" note="CTA: 記事サムネイル or /links/ 画面録画"/>
            <text_overlay>
              <content>${escapeXml(cta)}</content>
              <font>Noto Sans JP Bold</font>
              <size>52</size>
              <color>#FFFFFF</color>
              <stroke_color>#000000</stroke_color>
              <stroke_width>3</stroke_width>
              <position>center</position>
              <animation_in>zoom_in</animation_in>
            </text_overlay>
            <color_bar>
              <position>top</position>
              <height>4</height>
              <color>${categoryColor}</color>
            </color_bar>
            <cta_button>
              <text>プロフィールリンク 👉 詳細チェック</text>
              <background>${categoryColor}</background>
              <text_color>#FFFFFF</text_color>
              <position>bottom_center</position>
              <margin_bottom>200</margin_bottom>
            </cta_button>
          </clip>`;
  
  xml += `
        </clips>
      </track>
      
      <track id="video_broll" type="video" enabled="true">
        <clips>
          <!-- B-roll clips go here (generated from shotlist) -->
        </clips>
      </track>
    </video_tracks>
    
    <audio_tracks>
      <track id="audio_voice" type="audio" enabled="true">
        <clips>
          <!-- Voiceover clips - record separately and import -->
        </clips>
      </track>
      <track id="audio_bgm" type="audio" enabled="true" volume="0.15">
        <clips>
          <clip id="bgm_main" start="0" duration="${(totalDuration * 1000000).toFixed(0)}">
            <source type="file" path="assets/bgm/lofi_short.mp3" note="Low volume Lo-fi, voice priority"/>
          </clip>
        </clips>
      </track>
      <track id="audio_sfx" type="audio" enabled="true">
        <clips>
          <!-- Sound effects for transitions -->
        </clips>
      </track>
    </audio_tracks>
  </tracks>
  
  <effects>
    <transition id="trans_default" type="cross_dissolve" duration="300000"/>
    <color_grading preset="clean_natural" intensity="0.8"/>
  </effects>
  
  <export_settings>
    <format>mp4</format>
    <codec>h264</codec>
    <bitrate>8000000</bitrate>
    <fps>30</fps>
    <resolution>1080x1920</resolution>
  </export_settings>
</project>`;
  
  return xml;
}

function escapeXml(str) {
  return str
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&apos;');
}

if (targetSlug) {
  const scriptFile = path.join(scriptsDir, `short-${targetSlug}.md`);
  if (!fs.existsSync(scriptFile)) {
    console.error(`Script not found: ${scriptFile}`);
    process.exit(1);
  }
  
  const data = parseShortScript(scriptFile);
  const xml = generateCapCutXML(data, targetSlug);
  const outFile = path.join(outputDir, `${targetSlug}_short_capcut.xml`);
  fs.writeFileSync(outFile, xml);
  console.log(`Generated CapCut project: ${outFile}`);
} else {
  // Generate for all short scripts
  const files = fs.readdirSync(scriptsDir).filter(f => f.startsWith('short-') && f.endsWith('.md'));
  for (const file of files) {
    const slug = file.replace('short-', '').replace('.md', '');
    const data = parseShortScript(path.join(scriptsDir, file));
    const xml = generateCapCutXML(data, slug);
    const outFile = path.join(outputDir, `${slug}_short_capcut.xml`);
    fs.writeFileSync(outFile, xml);
  }
  console.log(`Generated ${files.length} CapCut projects in ${outputDir}`);
}