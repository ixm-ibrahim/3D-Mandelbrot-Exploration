// tools/shots/shot.js: pictures of mandelbulb-raytracer.html taken by script, drawn on the processor.
//   node shot.js jobs.json [out dir]        PAR=4 draws four at a time, PAGE=<file> takes another page
// jobs.json is a list of jobs: {name, state, patch?, sel?, size?, timeout?}
//   state    what the page's address holds after #, e.g. {"formula":"infl2s22","mode":"mandel","iter":80,
//            "cam":{"M":{"target":[-0.5,0,0],"dist":6,"yaw":0,"pitch":0,"fit":true}}}; mode is "julia", "mandel"
//            or "both", c is the Julia picture's c, yaw and pitch are in radians
//   patch    JavaScript run in the page before it draws, e.g. to switch a node on:
//            "(()=>{const P=MB.prog();P.pre[1].nodes[1].on=true;MB.nodesChanged();})()"
//   sel      what to take: "#views" (default), "#viewM canvas", "#viewJ canvas"
//   size     [width, height] of the window; timeout in seconds (default 240)
// Prints one line a job: its name, ok or TIMEOUT, the seconds, and any error of the page or of the formula.
// Two cautions from PREVIOUS_ATTEMPTS.md: a picture drawn here cannot show a fault of a graphics chip (run
// tools/chip-check for that), and a patched picture belongs in a run of its own.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const FILE = process.env.PAGE || path.resolve(__dirname, '../../mandelbulb-raytracer.html');
(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const out = process.argv[3] || '.';
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const par = +(process.env.PAR || 3);
  let idx = 0;
  async function worker() {
    while (idx < jobs.length) {
      const job = jobs[idx++];
      const size = job.size || [900, 700];
      const ctx = await browser.newContext({ viewport: { width: size[0], height: size[1] }, deviceScaleFactor: 1 });
      const page = await ctx.newPage();
      const errs = [];
      page.on('pageerror', e => errs.push('EXC ' + e.message));
      page.on('console', m => { if (m.type() === 'error') errs.push('ERR ' + m.text()); });
      const st = Object.assign({ docks: { left: [], right: [], top: [], bottom: ['panel', 'nodes'] }, sizes: { panel: { bottom: 60 }, nodes: { bottom: 60 } }, grid: false, axes: false, labels: false, dot: false, px: 0, aa: 1 }, job.state);
      const t0 = Date.now();
      await page.goto('file://' + FILE + '#' + encodeURIComponent(JSON.stringify(st)));
      if (job.patch) await page.evaluate(job.patch);
      const ok = await page.waitForFunction(() => { const m = window.MB; if (!m) return false; const vs = [m.VM, m.VJ].filter(v => !v.el.hidden); return vs.length && vs.every(v => v.done); }, null, { timeout: (job.timeout || 240) * 1000, polling: 250 }).then(() => true, () => false);
      const sel = job.sel || '#views';
      const el = await page.$(sel);
      await el.screenshot({ path: path.join(out, job.name + '.png') });
      const log = await page.evaluate(() => { let e = ''; try { e = [...window.MB.F.errors.values()].join(' / '); } catch (x) { e = 'noF ' + x.message; } return (e ? 'COMPILE ' + e + ' ' : '') + (window.MB.VM.log || '') + (window.MB.VJ.log || ''); });
      console.log(job.name, ok ? 'ok' : 'TIMEOUT', ((Date.now() - t0) / 1000).toFixed(1) + 's', errs.slice(0, 3).join(' | '), log ? 'LOG ' + log.slice(0, 300) : '');
      await ctx.close();
    }
  }
  await Promise.all(Array.from({ length: par }, worker));
  await browser.close();
})();
