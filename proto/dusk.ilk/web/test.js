// The page, held to the law and to the published program: node --test proto/dusk.ilk/web/test.js
// The logic runs in Node. The last tests open the page in headless Chromium, or in the engine that ENGINE names, and use it by hand; without one they are skipped.
'use strict';
const { execFileSync } = require('child_process'), fs = require('fs'), os = require('os'), path = require('path'), test = require('node:test'), is = require('node:assert').strict;
const here = __dirname, tmp = path.join(fs.mkdtempSync(path.join(os.tmpdir(), 'dusk-')), 'data.js');
fs.writeFileSync(tmp, execFileSync('python3', [path.join(here, 'build.py'), '--data'], { maxBuffer: 1 << 26 }));
const DATA = require(tmp), C = require('./src/core.js'), { scene } = require('./src/scene.js'), browser = require('../../../tools/browser.js');
const lines = (all) => all.flatMap((s) => s.lines), rnd = ((s) => () => (s = Math.imul(s, 48271) % 2147483647, (s < 0 ? s + 2147483647 : s) / 2147483647))(7);
const law = (byte, c) => Math.min(Math.round(byte * [1.6, 1.6, 1.6, 1][c] * [0.8, 0.49, 0.45, 1][c]), 255);
const some = () => ({ light: [0, 1, 2].map(() => +(rnd() * 3).toFixed(2)), tint: [0, 1, 2].map(() => +(rnd() * 1.5).toFixed(2)), stop: rnd() < 0.5, off: [C.LIGHT, C.TINT].filter(() => rnd() < 0.2), step: 4 });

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
  for (const p of [C.PUBLISHED, { ...C.PUBLISHED, light: [2.03, 0.7, 1], tint: [1, 1.31, 0.02] }, { ...C.PUBLISHED, off: [C.LIGHT] }]) for (let v = 0; v < 256; v++) {
    const last = [...C.arm(C.armSteps(DATA, p), [v, v, v, v], 1)].pop();
    is.deepEqual(last.wrote, [0, 1, 2, 3].map((c) => C.says(p, v, c))); is.deepEqual(last.v[0], last.wrote);
  }
  is.equal([...C.arm(C.armSteps(DATA, C.PUBLISHED), [1, 2, 3, 4], 3)].filter((s) => s.line.startsWith('str')).length, 3);
});
test('every Arm line has words of its own, for its job in this program', () => {
  const code = lines(C.armSteps(DATA, C.PUBLISHED)).filter((l) => !/^L\d+:$|^\.float/.test(l)); is.deepEqual(Object.keys(C.JOB).sort(), [...new Set(code)].sort());
});
test('what the grid of squares shows is all there is to a look', () => { for (const [k, f] of Object.entries(C.LOOKS)) if (f) is.deepEqual([...C.table(C.painted(C.cells(f)))], [...C.table(f)], k); });
test('a table keeps the brightness, or takes light away where the squares take away more than they add', () => {
  for (const [cells, sum] of [[[1], 1], [[1, 0.5, -0.5, 1], 1], [[-0.5], -1], [[-0.5, 1, -0.5, -0.5], -1], [[1, -0.5, -0.5], 0]]) {
    const w = C.table(C.painted([...cells, ...Array(C.SIDE ** 2 - cells.length).fill(0)])), row = w.subarray((8 * C.ACROSS + 16) * C.DOTS, (8 * C.ACROSS + 17) * C.DOTS);
    is.ok(Math.abs(row.reduce((a, x) => a + x, 0) - sum) < 0.001, String(cells)); is.deepEqual([...row].filter(Boolean).map(Math.sign), cells.map(Math.sign), 'a square below 0 takes light away, always');
  }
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
test('the numbers that time the graphics chip leave every byte as it is', () => {
  for (const [light, tint, off] of [[1.6, 0.6249, []], [0.9999, 0.9999, [C.LIGHT]], [0.9999, 0.9999, [C.TINT]]]) for (let i = 0; i < 1024; i++) is.equal(C.says({ light: [light, light, light], tint: [tint, tint, tint], stop: false, off, step: 4 }, i >> 2, i & 3), i >> 2);
});
test('a graphics chip goes by its own name', () => {
  for (const [name, says] of [['Apple M1 Pro', 'ANGLE (Apple, ANGLE Metal Renderer: Apple M1 Pro, Unspecified Version)'], ['NVIDIA GeForce RTX 3070', 'ANGLE (NVIDIA, NVIDIA GeForce RTX 3070 (0x00002484) Direct3D11 vs_5_0 ps_5_0, D3D11)'], ['Intel Iris Xe Graphics', 'ANGLE (Intel, Intel(R) Iris(R) Xe Graphics (0x00009A49) Direct3D11 vs_5_0 ps_5_0, D3D11)'],
    ['NVIDIA GeForce GTX 1080', 'ANGLE (NVIDIA Corporation, NVIDIA GeForce GTX 1080/PCIe/SSE2, OpenGL 4.5.0 NVIDIA 535.54)'], ['Apple M1', 'ANGLE (Mesa, Vulkan 1.4.363 (Apple M1 (G13G B1) (0x00008103)), Borealis)'], ['Apple M1', 'ANGLE (Mesa, AGX G13G B1, OpenGL ES 3.2)'], ['Samsung Xclipse 920', 'ANGLE (Samsung Xclipse 920) on Vulkan 1.1.179'], ['Adreno 650', 'Adreno (TM) 650'],
    ['Apple M1, or similar', 'Apple M1, or similar']]) is.equal(C.chipName(says), name);      // the last is what Firefox says on every Mac with an Apple chip, so its doubt stays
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
  b.says = () => b.ev("[...document.querySelectorAll('#lesson p[role=status]')].map((e) => e.textContent).join(' ')");      // what is said about this program, without the hidden words that keep its place
  b.numbers = () => b.ev("[...document.querySelectorAll('.grip')].map((e) => +e.textContent)");
  b.name = (words, id) => b.ev(`[...document.querySelectorAll('.step,button')].find((e) => e.textContent.startsWith(${JSON.stringify(words)})).id = ${JSON.stringify(id)}`);
  b.shows = async (p) => { const got = await b.ev("(() => { const c = document.querySelector('#view'), d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; return Array.from({ length: Math.ceil(d.length / 97) }, (_, i) => d[97 * i]); })()"); is.deepEqual(got, got.map((_, i) => C.says(p, day[97 * i], 97 * i & 3))); };
  try { await f(b); is.deepEqual(b.errors, []); } finally { await b.close(); }
}
/** Drop a picture on the page: 640 × 480, painted by `js` on the 2d context x. */
const drop = async (b, js) => {
  await b.ev(`new Promise((done) => { const c = document.createElement('canvas'); c.width = 640; c.height = 480; const x = c.getContext('2d'); ${js}; c.toBlob((f) => { const d = new DataTransfer(); d.items.add(new File([f], 'mine.png', { type: 'image/png' })); document.dispatchEvent(new DragEvent('drop', { dataTransfer: d, cancelable: true })); done(); }); })`);
  for (let i = 0; i < 40 && await b.ev("document.querySelector('#view').height") !== 720; i++) await new Promise((r) => setTimeout(r, 100)); await new Promise((r) => setTimeout(r, 200));
};
/** Wait until no bar says that it is still being timed. */
const timed = async (b) => { for (let i = 0; i < 60 && /timing it/.test(await b.text('.bars')); i++) await new Promise((r) => setTimeout(r, 250)); is.doesNotMatch(await b.text('.bars'), /timing it/); };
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
  await b.drag('.grip', 900); is.equal((await b.numbers())[0], 4);                // at its end; and turning back answers at once
  await b.drag('.grip', 900, 0, { held: true }); await b.move([b.at[0] - 20, b.at[1]]); is.equal((await b.numbers())[0], 3.9); await b.drop();
  await b.name('Undo', 'undo'); await b.press('#undo'); await b.press('#undo'); is.equal((await b.numbers())[0], 1.6);
  await b.ev("document.querySelectorAll('.grip')[4].focus()"); await b.key('Enter'); await b.type('0.3'); await b.key('Enter'); is.equal((await b.numbers())[4], 0.3);
  await b.point(await b.ev("(() => { const r = document.querySelectorAll('.step.nums')[1].querySelector('.l').getBoundingClientRect(); return [r.left + 30, r.top + 14]; })()")); is.match(await b.text('#tip'), /0\.8, 0\.3, 0\.45/, 'the words belong to the line as it stands now');
  await b.press('#nav a:nth-child(3)'); is.equal(await b.text('h1'), 'Find the step that flattened the clouds'); await b.shows({ ...C.DRAFT, tint: [0.8, 0.3, 0.45] });
  await new Promise((r) => setTimeout(r, 400)); is.equal(await b.ev('location.hash'), '#3&tint=0.8,0.3,0.45');
  await b.ev('location.reload()'); await new Promise((r) => setTimeout(r, 900)); await b.shows({ ...C.DRAFT, tint: [0.8, 0.3, 0.45] });
}));
test('in a browser: chapter 3 answers from the picture, whichever step is out', { skip: none }, () => page({ size: [1360, 900] }, async (b) => {
  const answer = () => b.ev("document.querySelector('.verdict')?.textContent || ''"), cap = () => b.text('#cap');
  const says = async (start, shades) => { is.equal((await answer()).slice(0, start.length), start); is.deepEqual(await b.ev("[...document.querySelectorAll('.close span')].map((e) => e.textContent)"), ['more than 100 shades', shades ? 'more than 100 shades' : '1 shade'], start); };
  const toggle = async (step) => { await b.name(step, 'it'); await b.press('#it button'); };                  // the press makes the rows anew, so the name is free again
  await b.go(url + '#3'); await says('', false); is.match(await cap(), /^In the rings: two pixels/);
  await toggle('multiply by the light'); await says('The detail is back, but the look went with it.', true); is.equal(await cap(), await answer(), 'the photo’s caption says it too'); await toggle('multiply by the light'); await says('', false);
  await toggle('multiply by the tint'); await says('That changes the look, but the bright places are still flat.', false); await toggle('multiply by the tint');
  is.doesNotMatch(await b.ev("document.querySelector('#lesson').innerText"), /clipping|darken first|cut last/i, 'the moral waits for the answer');
  await toggle('stop at 255'); await says('That was the step, and the detail is back. The stop came too early', true); is.match(await answer(), /green and blue down, so their shades survive\. Only the brightest red is still cut\. The rule to take away: cut last\.$/); is.equal(await cap(), 'That was the step, and the detail is back.'); is.match(await b.text('#lesson'), /darken first, brighten last\.[^]*clipping/);
  is.equal(await b.ev("document.querySelector('.verdict').previousElementSibling.querySelector('.name').textContent.slice(0, 11)"), 'stop at 255', 'the answer stands under the button that was pressed');
  await toggle('multiply by the light'); await says('That was the step. But without “multiply by the light” the look is gone too. Restore it.', true); await toggle('multiply by the light');
  await toggle('multiply by the tint'); await says('That was the step. But with these numbers the bright places are flat again', false); is.match(await answer(), /Restore the tint\.$/);
  const told = async (hash, words) => { if (hash) await b.go(url + hash); is.match(await answer(), words); };
  await told('#3&stop=out&light=4,4,4', /^That was the step\.[^]*Turn the light down\.$/); await told('#3&stop=out&light=0,0,0', /^With these numbers the whole picture is black/); await told('#3&stop=out&light=1,1,1', /^That was the step\. With these numbers it hardly shows/); await told('#3&out=light&light=1,1,1', /^That isn’t the one/);
  for (const plain of ["x.fillStyle = '#fff'; x.fillRect(0, 0, 640, 480)", "x.fillStyle = '#ddd'; x.fillRect(0, 0, 640, 480)"]) {      // nothing in these has shades to lose
    await b.go(url + '#3'); await drop(b, plain); is.match(await b.text('#lesson p'), /In your photo that hardly shows/); await toggle('multiply by the light'); await told('', /^That isn’t the one/); await toggle('multiply by the light'); await toggle('stop at 255'); await told('', /^That was the step\. In your photo it hardly shows/);
  }
  await b.go(url + '#3'); await drop(b, "const g = x.createLinearGradient(0, 0, 640, 0); g.addColorStop(0, '#ccc'); g.addColorStop(1, '#fafafa'); x.fillStyle = g; x.fillRect(0, 0, 640, 480)"); is.match(await b.text('#lesson p'), /^By day the bright places in your photo have detail/);
  const two = await rings(b); is.ok(two['pick up one pixel'][0] !== two['pick up one pixel'][1] && two['stop at 255'][0] === two['stop at 255'][1], 'in a photo of one’s own, too, the rings start where the question has an answer'); await toggle('stop at 255'); await told('', /^That was the step, and the detail is back/); is.match(await b.text('#lesson'), /The brightest places go flat: each layer/);
  // white at the very edge, and a grey (159) that stays just below the stop: neither is a place for a ring
  await b.go(url + '#3'); await drop(b, "for (const [c, ...r] of [['#9f9f9f', 0, 0, 640, 480], ['#fff', 0, 0, 640, 30], ['#fafafa', 200, 200, 100, 90], ['#b0b0b0', 420, 300, 100, 90]]) { x.fillStyle = c; x.fillRect(...r); }");
  const edge = await rings(b); is.deepEqual(edge['pick up one pixel'], ['250 250 250 255', '176 176 176 255']); is.equal(edge['stop at 255'][0], edge['stop at 255'][1]); is.notEqual(edge['multiply by the light'][0], edge['multiply by the light'][1]);
}));
/** What the numbers beside each step are, for ring A and for ring B. */
const rings = (b) => b.ev("Object.fromEntries([...document.querySelectorAll('.step')].map((e) => [e.querySelector('.name span').firstChild.textContent, [...e.querySelectorAll('.vals')].map((v) => [...v.querySelectorAll('.v')].map((x) => x.textContent).join(' '))]))");
test('in a browser: the two rings of chapter 3 differ until the early stop, and each goes where it is dragged', { skip: none }, () => page({ size: [1360, 900] }, async (b) => {
  await b.go(url + '#3'); const was = await rings(b); is.deepEqual(Object.entries(was).map(([k, [x, y]]) => (x === y ? k : '')).filter(Boolean), ['stop at 255', 'multiply by the tint', 'round', 'pack into four bytes', 'put it back']);
  const at = (id) => b.ev(`(() => { const r = document.querySelector('${id}').getBoundingClientRect(); return [Math.round(r.left + r.width / 2), Math.round(r.top + r.height / 2)]; })()`), A = await at('#ring'), B = await at('#ringb');
  await b.drag(B, 40, 160); is.deepEqual(await at('#ring'), A); is.deepEqual(await at('#ringb'), [B[0] + 40, B[1] + 160]); const now = await rings(b); is.equal(now['pick up one pixel'][0], was['pick up one pixel'][0]); is.notEqual(now['pick up one pixel'][1], was['pick up one pixel'][1]); is.match(await b.text('.close'), /^Ring B by day/);
  is.match(await b.ev("document.querySelector('p.try').textContent"), /^Put rings A and B on two bright places/); await b.press('#nav a:nth-child(2)'); is.equal((await rings(b))['pick up one pixel'][0], was['pick up one pixel'][1], 'the ring of the other chapters is another one');
}));
test('in a browser: with other numbers chapter 3 still has its answer, or says that they leave none', { skip: none }, () => page({ size: [1360, 900] }, async (b) => {
  const asks = () => b.ev("[...document.querySelectorAll('#lesson .room .try')].filter((e) => getComputedStyle(e).visibility === 'visible').map((e) => e.innerText).join()"), top = () => b.ev("document.querySelector('.prog').getBoundingClientRect().top");
  await b.go(url); await b.drag('.grip', -60); is.deepEqual((await b.numbers()).slice(0, 3), [1.3, 1.3, 1.3]); await b.press('#nav a:nth-child(3)');      // as a reader does who follows chapter 1
  for (const light of [1.3, 1.1, 2.4]) { if (light !== 1.3) await b.go(`${url}#3&light=${light},${light},${light}`); is.match(await asks(), /After which step do their colours come out the same\?/); for (const [step, [x, y]] of Object.entries(await rings(b))) (/^(pick|make|multiply by the light)/.test(step) ? is.notDeepEqual : is.deepEqual)(x, y, light + ': ' + step); }
  const at = await top(); await b.go(url + '#3&light=1,1.2,1'); is.match(await asks(), /^With your numbers for the light the mistake hardly shows/); is.equal(await top(), at, 'the list stays where it is');
  await b.name('Set the light back', 'back'); await b.press('#back'); is.deepEqual((await b.numbers()).slice(0, 3), [1.6, 1.6, 1.6]); is.match(await asks(), /^Ring A is on a white part/); is.equal(await top(), at);
  await drop(b, "x.fillStyle = '#336699'; x.fillRect(0, 0, 640, 480)"); is.match(await asks(), /^The page finds no two bright places in your photo to compare/);      // and a photo of one's own can be too dark for the question
  await b.name('Hunt in the lake', 'lake'); await b.press('#lake'); is.match(await asks(), /^Ring A is on a white part/); is.match(await b.text('#facts'), /The lake is drawn by this page/);
}));
test('in a browser: chapter 1 says what the numbers do, and a ticked box is true', { skip: none }, () => page({ size: [1360, 900] }, async (b) => {
  await b.go(url + '#1&light=0,0,0'); is.match(await b.says(), /Together they make everything black\./); is.doesNotMatch(await b.says(), /the mistake gets in the way/); await b.go(url + '#1&light=0.02,0.02,0.02'); is.doesNotMatch(await b.says(), /the mistake gets in the way/); await b.go(url); is.match(await b.says(), /the mistake gets in the way/);
  const box = () => b.ev("document.querySelector('.link input').checked"); await b.press('.link input'); await b.drag('.grip.B', 60); is.deepEqual((await b.numbers()).slice(0, 3), [1.6, 1.6, 1.9]); await b.press('.link input'); is.equal(await box(), true); is.deepEqual((await b.numbers()).slice(0, 3), [1.9, 1.9, 1.9]);
  await b.name('Undo', 'undo'); await b.press('#undo'); is.deepEqual((await b.numbers()).slice(0, 3), [1.6, 1.6, 1.9]); is.equal(await box(), false);
}));
test('in a browser: the page times nothing while something is held, and has one time for one program', { skip: none }, () => page({ size: [1360, 900] }, async (b) => {
  const mouse = (type, [x, y]) => b.send('Input.dispatchMouseEvent', { type, x, y, button: 'left', buttons: type === 'mouseReleased' ? 0 : 1, clickCount: 1 }), bars = () => b.text('.bars'), under = async () => /([\d.…]+) ms for 576,000 pixels/.exec(await b.text('#facts'))[1];
  await b.go(url + '#2&stop=out'); const at = await spot(b, '#ring'); await mouse('mousePressed', at); await b.ev("location.hash = '#5&stop=out'"); await b.frames(); await new Promise((r) => setTimeout(r, 1500)); is.match(await bars(), /timing it[^]*timing it/, 'held');
  await mouse('mouseReleased', at); await timed(b); const [one, four] = await b.ev("[...document.querySelectorAll('.tbar b')].map((e) => parseFloat(e.textContent))"); is.ok(one > four, one + ' ' + four);
  const [, w, h] = /It has (\d+) × (\d+) pixels/.exec(await b.says()), times = w * h / 576000;
  await b.press('#nav a:nth-child(1)'); for (let i = 0; i < 40 && await under() === '…'; i++) await new Promise((r) => setTimeout(r, 100)); const small = await under(); is.ok(four / small > 0.55 * times && four / small < 1.8 * times, `${times.toFixed(1)} times the pixels: ${four} ms and ${small} ms`);
  for (const ch of [2, 3, 8, 1]) { await b.press(`#nav a:nth-child(${ch})`); is.equal(await under(), small, 'chapter ' + ch); }
}));
test('in a browser: the film is the program’s own work, picture by picture, and it stops', { skip: none }, async () => {
  for (const opt of [{ size: [1360, 900] }, { size: [390, 844, 2], touch: true }]) await page(opt, async (b) => {
    const cap = () => b.text('#cap'), look = () => b.ev("(() => { const c = document.querySelector('#view'), d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; return Array.from({ length: 400 }, (_, i) => [...d.subarray(4 * 1439 * i, 4 * 1439 * i + 3)].join()); })()"), until = async (ok) => { for (let i = 0; i < 80 && !ok(await cap()); i++) await new Promise((r) => setTimeout(r, 100)); is.ok(ok(await cap()), await cap()); };
    await b.go(url + '#5&stop=out'); await b.shows(C.PUBLISHED); await b.ev("document.querySelector('[data-way]').scrollIntoView({ block: 'center' })"); await b.frames(); const at = {}; for (const way of ['one', 'four']) at[way] = await spot(b, `[data-way=${way}]`);
    for (const [way, name] of [['one', 'One at a time'], ['four', 'Four at once']]) {
      await b.press(at[way]); is.deepEqual([await spot(b, '[data-way=one]'), await spot(b, '[data-way=four]')], [at.one, at.four], 'the buttons stay when the film begins'); is.equal(await b.ev("document.querySelector('#ring').hidden"), true);
      await until((s) => new RegExp(`^${name}: \\d+ pictures a second\\.$`).test(s)); const was = await look(); await new Promise((r) => setTimeout(r, 400)); is.notDeepEqual(await look(), was, 'it moves');
    }
    is.match(await b.says(), /One at a time reached \d+ pictures a second, and four at once \d+/); is.doesNotMatch(await b.text('.bars'), /timing it/, 'the film’s own times are in the bars'); await b.press(at.four); is.equal(await b.ev("document.querySelector('#ring').hidden"), false, 'the same button stops it'); await b.shows(C.PUBLISHED); is.match(await b.says(), /and four at once \d+/, 'what was found out stays');
    await b.press(at.one); await b.press('#nav a:nth-child(2)'); await b.shows(C.PUBLISHED); is.equal(await b.ev("document.querySelector('#ring').hidden"), false, 'and so does leaving');
    // a photo of one colour stays one colour wherever the window is: the program's own answer, whichever way
    await b.go(url + '#5'); await drop(b, "x.fillStyle = '#a0c8f0'; x.fillRect(0, 0, 640, 480)"); const answer = [0xa0, 0xc8, 0xf0].map((v, c) => C.says(C.DRAFT, v, c)).join();
    for (const way of ['one', 'four']) { await b.press(`[data-way=${way}]`); await until((s) => /\d/.test(s)); is.deepEqual([...new Set(await look())], [answer], way); }
  });
});
test('in a browser: where the browser shows only half as many pictures, the film still tells the two ways apart', { skip: none }, () => page({ size: [1360, 900] }, async (b) => {
  await b.send('Page.addScriptToEvaluateOnNewDocument', { source: 'const every = window.requestAnimationFrame; window.requestAnimationFrame = (f) => every.call(window, () => every.call(window, f));' });      // as when it saves the battery
  await b.go(url + '#5&stop=out'); for (const way of ['one', 'four']) { await b.press(`[data-way=${way}]`); await new Promise((r) => setTimeout(r, 3000)); }
  const [, one, four] = /One at a time reached (\d+) pictures a second, and four at once (\d+)\. Your browser shows no more than 30 at the moment/.exec(await b.says()).map(Number); is.ok(four > 24 && one < 0.8 * four, one + ' and ' + four);
}));
test('in a browser: an answer stands where the eyes are, and no tick stands beside a mistake', { skip: none }, () => page({ size: [1360, 900] }, async (b) => {
  const cap = () => b.text('#cap'), tick = () => b.ev("document.querySelectorAll('#facts .checked').length");
  await b.go(url + '#2'); is.match(await cap(), /^In the ring: the pixel by day/); const [x, y] = await spot(b, '#pic'); await b.press([x - 190, y - 110]); is.equal(await cap(), 'In this pixel red, green and blue pass 255 after “multiply by the light”.'); await b.press([x, y + 40]); is.equal(await cap(), 'In this pixel no number passes 255.');
  await b.go(url + '#1&light=1.5,1.5,1.5'); is.equal(await tick(), 0); is.match(await b.text('#facts'), /This is your version, and the mistake is still in it\./); await b.go(url + '#1&light=1.5,1.5,1.5&stop=out'); is.equal(await tick(), 1); is.match(await b.text('#facts'), /This is your version\./);
  await b.go(url + '#4&stop=out&step=8'); is.equal(await cap(), 'Only every second pixel is done.'); await b.go(url + '#4&stop=out&step=5'); is.match(await cap(), /^It lands in the middle of pixels/);
  await b.go(url + '#4&stop=out'); is.match(await b.text('.loupe'), /The frame is on the next pixel/); await b.ev("(() => { const e = document.querySelector('#lesson input[type=range]'); e.value = 1000; e.dispatchEvent(new Event('input')); })()"); await b.frames(); is.match(await b.text('.loupe'), /No pixel is left to do/);
  await b.go(url + '#8&stop=out&light=2,2,2'); is.equal(await b.text('.text:not([hidden])'), C.filter({ ...C.PUBLISHED, light: [2, 2, 2] }), 'the filter is there to be read'); is.equal(await b.ev("document.querySelectorAll('.text:not([hidden])').length"), 1);
  await b.name('Copy the shader', 'copy'); await b.press('#copy'); is.equal(await b.ev("document.querySelector('#copy').parentNode.querySelector('.text').textContent"), C.frag(DATA, { ...C.PUBLISHED, light: [2, 2, 2] }), 'and so is what was copied');
}));
/** Where the middle of something is, in whole pixels of the window. `what`: a selector, or [selector, how its text starts, selector inside it]. */
const spot = (b, what) => b.ev(`(() => { const [s, words, inner] = ${JSON.stringify([what].flat())}, e = [...document.querySelectorAll(s)].find((x) => x.textContent.startsWith(words || '')), r = (inner ? e.querySelector(inner) : e).getBoundingClientRect(); return [Math.round(r.left + r.width / 2), Math.round(r.top + r.height / 2)]; })()`);
test('in a browser: what is under the hand stays there, on a desk and on a phone', { skip: none }, async () => {
  for (const opt of [{ size: [1360, 900] }, { size: [390, 844, 2], touch: true }]) await page(opt, async (b) => {
    const where = ' at ' + opt.size[0], again = async (what, times) => { const at = await spot(b, what); for (let i = 0; i < times; i++) { await b.press(at); is.deepEqual(await spot(b, what), at, what + where); } };      // the hand rests, and presses again
    await b.go(url + '#3'); for (const step of ['multiply by the light', 'stop at 255', 'multiply by the tint']) { await b.ev(`[...document.querySelectorAll('.step')].find((e) => e.textContent.startsWith('${step}')).scrollIntoView({ block: 'center' })`); await b.frames(); await again(['.step', step, '.cut'], 4); is.equal(await b.ev("document.querySelector('.gone')"), null, 'out and back twice'); }
    await b.go(url + '#4&stop=out'); await b.name('Next pixel', 'next'); const turns = async () => +(await b.text('#facts')).match(/([\d,]+) turns/)[1].replace(/,/g, ''), was = await turns(); await again('#next', 3); is.equal(await turns(), was + 3);
    await b.name('Run it slowly', 'run'); const wide = () => b.ev("document.querySelector('#run').offsetWidth"), before = await wide(); await again('#run', 1); is.equal(await b.text('#run'), 'Stop'); is.equal(await wide(), before); await again('#run', 1); is.equal(await b.text('#run'), 'Run it slowly');
    await b.go(url + '#7'); await b.ev("document.querySelector('.paint').scrollIntoView({ block: 'center' })"); await b.frames(); const sq = await spot(b, '.paint button:nth-child(41)'), own = () => b.ev("getComputedStyle(document.querySelector('[data-k=painted]')).visibility"); is.equal(await own(), 'hidden', 'there is nothing of one’s own yet'); for (const n of [17, 25, 41]) await b.press(`.paint button:nth-child(${n})`); is.deepEqual(await spot(b, '.paint button:nth-child(41)'), sq, 'the squares' + where); is.equal(await own(), 'visible');
    await b.go(url + '#9&stop=out'); await b.name('Next line', 'next'); await b.press('#next'); await again('#next', 13); is.equal(await b.ev("document.querySelector('.l.on').textContent"), 'ret'); is.equal(await b.ev("document.querySelector('.now code').textContent"), 'ret');
  });
});
test('in a browser: every line of every chapter has words, and nothing on the page is undefined', { skip: none }, () => page({ size: [1360, 900] }, async (b) => {
  let lines = 0;
  for (const state of ['', '&stop=out', '&out=light,tint', '&stop=out&out=tint&light=3,0,1.25']) for (let ch = 1; ch <= 9; ch++) {
    await b.go(url + '#' + ch + state); await b.ev("for (const e of document.querySelectorAll('details')) e.open = true; 0"); await b.frames();
    const [n, bad] = await b.ev(`(() => { const tip = document.querySelector('#tip'), bad = [], odd = /undefined|NaN|null|\\[object/i; let n = 0;
      for (const e of document.querySelectorAll('.l[data-isa]')) { n++; e.dispatchEvent(new PointerEvent('pointermove', { bubbles: true, pointerType: 'mouse' })); if (tip.hidden || !/^([A-Z1].* .*|[a-z]+\\d.*)$/.test(tip.textContent) || odd.test(tip.textContent)) bad.push(e.textContent + ': ' + (tip.hidden ? 'no words' : tip.textContent)); }
      for (const e of document.body.querySelectorAll('*:not(script):not(style)')) { for (const a of e.attributes) if (odd.test(a.value)) bad.push(e.tagName + ' ' + a.name + '=' + a.value); for (const t of e.childNodes) if (t.nodeType === 3 && odd.test(t.data)) bad.push(t.data.slice(0, 90)); }
      return [n, bad]; })()`);
    is.deepEqual(bad, [], 'chapter ' + ch + state); lines += n;
  }
  is.ok(lines > 500, lines + ' lines');
}));
test('in a browser: the filter to take away is the program, and layers go flat in one order and not in the other', { skip: none }, () => page({ size: [1024, 400] }, async (b) => {
  const some_ = [C.PUBLISHED, C.DRAFT, { ...C.PUBLISHED, off: [C.TINT] }, { ...C.DRAFT, off: [C.LIGHT] }, ...Array.from({ length: 8 }, some)], over = (css) => `<div style="background:${css};position:absolute;inset:0"></div>`, DODGE = '#606060;mix-blend-mode:color-dodge', TINT = '#cc7d73;mix-blend-mode:multiply';
  const strips = [...some_.map((p, i) => [C.filter(p).replace(/#dusk|"dusk"/g, (x) => x.replace('dusk', 'f' + i)), `filter:url(#f${i})`, '']), ['', '', over(DODGE) + over(TINT)], ['', '', over(TINT) + over(DODGE)]];
  await b.go('about:blank'); await b.ev(`document.body.style.cssText = 'margin:0;background:#000'; document.body.innerHTML = ${JSON.stringify(strips.map(([svg, css, on], i) => `${svg}<div style="position:absolute;left:0;top:${20 * i}px;width:1024px;height:8px;isolation:isolate"><canvas width="1024" height="8" style="position:absolute;inset:0;${css}"></canvas>${on}</div>`).join(''))};
    for (const c of document.querySelectorAll('canvas')) { const x = c.getContext('2d'), m = x.createImageData(1024, 8); for (let i = 0; i < m.data.length; i++) m.data[i] = i % 4 === 3 ? 255 : (i >> 4) % 256; x.putImageData(m, 0, 0); } 0`);
  const file = path.join(path.dirname(tmp), 'strips.png'); await b.frames(); await b.shot(file);
  const got = await b.ev(`(async () => { const m = await createImageBitmap(new Blob([Uint8Array.from(atob('${fs.readFileSync(file).toString('base64')}'), (c) => c.charCodeAt(0))])), c = document.createElement('canvas'); c.width = m.width; c.height = m.height; const x = c.getContext('2d'); x.drawImage(m, 0, 0); return Array.from({ length: ${strips.length} }, (_, r) => { const d = x.getImageData(0, 20 * r + 4, 1024, 1).data; return Array.from({ length: 256 }, (_, v) => [...d.slice(16 * v + 4, 16 * v + 7)]); }); })()`);
  const near = process.env.ENGINE === 'firefox' ? 2 : 1;           // Firefox puts one value of the first draft two away
  some_.forEach((p, i) => got[i].forEach((px, v) => px.forEach((x, c) => is.ok(Math.abs(x - C.says(p, v, c)) <= near, `${JSON.stringify(p)}: ${v} of colour ${c} gives ${x}`))));
  const [flat, kept] = got.slice(-2), shades = (r) => new Set(r.slice(162).map(String)).size; is.equal(shades(flat), 1); is.ok(shades(kept) > 60); kept.forEach((px, v) => px.forEach((x, c) => is.ok(Math.abs(x - C.says(C.PUBLISHED, v, c)) <= 2, `darken first: ${v} of colour ${c} gives ${x}`)));
}));
test('in a browser: an odd link opens, and its numbers are the ones the page checks', { skip: none }, () => page({ size: [1360, 900] }, async (b) => {
  await b.go(url + '#2&light=100%,1,1'); is.equal(await b.text('h1'), 'Follow one pixel'); await b.shows(C.DRAFT);
  await b.go(url + '#1&stop=out&tint=1,1,1&light=0.49999997,0.49999997,0.49999997'); is.equal(await b.ev("document.querySelectorAll('#facts .checked').length"), 1); await b.go(url + '#12'); is.match(await b.text('h1'), /^Extra/);
}));
test('in a browser: what you save is what the program makes, under its own name', { skip: none }, () => page({ size: [1360, 900] }, async (b) => {
  await b.go(url + '#8&stop=out'); await b.ev("window.made = []; const make = URL.createObjectURL; URL.createObjectURL = (f) => { made.push([f]); return make.call(URL, f); }; HTMLAnchorElement.prototype.click = function () { made.at(-1).push(this.download); }; 0");
  const files = [['Save the picture', 'dusk.png'], ['Save the program', 'dusk.wasm'], ['Save the lines', 'dusk.ilk.wasm.htm'], ['Save the shader', 'dusk.frag'], ['Save the table program', 'look-blur.anec']];
  for (const [i, [label, name]] of files.entries()) { await b.name(label, 'it' + i); await b.press('#it' + i); for (let k = 0; k < 40 && await b.ev('made.length') <= i; k++) await new Promise((r) => setTimeout(r, 100)); is.equal(await b.ev(`made[${i}][1]`), name); }
  const got = await b.ev("createImageBitmap(made[0][0]).then((m) => { const c = document.createElement('canvas'); c.width = m.width; c.height = m.height; const x = c.getContext('2d'); x.drawImage(m, 0, 0); const d = x.getImageData(0, 0, c.width, c.height).data; return [m.width, m.height, Array.from({ length: Math.ceil(d.length / 97) }, (_, i) => d[97 * i])]; })"), day = scene(960, 600);
  is.deepEqual(got.slice(0, 2), [960, 600]); is.deepEqual(got[2], got[2].map((_, i) => C.says(C.PUBLISHED, day[97 * i], 97 * i & 3)));
  is.deepEqual(await b.ev('made[1][0].arrayBuffer().then((a) => [...new Uint8Array(a)])'), DATA.published); is.equal(await b.ev('made[4][0].size'), 4736 + 2 * 512 * 512);
  await b.press('#whole summary'); await b.name('save .wasm', 'own'); await b.press('#own'); is.equal(await b.ev('made[5][1]'), 'dusk.wasm'); is.deepEqual(await b.ev('made[5][0].arrayBuffer().then((a) => [...new Uint8Array(a)])'), DATA.published);
}));
test('in a browser: how far the loop steps stays in chapter 4, and a chapter made from another program or photo is made again', { skip: none }, () => page({ size: [1360, 900] }, async (b) => {
  await b.go(url + '#4&stop=out&step=8'); is.match(await b.text('#facts'), /132,726 turns of the loop/); await b.press('#nav a:nth-child(9)'); await b.shows(C.PUBLISHED); await b.press('#nav a:nth-child(4)'); is.deepEqual(await b.numbers(), [4]);
  await b.go(url + '#3'); await b.name('stop at 255', 'it'); await b.press('#it button'); await b.press('#nav a:nth-child(5)'); const lines = () => b.ev("[...document.querySelectorAll('.sideby .l')].filter((e) => e.textContent === 'f32x4.min').length"); is.equal(await lines(), 0);
  await b.send('Input.dispatchKeyEvent', { type: 'keyDown', key: 'z', code: 'KeyZ', windowsVirtualKeyCode: 90, modifiers: 2 }); await b.frames(); is.equal(await lines(), 1, 'undo from the keyboard makes the chapter again');
  await b.go(url + '#4&stop=out&light=2.2,2.2,2.2'); await b.name('Start over', 'again'); await b.press('#again'); is.match(await b.ev("document.querySelector('.fold .code').textContent"), /f32x4 1\.6 1\.6 1\.6 1\.0/, 'a folded line follows the numbers'); is.match(await b.text('#facts .small'), /^This is our finished program/, 'Start over leaves the repair alone');
  await b.go(url + '#2&stop=out'); await b.name('Start over', 'first'); await b.press('#first'); await b.shows(C.DRAFT);
  await b.go(url + '#5&stop=out'); await timed(b); await drop(b, "x.fillStyle = '#336699'; x.fillRect(0, 0, 640, 480)");
  is.deepEqual(await b.ev("[...document.querySelector('#view').getContext('2d').getImageData(480, 360, 1, 1).data]"), [0x33, 0x66, 0x99, 255].map((v, c) => C.says(C.PUBLISHED, v, c))); await timed(b);
  await b.name('Back to the lake', 'lake'); await b.press('#lake'); await b.shows(C.PUBLISHED); is.equal(await b.ev("document.querySelector('#lake').hidden"), true);
}));
test('in a browser: a picture with see-through parts gets white behind it, and the page says so', { skip: none }, () => page({ size: [1360, 900] }, async (b) => {
  await b.go(url + '#1&stop=out'); await drop(b, "x.fillStyle = '#336699'; x.fillRect(0, 0, 320, 480)"); is.match(await b.text('#facts'), /see-through parts are white/); is.deepEqual(await b.ev("[...document.querySelector('#view').getContext('2d').getImageData(900, 360, 1, 1).data]"), [255, 200, 184, 255]);
  await drop(b, "x.fillStyle = '#336699'; x.fillRect(0, 0, 640, 480)"); is.doesNotMatch(await b.text('#facts'), /see-through/);
}));
test('in a browser: in a low window, scrolling brings every button beside the lesson into view', { skip: none }, () => page({ size: [1280, 640] }, async (b) => {
  for (let ch = 1; ch <= 9; ch++) {
    await b.go(`${url}#${ch}&stop=out`); await b.ev('scrollTo(0, 400)'); await b.frames();
    const [top, bottom, high] = await b.ev("(() => { const q = [...document.querySelectorAll('#stage button')].filter((e) => e.checkVisibility()).map((e) => e.getBoundingClientRect()); return [Math.min(...q.map((r) => r.top)), Math.max(...q.map((r) => r.bottom)), innerHeight]; })()");
    is.ok(top > 0 && bottom < high, `chapter ${ch}: buttons from ${top} to ${bottom} in a window of ${high}`);
  }
}));
test('in a browser: taking the early stop out gives the published program', { skip: none }, () => page({ size: [1360, 900] }, async (b) => {
  await b.go(url + '#3'); await b.shows(C.DRAFT); await b.name('stop at 255', 'culprit'); await b.press('#culprit button'); is.match(await b.text('#facts .small'), /^This is our finished program, byte for byte/); await b.shows(C.PUBLISHED);
  is.equal(await b.ev('document.activeElement.textContent'), 'Restore it'); await b.key('Enter'); await b.shows(C.DRAFT); await b.key('Enter'); await b.shows(C.PUBLISHED);      // the keyboard stays where the hand was
}));
test('in a browser: the Arm lines step to the end, the loop pauses where it is told, and a painted table can be undone', { skip: none }, () => page({ size: [1360, 900] }, async (b) => {
  await b.go(url + '#9&stop=out'); await b.name('Next line', 'next');
  const steps = [...C.arm(C.armSteps(DATA, C.PUBLISHED), [1, 2, 3, 4], 1)]; is.equal(await b.ev("document.querySelector('.l.on').textContent"), steps[2].line, 'it starts with the light and the tint in their boxes');
  for (const s of steps.slice(3)) { await b.press('#next'); is.equal(await b.ev("document.querySelector('.l.on').textContent"), s.line); is.ok(await b.ev("(() => { const r = document.querySelector('.l.on').getBoundingClientRect(); return r.top > 0 && r.bottom <= innerHeight; })()"), 'in sight: ' + s.line); }
  await b.go(url + '#4&stop=out&step=8'); await b.ev("document.querySelector('input[type=range]').value = 500; document.querySelector('input[type=range]').dispatchEvent(new Event('input'))"); await b.frames();
  const at = await b.ev("(() => { const c = document.querySelector('#view').getContext('2d'); return [[0, 0], [1, 0], [2, 0], [0, 400]].map(([x, y]) => [...c.getImageData(x, y, 1, 1).data]); })()"), day = scene(960, 600), px = (x, y) => [...day.subarray(4 * (960 * y + x), 4 * (960 * y + x) + 4)];
  is.deepEqual(at, [px(0, 0).map((v, c) => C.says(C.PUBLISHED, v, c)), px(1, 0), px(2, 0).map((v, c) => C.says(C.PUBLISHED, v, c)), px(0, 400)]);
  await b.go(url + '#7'); await b.press('.paint button:nth-child(1)'); is.equal(await b.ev("document.querySelector('[data-k=painted]').getAttribute('aria-pressed')"), 'true');
  await b.name('Undo', 'undo'); await b.press('#undo'); is.equal(await b.ev("document.querySelector('[data-k=blur]').getAttribute('aria-pressed')"), 'true');
}));
// The browser in the other tests imitates a graphics chip. DUSK_GPU=gl-egl (or vulkan, metal, d3d11: what Chromium's --use-angle takes) gives this one the real one.
test('in a browser: a real graphics chip draws the processor’s picture, and both are timed', { skip: none || (process.env.DUSK_GPU ? false : 'set DUSK_GPU to try the graphics chip of this machine') }, (t) => page({ size: [1360, 900], gpu: process.env.DUSK_GPU }, async (b) => {
  await b.go(url + '#6&stop=out'); is.match(await b.text('#cap'), /^Drawn by your graphics chip/); t.diagnostic(await b.text('#cap'));
  for (let i = 0; i < 120 && /timing it/.test(await b.text('.bars')); i++) await new Promise((r) => setTimeout(r, 250));
  is.match(await b.text('#lesson'), /The picture is the same as the processor’s, all 2,304,000 bytes/); is.doesNotMatch(await b.text('.bars'), /timing it/);
  for (const row of await b.ev("[...document.querySelectorAll('.tbar')].map((e) => e.innerText.replace(/\\s+/g, ' '))")) t.diagnostic(row);
}));
// What each chapter asks for, done with one hand only. By keys, every place is reached with Tab, so a control that Tab can't reach fails here.
for (const hand of ['a mouse', 'a finger', 'the keyboard']) test('in a browser: what every chapter asks for, with ' + hand, { skip: none }, () => page(hand === 'a finger' ? { size: [390, 844, 2], touch: true } : { size: [1360, 900] }, async (b) => {
  const keys = hand === 'the keyboard', finger = hand === 'a finger', read = (js) => () => b.ev(js), words = (s) => read(`[...document.querySelectorAll(${JSON.stringify(s)})].map((e) => e.innerText).join(' ')`), tip = read("document.querySelector('#tip').hidden ? '' : document.querySelector('#tip').textContent");
  const tab = async (s) => { for (let i = 0; i < 90; i++) { if (await b.ev(`document.activeElement.matches(${JSON.stringify(s)})`)) return; await b.key('Tab'); } throw new Error('Tab never comes to ' + s); };
  const press = async (s) => { if (!keys) return b.press(s); await tab(s); await b.key('Enter'); };
  const point = async (s) => (finger ? b.press(s) : b.point(s)), arrows = (s, ...k) => async () => { await tab(s); await b.key(...k); };
  const changes = async (what, see, act) => { const was = await see(); await act(); let is_; for (let i = 0; i < 40; i++) { is_ = await see(); if (JSON.stringify(is_) !== JSON.stringify(was)) break; await new Promise((r) => setTimeout(r, 50)); } is.notDeepEqual(is_, was, what); return is_; };      // a tap that comes while the page is timing something is served a moment later
  const go = (ch, more = '') => b.go(`${url}#${ch}${more}`);

  await go(1); is.deepEqual((await changes('1: a number', b.numbers, keys ? arrows('.grip', 'ArrowRight', 'ArrowRight') : () => b.drag('.grip', 50))).slice(0, 3), Array(3).fill(keys ? 1.7 : 1.85));
  await changes('1: day beside dusk', read("document.querySelector('#split').getAttribute('aria-valuenow')"), keys ? arrows('#split', 'ArrowRight') : () => b.drag('#pic', 60));
  await go(2); await changes('2: another pixel', words('.vals'), keys ? arrows('#ring', ...Array(24).fill('ArrowDown')) : () => b.drag('#pic', 40, 90));
  is.match(await changes('2: a line in words', tip, keys ? arrows('.prog', 'ArrowDown') : () => point('.step:nth-of-type(3) .l')), /^[A-Z].*[a-z]/); if (keys) is.equal(await b.ev("document.querySelector('.l.read').closest('.step') !== null"), true, '2: not a folded line');
  await go(3); await changes('3: the second ring', async () => (await rings(b))['pick up one pixel'][1], keys ? arrows('#ringb', ...Array(12).fill('ArrowDown')) : () => b.drag('#ringb', 10, 90)); await b.name('stop at 255', 'culprit'); await b.ev("document.querySelector('#culprit button').className += ' out'");
  await changes('3: a step taken out', words('#facts .small'), () => press('.out')); await b.shows(C.PUBLISHED);
  await go(4, '&stop=out'); await changes('4: how far the loop has got', words('#lesson [role=status]'), keys ? arrows('input[type=range]', 'ArrowRight', 'ArrowRight') : () => b.drag('#pic', 0, 40)); await b.name('Next pixel', 'next'); await changes('4: one pixel more', words('#lesson [role=status]'), () => press('#next')); await changes('4: how far it steps', b.numbers, keys ? arrows('.grip', 'ArrowRight') : () => b.drag('.grip', 60));
  await go(5, '&stop=out'); await changes('5: a film', read("document.querySelector('#ring').hidden"), () => press('[data-way=four]')); await b.name('Stop', 'stop'); await changes('5: and its end', read("document.querySelector('#ring').hidden"), () => press('#stop')); await changes('5: the two orders', words('.order'), keys ? arrows('.order + input', 'ArrowRight') : () => b.drag('.order + input', 60)); await press('.more summary'); await changes('5: a line in words', tip, keys ? arrows('.sideby', 'ArrowDown') : () => point('.sideby .l'));
  await go(6, '&stop=out'); await changes('6: a number on the graphics chip', b.numbers, keys ? arrows('.grip', 'ArrowLeft') : () => b.drag('.grip', -30)); await changes('6: the two orders', words('#lesson p.small'), keys ? arrows('.order + input', 'ArrowRight') : () => b.drag('.order + input', 40)); await changes('6: the chip’s own lines', words('.more .code'), () => press('.more summary'));
  await go(7); await changes('7: a square painted', words('.paint'), keys ? async () => { await tab('.paint button'); await b.key('ArrowUp', 'ArrowRight', 'Enter'); } : () => press('.paint button:nth-child(1)')); await changes('7: another pixel', read("document.querySelector('#newdots').getAttribute('aria-valuetext')"), keys ? arrows('#newdots', 'ArrowLeft', 'ArrowDown') : () => point('#newdots')); await press('[data-k=mirror]'); is.equal(await b.ev("document.querySelector('[data-k=mirror]').getAttribute('aria-pressed')"), 'true');
  await go(8, '&stop=out'); await b.name('Copy for a web page', 'copy'); await changes('8: a copy to take', words('#copy'), () => press('#copy'));
  await press('#whole summary'); await changes('8: the lines of a part of the story', read("document.querySelectorAll('ilk-mc .hit').length"), keys ? () => tab('.story li:nth-child(2) button') : () => press('.story li:nth-child(2) button')); await changes('8: a line in words', words('.ilk-tip'), keys ? arrows('ilk-mc', 'ArrowDown') : () => point('ilk-mc .ln'));
  await go(9, '&stop=out'); await b.name('Next line', 'next'); await changes('9: the next line', words('.now'), () => press('#next'));
}));
