#!/usr/bin/env node
// Unit tests for docs/assets/js/language.js (pure helpers only).
// Usage: node tests/language_test.js

const assert = require('assert');
const path = require('path');

const lang = require(path.join(__dirname, '..', 'docs', 'assets', 'js', 'language.js'));

let passed = 0;
function check(name, fn) {
  fn();
  passed += 1;
  console.log(`ok - ${name}`);
}

check('normalizeCode maps regional tags to primary codes', () => {
  assert.strictEqual(lang.normalizeCode('ja-JP'), 'ja');
  assert.strictEqual(lang.normalizeCode('en-US'), 'en');
  assert.strictEqual(lang.normalizeCode('EN_gb'), 'en');
  assert.strictEqual(lang.normalizeCode('fr-CA'), 'fr');
  assert.strictEqual(lang.normalizeCode('es-419'), 'es');
  assert.strictEqual(lang.normalizeCode('es-MX'), 'es');
  assert.strictEqual(lang.normalizeCode('pt-BR'), 'pt-BR');
  assert.strictEqual(lang.normalizeCode('pt-PT'), 'pt-PT');
  assert.strictEqual(lang.normalizeCode('zh-CN'), 'zh-CN');
  assert.strictEqual(lang.normalizeCode('zh-SG'), 'zh-CN');
  assert.strictEqual(lang.normalizeCode('zh-TW'), 'zh-TW');
  assert.strictEqual(lang.normalizeCode('zh-HK'), 'zh-TW');
  assert.strictEqual(lang.normalizeCode('in-ID'), 'id');
  assert.strictEqual(lang.normalizeCode(''), '');
  assert.strictEqual(lang.normalizeCode(null), '');
});

check('detectPreferred returns first available language in browser order', () => {
  assert.strictEqual(lang.detectPreferred(['es-MX', 'en-US'], ['ja', 'en']), 'en');
  assert.strictEqual(lang.detectPreferred(['en-US', 'ja'], ['ja', 'en']), 'en');
  assert.strictEqual(lang.detectPreferred(['de-DE'], ['ja', 'en']), '');
  assert.strictEqual(lang.detectPreferred([], ['ja', 'en']), '');
});

check('chooseTarget prefers a saved choice over browser settings', () => {
  assert.strictEqual(
    lang.chooseTarget({ current: 'en', stored: 'ja', languages: ['en-US'], availableCodes: ['ja', 'en'] }),
    'ja'
  );
});

check('chooseTarget ignores saved choices that are not published', () => {
  assert.strictEqual(
    lang.chooseTarget({ current: 'ja', stored: 'es', languages: ['en-US'], availableCodes: ['ja', 'en'] }),
    'en'
  );
});

check('chooseTarget returns empty when already on the preferred language', () => {
  assert.strictEqual(
    lang.chooseTarget({ current: 'ja', stored: '', languages: ['ja-JP'], availableCodes: ['ja', 'en'] }),
    ''
  );
  assert.strictEqual(
    lang.chooseTarget({ current: 'ja', stored: '', languages: ['es-MX'], availableCodes: ['ja', 'en'] }),
    ''
  );
});

check('formatLanguageCount shows the published-language count in fixed English', () => {
  assert.strictEqual(lang.formatLanguageCount(20), '20 languages');
  assert.strictEqual(lang.formatLanguageCount(21), '21 languages');
  assert.strictEqual(lang.formatLanguageCount(1), '1 language');
  assert.strictEqual(lang.formatLanguageCount(0), '0 languages');
});

console.log(`language_test: ${passed} checks passed.`);
