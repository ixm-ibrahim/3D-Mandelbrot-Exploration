// node dump.js <out dir> <formula key> ...
// Writes, for each formula of mandelbulb-raytracer.html, the shader text the page makes of its nodes (<key>.glsl)
// and the numbers of its sliders (<key>.up). Needs node with playwright; the page is drawn on the processor.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const FILE = process.env.PAGE || path.resolve(__dirname, '../../mandelbulb-raytracer.html');
(async () => {
  const out = process.argv[2];
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  for (const f of process.argv.slice(3)) {
    const page = await (await browser.newContext({ viewport: { width: 400, height: 300 } })).newPage();
    await page.goto('file://' + FILE + '#' + encodeURIComponent(JSON.stringify({ formula: f, mode: 'julia', iter: 2, px: 0, aa: 1 })));
    await page.waitForFunction(() => window.MB && window.MB.F);
    fs.writeFileSync(path.join(out, f + '.glsl'), await page.evaluate(() => fragFormula(MB.F)));
    fs.writeFileSync(path.join(out, f + '.up'), (await page.evaluate(() => MB.F.uni.map(g => +g()))).join(' '));
    await page.close();
  }
  await browser.close();
})();
