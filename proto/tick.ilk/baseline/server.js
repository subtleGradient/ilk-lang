// Node/Bun baseline `tick`: the ordinary idiomatic way (node:http, res.write, one setTimeout chain). No tuning.
// Same file runs under node and bun. Protocol constants mirror protocol.h (change both together).
const http = require('node:http');
// PORTS=18080,18081,... listens on several ports (one (client address, server port) pair holds ~17000 connects);
// PORT=n for one. Same handler and one client set for all.
const PORTS = (process.env.PORTS || process.env.PORT || '8080').split(',').map(Number);
const PERIOD = 1000;
const clients = new Set();

// The laws' page (../laws/_tick.ilk.lean `page`), sent as the first chunk, and their 404 body.
const PAGE = '<!doctype html><meta charset="utf-8"><title>tick</title>\n' +
  '<p>time <b id="t">-</b><br>clients <b id="n">-</b></p>\n' +
  '<script>function t(s,n){document.getElementById("t").textContent=new Date(s*1000).toLocaleString();' +
  'document.getElementById("n").textContent=+n;document.currentScript.remove()}</script>\n';
const handler = (req, res) => {
  if (req.method !== 'GET' || req.url !== '/' || req.httpVersion !== '1.1') {
    res.writeHead(404, { 'Content-Type': 'text/plain', 'Connection': 'close' }).end('not found\n'); return;
  }
  res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-store',
                       'X-Content-Type-Options': 'nosniff' }); // chunked by default
  res.write(PAGE);
  clients.add(res);
  req.on('close', () => clients.delete(res));
  res.on('error', () => clients.delete(res));
};
for (const port of PORTS) http.createServer(handler).listen(port, '0.0.0.0', 4096, () => console.error(`tick baseline listening on ${port} pid ${process.pid}`));

let next = Math.ceil(Date.now() / PERIOD) * PERIOD;
function tick() {
  // protocol.h: the scheduled tick's Unix seconds (10 digits) and the count (5 digits), as strings
  const msg = `<script>t("${String((next / 1000) % 1e10).padStart(10, '0')}","${String(clients.size % 1e5).padStart(5, '0')}")</script>\n`;
  for (const res of clients) res.write(msg);
  next += PERIOD;
  setTimeout(tick, Math.max(0, next - Date.now()));
}
setTimeout(tick, Math.max(0, next - Date.now()));
