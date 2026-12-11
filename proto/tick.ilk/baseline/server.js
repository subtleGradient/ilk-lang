// Node/Bun baseline `tick`: the ordinary idiomatic way (node:http, res.write, one setTimeout chain). No tuning.
// Same file runs under node and bun. Protocol constants mirror protocol.h (change both together).
const http = require('node:http');
// PORTS=18080,18081,... listens on several ports (one (client address, server port) pair holds ~17000 connects);
// PORT=n for one. Same handler and one client set for all.
const PORTS = (process.env.PORTS || process.env.PORT || '8080').split(',').map(Number);
const PERIOD = 1000;
const clients = new Set();

const handler = (req, res) => {
  if (req.method !== 'GET' || req.url !== '/') { res.writeHead(404).end(); return; }
  res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-store' }); // chunked by default
  res.write('<!doctype html><title>tick</title><body>');
  clients.add(res);
  req.on('close', () => clients.delete(res));
  res.on('error', () => clients.delete(res));
};
for (const port of PORTS) http.createServer(handler).listen(port, '0.0.0.0', 4096, () => console.error(`tick baseline listening on ${port} pid ${process.pid}`));

let next = Math.ceil(Date.now() / PERIOD) * PERIOD;
function tick() {
  const msg = `<script>t(${next},${clients.size})</script>\n`;
  for (const res of clients) res.write(msg);
  next += PERIOD;
  setTimeout(tick, Math.max(0, next - Date.now()));
}
setTimeout(tick, Math.max(0, next - Date.now()));
