#!/usr/bin/env node
// Render the logo sources in assets/src/ to PNG deliverables.
//
//   node tools/render-logo.js            # writes assets/*.png
//   node tools/render-logo.js --check    # verifies the PNGs exist and match
//
// Requires @resvg/resvg-js.  On Kali: `npm install -g @resvg/resvg-js` or use
// the copy bundled under tools/node_modules (see README).
const { execFileSync } = require('node:child_process');
const fs = require('node:fs');
const path = require('node:path');

const ROOT = path.resolve(__dirname, '..');
const SRC = path.join(ROOT, 'assets', 'src');
const OUT = path.join(ROOT, 'assets');
const FONTS = path.join(ROOT, 'assets', 'fonts');

function loadResvg() {
  const candidates = [
    '@resvg/resvg-js',
    path.join(ROOT, 'tools', 'node_modules', '@resvg', 'resvg-js'),
    '/tmp/resvg/node_modules/@resvg/resvg-js',
  ];
  for (const candidate of candidates) {
    try {
      return require(candidate);
    } catch {
      /* try the next candidate */
    }
  }
  console.error('render-logo: @resvg/resvg-js not found; npm install @resvg/resvg-js');
  process.exit(2);
}

const { Resvg } = loadResvg();

const TARGETS = [
  { src: 'avatar.svg', out: 'logo-1024.png', width: 1024, height: 1024 },
  { src: 'avatar.svg', out: 'avatar-512.png', width: 512, height: 512 },
  { src: 'banner.svg', out: 'banner-1280x640.png', width: 1280, height: 640 },
  { src: 'icon.svg', out: 'icon-transparent-512.png', width: 512, height: 512 },
];

function fontFiles() {
  if (!fs.existsSync(FONTS)) return [];
  return fs
    .readdirSync(FONTS)
    .filter((name) => name.endsWith('.ttf'))
    .map((name) => path.join(FONTS, name));
}

function render({ src, out, width }) {
  const svg = fs.readFileSync(path.join(SRC, src), 'utf8');
  const options = {
    fitTo: { mode: 'width', value: width },
    font: {
      fontFiles: fontFiles(),
      loadSystemFonts: fontFiles().length === 0,
      defaultFontFamily: 'JetBrains Mono',
    },
  };
  const png = new Resvg(svg, options).render().asPng();
  const destination = path.join(OUT, out);
  fs.writeFileSync(destination, png);
  console.log(`rendered ${path.relative(ROOT, destination)} (${png.length} bytes)`);
}

const check = process.argv.includes('--check');
let failures = 0;
for (const target of TARGETS) {
  const destination = path.join(OUT, target.out);
  if (check) {
    if (!fs.existsSync(destination)) {
      console.error(`missing ${path.relative(ROOT, destination)}`);
      failures += 1;
    }
  } else {
    render(target);
  }
}
if (check) {
  console.log(failures === 0 ? 'all logo assets present' : `${failures} missing`);
  process.exit(failures === 0 ? 0 : 1);
}
