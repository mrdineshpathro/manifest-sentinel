#!/usr/bin/env node
// Render a captured ANSI terminal transcript to an SVG "terminal window".
//
//   AMS_FORCE_COLOR=1 ./run.sh samples/vulnerable-manifest.xml \
//     | node tools/ansi-to-svg.js --title "manifest-analyzer" \
//            --out assets/demo-terminal.svg --rows 30 --cols 108
//
// Supports the SGR codes the analyzer emits: reset, bold, dim, 256-colour and
// basic foreground colours. Anything else is ignored, so a stray escape never
// corrupts the drawing. No dependencies.
const fs = require('node:fs');

const args = process.argv.slice(2);
function opt(name, fallback) {
  const index = args.indexOf(`--${name}`);
  return index === -1 ? fallback : args[index + 1];
}
const title = opt('title', 'manifest-analyzer');
const outPath = opt('out', 'assets/demo-terminal.svg');
const rows = Number(opt('rows', 30));
const cols = Number(opt('cols', 108));
const prompt = opt('prompt', '$ ');

const input = fs.readFileSync(0, 'utf8');

// xterm 256-colour palette (the 16 base colours plus the 6x6x6 cube and greys).
const BASE16 = [
  '#000000', '#cd3131', '#0dbc79', '#e5e510', '#2472c8', '#bc3fbc', '#11a8cd', '#e5e5e5',
  '#666666', '#f14c4c', '#23d18b', '#f5f543', '#3b8eea', '#d670d6', '#29b8db', '#ffffff',
];
function palette(n) {
  if (n < 16) return BASE16[n];
  if (n < 232) {
    const q = [0, 95, 135, 175, 215, 255];
    const i = n - 16;
    return `rgb(${q[Math.floor(i / 36)]},${q[Math.floor((i % 36) / 6)]},${q[i % 6]})`;
  }
  const v = 8 + (n - 232) * 10;
  return `rgb(${v},${v},${v})`;
}

const DEFAULT_FG = '#c9d1d9';
const cells = [[]]; // array of lines, each an array of {ch, fg, bold, dim}
let fg = DEFAULT_FG;
let bold = false;
let dim = false;

// The bundled font subset has no box-drawing glyphs; draw them as ASCII so the
// SVG matches what a terminal without a fallback font shows anyway.
const ASCII_FALLBACK = new Map([
  ['\u2500', '-'], ['\u2501', '-'], ['\u2502', '|'], ['\u2503', '|'],
  ['\u250c', '+'], ['\u250f', '+'], ['\u2510', '+'], ['\u2513', '+'],
  ['\u2514', '+'], ['\u2517', '+'], ['\u2518', '+'], ['\u251b', '+'],
  ['\u251c', '+'], ['\u2523', '+'], ['\u2524', '+'], ['\u252b', '+'],
  ['\u252c', '+'], ['\u2533', '+'], ['\u2534', '+'], ['\u253b', '+'],
  ['\u253c', '+'], ['\u254b', '+'],
]);

function push(ch) {
  if (ASCII_FALLBACK.has(ch)) ch = ASCII_FALLBACK.get(ch);
  if (ch === '\n') {
    cells.push([]);
  } else if (ch === '\r') {
    // carriage returns only move the cursor; irrelevant for a transcript
  } else if (ch === '\t') {
    const line = cells[cells.length - 1];
    const pad = 4 - (line.length % 4);
    for (let i = 0; i < pad; i += 1) line.push({ ch: ' ', fg, bold, dim });
  } else {
    cells[cells.length - 1].push({ ch, fg, bold, dim });
  }
}

for (let i = 0; i < input.length; i += 1) {
  const c = input[i];
  if (c !== '\u001b') {
    push(c);
    continue;
  }
  if (input[i + 1] !== '[') continue; // not a CSI sequence
  const end = input.indexOf('m', i + 2);
  if (end === -1) continue;
  const codes = input.slice(i + 2, end).split(';').map((v) => Number(v || 0));
  for (let k = 0; k < codes.length; k += 1) {
    const code = codes[k];
    if (code === 0) {
      fg = DEFAULT_FG;
      bold = false;
      dim = false;
    } else if (code === 1) bold = true;
    else if (code === 2) dim = true;
    else if (code === 22) {
      bold = false;
      dim = false;
    } else if (code === 38 && codes[k + 1] === 5) {
      fg = palette(codes[k + 2]);
      k += 2;
    } else if (code === 39) fg = DEFAULT_FG;
    else if (code >= 30 && code <= 37) fg = palette(code - 30);
    else if (code >= 90 && code <= 97) fg = palette(code - 90 + 8);
  }
  i = end;
}

// Trim leading and trailing blank lines, pad to a stable size, wrap long lines.
const raw = cells.map((line) => {
  const text = [];
  for (const cell of line) text.push(cell);
  return text;
});
const isBlank = (line) => line.every((cell) => cell.ch === ' ');
let firstNonBlank = raw.findIndex((line) => !isBlank(line));
if (firstNonBlank === -1) firstNonBlank = 0;
const lastNonBlank = raw.reduce((acc, line, index) => (isBlank(line) ? acc : index), firstNonBlank);
const lines = raw.slice(firstNonBlank, lastNonBlank + 1);

const LIMIT = cols - 2;
function indentOf(line) {
  const match = line.map((cell) => cell.ch).join('').match(/^\s*/);
  return match ? match[0].length : 0;
}
const wrapped = [];
for (const line of lines) {
  if (line.length <= LIMIT) {
    wrapped.push(line);
    continue;
  }
  const indent = indentOf(line);
  let current = line;
  while (current.length > LIMIT) {
    // Prefer breaking at the last space inside the limit; fall back to a hard cut.
    let cut = -1;
    for (let i = LIMIT - 1; i > indent; i -= 1) {
      if (current[i].ch === ' ') {
        cut = i;
        break;
      }
    }
    if (cut <= 0) cut = LIMIT;
    wrapped.push(current.slice(0, cut));
    const rest = current.slice(cut);
    while (rest.length && rest[0].ch === ' ') rest.shift();
    const prefix = [];
    for (let i = 0; i < indent; i += 1) {
      prefix.push({ ch: ' ', fg: DEFAULT_FG, bold: false, dim: false });
    }
    current = prefix.concat(rest);
  }
  wrapped.push(current);
}
while (wrapped.length < rows) wrapped.push([]);

const CHAR_W = 8.4;
const LINE_H = 19;
const PAD_X = 26;
const PAD_TOP = 60;
const W = Math.round(cols * CHAR_W + PAD_X * 2);
const H = Math.round(PAD_TOP + rows * LINE_H + 26);

const esc = (s) =>
  s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

// Group adjacent cells with identical styling into one <tspan>.
function tspans(line, y) {
  const parts = [];
  let run = null;
  const flush = () => {
    if (!run || !run.text) return;
    const weight = run.bold ? ' font-weight="700"' : '';
    const opacity = run.dim ? ' opacity="0.62"' : '';
    parts.push(
      `<tspan fill="${run.fg}"${weight}${opacity}>${esc(run.text)}</tspan>`
    );
    run = null;
  };
  for (const cell of line) {
    if (!run || run.fg !== cell.fg || run.bold !== cell.bold || run.dim !== cell.dim) {
      flush();
      run = { fg: cell.fg, bold: cell.bold, dim: cell.dim, text: cell.ch };
    } else {
      run.text += cell.ch;
    }
  }
  flush();
  return `<text x="${PAD_X}" y="${y}" xml:space="preserve">${parts.join('')}</text>`;
}

const body = wrapped
  .map((line, index) => tspans(line, PAD_TOP + index * LINE_H + 14))
  .join('\n  ');

const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}" font-family="'JetBrains Mono','DejaVu Sans Mono',monospace" font-size="13.2">
  <defs>
    <linearGradient id="chrome" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#21262d"/>
      <stop offset="1" stop-color="#161b22"/>
    </linearGradient>
    <clipPath id="screen"><rect x="1" y="1" width="${W - 2}" height="${H - 2}" rx="12"/></clipPath>
  </defs>
  <g clip-path="url(#screen)">
    <rect width="${W}" height="${H}" fill="#0d1117"/>
    <rect width="${W}" height="46" fill="url(#chrome)"/>
    <circle cx="26" cy="23" r="6.5" fill="#ff5f57"/>
    <circle cx="48" cy="23" r="6.5" fill="#febc2e"/>
    <circle cx="70" cy="23" r="6.5" fill="#28c840"/>
    <text x="${W / 2}" y="28" text-anchor="middle" fill="#8b949e" font-size="12.5">${esc(title)}</text>
    ${prompt ? `<text x="${PAD_X}" y="${PAD_TOP - 12}" fill="#00ff9c">${esc(prompt)}</text>` : ''}
    <g fill="${DEFAULT_FG}">
  ${body}
    </g>
  </g>
  <rect x="0.5" y="0.5" width="${W - 1}" height="${H - 1}" rx="12" fill="none" stroke="#30363d"/>
</svg>
`;

fs.mkdirSync(require('node:path').dirname(outPath), { recursive: true });
fs.writeFileSync(outPath, svg);
console.log(`${outPath}: ${W}x${H}, ${wrapped.length} rows from ${lines.length} lines`);
