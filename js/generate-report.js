#!/usr/bin/env node
/**
 * generate-report.js - render the analyzer's JSON report as a standalone
 * HTML file.
 *
 *   node js/generate-report.js report.json --out report.html [--title "..."]
 *        [--no-open] [--stdout]
 *
 * The generator is dependency free (no npm install needed) and escapes every
 * value it interpolates, so a hostile manifest cannot inject markup into the
 * report.  The produced file has no external requests: it works offline and
 * can be attached to a ticket.
 */
'use strict';

const fs = require('fs');
const path = require('path');
const { escapeHtml, severityRank, summarize, renderFinding } = require('./lib/render');

const VERSION = '1.0.0';
const TEMPLATE_DIR = path.join(__dirname, 'template');

function parseArgs(argv) {
  const options = { input: null, out: null, title: null, stdout: false, quiet: false };
  for (let i = 0; i < argv.length; i += 1) {
    const arg = argv[i];
    if (arg === '--out' || arg === '-o') {
      options.out = argv[(i += 1)];
    } else if (arg === '--title') {
      options.title = argv[(i += 1)];
    } else if (arg === '--stdout') {
      options.stdout = true;
    } else if (arg === '--quiet' || arg === '-q') {
      options.quiet = true;
    } else if (arg === '--help' || arg === '-h') {
      options.help = true;
    } else if (arg === '--version') {
      options.version = true;
    } else if (arg.startsWith('-')) {
      throw new Error(`unknown option ${arg}`);
    } else if (!options.input) {
      options.input = arg;
    } else {
      throw new Error(`unexpected argument ${arg}`);
    }
  }
  return options;
}

function loadTemplate(name) {
  return fs.readFileSync(path.join(TEMPLATE_DIR, name), 'utf8');
}

function buildDocument(report, options) {
  const template = loadTemplate('report.html');
  const title = options.title || `Android Manifest Analyzer - ${report.package || report.target}`;
  const findings = Array.isArray(report.findings) ? report.findings : [];
  const counts = report.counts || summarize(findings);
  const worst = findings.reduce(
    (acc, f) => (severityRank(f.severity) > severityRank(acc) ? f.severity : acc),
    'Info'
  );

  const findingsHtml = findings.length
    ? findings.map((finding, index) => renderFinding(finding, index + 1)).join('\n')
    : '<p class="clean">No findings. The manifest passed every enabled rule.</p>';

  const filters = ['All', 'Critical', 'High', 'Medium', 'Low', 'Info']
    .map(
      (name, index) =>
        `<button type="button" class="filter${index === 0 ? ' active' : ''}" data-filter="${name}">${name}${
          name === 'All' ? ` (${findings.length})` : ` (${counts[name] || 0})`
        }</button>`
    )
    .join('\n      ');

  const metadata = report.metadata || {};
  const metaRows = Object.entries({
    'Target': report.target,
    'Package': report.package || '(unknown)',
    'Version': [report.version_name, report.version_code].filter(Boolean).join(' / ') || '(unknown)',
    'Scanned at': report.finished_at || '',
    'Duration': `${report.duration_ms || 0} ms`,
    'Rule engine': metadata.rule_engine || '',
    'Tokenizer': metadata.tokenizer || '',
    'Rule pack': metadata.rule_pack_version || '',
    'Tokens': metadata.tokens ? String(metadata.tokens) : '',
    'Manifest SHA-256': metadata.manifest_sha256 || '',
    'Target SHA-256': metadata.target_sha256 || '',
  })
    .filter(([, value]) => value && value !== '(unknown)' || value === '(unknown)')
    .map(([key, value]) => `<tr><th>${escapeHtml(key)}</th><td>${escapeHtml(String(value))}</td></tr>`)
    .join('\n');

  const warnings = (report.warnings || []).length
    ? `<section class="warnings"><h2>Warnings</h2><ul>${report.warnings
        .map((w) => `<li>${escapeHtml(w)}</li>`)
        .join('')}</ul></section>`
    : '';

  const replacements = {
    '{{TITLE}}': escapeHtml(title),
    '{{TOOL_VERSION}}': escapeHtml(report.version || VERSION),
    '{{GENERATED_AT}}': escapeHtml(new Date().toISOString()),
    '{{SUMMARY}}': escapeHtml(report.summary || ''),
    '{{WORST}}': escapeHtml(worst),
    '{{WORST_CLASS}}': worst.toLowerCase(),
    '{{TOTAL}}': String(findings.length),
    '{{CRITICAL}}': String(counts.Critical || 0),
    '{{HIGH}}': String(counts.High || 0),
    '{{MEDIUM}}': String(counts.Medium || 0),
    '{{LOW}}': String(counts.Low || 0),
    '{{INFO}}': String(counts.Info || 0),
    '{{FILTERS}}': filters,
    '{{FINDINGS}}': findingsHtml,
    '{{METADATA}}': metaRows || '<tr><td colspan="2">no metadata</td></tr>',
    '{{WARNINGS}}': warnings,
  };

  let html = template;
  for (const [token, value] of Object.entries(replacements)) {
    html = html.split(token).join(value);
  }
  return html;
}

function main(argv) {
  let options;
  try {
    options = parseArgs(argv);
  } catch (error) {
    process.stderr.write(`generate-report: ${error.message}\n`);
    return 2;
  }
  if (options.version) {
    process.stdout.write(`generate-report ${VERSION}\n`);
    return 0;
  }
  if (options.help || !options.input) {
    process.stdout.write(
      'usage: node js/generate-report.js <report.json> --out <report.html>\n' +
        '       node js/generate-report.js <report.json> --stdout\n'
    );
    return options.help ? 0 : 2;
  }

  let report;
  try {
    report = JSON.parse(fs.readFileSync(options.input, 'utf8'));
  } catch (error) {
    process.stderr.write(`generate-report: cannot read ${options.input}: ${error.message}\n`);
    return 2;
  }
  if (!report || typeof report !== 'object' || !Array.isArray(report.findings)) {
    process.stderr.write('generate-report: input is not an analyzer JSON report\n');
    return 2;
  }

  let html;
  try {
    html = buildDocument(report, options);
  } catch (error) {
    process.stderr.write(`generate-report: ${error.message}\n`);
    return 2;
  }

  if (options.stdout) {
    process.stdout.write(html);
    return 0;
  }
  const outPath = options.out || 'manifest-report.html';
  try {
    fs.mkdirSync(path.dirname(path.resolve(outPath)), { recursive: true });
    fs.writeFileSync(outPath, html, 'utf8');
  } catch (error) {
    process.stderr.write(`generate-report: cannot write ${outPath}: ${error.message}\n`);
    return 2;
  }
  if (!options.quiet) {
    process.stdout.write(
      `generate-report ${VERSION}: ${report.findings.length} finding(s) -> ${outPath}\n`
    );
  }
  return 0;
}

if (require.main === module) {
  process.exitCode = main(process.argv.slice(2));
}

module.exports = { buildDocument, main, parseArgs, VERSION };
