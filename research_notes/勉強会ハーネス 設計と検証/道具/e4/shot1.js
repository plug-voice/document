// 1つの HTML ファイルを、指定の幅で撮る。 node shot1.js <html> <out.png> [width] [maxHeight]
const { chromium } = require('playwright');
(async () => {
  const [file, out, w = '390', mh = '2600'] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: +w, height: 900 }, deviceScaleFactor: 1 });
  const errs = [];
  p.on('console', m => { if (m.type() === 'error') errs.push(m.text().slice(0, 160)); });
  p.on('pageerror', e => errs.push(String(e).slice(0, 160)));
  await p.goto('file://' + require('path').resolve(file), { waitUntil: 'networkidle' });
  const h = await p.evaluate(() => document.documentElement.scrollHeight);
  await p.screenshot({ path: out, fullPage: true, clip: { x: 0, y: 0, width: +w, height: Math.min(h, +mh) } });
  console.log('height', h, 'errors', errs.length, errs.slice(0, 3).join(' | '));
  await b.close();
})();
