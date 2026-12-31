// 審査役に見せる、画面の画像の束を作る。 node imgpk.js <site> <out> [--width 820]
// 本文の部分だけを、PC の幅で撮り、見出し（h2）の切れ目で縦 1400px 以下に分ける。
const fs = require('fs'), path = require('path'), http = require('http');
const { chromium } = require('playwright');
const args = process.argv.slice(2);
const wi = args.indexOf('--width'); const WIDTH = wi >= 0 ? parseInt(args.splice(wi, 2)[1], 10) : 820;
const [site, out, ...only] = args;
const pages = (only.length ? only : fs.readdirSync(site).filter(f => f.endsWith('.html') && f !== '404.html')).sort();
fs.mkdirSync(out, { recursive: true });
const MIME = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript', '.png': 'image/png', '.svg': 'image/svg+xml', '.json': 'application/json', '.woff2': 'font/woff2', '.jpg': 'image/jpeg' };
const server = http.createServer((req, res) => {
  let p = path.join(site, decodeURIComponent(req.url.split('?')[0]));
  if (p.endsWith('/')) p += 'index.html';
  fs.readFile(p, (e, d) => { if (e) { res.writeHead(404); res.end(); } else { res.writeHead(200, { 'Content-Type': MIME[path.extname(p)] || 'application/octet-stream' }); res.end(d); } });
});
(async () => {
  await new Promise(r => server.listen(0, '127.0.0.1', r));
  const base = `http://127.0.0.1:${server.address().port}/`;
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ viewport: { width: WIDTH, height: 900 }, deviceScaleFactor: 1, locale: 'ja-JP' });
  let total = 0;
  for (const pg of pages) {
    const page = await ctx.newPage();
    await page.goto(base + pg, { waitUntil: 'load' });
    await page.waitForTimeout(1500);
    await page.addStyleTag({ content: '.md-header,.md-tabs,.md-sidebar,.md-footer,.md-top,.headerlink,.md-content__button{display:none!important}.md-main__inner{margin-top:0!important}.md-content{margin:0!important}.footnote{display:none!important}' });
    await page.waitForTimeout(300);
    const info = await page.evaluate(() => {
      const root = document.querySelector('.md-content') || document.body;
      const h2 = [...root.querySelectorAll('h1, h2')].map(e => Math.round(e.getBoundingClientRect().top + scrollY - 12));
      return { h2, top: Math.max(0, Math.round(root.getBoundingClientRect().top + scrollY)), bottom: Math.round(root.getBoundingClientRect().bottom + scrollY) };
    });
    const MAX = 1400; const cuts = [info.top]; const marks = info.h2.filter(m => m > info.top).concat([info.bottom]);
    while (cuts[cuts.length - 1] < info.bottom) {
      const s = cuts[cuts.length - 1]; const c = marks.filter(m => m > s + 400 && m <= s + MAX);
      cuts.push(c.length ? Math.max(...c) : Math.min(info.bottom, s + MAX));
    }
    const name = pg.replace(/\.html$/, '');
    for (let i = 0; i + 1 < cuts.length; i++) {
      await page.screenshot({ path: path.join(out, `${name}.${String(i + 1).padStart(2, '0')}.png`), fullPage: true, clip: { x: 0, y: cuts[i], width: WIDTH, height: cuts[i + 1] - cuts[i] } });
      total++;
    }
    await page.close();
  }
  await browser.close(); server.close();
  console.log(`${pages.length} ページ、画像 ${total} 枚`);
})().catch(e => { console.error(e); process.exit(1); });
