const fs = require('fs');
const path = require('path');

function checkFile(filePath) {
  const content = fs.readFileSync(filePath, 'utf8');
  const allPassed = [];
  let hasError = false;
  
  // Check for BOM
  const hasBOM = content.startsWith('\uFEFF');
  if (hasBOM) {
    console.log(`${filePath}: ❌ BOM detected`);
    hasError = true;
  } else {
    allPassed.push('✓ No BOM');
  }
  
  // Check for CR (\\r) characters
  const hasCR = content.includes('\r');
  if (hasCR) {
    console.log(`${filePath}: ❌ CRLF (\\r) detected`);
    hasError = true;
  } else {
    allPassed.push('✓ LF only');
  }
  
  // Check for TODO or placeholder comments
  const hasTodo = /TODO|FIXME|XXX|<!--\s*TODO/i.test(content);
  if (hasTodo) {
    console.log(`${filePath}: ❌ TODO/FIXME/XXX found`);
    hasError = true;
  } else {
    allPassed.push('✓ No TODO/placeholders');
  }
  
  // Check for ## Manazarta section
  const hasManazarta = /##\s*Manazarta/.test(content);
  if (!hasManazarta) {
    console.log(`${filePath}: ❌ Missing ## Manazarta section`);
    hasError = true;
  } else {
    allPassed.push('✓ Has ## Manazarta section');
  }
  
  // Check for ranar tabbatarwa dates (YYYY-MM-DD)
  const datePattern = /\(ranar tabbatarwa: \d{4}-\d{2}-\d{2}\)/g;
  const dates = content.match(datePattern);
  if (!dates) {
    console.log(`${filePath}: ❌ Missing ranar tabbatarwa date(s)`);
    hasError = true;
  } else {
    allPassed.push(`✓ Has ${dates.length} ranar tabbatarwa date(s)`);
  }
  
  // Check that dates match the article date (2026-12-11)
  const articleDate = new Date('2026-12-11');
  const validDates = dates.map(d => {
    const match = d.match(/\d{4}-\d{2}-\d{2}/);
    return match ? new Date(match[0]) : null;
  }).filter(d => d && d.getTime() === articleDate.getTime());
  
  if (validDates.length === 0) {
    console.log(`${filePath}: ❌ Date mismatch in ranar tabbatarwa`);
    hasError = true;
  } else {
    allPassed.push(`✓ All dates are 2026-12-11`);
  }
  
  // Check for Japanese URLs in body (not in front matter)
  // Front matter ends at first --- on its own line
  const frontMatterEnd = content.indexOf('\n---\n');
  const body = frontMatterEnd > 0 ? content.substring(frontMatterEnd + 5) : content;
  
  // Check for specific Japanese URL patterns like /2026/12/11/slug/ that are NOT hausa URLs
  // Hausa URLs should have /ha/ before the date
  const japaneseBodyUrlPattern = /\/2026\/\d{2}\/\d{2}\/[a-z-]+(?<!ha)\//;
  if (japaneseBodyUrlPattern.test(body)) {
    console.log(`${filePath}: ❌ Japanese URL found in body`);
    hasError = true;
  } else {
    allPassed.push('✓ No Japanese URLs in body');
  }
  
  // Check for lang: ha in front matter
  const hasLangHa = /^lang:\s*ha$/m.test(content);
  if (!hasLangHa) {
    console.log(`${filePath}: ❌ Missing lang: ha in front matter`);
    hasError = true;
  } else {
    allPassed.push('✓ Has lang: ha');
  }
  
  // Check for lang: in front matter (should exist)
  const hasLang = /^lang:/m.test(content);
  if (!hasLang) {
    console.log(`${filePath}: ❌ Missing lang in front matter`);
    hasError = true;
  }
  
  // Check for correct permalink format
  const hasPermalink = /^permalink:\s*\/ha\/2026\/12\/11\//m.test(content);
  if (!hasPermalink) {
    console.log(`${filePath}: ❌ Incorrect or missing permalink`);
    hasError = true;
  } else {
    allPassed.push('✓ Has correct permalink');
  }
  
  // Check for affiliate disclosure if affiliate_link exists
  if (body.includes('affiliate_link')) {
    const hasDisclosure = /Wannan labarin ya ƙumshi tallace-tallacen haɗin gwiwa \(hanyoyin samfura\)/.test(body);
    if (!hasDisclosure) {
      console.log(`${filePath}: ❌ Missing affiliate disclosure`);
      hasError = true;
    } else {
      allPassed.push('✓ Has affiliate disclosure');
    }
  }
  
  if (allPassed.length > 0) {
    console.log(`${filePath}: ${allPassed.join(', ')}`);
  }
  
  return !hasError;
}

const files = [
  'docs/_posts/2026-12-11-push-pin-checklist-ha.md',
  'docs/_posts/2026-12-11-weekly-report-checklist-ha.md'
];

let allSuccess = true;
files.forEach(file => {
  const success = checkFile(file);
  if (!success) allSuccess = false;
});

if (allSuccess) {
  console.log('\n✅ All UTF-8 checks completed successfully');
  process.exit(0);
} else {
  console.log('\n❌ Some checks failed');
  process.exit(1);
}