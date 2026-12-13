// Browser checks for the standalone file or its tailnet URL. See TENSOR-GRID.md.
const assert = require('node:assert/strict');
const { pathToFileURL } = require('node:url');
const { chromium } = require('playwright-core');
const url = process.argv[2] || pathToFileURL(`${__dirname}/public/tensor-grid.html`).href;

async function check(browser, width, height, mobile) {
  const page = await browser.newPage({
    viewport: {width, height}, isMobile: mobile, hasTouch: mobile,
    colorScheme: mobile ? 'light' : 'dark', reducedMotion: 'reduce'
  });
  const errors = [], requests = [];
  page.on('pageerror', e => errors.push(e.message));
  page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  page.on('request', r => requests.push(r.url()));
  const click = selector => mobile ? page.tap(selector) : page.click(selector);
  const text = selector => page.innerText(selector);
  const cells = state => page.locator(`#tensor .tcell.${state}`).count();
  const chooseX = async () => {
    const pad = await page.locator('#split-pad').boundingBox();
    const vertex = [pad.x+pad.width/2,pad.y+pad.height*.12];
    if (mobile) await page.touchscreen.tap(...vertex);
    else await page.mouse.click(...vertex);
  };
  const matrix = async () => {
    const cells = await page.locator('.tcell').evaluateAll(els => els.map(el => el.title.split(' = ')[1]));
    assert.equal(cells.length,16);
    return cells.map(Number);
  };
  await page.goto(url);
  assert.equal(await page.locator('.view-tabs button').count(),3);
  assert.ok(await page.isVisible('#xyz-split'));
  assert.equal(await text('#verdict-word'),'Macro crossover');
  assert.equal((await matrix())[5],18769);
  await click('[data-preset="¼ left"]');
  assert.deepEqual(await matrix(),[-.25,0,0,0, 0,4,0,0, 0,0,4,0, 0,0,0,4]);
  assert.match(await text('#clock-head'),/12 hours per day/);
  const before = await matrix();
  await chooseX();
  assert.deepEqual(await matrix(),[-.25,0,0,0, 0,12,0,0, 0,0,0,0, 0,0,0,0]);
  assert.deepEqual(await page.locator('#tensor .lab-pct').allTextContents(),['100%','0%','0%']);
  assert.equal(await text('#verdict-word'),'Outside rest model');
  assert.match(await text('#cell-rule'),/−1\/TT = 4$/);
  assert.equal(await cells('bad'),3);
  assert.ok(await page.isVisible('#split-canvas'));
  assert.equal(await text('#sample-key'),'equal only');
  assert.match(await page.getAttribute('#plot','aria-valuetext'),/XX \+12 off curve/);
  await click('#split-reset');
  assert.deepEqual(await matrix(),before);
  assert.ok(await page.isHidden('#split-canvas'));
  assert.equal(await text('#sample-key'),'reciprocal');
  assert.equal(await cells('ok'),4);
  assert.equal(await text('#verdict-word'),'Reciprocal');
  await page.press('#split-pad','ArrowRight');
  const tilted = await matrix();
  assert.equal(tilted[0],-.25);
  assert.ok(tilted[10] > tilted[5] && tilted[5] > tilted[15]);
  assert.ok(Math.abs(tilted[5]+tilted[10]+tilted[15]-12) < 1e-12);
  assert.equal(await cells('bad'),2);
  assert.match(await page.getAttribute('#plot','aria-valuetext'),/XX \+4 fits, YY .* off curve, ZZ .* off curve/);
  const weights = await page.getAttribute('#split-pad','aria-valuetext');
  await click('.split-help');
  assert.match(await text('#help-title'),/Diagonal split/);
  await click('#help-close');
  await click('#pair-time-pct');
  await page.press('#de-bar','Home');
  assert.equal(await text('#verdict-word'),'Limit only');
  assert.ok(await page.isHidden('#split-canvas'));
  assert.equal(await cells('ok'),0);
  assert.equal(await page.locator('.tcell').nth(5).innerText(),'—');
  await click('[data-preset="10⁶"]');
  assert.equal(await text('#verdict-word'),'Outside rest model');
  const scaled = await matrix();
  for (const i of [5,10,15]) assert.ok(Math.abs(scaled[i]/1e6-tilted[i]/4) < 1e-12);

  await click('#view-shear');
  assert.ok(await page.isHidden('#split-canvas'));
  assert.match(await page.getAttribute('#split-pad','aria-valuetext'),/equally shared/);
  await click('[data-preset="+50%"]');
  const a = await matrix();
  assert.match(await text('#reason'),/25%/);
  assert.match(await page.locator('.tcell').nth(5).innerText(),/1\.33333/);
  assert.ok(Math.abs((a[1]**2 + a[2]**2 + a[3]**2)*137**3 - .25) < 1e-14);
  for (const i of [1,2,3]) {
    assert.equal(a[i],-a[4*i]);
    assert.equal(a[0]*a[5*i],-1);
  }
  await click('[data-preset="−50%"]');
  assert.equal((await matrix())[1],-a[1]);
  await chooseX();
  const x = await matrix();
  assert.equal(x[2],0);
  assert.equal(x[3],0);
  assert.equal(x[5],x[10]);
  assert.ok(Math.abs(x[1]**2 * 137**3 - .25) < 1e-14);
  await click('#pair-space-pct');
  await page.press('#de-bar','End');
  assert.equal(await text('#verdict-word'),'Over budget');
  assert.equal(await cells('diag.ok'),4);
  assert.equal(await cells('shear.bad'),6);

  await click('#view-spin');
  await click('[data-preset="α"]');
  assert.equal(await text('#verdict-word'),'Load unresolved');
  assert.equal(await cells('diag.ok'),4);
  assert.equal(await cells('shear.warn'),6);
  const spin = await matrix();
  for (const [i,j] of [[11,14],[13,7],[6,9]]) {
    assert.ok(spin[i] < 0);
    assert.equal(spin[i],-spin[j]);
  }
  await page.press('#spin-balance','Home');
  assert.equal((await matrix())[11],-spin[11]);
  await page.locator('#spin-balance').fill('0');
  assert.equal((await matrix())[11],0);
  assert.equal(await text('#verdict-word'),'Zero vorticity');
  for (const tab of ['other','limit','details']) {
    await click('#tab-'+tab);
    assert.ok(await page.isVisible('#pane-'+tab));
  }
  await page.press('#view-spin','ArrowRight');
  assert.equal(await page.getAttribute('#view-space','aria-selected'),'true');
  assert.deepEqual(await matrix(),scaled);
  assert.ok(await page.isVisible('#split-canvas'));
  assert.equal(await page.getAttribute('#split-pad','aria-valuetext'),weights);
  await click('.help-btn');
  assert.ok(await page.isVisible('#help-sheet, .help-sheet'));
  await page.keyboard.press('Escape');
  assert.ok(await page.evaluate(() => document.body.scrollWidth <= innerWidth &&
    document.getElementById('field-canvas').width > 0));
  assert.deepEqual(errors,[]);
  assert.deepEqual(requests,[url]);
  console.log(`${width}×${height}: three views, limits, controls, one document request`);
  await page.close();
}

(async () => {
  const browser = await chromium.launch({executablePath:'/usr/bin/chromium', args:['--disable-gpu']});
  try {
    await check(browser,390,844,true);
    await check(browser,1360,820,false);
  } finally {
    await browser.close();
  }
})().catch(e => { console.error(e); process.exitCode = 1; });
