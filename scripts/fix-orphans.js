const fs = require('fs');
const path = require('path');

// 孤立記事のURLリスト
const ORPHAN_URLS = [
  "/2026/12/15/ai-chat-find-errors",
  "/2026/12/15/ai-coding-find-errors",
  "/2026/12/15/ai-coding-free-tier",
  "/2026/12/15/ai-coding-verify-output",
  "/2026/12/15/ai-image-find-errors",
  "/2026/12/15/ai-image-free-tier",
  "/2026/12/15/ai-image-verify-output",
  "/2026/12/15/ai-minutes-find-errors",
  "/2026/12/15/ai-minutes-free-tier",
  "/2026/12/15/ai-minutes-safety-check",
  "/2026/12/15/ai-minutes-verify-output",
  "/2026/12/15/ai-translation-data-prep",
  "/2026/12/15/ai-translation-find-errors",
  "/2026/12/15/ai-translation-free-tier",
  "/2026/12/15/ai-translation-safety-check",
  "/2026/12/15/ai-translation-verify-output",
  "/2026/12/15/air-conditioner-winter",
  "/2026/12/15/cable-tray-cleaning",
  "/2026/12/15/chair-mat-load-limit",
  "/2026/12/15/chair-seat-long-life",
  "/2026/12/15/contract-deadline",
  "/2026/12/15/contract-mistake",
  "/2026/12/15/contract-trouble",
  "/2026/12/15/desktop-pc-noise-reduction",
  "/2026/12/15/english-record",
  "/2026/12/15/english-review",
  "/2026/12/15/estimate-annual-review",
  "/2026/12/15/estimate-deadline",
  "/2026/12/15/estimate-digitization",
  "/2026/12/15/exam-keep-going",
  "/2026/12/15/exam-materials",
  "/2026/12/15/exam-record",
  "/2026/12/15/exam-review",
  "/2026/12/15/fiber-line-moving",
  "/2026/12/15/fiber-line-outage-check",
  "/2026/12/15/fiber-line-security-check",
  "/2026/12/15/focus-before-start",
  "/2026/12/15/footrest-cleaning",
  "/2026/12/15/humidifier-condensation",
  "/2026/12/15/invoice-record-copy",
  "/2026/12/15/keyboard-before-reset",
  "/2026/12/15/keyboard-connection-drops",
  "/2026/12/15/laptop-long-life",
  "/2026/12/15/microphone-before-reset",
  "/2026/12/15/microphone-cleaning",
  "/2026/12/15/microphone-connection-drops",
  "/2026/12/15/microphone-noise-reduction",
  "/2026/12/15/mobile-battery-long-life",
  "/2026/12/15/mobile-router-replacement",
  "/2026/12/15/monitor-arm-load-limit",
  "/2026/12/15/monitor-arm-moving",
  "/2026/12/15/monitor-before-reset",
  "/2026/12/15/monitor-cleaning",
  "/2026/12/15/mouse-before-reset",
  "/2026/12/15/mouse-cleaning",
  "/2026/12/15/mouse-connection-drops",
  "/2026/12/15/note-before-start",
  "/2026/12/15/online-course-before-start",
  "/2026/12/15/online-course-record",
  "/2026/12/15/online-course-review",
  "/2026/12/15/power-strip-long-life",
  "/2026/12/15/power-strip-replacement-timing",
  "/2026/12/15/provider-moving",
  "/2026/12/15/reading-review",
  "/2026/12/15/receipt-annual-review",
  "/2026/12/15/receipt-before-tax-advisor",
  "/2026/12/15/receipt-record-copy",
  "/2026/12/15/receipt-trouble",
  "/2026/12/15/smartphone-before-disposal",
  "/2026/12/15/speaker-noise-reduction",
  "/2026/12/15/storage-rack-long-life",
  "/2026/12/15/study-plan-before-start",
  "/2026/12/15/tablet-summer-heat",
  "/2026/12/15/under-desk-cleaning",
  "/2026/12/15/video-editing-record",
  "/2026/12/15/video-editing-review",
  "/2026/12/15/vpn-outage-check",
  "/2026/12/15/vpn-security-check",
  "/2026/12/15/wired-lan-outage-check",
  "/2026/12/15/withholding-deadline",
  "/2026/12/15/withholding-trouble"
];

// キーワードから孤立記事へのマッピング（関連性ベース）
const KEYWORD_TO_ORPHAN = {
  // AI 関連
  'チャット.*エラー': '/2026/12/15/ai-chat-find-errors',
  'コーディング.*エラー': '/2026/12/15/ai-coding-find-errors',
  'コーディング.*無料': '/2026/12/15/ai-coding-free-tier',
  'コーディング.*検証': '/2026/12/15/ai-coding-verify-output',
  '画像.*エラー': '/2026/12/15/ai-image-find-errors',
  '画像.*無料': '/2026/12/15/ai-image-free-tier',
  '画像.*検証': '/2026/12/15/ai-image-verify-output',
  '議事録.*エラー': '/2026/12/15/ai-minutes-find-errors',
  '議事録.*無料': '/2026/12/15/ai-minutes-free-tier',
  '議事録.*安全': '/2026/12/15/ai-minutes-safety-check',
  '議事録.*検証': '/2026/12/15/ai-minutes-verify-output',
  '翻訳.*データ準備': '/2026/12/15/ai-translation-data-prep',
  '翻訳.*エラー': '/2026/12/15/ai-translation-find-errors',
  '翻訳.*無料': '/2026/12/15/ai-translation-free-tier',
  '翻訳.*安全': '/2026/12/15/ai-translation-safety-check',
  '翻訳.*検証': '/2026/12/15/ai-translation-verify-output',
  
  // デスク環境
  'エアコン.*冬': '/2026/12/15/air-conditioner-winter',
  'ケーブルトレイ.*掃除': '/2026/12/15/cable-tray-cleaning',
  'チェアマット.*耐荷重': '/2026/12/15/chair-mat-load-limit',
  'シート.*長持ち': '/2026/12/15/chair-seat-long-life',
  '足置き.*掃除': '/2026/12/15/footrest-cleaning',
  '加湿器.*結露': '/2026/12/15/humidifier-condensation',
  'モニターアーム.*耐荷重': '/2026/12/15/monitor-arm-load-limit',
  'モニターアーム.*移動': '/2026/12/15/monitor-arm-moving',
  '電源タップ.*長持ち': '/2026/12/15/power-strip-long-life',
  '電源タップ.*交換時期': '/2026/12/15/power-strip-replacement-timing',
  'プロバイダ.*移転': '/2026/12/15/provider-moving',
  '机下.*掃除': '/2026/12/15/under-desk-cleaning',
  '収納ラック.*長持ち': '/2026/12/15/storage-rack-long-life',
  'タブレット.*夏': '/2026/12/15/tablet-summer-heat',
  
  // ビジネス
  '契約.*期限': '/2026/12/15/contract-deadline',
  '契約.*ミス': '/2026/12/15/contract-mistake',
  '契約.*トラブル': '/2026/12/15/contract-trouble',
  '見積もり.*年次': '/2026/12/15/estimate-annual-review',
  '見積もり.*期限': '/2026/12/15/estimate-deadline',
  '見積もり.*電子化': '/2026/12/15/estimate-digitization',
  '請求書.*記録.*コピー': '/2026/12/15/invoice-record-copy',
  '領収書.*年次': '/2026/12/15/receipt-annual-review',
  '領収書.*税理士': '/2026/12/15/receipt-before-tax-advisor',
  '領収書.*記録.*コピー': '/2026/12/15/receipt-record-copy',
  '領収書.*トラブル': '/2026/12/15/receipt-trouble',
  '源泉徴収.*期限': '/2026/12/15/withholding-deadline',
  '源泉徴収.*トラブル': '/2026/12/15/withholding-trouble',
  
  // デバイス
  'デスクトップ.*騒音': '/2026/12/15/desktop-pc-noise-reduction',
  'キーボード.*リセット前': '/2026/12/15/keyboard-before-reset',
  'キーボード.*接続.*切れ': '/2026/12/15/keyboard-connection-drops',
  'ノートPC.*長持ち': '/2026/12/15/laptop-long-life',
  'マイク.*リセット前': '/2026/12/15/microphone-before-reset',
  'マイク.*掃除': '/2026/12/15/microphone-cleaning',
  'マイク.*接続.*切れ': '/2026/12/15/microphone-connection-drops',
  'マイク.*ノイズ': '/2026/12/15/microphone-noise-reduction',
  'モバイルバッテリー.*長持ち': '/2026/12/15/mobile-battery-long-life',
  'モバイルルーター.*買い替え': '/2026/12/15/mobile-router-replacement',
  'モニター.*リセット前': '/2026/12/15/monitor-before-reset',
  'モニター.*掃除': '/2026/12/15/monitor-cleaning',
  'マウス.*リセット前': '/2026/12/15/mouse-before-reset',
  'マウス.*掃除': '/2026/12/15/mouse-cleaning',
  'マウス.*接続.*切れ': '/2026/12/15/mouse-connection-drops',
  'スマホ.*処分前': '/2026/12/15/smartphone-before-disposal',
  'スピーカー.*ノイズ': '/2026/12/15/speaker-noise-reduction',
  '光回線.*移設': '/2026/12/15/fiber-line-moving',
  '光回線.*障害.*確認': '/2026/12/15/fiber-line-outage-check',
  '光回線.*セキュリティ': '/2026/12/15/fiber-line-security-check',
  '有線LAN.*障害.*確認': '/2026/12/15/wired-lan-outage-check',
  'VPN.*障害.*確認': '/2026/12/15/vpn-outage-check',
  'VPN.*セキュリティ': '/2026/12/15/vpn-security-check',
  
  // 学習
  '英語.*記録': '/2026/12/15/english-record',
  '英語.*復習': '/2026/12/15/english-review',
  '試験.*継続': '/2026/12/15/exam-keep-going',
  '試験.*教材': '/2026/12/15/exam-materials',
  '試験.*記録': '/2026/12/15/exam-record',
  '試験.*復習': '/2026/12/15/exam-review',
  '集中.*開始前': '/2026/12/15/focus-before-start',
  'ノート.*開始前': '/2026/12/15/note-before-start',
  'オンライン講座.*開始前': '/2026/12/15/online-course-before-start',
  'オンライン講座.*記録': '/2026/12/15/online-course-record',
  'オンライン講座.*復習': '/2026/12/15/online-course-review',
  '読書.*復習': '/2026/12/15/reading-review',
  '学習計画.*開始前': '/2026/12/15/study-plan-before-start',
  '動画編集.*記録': '/2026/12/15/video-editing-record',
  '動画編集.*復習': '/2026/12/15/video-editing-review',
};

// 記事を読み込み、関連リンクを追加する
function processArticles() {
  const postsDir = path.join(__dirname, '..', 'docs', '_posts');
  const files = fs.readdirSync(postsDir).filter(f => f.endsWith('.md') && f.startsWith('2026-'));
  
  let updated = 0;
  let skipped = 0;
  
  for (const file of files) {
    const filePath = path.join(postsDir, file);
    let content = fs.readFileSync(filePath, 'utf8');
    const originalContent = content;
    
    // 既に関連リンクがあるかチェック（簡易）
    const hasRelatedSection = content.includes('## 関連記事') || content.includes('## 関連リンク');
    if (hasRelatedSection) {
      skipped++;
      continue;
    }
    
    // 記事の内容からキーワードマッチ
    const matchedOrphans = new Set();
    
    for (const [keyword, orphanUrl] of Object.entries(KEYWORD_TO_ORPHAN)) {
      const regex = new RegExp(keyword, 'i');
      if (regex.test(content) && !content.includes(orphanUrl)) {
        matchedOrphans.add(orphanUrl);
      }
    }
    
    // カテゴリも考慮
    const categoryMatch = content.match(/^category:\s*(\w+)/m);
    const category = categoryMatch ? categoryMatch[1] : null;
    
    // 同じカテゴリの孤立記事も追加（最大3件）
    if (category) {
      const categoryOrphans = ORPHAN_URLS.filter(url => {
        // URLからカテゴリを推定（簡易）
        const urlCategoryMap = {
          'ai-': 'ai',
          'air-conditioner': 'desk',
          'cable-tray': 'desk',
          'chair-': 'desk',
          'footrest': 'desk',
          'humidifier': 'desk',
          'monitor-arm': 'desk',
          'power-strip': 'device',
          'provider': 'network',
          'under-desk': 'desk',
          'storage-rack': 'desk',
          'tablet-': 'device',
          'contract-': 'business',
          'estimate-': 'business',
          'invoice-': 'business',
          'receipt-': 'business',
          'withholding-': 'business',
          'desktop-': 'device',
          'keyboard-': 'device',
          'laptop-': 'device',
          'microphone-': 'device',
          'mobile-battery': 'device',
          'mobile-router': 'network',
          'monitor-': 'device',
          'mouse-': 'device',
          'smartphone-': 'device',
          'speaker-': 'device',
          'fiber-': 'network',
          'wired-lan': 'network',
          'vpn-': 'network',
          'english-': 'learn',
          'exam-': 'learn',
          'focus-': 'learn',
          'note-': 'learn',
          'online-course': 'learn',
          'reading-': 'learn',
          'study-plan': 'learn',
          'video-editing': 'learn',
        };
        for (const [prefix, cat] of Object.entries(urlCategoryMap)) {
          if (url.includes(prefix) && cat === category) {
            return true;
          }
        }
        return false;
      });
      
      for (const url of categoryOrphans.slice(0, 3)) {
        if (!content.includes(url)) {
          matchedOrphans.add(url);
        }
      }
    }
    
    if (matchedOrphans.size > 0) {
      // 記事末尾に関連記事セクションを追加
      const links = Array.from(matchedOrphans).slice(0, 5).map(url => {
        const title = url.split('/').pop().replace(/-/g, ' ');
        return `- [${title}](${url})`;
      }).join('\n');
      
      const relatedSection = `\n## 関連記事\n\n${links}\n`;
      
      // 最後の見出しの前、または末尾に追加
      const lastHeadingIndex = content.lastIndexOf('\n## ');
      if (lastHeadingIndex > 0) {
        content = content.slice(0, lastHeadingIndex) + relatedSection + content.slice(lastHeadingIndex);
      } else {
        content = content.trimEnd() + relatedSection;
      }
      
      fs.writeFileSync(filePath, content);
      updated++;
      console.log(`Updated: ${file} (+${matchedOrphans.size} links)`);
    } else {
      skipped++;
    }
  }
  
  console.log(`\n完了: 更新 ${updated} 件, スキップ ${skipped} 件`);
}

processArticles();