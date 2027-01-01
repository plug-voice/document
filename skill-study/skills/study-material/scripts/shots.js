#!/usr/bin/env node
// ビルドした資料のページを画像として保存する。あわせて、横のはみ出しと小さい字を調べる。
// 画像は、見出し（h2）の位置で縦に分割する。
//
// 使い方: node shots.js <site フォルダ> <出力フォルダ> [ページ.html ...] [--width 390] [--wide] [--plain]
//   ページを省略した場合は、site フォルダ直下の全ページ（404.html を除く）を対象にする。
//   既定の幅は、スマートフォンの幅（390px）である。--wide を付けると、PC の幅（1280px）の画像も保存する。
//   --plain を付けると、読み比べの役に見せる画像を作成する。本文だけを幅 820px で保存する（ヘッダー、目次、脚注は非表示にする）。
const fs = require('fs'), path = require('path'), http = require('http');
const { chromium } = require('playwright');

const args = process.argv.slice(2);
const BOOL = ['--wide', '--plain'];
const flag = (n) => { const i = args.indexOf(n); if (i < 0) return null; const v = args[i + 1]; args.splice(i, BOOL.includes(n) ? 1 : 2); return BOOL.includes(n) ? true : v; };
const PLAIN = !!flag('--plain');
const WIDTH = parseInt(flag('--width') || (PLAIN ? '820' : '390'), 10);
const WIDE = !!flag('--wide');
const MAX = PLAIN ? 1400 : 1200;
const [site, out, ...pagesArg] = args;
if (!site || !out) { console.error('使い方: node shots.js <site> <out> [page.html ...]'); process.exit(2); }
const pages = pagesArg.length ? pagesArg : fs.readdirSync(site).filter(f => f.endsWith('.html') && !['404.html'].includes(f)).sort();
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
  const report = [];
  for (const [w, tag] of [[WIDTH, 'phone']].concat(WIDE ? [[1280, 'wide']] : [])) {
    const ctx = await browser.newContext({ viewport: { width: w, height: 844 }, deviceScaleFactor: PLAIN ? 1 : 2, locale: 'ja-JP' });
    for (const pg of pages) {
      const page = await ctx.newPage();
      await page.goto(base + pg, { waitUntil: 'load' });
      await page.waitForTimeout(1200);
      await page.addStyleTag({ content: PLAIN
        ? '.md-header,.md-tabs,.md-sidebar,.md-footer,.md-top,.headerlink,.md-content__button,.footnote{display:none!important}.md-main__inner{margin-top:0!important}.md-content{margin:0!important}'
        : '.md-header,.md-tabs{position:static!important}.md-top{display:none!important}' });
      await page.waitForTimeout(200);
      const info = await page.evaluate(() => {
        const root = document.querySelector('.md-content') || document.body;
        const over = [];
        if (document.documentElement.scrollWidth > document.documentElement.clientWidth + 1) over.push('ページ全体が横にはみ出している');
        for (const el of root.querySelectorAll('pre, table, .fig, img, svg')) {
          const r = el.getBoundingClientRect();
          if (r.right > document.documentElement.clientWidth + 1 && !el.closest('pre') && el.tagName !== 'PRE') over.push((el.className || el.tagName) + ' が右にはみ出している');
        }
        const pre = [...root.querySelectorAll('pre')].filter(el => { const c = el.querySelector('code') || el; return c.scrollWidth > c.clientWidth + 1; }).length;
        const small = [];
        const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
        const seen = new Set();
        while (walker.nextNode()) {
          const t = walker.currentNode.nodeValue.trim(); if (!t) continue;
          const el = walker.currentNode.parentElement; if (!el || el.closest('.md-footer, .headerlink, .md-nav, sup, .footnote, code, pre, kbd')) continue;
          const fs = parseFloat(getComputedStyle(el).fontSize);
          if (fs < 12.5 && !seen.has(t.slice(0, 20))) { seen.add(t.slice(0, 20)); small.push(`${fs}px「${t.slice(0, 24)}」`); }
        }
        const imgs = [...root.querySelectorAll('img')].map(i => ({ src: (i.getAttribute('src') || '').split('/').pop(), natural: i.naturalWidth, shown: Math.round(i.getBoundingClientRect().width) }));
        const h2 = [...root.querySelectorAll('h1, h2')].map(e => Math.round(e.getBoundingClientRect().top + scrollY - 16));
        const top = Math.max(0, Math.round(root.getBoundingClientRect().top + scrollY) - 8);
        const bottom = Math.round(root.getBoundingClientRect().bottom + scrollY);
        const copy = root.cloneNode(true); copy.querySelectorAll('pre, .footnote, .md-source-file, nav').forEach(e => e.remove());
        const chars = (copy.textContent || '').replace(/\s/g, '').length;
        return { over, pre, small: small.slice(0, 12), imgs, h2, top, bottom, chars };
      });
      const cuts = [info.top]; const marks = info.h2.filter(m => m > info.top).concat([info.bottom]);
      while (cuts[cuts.length - 1] < info.bottom) {
        const s = cuts[cuts.length - 1]; const c = marks.filter(m => m > s + 300 && m <= s + MAX);
        cuts.push(c.length ? Math.max(...c) : Math.min(info.bottom, s + MAX));
      }
      const name = pg.replace(/\.html$/, '').replace(/\//g, '_');
      const files = [];
      for (let i = 0; i + 1 < cuts.length; i++) {
        const f = path.join(out, PLAIN ? `${name}.${String(i + 1).padStart(2, '0')}.png` : `${name}.${tag}.${String(i + 1).padStart(2, '0')}.png`);
        await page.screenshot({ path: f, fullPage: true, clip: { x: 0, y: cuts[i], width: w, height: cuts[i + 1] - cuts[i] } });
        files.push(f);
      }
      report.push({ page: pg, width: w, tiles: files, chars: info.chars, minutes: Math.round(info.chars / 400 * 10) / 10, overflow: info.over, code_scroll: info.pre, small_text: info.small, images: info.imgs.filter(i => i.natural && i.shown).map(i => ({ ...i, scale: Math.round(i.shown / i.natural * 100) / 100 })) });
      await page.close();
    }
    await ctx.close();
  }
  if (!PLAIN) {
    // PC の幅（1280px）で、文が細かく折り返す表の列を探す。狭い画面では表を縦に並べ替えるため、この問題は広い画面だけで発生する
    const ctx = await browser.newContext({ viewport: { width: 1280, height: 900 }, locale: 'ja-JP' });
    for (const pg of pages) {
      const page = await ctx.newPage();
      await page.goto(base + pg, { waitUntil: 'load' });
      await page.waitForTimeout(600);
      const narrow = await page.evaluate(() => {
        const found = [];
        for (const td of (document.querySelector('.md-content') || document.body).querySelectorAll('table td')) {
          const t = (td.textContent || '').replace(/\s/g, '');
          if (t.length < 16) continue;
          const cs = getComputedStyle(td);
          const per = (td.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight)) / parseFloat(cs.fontSize);
          if (per < 9) found.push(`「${t.slice(0, 14)}」（1行に約${Math.floor(per)}字）`);
        }
        return found;
      });
      const r = report.find(x => x.page === pg && x.width === WIDTH);
      if (r) r.narrow = narrow;
      await page.close();
    }
    await ctx.close();
  }
  await browser.close(); server.close();
  fs.writeFileSync(path.join(out, 'report.json'), JSON.stringify(report, null, 1));
  for (const r of report) {
    console.log(`${r.page} (${r.width}px): 画像 ${r.tiles.length}枚、本文 約${r.chars}字（約${r.minutes}分）` + (r.overflow.length ? `、はみ出し: ${[...new Set(r.overflow)].join(' / ')}` : '') + (r.code_scroll ? `、横に切れるコード ${r.code_scroll}個` : '') + (r.small_text.length ? `、小さい字: ${r.small_text.join(' ')}` : '') + ((r.narrow || []).length ? `、PC の幅で細かく折り返す表の列 ${r.narrow.length}個` : ''));
  }
})().catch(e => { console.error(e); process.exit(1); });
