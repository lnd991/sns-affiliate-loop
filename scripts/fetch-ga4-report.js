#!/usr/bin/env node
// Fetch weekly GA4 report for SNS traffic using GA4 Data API
// Usage: node scripts/fetch-ga4-report.js --property=YOUR_PROPERTY_ID --credentials=path/to/service-account.json
//
// Prerequisites:
// 1. Enable Google Analytics Data API in Google Cloud Console
// 2. Create service account with GA4 Viewer role
// 3. Download JSON key and save as credentials/ga4-service-account.json
// 4. Add custom dimensions: utm_source, utm_medium, utm_campaign, utm_content, utm_term (event scope)

const fs = require('fs');
const path = require('path');
const { BetaAnalyticsDataClient } = require('@google-analytics/data');

const root = path.resolve(__dirname, '..');
const args = process.argv.slice(2);
const propertyId = args.find(a => a.startsWith('--property='))?.split('=')[1];
const credentialsPath = args.find(a => a.startsWith('--credentials='))?.split('=')[1] || path.join(root, 'credentials', 'ga4-service-account.json');
const outputDir = path.join(root, 'reports', 'ga4');
const daysBack = parseInt(args.find(a => a.startsWith('--days='))?.split('=')[1] || '7');

if (!propertyId) {
  console.error('Usage: node scripts/fetch-ga4-report.js --property=YOUR_GA4_PROPERTY_ID [--credentials=path] [--days=7]');
  console.error('\nSet GA4_PROPERTY_ID env var or pass --property=');
  process.exit(1);
}

if (!fs.existsSync(credentialsPath)) {
  console.error(`Credentials not found: ${credentialsPath}`);
  console.error('Create service account in GCP, download JSON, save to credentials/ga4-service-account.json');
  process.exit(1);
}

if (!fs.existsSync(outputDir)) {
  fs.mkdirSync(outputDir, { recursive: true });
}

process.env.GOOGLE_APPLICATION_CREDENTIALS = credentialsPath;
const client = new BetaAnalyticsDataClient();

const endDate = new Date();
const startDate = new Date();
startDate.setDate(startDate.getDate() - daysBack);

const formatDate = d => d.toISOString().split('T')[0];

async function runReport() {
  console.log(`Fetching GA4 data for property ${propertyId} (${formatDate(startDate)} to ${formatDate(endDate)})`);

  // Report 1: SNS Traffic Overview
  const overview = await client.runReport({
    property: `properties/${propertyId}`,
    dateRanges: [{ startDate: formatDate(startDate), endDate: formatDate(endDate) }],
    dimensions: [
      { name: 'sessionSource' },
      { name: 'sessionMedium' },
      { name: 'sessionCampaignName' },
      { name: 'sessionManualTerm' },
      { name: 'sessionManualContent' },
    ],
    metrics: [
      { name: 'sessions' },
      { name: 'totalUsers' },
      { name: 'newUsers' },
      { name: 'engagedSessions' },
      { name: 'averageSessionDuration' },
      { name: 'bounceRate' },
      { name: 'conversions' },
      { name: 'totalRevenue' },
    ],
    dimensionFilter: {
      andGroup: {
        expressions: [
          { filter: { fieldName: 'sessionMedium', stringFilter: { matchType: 'EXACT', value: 'social' } } },
          { filter: { fieldName: 'sessionSource', inListFilter: { values: ['youtube', 'tiktok', 'instagram', 'linkedin'] } } }
        ]
      }
    },
    orderBys: [{ metric: { metricName: 'sessions' }, desc: true }],
    limit: 100
  });

  // Report 2: Article-level performance (utm_campaign)
  const byArticle = await client.runReport({
    property: `properties/${propertyId}`,
    dateRanges: [{ startDate: formatDate(startDate), endDate: formatDate(endDate) }],
    dimensions: [
      { name: 'sessionCampaignName' },
      { name: 'sessionSource' },
      { name: 'sessionMedium' },
    ],
    metrics: [
      { name: 'sessions' },
      { name: 'engagedSessions' },
      { name: 'averageSessionDuration' },
      { name: 'conversions' },
      { name: 'totalRevenue' },
    ],
    dimensionFilter: {
      andGroup: {
        expressions: [
          { filter: { fieldName: 'sessionMedium', stringFilter: { matchType: 'EXACT', value: 'social' } } },
          { filter: { fieldName: 'sessionSource', inListFilter: { values: ['youtube', 'tiktok', 'instagram', 'linkedin'] } } }
        ]
      }
    },
    orderBys: [{ metric: { metricName: 'sessions' }, desc: true }],
    limit: 50
  });

  // Report 3: Affiliate click events (custom event)
  const affiliateClicks = await client.runReport({
    property: `properties/${propertyId}`,
    dateRanges: [{ startDate: formatDate(startDate), endDate: formatDate(endDate) }],
    dimensions: [
      { name: 'eventName' },
      { name: 'sessionCampaignName' },
      { name: 'sessionSource' },
      { name: 'sessionManualContent' },
    ],
    metrics: [
      { name: 'eventCount' },
    ],
    dimensionFilter: {
      andGroup: {
        expressions: [
          { filter: { fieldName: 'eventName', stringFilter: { matchType: 'EXACT', value: 'affiliate_click' } } },
          { filter: { fieldName: 'sessionMedium', stringFilter: { matchType: 'EXACT', value: 'social' } } }
        ]
      }
    },
    orderBys: [{ metric: { metricName: 'eventCount' }, desc: true }],
    limit: 50
  });

  // Report 4: Link-in-bio page performance
  const linksPage = await client.runReport({
    property: `properties/${propertyId}`,
    dateRanges: [{ startDate: formatDate(startDate), endDate: formatDate(endDate) }],
    dimensions: [
      { name: 'pagePath' },
      { name: 'sessionSource' },
    ],
    metrics: [
      { name: 'screenPageViews' },
      { name: 'totalUsers' },
      { name: 'averageSessionDuration' },
    ],
    dimensionFilter: {
      filter: { fieldName: 'pagePath', stringFilter: { matchType: 'CONTAINS', value: '/links/' } }
    },
    orderBys: [{ metric: { metricName: 'screenPageViews' }, desc: true }],
    limit: 20
  });

  return { overview, byArticle, affiliateClicks, linksPage };
}

function formatRow(row, dimensionHeaders, metricHeaders) {
  const obj = {};
  row.dimensionValues.forEach((v, i) => obj[dimensionHeaders[i].name] = v.value);
  row.metricValues.forEach((v, i) => obj[metricHeaders[i].name] = v.value);
  return obj;
}

function toCSV(report, name) {
  if (!report.rows || report.rows.length === 0) return '';
  const dimHeaders = report.dimensionHeaders.map(h => h.name);
  const metHeaders = report.metricHeaders.map(h => h.name);
  const headers = [...dimHeaders, ...metHeaders];
  const rows = report.rows.map(r => {
    const vals = [...r.dimensionValues.map(v => v.value), ...r.metricValues.map(v => v.value)];
    return vals.map(v => `"${v}"`).join(',');
  });
  return [headers.join(','), ...rows].join('\n');
}

function toMarkdown(report, title) {
  if (!report.rows || report.rows.length === 0) return `## ${title}\n\nNo data.\n`;
  const dimHeaders = report.dimensionHeaders.map(h => h.name);
  const metHeaders = report.metricHeaders.map(h => h.name);
  const headers = [...dimHeaders, ...metHeaders];
  const lines = [
    `## ${title}`,
    '',
    '| ' + headers.join(' | ') + ' |',
    '| ' + headers.map(() => '---').join(' | ') + ' |'
  ];
  report.rows.slice(0, 20).forEach(row => {
    const vals = [...row.dimensionValues.map(v => v.value), ...row.metricValues.map(v => v.value)];
    lines.push('| ' + vals.join(' | ') + ' |');
  });
  if (report.rows.length > 20) lines.push(`| ... | (showing 20 of ${report.rows.length} rows) |`);
  lines.push('');
  return lines.join('\n');
}

async function main() {
  try {
    const { overview, byArticle, affiliateClicks, linksPage } = await runReport();

    const timestamp = new Date().toISOString().replace(/[:.]/g, '-').slice(0, 19);
    const baseName = `ga4_sns_weekly_${formatDate(startDate)}_to_${formatDate(endDate)}_${timestamp}`;

    // Save CSVs
    fs.writeFileSync(path.join(outputDir, `${baseName}_overview.csv`), toCSV(overview[0], 'overview'));
    fs.writeFileSync(path.join(outputDir, `${baseName}_by_article.csv`), toCSV(byArticle[0], 'byArticle'));
    fs.writeFileSync(path.join(outputDir, `${baseName}_affiliate_clicks.csv`), toCSV(affiliateClicks[0], 'affiliateClicks'));
    fs.writeFileSync(path.join(outputDir, `${baseName}_links_page.csv`), toCSV(linksPage[0], 'linksPage'));

    // Save Markdown summary
    const md = [
      `# GA4 SNS Weekly Report`,
      `**Period**: ${formatDate(startDate)} to ${formatDate(endDate)}`,
      `**Property**: ${propertyId}`,
      `**Generated**: ${new Date().toISOString()}`,
      '',
      toMarkdown(overview[0], '1. SNS Traffic Overview (Source/Medium/Campaign)'),
      toMarkdown(byArticle[0], '2. By Article (utm_campaign)'),
      toMarkdown(affiliateClicks[0], '3. Affiliate Clicks (event: affiliate_click)'),
      toMarkdown(linksPage[0], '4. /links/ Page Performance'),
      '',
      '---',
      '*Run: node scripts/fetch-ga4-report.js --property=YOUR_PROPERTY_ID*'
    ].join('\n');

    fs.writeFileSync(path.join(outputDir, `${baseName}_summary.md`), md);
    console.log(`\nReports saved to ${outputDir}/`);
    console.log(`- ${baseName}_overview.csv`);
    console.log(`- ${baseName}_by_article.csv`);
    console.log(`- ${baseName}_affiliate_clicks.csv`);
    console.log(`- ${baseName}_links_page.csv`);
    console.log(`- ${baseName}_summary.md`);

    // Print quick summary to console
    console.log('\n=== QUICK SUMMARY ===');
    if (overview[0].rows?.length) {
      const totalSessions = overview[0].rows.reduce((sum, r) => sum + parseInt(r.metricValues[0].value), 0);
      const totalConversions = overview[0].rows.reduce((sum, r) => sum + parseInt(r.metricValues[6].value), 0);
      console.log(`Total SNS Sessions: ${totalSessions}`);
      console.log(`Total Conversions: ${totalConversions}`);
    }
    if (byArticle[0].rows?.length) {
      console.log(`\nTop 5 Articles by Sessions:`);
      byArticle[0].rows.slice(0, 5).forEach(r => {
        const camp = r.dimensionValues[0].value || '(not set)';
        const src = r.dimensionValues[1].value;
        const sess = r.metricValues[0].value;
        console.log(`  ${camp} (${src}): ${sess} sessions`);
      });
    }
    if (affiliateClicks[0].rows?.length) {
      const totalClicks = affiliateClicks[0].rows.reduce((sum, r) => sum + parseInt(r.metricValues[0].value), 0);
      console.log(`\nTotal Affiliate Clicks from SNS: ${totalClicks}`);
    }

  } catch (err) {
    console.error('Error:', err.message);
    if (err.message.includes('PERMISSION_DENIED')) {
      console.error('\nFix: Ensure service account has "GA4 Viewer" role on the GA4 property.');
    }
    if (err.message.includes('API has not been used')) {
      console.error('\nFix: Enable "Google Analytics Data API" in Google Cloud Console for your project.');
    }
    process.exit(1);
  }
}

main();