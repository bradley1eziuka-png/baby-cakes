// Usage: node screenshot.mjs <url> [label] [--w=1440] [--h=900] [--full]
// Saves to ./temporary screenshots/screenshot-N[-label].png, auto-incremented.
import { chromium } from 'playwright';
import { mkdirSync, readdirSync } from 'node:fs';
import { join } from 'node:path';

const args = process.argv.slice(2);
const flags = Object.fromEntries(
  args.filter(a => a.startsWith('--')).map(a => {
    const [k, v = 'true'] = a.replace(/^--/, '').split('=');
    return [k, v];
  })
);
const positional = args.filter(a => !a.startsWith('--'));
const url = positional[0];
const label = positional[1];

if (!url) {
  console.error('Usage: node screenshot.mjs <url> [label] [--w=1440] [--h=900] [--full]');
  process.exit(1);
}

const width = Number(flags.w ?? 1440);
const height = Number(flags.h ?? 900);
const fullPage = flags.full === 'true';

const DIR = 'temporary screenshots';
mkdirSync(DIR, { recursive: true });

let next = 1;
for (const f of readdirSync(DIR)) {
  const m = f.match(/^screenshot-(\d+)/);
  if (m) next = Math.max(next, Number(m[1]) + 1);
}
const file = join(DIR, `screenshot-${next}${label ? `-${label}` : ''}.png`);

const browser = await chromium.launch();
const page = await browser.newPage({
  viewport: { width, height },
  deviceScaleFactor: 2,
});
await page.goto(url, { waitUntil: 'networkidle' });
await page.evaluate(() => document.fonts.ready);
await page.waitForTimeout(400);
await page.screenshot({ path: file, fullPage });
await browser.close();

console.log(`${file}  (${width}x${height}${fullPage ? ', full page' : ''})`);
