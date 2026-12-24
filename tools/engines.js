// The commands that tools/browser.js sends to Chromium, carried out by another engine: `webkit`, which is Safari's, or `firefox`. Both are the builds
// Playwright tests with, taken from nixpkgs, so nothing gets installed and the host needs Nix: cake has it. Two things differ from Chromium there: a
// finger that drags is really the mouse, because Playwright only has taps, and Firefox loses a pointer that goes far outside the window.
'use strict';
const { execFileSync } = require('child_process'), path = require('path');
const got = {}, nix = (what) => (got[what] ??= execFileSync('nix', ['build', '--no-link', '--print-out-paths', 'nixpkgs#playwright-driver' + what], { encoding: 'utf8', stdio: ['ignore', 'pipe', 'inherit'] }).trim());
const PROGRAM = { webkit: 'pw_run.sh', firefox: process.platform === 'darwin' ? 'firefox/Nightly.app/Contents/MacOS/firefox' : 'firefox/firefox' };

module.exports = async (engine, [width, height, deviceScaleFactor = 1], touch) => {
  const app = await require(nix(''))[engine].launch({ executablePath: path.join(nix('.components.' + engine), PROGRAM[engine]) }), errors = [];
  const page = await (await app.newContext({ viewport: { width, height }, deviceScaleFactor, hasTouch: touch, isMobile: touch && engine === 'webkit', offline: true })).newPage();
  page.on('pageerror', (e) => errors.push(e.stack || String(e))); page.on('console', (m) => { if (m.type() === 'error' && !/^(Not allowed|Failed) to load /.test(m.text())) errors.push(m.text()); });      // a file that isn't there is no console.error in Chromium either
  let at = null, dragging = false;                                // where the finger is, and whether it has moved since it came down
  const does = {
    'Runtime.evaluate': async ({ expression }) => { try { return { result: { value: await page.evaluate(expression) } }; } catch (e) { return { exceptionDetails: { text: e.message } }; } },
    'Input.dispatchMouseEvent': async ({ type, x, y }) => { await page.mouse.move(x, y); if (type === 'mousePressed') await page.mouse.down(); if (type === 'mouseReleased') await page.mouse.up(); },
    'Input.dispatchTouchEvent': async ({ type, touchPoints: [p] }) => {
      if (type === 'touchEnd') { if (dragging) await page.mouse.up(); else await page.touchscreen.tap(...at); return; }
      if (type === 'touchStart') dragging = false; else if (!dragging) { await page.mouse.move(...at); await page.mouse.down(); dragging = true; }
      at = [p.x, p.y]; if (dragging) await page.mouse.move(...at);
    },
    'Input.dispatchKeyEvent': async ({ type, key, modifiers }) => { const k = (modifiers === 2 ? 'Control+' : '') + (key === ' ' ? 'Space' : key); if (type === 'keyDown') await page.keyboard.press(k); },
    'Input.insertText': ({ text }) => page.keyboard.insertText(text),
    'Page.addScriptToEvaluateOnNewDocument': ({ source }) => page.addInitScript(source),
    'Page.captureScreenshot': async ({ clip, captureBeyondViewport: fullPage }) => { const { scale, ...part } = clip || {}; return { data: (await page.screenshot({ fullPage, clip: clip && !fullPage ? part : undefined })).toString('base64') }; },
    'Page.getLayoutMetrics': async () => ({ cssContentSize: await page.evaluate('({ width: document.documentElement.scrollWidth, height: document.documentElement.scrollHeight })') }),
    'Emulation.setDeviceMetricsOverride': (size) => page.setViewportSize({ width: size.width, height: size.height }),
    'Emulation.setEmulatedMedia': ({ features }) => { const q = Object.fromEntries(features.map((f) => [f.name, f.value])); return page.emulateMedia({ colorScheme: q['prefers-color-scheme'], reducedMotion: q['prefers-reduced-motion'] }); },
  };
  return { errors, send: async (method, params = {}) => ({ result: (does[method] && await does[method](params)) || {} }), load: (url) => page.goto(url), quit: () => app.close() };
};
