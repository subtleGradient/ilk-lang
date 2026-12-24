// The page, held to the law and to the published program: node --test proto/dusk.ilk/web/test.js
// The logic runs in Node. The last tests open the page in headless Chromium and use it by hand; without one they are skipped.
'use strict';
const { execFileSync } = require('child_process'), fs = require('fs'), os = require('os'), path = require('path'), test = require('node:test'), is = require('node:assert').strict;
const here = __dirname, tmp = path.join(fs.mkdtempSync(path.join(os.tmpdir(), 'dusk-')), 'data.js');
fs.writeFileSync(tmp, execFileSync('python3', [path.join(here, 'build.py'), '--data'], { maxBuffer: 1 << 26 }));
const DATA = require(tmp), C = require('./src/core.js'), { scene } = require('./src/scene.js'), browser = require('../../../tools/browser.js');
const lines = (all) => all.flatMap((s) => s.lines), rnd = ((s) => () => (s = Math.imul(s, 48271) % 2147483647, (s < 0 ? s + 2147483647 : s) / 2147483647))(7);
const law = (byte, c) => Math.min(Math.round(byte * [1.6, 1.6, 1.6, 1][c] * [0.8, 0.49, 0.45, 1][c]), 255);
const some = () => ({ light: [0, 1, 2].map(() => +(rnd() * 3).toFixed(2)), tint: [0, 1, 2].map(() => +(rnd() * 1.5).toFixed(2)), stop: rnd() < 0.5, off: ['× light', '× tint'].filter(() => rnd() < 0.2), step: 4 });

test('the page’s program with the published numbers is the published module, byte for byte', () => {
  is.deepEqual([...C.assemble(lines(C.wasmSteps(DATA, C.PUBLISHED))).bytes], DATA.published);
  for (let i = 0; i < 1024; i++) is.equal(C.says(C.PUBLISHED, i >> 2, i & 3), law(i >> 2, i & 3));
});
test('every edit the page allows does what its steps say, on all 1,024 inputs; one number at a time gives the same', () => {
  const m = new C.Machine();
  for (const p of [C.PUBLISHED, C.DRAFT, ...Array.from({ length: 200 }, some)]) for (const make of [C.wasmSteps, C.oneSteps]) {
    const got = m.check(m.load(C.assemble(lines(make(DATA, p))).bytes), p);
    is.deepEqual(got, [1024, 0], make.name + ' ' + JSON.stringify(p));
  }
});
test('a changed number changes its own four bytes and no others', () => {
  const a = C.assemble(lines(C.wasmSteps(DATA, C.PUBLISHED))).bytes, b = C.assemble(lines(C.wasmSteps(DATA, { ...C.PUBLISHED, light: [1.6, 2.1, 1.6] }))).bytes;
  const at = [...a.keys()].filter((i) => a[i] !== b[i]);
  is.equal(a.length, b.length); is.ok(at.length && at[at.length - 1] - at[0] < 4);
});
test('the walk is the program: it ends in the same four bytes, and shows what each line made', () => {
  const m = new C.Machine();
  for (const p of [C.DRAFT, ...Array.from({ length: 40 }, some)]) {
    const px = [0, 1, 2, 3].map(() => Math.floor(rnd() * 256)), { trail, out } = C.walk(m, C.wasmSteps(DATA, p), px);
    is.deepEqual(out, px.map((v, c) => C.says(p, v, c)));
    is.deepEqual(trail[0].four, px); is.deepEqual(trail[trail.length - 1].four, out);
  }
  const { trail } = C.walk(m, C.wasmSteps(DATA, C.DRAFT), [250, 200, 100, 255]);
  is.deepEqual(trail.filter((t) => t.line === 'f32x4.min')[0].four, [255, 255, 160, 255]);
});
test('the page’s reading of the Arm lines gives the law on all 1,024 inputs', () => {
  for (const p of [C.PUBLISHED, { ...C.PUBLISHED, light: [2.03, 0.7, 1], tint: [1, 1.31, 0.02] }, { ...C.PUBLISHED, off: ['× light'] }]) for (let v = 0; v < 256; v++) {
    const last = [...C.arm(C.armSteps(DATA, p), [v, v, v, v], 1)].pop();
    is.deepEqual(last.wrote, [0, 1, 2, 3].map((c) => C.says(p, v, c))); is.deepEqual(last.v[0], last.wrote);
  }
  is.equal([...C.arm(C.armSteps(DATA, C.PUBLISHED), [1, 2, 3, 4], 3)].filter((s) => s.line.startsWith('str')).length, 3);
});
test('the Arm lines with the page’s numbers are lines ilk reads', () => {
  const T = C.MC.compile(C.MC.TABLES.a64), m = C.MC.analyze([{ t: 'text', s: lines(C.armSteps(DATA, { ...C.PUBLISHED, light: [2.03, 0.7, 1] })).join('\n') }], T);
  is.deepEqual(m.rows.filter((r) => r.err), []);
});
test('the maps are maps of these very lines', () => {
  for (const [isa, all] of [['wasm', C.wasmSteps(DATA, C.PUBLISHED)], ['a64', C.armSteps(DATA, C.PUBLISHED)]]) {
    const T = C.MC.compile(C.MC.TABLES[isa]), s = [{ t: 'text', s: lines(all).join('\n') }];
    is.equal(C.MC.glossKey((isa === 'wasm' ? C.MC.analyzeWasm : C.MC.analyze)(s, T).rows, T), DATA.maps[isa].key, isa);
  }
});
test('16-bit numbers', () => {
  for (const [x, h] of [[0, 0], [1, 0x3c00], [-2, 0xc000], [65504, 0x7bff], [0.1, 0x2e66], [2 ** -24, 1], [2 ** -14, 0x400], [1 + 2 ** -11, 0x3c00], [1 + 3 * 2 ** -11, 0x3c02], [65520, 0x7c00]]) is.equal(C.half(x), h, String(x));
  for (let h = 0; h < 0x7c00; h++) is.equal(C.half(C.unhalf(h)), h);
});
test('what the neural chip did is what the law says, within its 16 bits', { skip: !DATA.npu }, () => {
  const { runs, paint } = DATA.npu, bytes = (s) => [...Buffer.from(s, 'base64')], picture = bytes(DATA.npu.picture), looks = { ...C.LOOKS, painted: C.painted(JSON.parse(paint)) }, x = [0, 1, 2].map((c) => Array.from({ length: C.DOTS }, (_, i) => C.unhalf(C.half(picture[3 * i + c] / 255))));
  is.deepEqual(picture, [...C.dots(scene(960, 600), 960, 600)]);
  for (const r of runs) {
    const w = C.table(looks[r.look]), y = x.map((v) => C.through(w, v, r.strength));
    bytes(r.out).forEach((b, i) => is.ok(Math.abs(b - Math.min(255, Math.max(0, y[i % 3][i / 3 | 0] * 255))) <= 1, `${r.look} ${r.strength} ${i}`));
  }
});
test('the snippet for a web page runs', () => {
  const run = new Function('atob', C.snippet(Uint8Array.from(DATA.published)) + 'return dusk;')((s) => Buffer.from(s, 'base64').toString('latin1'));
  const img = { data: Uint8ClampedArray.from({ length: 400000 }, (_, i) => i % 256) }, want = img.data.map((v, i) => law(v, i % 4));
  is.deepEqual(run(img).data, want);
});
test('the committed page is what the sources make', { skip: !fs.existsSync(path.join(here, 'src/page.js')) }, () => { execFileSync('python3', [path.join(here, 'build.py'), '--check']); });

const none = browser.find() ? false : 'no Chromium here', url = 'file://' + path.join(here, 'index.html');
/** The page in a browser, for one test: what it says, its numbers, and every 97th byte of the photo it shows beside what the program makes of the day. */
async function page(opt, f) {
  const b = await browser.open(opt), day = scene(960, 600);
  b.text = (s) => b.ev(`document.querySelector(${JSON.stringify(s)}).textContent`);
  b.numbers = () => b.ev("[...document.querySelectorAll('.grip')].map((e) => +e.textContent)");
  b.name = (words, id) => b.ev(`[...document.querySelectorAll('.step,button')].find((e) => e.textContent.startsWith(${JSON.stringify(words)})).id = ${JSON.stringify(id)}`);
  b.shows = async (p) => { const got = await b.ev("(() => { const c = document.querySelector('#view'), d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; return Array.from({ length: Math.ceil(d.length / 97) }, (_, i) => d[97 * i]); })()"); is.deepEqual(got, got.map((_, i) => C.says(p, day[97 * i], 97 * i & 3))); };
  try { await f(b); is.deepEqual(b.errors, []); } finally { await b.close(); }
}
test('in a browser: every chapter opens on a desk and on a phone, and nothing is wider than the screen', { skip: none }, async () => {
  for (const opt of [{ size: [1360, 900] }, { size: [390, 844, 2], touch: true }]) await page(opt, async (b) => {
    const seen = new Set();
    for (let ch = 1; ch <= 9; ch++) {
      await b.go(`${url}#${ch}&stop=out`); seen.add(await b.text('h1'));
      is.deepEqual(b.errors, [], 'chapter ' + ch); is.ok(await b.ev('document.documentElement.scrollWidth <= innerWidth'), `chapter ${ch} at ${opt.size[0]}`);
      if (ch === 3) await b.shows(C.PUBLISHED);
    }
    is.equal(seen.size, 9);
  });
});
test('in a browser: a number follows the hand, comes back on Escape, by Undo and by typing, and a link pressed right after still works', { skip: none }, () => page({ size: [1360, 900] }, async (b) => {
  await b.go(url); is.deepEqual(await b.numbers(), [1.6, 1.6, 1.6, 0.8, 0.49, 0.45]);
  await b.drag('.grip', 50, 0, { held: true }); is.deepEqual((await b.numbers()).slice(0, 3), [1.85, 1.85, 1.85]);
  await b.key('Escape'); is.equal((await b.numbers())[0], 1.6); await b.drop();
  await b.drag('.grip', 4000); is.equal((await b.numbers())[0], 4);                // at its end; and turning back answers at once
  await b.drag('.grip', 4000, 0, { held: true }); await b.move([b.at[0] - 20, b.at[1]]); is.equal((await b.numbers())[0], 3.9); await b.drop();
  await b.name('Undo', 'undo'); await b.press('#undo'); await b.press('#undo'); is.equal((await b.numbers())[0], 1.6);
  await b.ev("document.querySelectorAll('.grip')[4].focus()"); await b.key('Enter'); await b.type('0.3'); await b.key('Enter'); is.equal((await b.numbers())[4], 0.3);
  await b.press('#nav a:nth-child(3)'); is.equal(await b.text('h1'), 'Find the line that flattened the clouds'); await b.shows({ ...C.DRAFT, tint: [0.8, 0.3, 0.45] });
  await new Promise((r) => setTimeout(r, 400)); is.equal(await b.ev('location.hash'), '#3&tint=0.8,0.3,0.45');
  await b.ev('location.reload()'); await new Promise((r) => setTimeout(r, 900)); await b.shows({ ...C.DRAFT, tint: [0.8, 0.3, 0.45] });
}));
test('in a browser: taking the early stop out gives the published program', { skip: none }, () => page({ size: [1360, 900] }, async (b) => {
  await b.go(url + '#3'); await b.shows(C.DRAFT); await b.name('stop at 255', 'culprit');
  await b.point('#culprit .code'); is.match(await b.text('#cap'), /^Bright: the 405,168 of 576,000 pixels/);
  await b.press('#culprit button'); is.match(await b.text('#facts .small'), /^This is the published program, byte for byte/); await b.shows(C.PUBLISHED);
  is.equal(await b.ev('document.activeElement.textContent'), 'Put it back'); await b.key('Enter'); await b.shows(C.DRAFT); await b.key('Enter'); await b.shows(C.PUBLISHED);      // the keyboard stays where the hand was
}));
test('in a browser: the Arm lines step to the end, the loop pauses where it is told, and a painted table can be undone', { skip: none }, () => page({ size: [1360, 900] }, async (b) => {
  await b.go(url + '#6&stop=out'); await b.name('Next line', 'next');
  const steps = [...C.arm(C.armSteps(DATA, C.PUBLISHED), [1, 2, 3, 4], 1)];
  for (const s of steps) { await b.press('#next'); is.equal(await b.ev("document.querySelector('.l.on').dataset.line"), s.line); }
  await b.go(url + '#5&stop=out&step=8'); await b.ev("document.querySelector('input[type=range]').value = 500; document.querySelector('input[type=range]').dispatchEvent(new Event('input'))"); await b.frames();
  const at = await b.ev("(() => { const c = document.querySelector('#view').getContext('2d'); return [[0, 0], [1, 0], [2, 0], [0, 400]].map(([x, y]) => [...c.getImageData(x, y, 1, 1).data]); })()"), day = scene(960, 600), px = (x, y) => [...day.subarray(4 * (960 * y + x), 4 * (960 * y + x) + 4)];
  is.deepEqual(at, [px(0, 0).map((v, c) => C.says(C.PUBLISHED, v, c)), px(1, 0), px(2, 0).map((v, c) => C.says(C.PUBLISHED, v, c)), px(0, 400)]);
  await b.go(url + '#8'); await b.press('.paint button:nth-child(1)'); is.equal(await b.ev("document.querySelector('[data-k=painted]').getAttribute('aria-pressed')"), 'true');
  await b.name('Undo', 'undo'); await b.press('#undo'); is.equal(await b.ev("document.querySelector('[data-k=soften]').getAttribute('aria-pressed')"), 'true');
}));
// What each chapter asks for, done with one hand only. By keys, every place is reached with Tab, so a control that Tab can't reach fails here.
for (const hand of ['a mouse', 'a finger', 'the keyboard']) test('in a browser: what every chapter asks for, with ' + hand, { skip: none }, () => page(hand === 'a finger' ? { size: [390, 844, 2], touch: true } : { size: [1360, 900] }, async (b) => {
  const keys = hand === 'the keyboard', finger = hand === 'a finger', read = (js) => () => b.ev(js), words = (s) => read(`[...document.querySelectorAll(${JSON.stringify(s)})].map((e) => e.innerText).join(' ')`), tip = read("document.querySelector('#tip').hidden ? '' : document.querySelector('#tip').textContent");
  const tab = async (s) => { for (let i = 0; i < 90; i++) { if (await b.ev(`document.activeElement.matches(${JSON.stringify(s)})`)) return; await b.key('Tab'); } throw new Error('Tab never comes to ' + s); };
  const press = async (s) => { if (!keys) return b.press(s); await tab(s); await b.key('Enter'); };
  const point = async (s) => (finger ? b.press(s) : b.point(s)), arrows = (s, ...k) => async () => { await tab(s); await b.key(...k); };
  const changes = async (what, see, act) => { const was = await see(); await act(); const is_ = await see(); is.notDeepEqual(is_, was, what); return is_; };
  const go = (ch, more = '') => b.go(`${url}#${ch}${more}`);

  await go(1); is.deepEqual((await changes('1: a number', b.numbers, keys ? arrows('.grip', 'ArrowRight', 'ArrowRight') : () => b.drag('.grip', 50))).slice(0, 3), Array(3).fill(keys ? 1.7 : 1.85));
  await changes('1: day beside dusk', read("document.querySelector('#split').getAttribute('aria-valuenow')"), keys ? arrows('#split', 'ArrowRight') : () => b.drag('#pic', 60));
  await go(2); await changes('2: another pixel', words('.vals'), keys ? arrows('#ring', ...Array(24).fill('ArrowDown')) : () => b.drag('#pic', 40, 90));
  is.match(await changes('2: a line in words', tip, keys ? arrows('.prog', 'ArrowDown') : () => point('.step:nth-of-type(3) .l')), /^[A-Z].*[a-z]/); if (keys) is.equal(await b.ev("document.querySelector('.l.read').closest('.step') !== null"), true, '2: not a folded line');
  await go(3); await b.name('stop at 255', 'culprit'); await b.ev("document.querySelector('#culprit button').className += ' out'"); await changes('3: which pixels a step changes', read("document.querySelector('#mask').hidden"), keys ? () => tab('.out') : () => point('#culprit .code'));
  await changes('3: a step taken out', words('#facts .small'), () => press('.out')); is.equal(await b.ev("document.querySelector('#mask').hidden"), true); await b.shows(C.PUBLISHED);
  await go(4, '&stop=out'); await changes('4: a line in words', tip, keys ? arrows('.sideby', 'ArrowDown') : () => point('.sideby .l'));
  await go(5, '&stop=out'); await changes('5: how far the loop has got', words('#lesson [role=status]'), keys ? arrows('input[type=range]', 'ArrowRight', 'ArrowRight') : () => b.drag('#pic', 0, 40)); await changes('5: how far it steps', b.numbers, keys ? arrows('.grip', 'ArrowRight') : () => b.drag('.grip', 60));
  await go(6, '&stop=out'); await b.name('Next line', 'next'); await changes('6: the next line', words('.now'), () => press('#next'));
  await go(7, '&stop=out'); await changes('7: a number on the graphics chip', b.numbers, keys ? arrows('.grip', 'ArrowLeft') : () => b.drag('.grip', -30)); await changes('7: the two orders', words('.order ~ p, #lesson p.small'), keys ? arrows('.order + input', 'ArrowRight') : () => b.drag('.order + input', 40));
  await go(8); await changes('8: a cell painted', words('.paint'), keys ? async () => { await tab('.paint button'); await b.key('ArrowUp', 'ArrowRight', 'Enter'); } : () => press('.paint button:nth-child(1)')); await changes('8: another dot', read("document.querySelector('#newdots').getAttribute('aria-valuetext')"), keys ? arrows('#newdots', 'ArrowLeft', 'ArrowDown') : () => point('#newdots')); await press('[data-k=mirror]'); is.equal(await b.ev("document.querySelector('[data-k=mirror]').getAttribute('aria-pressed')"), 'true');
  await go(9, '&stop=out'); await changes('9: the lines of a part of the story', read("document.querySelectorAll('ilk-mc .hit').length"), keys ? () => tab('.story li:nth-child(2) button') : () => press('.story li:nth-child(2) button')); await changes('9: a line in words', words('.ilk-tip'), keys ? arrows('ilk-mc', 'ArrowDown') : () => point('ilk-mc .ln'));
  await b.name('Copy for a web page', 'copy'); await changes('9: a copy to take', words('#copy'), () => press('#copy'));
}));
