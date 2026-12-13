// SVG を、サイトと同じフォント（Noto Sans JP）で PNG に書き出す。
// 使い方：node render.js context-window.svg ../docs/img/context-window.png
//         node render.js context-window-narrow.svg ../docs/img/context-window-narrow.png
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const [src, out] = process.argv.slice(2);
  const svg = fs.readFileSync(src, 'utf8');
  const [, , w, h] = svg.match(/viewBox="([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+)"/).map(Number);
  const html = `<!doctype html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;700&display=swap">
<style>html,body{margin:0;background:#fff}svg{display:block}</style></head><body>${svg}</body></html>`;
  const browser = await chromium.launch();
  const context = await browser.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 2 });
  const page = await context.newPage();
  await page.setContent(html, { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  await page.locator('svg').screenshot({ path: out });
  await browser.close();
})();
