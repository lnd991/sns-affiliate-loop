'use strict';

// Three title patterns. The queue stores the source parts separately so the
// shape and the per-platform rotation are machine-checkable.
const TITLE_PATTERNS = ['failure-avoidance', 'specific', 'question-conclusion'];
const PATTERN_LABELS = {
  'failure-avoidance': '失敗回避型',
  specific: '数字/具体型',
  'question-conclusion': '質問/結論型'
};

const OVERCLAIM_PATTERNS = [
  { pattern: /絶対/, label: '絶対' },
  { pattern: /必ず/, label: '必ず' },
  { pattern: /No\.?\s*1/i, label: 'No.1' },
  { pattern: /日本一/, label: '日本一' },
  { pattern: /保証します/, label: '保証します' },
  { pattern: /円/, label: '価格らしき金額' }
];

function clean(value) {
  return typeof value === 'string' ? value.trim() : '';
}

function listSpecifics(entry) {
  return Array.isArray(entry && entry.specifics)
    ? entry.specifics.map(clean).filter(Boolean)
    : [];
}

function buildTitle(entry) {
  const problem = clean(entry && entry.problem);
  const failure = clean(entry && entry.failure);
  const conclusion = clean(entry && entry.conclusion);
  const specifics = listSpecifics(entry);

  switch (entry && entry.titlePattern) {
    case 'failure-avoidance':
      return `${problem}。${failure}を避けるには`;
    case 'specific':
      return `${problem}｜${specifics.join('・')}など${specifics.length}点を確認`;
    case 'question-conclusion':
      return `${problem}？｜${conclusion}`;
    default:
      return `${problem}｜${conclusion}`;
  }
}

function buildDetail(entry) {
  return `${clean(entry && entry.failure)}。${clean(entry && entry.conclusion)}。`;
}

function validateHook(hook, max = 40) {
  const errors = [];
  const text = clean(hook);
  if (!text) errors.push('hook is required');
  if (/[\r\n]/.test(text)) errors.push('hook must be one line');
  if (max && text.length > max) errors.push(`hook is ${text.length} chars; ${max} max (2-second read)`);

  const marks = text.match(/[。！？!?]/g) || [];
  if (marks.length > 1) errors.push('hook must be one sentence');
  if (marks.length === 1 && !/[。！？!?]$/.test(text)) {
    errors.push('hook sentence must end at the end of the hook');
  }
  return errors;
}

function validateTitle(entry, platformConfig = {}) {
  const errors = [];
  const warnings = [];
  const problem = clean(entry && entry.problem);
  const failure = clean(entry && entry.failure);
  const conclusion = clean(entry && entry.conclusion);
  const pattern = entry && entry.titlePattern;
  const specifics = listSpecifics(entry);

  if (!problem) errors.push('title.problem is required');
  if (!failure) errors.push('title.failure is required');
  if (!conclusion) errors.push('title.conclusion is required');
  if (!pattern) errors.push('titlePattern is required');
  else if (!TITLE_PATTERNS.includes(pattern)) {
    errors.push(`titlePattern must be one of: ${TITLE_PATTERNS.join(', ')}`);
  }

  const title = buildTitle(entry);

  if (problem && !title.startsWith(problem)) {
    errors.push('title must start with the short situation/problem');
  }

  if (pattern === 'failure-avoidance') {
    if (problem && !title.includes(problem)) errors.push('failure-avoidance title must contain the problem');
    if (failure && !title.includes(failure)) errors.push('failure-avoidance title must contain the failure');
  } else if (pattern === 'specific') {
    if (specifics.length < 2) errors.push('specific pattern needs at least 2 specifics');
    if (new Set(specifics).size !== specifics.length) errors.push('specifics must not contain duplicates');
    for (const item of specifics) {
      if (!title.includes(item)) errors.push(`specific title must contain: ${item}`);
    }
    if (specifics.length && !title.includes(`${specifics.length}点`)) {
      errors.push('specific title must show the count backed by the specifics list');
    }
  } else if (pattern === 'question-conclusion') {
    if (problem && !title.includes(problem)) errors.push('question-conclusion title must contain the problem');
    if (conclusion && !title.includes(conclusion)) errors.push('question-conclusion title must contain the conclusion');
    if (!/[？?]/.test(title)) errors.push('question-conclusion title must contain a question mark');
  }

  if (platformConfig.titleMax && title.length > platformConfig.titleMax) {
    errors.push(`title is ${title.length} chars; ${platformConfig.titleMax} max`);
  }

  const hook = clean(entry && entry.hook);
  errors.push(...validateHook(hook, platformConfig.hookMax || 40));

  const detail = buildDetail(entry);
  if (!detail || detail === '。') errors.push('detail is empty');

  for (const item of OVERCLAIM_PATTERNS) {
    if (item.pattern.test(title) || item.pattern.test(hook) || item.pattern.test(detail)) {
      warnings.push(`possible overclaim: ${item.label}`);
    }
  }

  return {
    ok: errors.length === 0,
    errors,
    warnings,
    title,
    hook,
    detail,
    patternLabel: PATTERN_LABELS[pattern] || ''
  };
}

module.exports = {
  TITLE_PATTERNS,
  PATTERN_LABELS,
  buildTitle,
  buildDetail,
  validateHook,
  validateTitle
};
