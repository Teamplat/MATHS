// Usage: node render.js in.html out.pdf  -> prints A4 PDF with page-number footer
const { chromium } = require('playwright');
(async () => {
  const [inp, out] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + inp, { waitUntil: 'load' });
  await page.waitForFunction(() => window.__katexDone === true, null, { timeout: 120000 });
  await page.pdf({
    path: out, format: 'A4', printBackground: true, preferCSSPageSize: true,
    displayHeaderFooter: true,
    headerTemplate: '<div></div>',
    footerTemplate: '<div style="font-size:8px;width:100%;text-align:center;color:#888;font-family:Helvetica,Arial,sans-serif"><span class="pageNumber"></span> / <span class="totalPages"></span></div>',
    margin: { top: '11mm', bottom: '12mm', left: '12mm', right: '12mm' },
  });
  await browser.close();
})();
