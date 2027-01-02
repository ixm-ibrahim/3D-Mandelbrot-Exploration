// node tools/ops-count/count.js <formula key> ...
// How much arithmetic does one round of a formula of mandelbulb-raytracer.html take? For each key it prints, from
// the shader text the page makes of the formula's nodes:
//   round   the operations of one round (every + − * and every division), and of those the square roots, the
//           sines, cosines and arc tangents, the divisions and the comparisons
//   start   the same for the part that runs once, before the first round
//   state   how many numbers a path carries from one round to the next
// The time a picture takes on a graphics chip grows with the first of these: the chip runs the round for every
// step of every ray, and a formula with de: 2 runs it for two paths at once. Made on 2 January 2027 (the user:
// "the algorithm is way slower now, what's up with that"): Inflated has 19 operations a round, step 10 172, step
// 28 317, step 30 366. Needs node with playwright.
const { chromium } = require('playwright');
const path = require('path');
const FILE = process.env.PAGE || path.resolve(__dirname, '../../mandelbulb-raytracer.html');
(async () => {
  const keys = process.argv.slice(2);
  if (!keys.length) { console.error('usage: node count.js <formula key> ...'); process.exit(1); }
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const page = await b.newPage();
  await page.goto('file://' + FILE);
  await page.waitForFunction(() => !!window.MB);
  const out = await page.evaluate(keys => keys.map(k => {
    if (!FORMULAS[k]) return [k, 'no such formula'];
    const F = compile(FORMULAS[k].prog());
    const c = t => ({ ops: (t.match(/[-+*]|dv\(/g) || []).length, sqrt: (t.match(/sqrt\(/g) || []).length, trig: (t.match(/(sin|cos|atan)\(/g) || []).length, div: (t.match(/dv\(/g) || []).length, cmp: (t.match(/[<>]=?/g) || []).length });
    return [k, 'round', c(F.iter), 'start', c(F.pre), 'state', (F.members.match(/;/g) || []).length];
  }), keys);
  out.forEach(o => console.log(JSON.stringify(o)));
  await b.close();
})();
