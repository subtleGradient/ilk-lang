// The viewer in headless Chromium over file:// (no server, no flags that change file access), with screenshots.
//   node proto/notes/ilk-mc-listing/shoot.js OUTDIR     (on tosh: tools/ilk-remote tosh --fetch OUTDIR -- node …)
// The browser (tools/browser.js) has no network: in a checkout the viewer must work anyway, and a listing copied out of it must stay
// readable text. Prints what it saw and writes it to OUTDIR/report.json; exits 1 when something is not as it should be.
'use strict';
const { execFileSync } = require('child_process'), fs = require('fs'), os = require('os'), path = require('path');
const { open } = require('../../../tools/browser.js');
const out = path.resolve(process.argv[2] || 'shots'), root = path.resolve(__dirname, '../../..'), url = (f) => 'file://' + f;
const sample = path.join(root, 'proto/mayaz.ilk/impl/aarch64/bias.ilk.a64.htm'), away = fs.mkdtempSync(path.join(os.tmpdir(), 'mc-copy-')), copy = path.join(away, 'bias.ilk.a64.htm');
fs.copyFileSync(sample, copy);

(async () => {
  const b = await open({ size: [1100, 640] }), shot = (n) => b.shot(path.join(out, n + '.png')), r = {}, wrong = [];
  const need = (what, ok) => { if (!ok) wrong.push(what); }, button = (t) => b.ev(`[...document.querySelectorAll('.bar button')].find((e) => e.textContent.startsWith(${JSON.stringify(t)})).click()`).then(b.frames);
  const all = (s) => b.ev(`[...document.querySelectorAll(${JSON.stringify(s)})].map((e) => e.textContent.replace(/\\s+/g, ' ').trim())`), tip = async () => (await all('.ilk-tip'))[0];
  const probe = () => b.ev("(() => { const m = document.querySelector('ilk-mc'); return { enhanced: m.hasAttribute('enhanced'), lines: m.querySelectorAll('.ln').length, story: m.hasAttribute('data-story') }; })()");

  await b.go(url(sample)); r.checkout = await probe(); need('the viewer runs in a checkout, and tells the story', r.checkout.enhanced && r.checkout.story);
  r.story = { title: (await all('.story h2'))[0], beats: (await all('.story ol button')).length, comments: (await all('.vc')).length };
  await b.point('.story li:nth-child(4) button'); r.story.lit = (await all('.ln.hit')).length; need('a part of the story lights its lines', r.story.lit > 0); await shot('1-story');
  await button('story'); r.plain = await probe(); need('the story can be put away', !r.plain.story);
  await b.point('.ln'); r.hover = await tip(); need('a line says what it does', /\S/.test(r.hover || '')); await shot('2-hover');
  await b.point([1050, 630]); await button('offset'); r.gutter = (await all('.ln')).slice(0, 3); await b.ev("document.querySelector('.lnk').scrollIntoView({ block: 'center' })"); await b.press('.lnk'); r.jump = await b.ev("!!document.querySelector('.flash')"); need('a branch jumps to its label', r.jump); await shot('3-gutter');
  await button('offset'); await button('in words'); await b.ev('scrollTo(0, 0)'); await b.frames(); await shot('4-words');

  r.listings = {};
  for (const f of execFileSync('find', [path.join(root, 'proto'), '-name', '*.ilk.*.htm', '-not', '-path', '*/build/*']).toString().trim().split('\n').sort()) {
    await b.go(url(f)); const p = await probe(), bad = (await all('.c-err')).length, name = path.relative(root, f);
    r.listings[name] = `${p.lines} lines, ${bad} errors, ` + (p.story ? 'story: ' + (await all('.story h2'))[0] : 'no story'); need(name + ' reads without an error', p.enhanced && p.lines && !bad);
  }
  need('no script failed', !b.errors.length); r.errors = [...b.errors];
  await b.go(url(copy)); r.copied = { ...await probe(), text: await b.ev("document.querySelector('ilk-mc').textContent.split('\\n').length") + ' lines of text' }; need('a copied listing stays readable', !r.copied.enhanced && parseInt(r.copied.text, 10) > 50); await shot('5-copied');
  r.wrong = wrong; fs.writeFileSync(path.join(out, 'report.json'), JSON.stringify(r, null, 1) + '\n'); console.log(JSON.stringify(r, null, 1));
  await b.close(); fs.rmSync(away, { recursive: true }); process.exit(wrong.length ? 1 : 0);
})().catch((e) => { console.error(e); process.exit(1); });
