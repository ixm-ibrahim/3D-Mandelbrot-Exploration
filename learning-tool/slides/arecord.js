// arecord.js : part A's pictures are taken from the frame page (frame.html), whose engine draws part A's ten steps live.
//   node arecord.js plan.json
// plan.json (written by arec.py): { "page": the frame page, "out": a folder, "shots": [ { "file": "0/r_000.png",
//   "step": 2, "k": 0, "v": [60], "slice": false } ... ] }: for each shot the step of part A (1 to 10), the fractal
//   (0 the Basilica, 1 the Rabbit), the values of the step's sliders and whether the slice along the flat plane shows.
// Each shot is the step's picture alone, 1360 x 760, on white. A picture that the engine draws in several passes is
// taken when two looks at it, a moment apart, are the same.
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');

(async () => {
  const plan = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const browser = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const page = await browser.newPage({ viewport: { width: 900, height: 1400 }, deviceScaleFactor: 2, colorScheme: 'light' });
  const errors = [];
  page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + plan.page);
  await page.addStyleTag({ content: ':root{--bg:#fff !important;--panel:#fff !important} body{background:#fff !important}' });
  await page.waitForSelector('#yb');
  await page.evaluate(() => { const box = document.getElementById('yb').parentNode; box.style.width = '680px'; box.style.background = '#fff'; });
  const box = page.locator('#yb').locator('xpath=..');

  async function stepNow() { const m = /(\d+) of (\d+)/.exec(await page.textContent('#yn')); return m ? +m[1] : 0; }
  async function toStep(n) {
    for (let i = 0; i < 40; i++) {
      const at = await stepNow();
      if (at === n) { return; }
      await page.click(at < n ? '#yf' : '#yk'); await page.waitForTimeout(60);
    }
    throw new Error('step ' + n + ' was not reached');
  }
  async function settle(most) {
    let before = await box.screenshot(), t0 = Date.now();
    for (;;) {
      await page.waitForTimeout(160);
      const now = await box.screenshot();
      if (now.equals(before) || Date.now() - t0 > most) { return now; }
      before = now;
    }
  }
  let last = { step: -1, k: -1, slice: null }, done = 0;
  for (const shot of plan.shots) {
    if (shot.step !== last.step) { await toStep(shot.step); last = { step: shot.step, k: -1, slice: null }; await page.waitForTimeout(250); }
    if (shot.k !== last.k) {
      const b = page.locator('#yt' + shot.k);
      if (await b.isVisible() && !(await b.isDisabled())) { await b.click(); await page.waitForTimeout(250); }
      last.k = shot.k;
    }
    await page.evaluate(v => {
      v.forEach((x, i) => {
        const r = document.getElementById('yr' + i);
        if (r && x !== null && String(r.value) !== String(x)) { r.value = String(x); r.dispatchEvent(new Event('input', { bubbles: true })); }
      });
    }, shot.v || []);
    if (!!shot.slice !== last.slice) {
      const q = page.locator('#yq');
      if (await q.isVisible()) {
        const on = /: on/.test(await q.textContent());
        if (on !== !!shot.slice) { await q.click(); await page.waitForTimeout(200); }
      }
      last.slice = !!shot.slice;
    }
    await page.mouse.move(5, 5);
    const png = await settle(shot.most || 6000);
    const file = path.join(plan.out, shot.file);
    fs.mkdirSync(path.dirname(file), { recursive: true }); fs.writeFileSync(file, png);
    done++;
    if (done % 25 === 0) { console.log(done + ' of ' + plan.shots.length); }
  }
  console.log('shots: ' + done + '; page errors: ' + JSON.stringify(errors.slice(0, 5)));
  await browser.close();
})();
