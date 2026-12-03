// Rend des calques HTML en PNG transparents avec Chromium (mise en forme arabe exacte)
// et renvoie les rectangles des éléments marqués data-w.
// usage : node layers.js jobs.json   (jobs = [{out, width, height, html}], css commun dans jobs.css)
const { chromium } = require('playwright');
const fs = require('fs');

(async () => {
  const spec = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const browser = await chromium.launch();
  const page = await browser.newPage({ deviceScaleFactor: 1 });
  const result = {};
  for (const job of spec.jobs) {
    await page.setViewportSize({ width: job.width, height: job.height });
    // page servie en file:// : sinon Chromium refuse de charger les polices locales
    const htmlPath = job.out.replace(/\.png$/, '.html');
    fs.writeFileSync(htmlPath,
      `<!doctype html><html><head><meta charset="utf-8"><style>${spec.css}
       html,body{margin:0;padding:0;background:transparent;width:${job.width}px;height:${job.height}px;overflow:hidden}
       </style></head><body>${job.html}</body></html>`);
    await page.goto('file://' + htmlPath, { waitUntil: 'load' });
    await page.evaluate(async () => {
      await document.fonts.ready;
      const bad = [...document.fonts].filter(f => f.status === 'error').map(f => f.family + ':' + f.status);
      if (bad.length) throw new Error('polices non chargées : ' + bad.join(', '));
    });
    const rects = await page.evaluate(() =>
      [...document.querySelectorAll('[data-w]')].map(e => {
        const r = e.getBoundingClientRect();
        return { id: e.dataset.w, x: r.x, y: r.y, w: r.width, h: r.height };
      }));
    await page.screenshot({ path: job.out, omitBackground: true, clip: { x: 0, y: 0, width: job.width, height: job.height } });
    result[job.out] = rects;
  }
  await browser.close();
  fs.writeFileSync(spec.result, JSON.stringify(result));
})();
