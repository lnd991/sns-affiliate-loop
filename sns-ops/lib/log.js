'use strict';

const fs = require('fs');
const path = require('path');

const LOG_HEADER = [
  'logged_at',
  'record_type',
  'post_id',
  'day',
  'platform',
  'article_slug',
  'utm_url',
  'posted_url',
  'title',
  'hook',
  'status',
  // Layer 1: the video itself
  'video_views',
  'hook_retention',
  'avg_view_sec',
  'completion_rate',
  'saves',
  'shares',
  // Layer 2: the profile
  'profile_views',
  'profile_link_clicks',
  // Layer 3: the blog (GA4/A8)
  'utm_sessions',
  'engaged_sessions',
  'pages_per_session',
  'affiliate_clicks',
  'exported_at',
  'source_note',
  'note'
];

function csvEscape(value) {
  const s = value === null || value === undefined ? '' : String(value);
  return /[",\r\n]/.test(s) ? `"${s.replace(/"/g, '""')}"` : s;
}

function csvRow(values) {
  return values.map(csvEscape).join(',');
}

function parseCsvLine(line) {
  const out = [];
  let cur = '';
  let quoted = false;
  for (let i = 0; i < line.length; i += 1) {
    const c = line[i];
    if (quoted) {
      if (c === '"') {
        if (line[i + 1] === '"') {
          cur += '"';
          i += 1;
        } else {
          quoted = false;
        }
      } else {
        cur += c;
      }
    } else if (c === '"') {
      quoted = true;
    } else if (c === ',') {
      out.push(cur);
      cur = '';
    } else {
      cur += c;
    }
  }
  out.push(cur);
  return out;
}

function ensureLogFile(logPath) {
  if (!logPath) throw new Error('log path is required');
  const dir = path.dirname(logPath);
  if (!fs.existsSync(dir)) fs.mkdirSync(dir, { recursive: true });
  if (!fs.existsSync(logPath)) {
    fs.writeFileSync(logPath, `${csvRow(LOG_HEADER)}\n`, { encoding: 'utf8', flag: 'wx' });
    return;
  }
  const first = fs.readFileSync(logPath, 'utf8').split(/\r?\n/)[0];
  if (first !== csvRow(LOG_HEADER)) {
    throw new Error(`log header mismatch in ${logPath}`);
  }
}

function readLog(logPath) {
  if (!fs.existsSync(logPath)) throw new Error(`log file not found: ${logPath}`);
  const text = fs.readFileSync(logPath, 'utf8');
  const lines = text.split(/\r?\n/).filter((line) => line.length > 0);
  if (lines.length === 0) throw new Error(`log file is empty: ${logPath}`);
  const header = parseCsvLine(lines[0]);
  if (header.join(',') !== LOG_HEADER.join(',')) throw new Error(`log header mismatch in ${logPath}`);
  return lines.slice(1).map((line, index) => {
    const cells = parseCsvLine(line);
    const row = { _line: index + 2 };
    LOG_HEADER.forEach((name, i) => { row[name] = cells[i] || ''; });
    return row;
  });
}

function appendLog(logPath, entry) {
  ensureLogFile(logPath);
  const row = LOG_HEADER.map((name) => entry[name] || '');
  fs.appendFileSync(logPath, `${csvRow(row)}\n`, 'utf8');
  return row;
}

function postedKeys(rows) {
  const keys = new Set();
  for (const row of rows) {
    const recordType = row.record_type || 'post';
    if (recordType === 'post' && row.status === 'posted') keys.add(`${row.platform}::${row.day}`);
  }
  return keys;
}

module.exports = {
  LOG_HEADER,
  csvEscape,
  csvRow,
  parseCsvLine,
  ensureLogFile,
  readLog,
  appendLog,
  postedKeys
};
