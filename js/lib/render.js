/**
 * render.js - pure helpers shared by the HTML generator and its tests.
 * Keeping them here lets `node --test js/test/` exercise the rendering
 * without touching the filesystem.
 */
'use strict';

const SEVERITY_ORDER = { Critical: 5, High: 4, Medium: 3, Low: 2, Info: 1, Unknown: 0 };

const ENTITIES = {
  '&': '&amp;',
  '<': '&lt;',
  '>': '&gt;',
  '"': '&quot;',
  "'": '&#39;',
  '`': '&#96;',
};

/** Escape a value for HTML text, attribute and script contexts. */
function escapeHtml(value) {
  if (value === null || value === undefined) {
    return '';
  }
  return String(value).replace(/[&<>"'`]/g, (ch) => ENTITIES[ch]);
}

function severityRank(severity) {
  return SEVERITY_ORDER[severity] || 0;
}

function summarize(findings) {
  const counts = { Critical: 0, High: 0, Medium: 0, Low: 0, Info: 0 };
  for (const finding of findings || []) {
    if (Object.prototype.hasOwnProperty.call(counts, finding.severity)) {
      counts[finding.severity] += 1;
    }
  }
  return counts;
}

function renderFinding(finding, index) {
  const severity = escapeHtml(finding.severity || 'Info');
  const cwe = finding.cwe || '';
  const cweUrl = finding.cwe_url || (cwe ? `https://cwe.mitre.org/data/definitions/${cwe.replace(/\D/g, '')}.html` : '');
  const rows = [
    ['Rule', finding.rule_id],
    ['Subject', finding.subject],
    ['Evidence', finding.evidence],
    ['CWE', cwe ? `${cwe}${finding.cwe_name ? ` (${finding.cwe_name})` : ''}` : ''],
    ['Location', finding.location],
    ['Hash', finding.hash],
  ]
    .filter(([, value]) => value)
    .map(
      ([label, value]) =>
        `<div class="kv"><span class="k">${escapeHtml(label)}</span>` +
        `<span class="v">${escapeHtml(value)}</span></div>`
    )
    .join('\n');

  return `
<article class="finding sev-${severity.toLowerCase()}" data-severity="${severity}">
  <header>
    <span class="badge">${severity}</span>
    <h3>${escapeHtml(index)}. ${escapeHtml(finding.title || finding.rule_id)}</h3>
    <span class="ruleid">${escapeHtml(finding.rule_id)}</span>
  </header>
  <p class="description">${escapeHtml(finding.description)}</p>
  <div class="details">${rows}</div>
  <div class="fix"><strong>Fix</strong><span>${escapeHtml(finding.recommendation)}</span></div>
  ${
    finding.reference
      ? `<p class="reference"><a href="${escapeHtml(finding.reference)}" rel="noreferrer">${escapeHtml(
          finding.reference
        )}</a></p>`
      : ''
  }
  ${
    cweUrl
      ? `<p class="cwe"><a href="${escapeHtml(cweUrl)}" rel="noreferrer">${escapeHtml(cwe)}</a></p>`
      : ''
  }
</article>`;
}

/** Short plain-text summary used by CLI tests and batch output. */
function summaryLine(report) {
  const counts = report.counts || summarize(report.findings || []);
  const total = (report.findings || []).length;
  return `${report.package || report.target}: ${total} finding(s) ` +
    `(critical=${counts.Critical || 0} high=${counts.High || 0} ` +
    `medium=${counts.Medium || 0} low=${counts.Low || 0} info=${counts.Info || 0})`;
}

module.exports = { escapeHtml, renderFinding, severityRank, summarize, summaryLine, SEVERITY_ORDER };
