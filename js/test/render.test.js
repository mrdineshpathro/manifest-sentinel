'use strict';
/**
 * Unit tests for the HTML report generator helpers.
 * Run with: node --test js/test
 */
const assert = require('node:assert/strict');
const test = require('node:test');
const path = require('node:path');
const fs = require('node:fs');
const os = require('node:os');
const { execFileSync } = require('node:child_process');

const { escapeHtml, renderFinding, severityRank, summarize, summaryLine } = require('../lib/render');
const { buildDocument, parseArgs } = require('../generate-report');

const FIXTURE = path.join(__dirname, '..', '..', 'tests', 'fixtures', 'report-sample.json');

test('escapeHtml neutralises markup', () => {
  assert.equal(escapeHtml('<script>alert("x")</script>'), '&lt;script&gt;alert(&quot;x&quot;)&lt;/script&gt;');
  assert.equal(escapeHtml("it's `quoted`"), 'it&#39;s &#96;quoted&#96;');
  assert.equal(escapeHtml(null), '');
  assert.equal(escapeHtml(undefined), '');
  assert.equal(escapeHtml(42), '42');
});

test('severityRank orders severities', () => {
  assert.ok(severityRank('Critical') > severityRank('High'));
  assert.ok(severityRank('High') > severityRank('Medium'));
  assert.ok(severityRank('Medium') > severityRank('Low'));
  assert.ok(severityRank('Low') > severityRank('Info'));
  assert.equal(severityRank('bogus'), 0);
});

test('summarize counts findings and ignores unknown severities', () => {
  const counts = summarize([
    { severity: 'Critical' },
    { severity: 'High' },
    { severity: 'High' },
    { severity: 'Weird' },
  ]);
  assert.deepEqual(counts, { Critical: 1, High: 2, Medium: 0, Low: 0, Info: 0 });
});

test('renderFinding escapes hostile manifest values', () => {
  const html = renderFinding(
    {
      title: '<img src=x onerror=alert(1)>',
      rule_id: 'AMS-DEBUGGABLE',
      severity: 'Critical',
      subject: '"><script>bad()</script>',
      description: '</article><script>evil()</script>',
      recommendation: 'set <debuggable> false',
      reference: 'https://example.com/?a="><script>',
      cwe: 'CWE-489',
      hash: 'deadbeefdeadbeef',
    },
    1
  );
  assert.ok(!html.includes('<script>bad()'));
  assert.ok(!html.includes('<img src=x'));
  assert.ok(html.includes('&lt;img src=x'));
  assert.ok(html.includes('sev-critical'));
  assert.ok(html.includes('CWE-489'));
});

test('buildDocument renders the sample fixture end to end', () => {
  const report = JSON.parse(fs.readFileSync(FIXTURE, 'utf8'));
  const html = buildDocument(report, {});
  assert.match(html, /ANDROID MANIFEST/);
  assert.ok(!html.includes('{{TITLE}}'));
  assert.ok(!/\{\{[A-Z_]+\}\}/.test(html), 'all template tokens must be replaced');
  assert.ok(html.includes('com.example.vuln'));
  assert.ok(html.includes('https://github.com/mrdineshpathro'));
  assert.ok(html.includes('https://www.instagram.com/mr_dineshpatro'));
  assert.ok(html.includes('https://buymeacoffee.com/mrdineshpathro'));
});

test('parseArgs understands the documented flags', () => {
  const options = parseArgs(['report.json', '--out', 'out.html', '--title', 'T']);
  assert.equal(options.input, 'report.json');
  assert.equal(options.out, 'out.html');
  assert.equal(options.title, 'T');
  assert.throws(() => parseArgs(['--nope']), /unknown option/);
});

test('summaryLine matches the CLI summary format', () => {
  const report = JSON.parse(fs.readFileSync(FIXTURE, 'utf8'));
  assert.match(summaryLine(report), /com\.example\.vuln: 3 finding\(s\)/);
});

test('CLI generates a report file and reports usage errors', () => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'ams-js-'));
  const out = path.join(tmp, 'report.html');
  const stdout = execFileSync(
    process.execPath,
    [path.join(__dirname, '..', 'generate-report.js'), FIXTURE, '--out', out],
    { encoding: 'utf8' }
  );
  assert.match(stdout, /finding\(s\) ->/);
  const html = fs.readFileSync(out, 'utf8');
  assert.ok(html.includes('<!DOCTYPE html>'));
  assert.ok(fs.statSync(out).size > 5000);
  fs.rmSync(tmp, { recursive: true, force: true });
});
