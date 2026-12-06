#!/usr/bin/env bun
// A static server for the browser runtime, its demos and its tests: serves proto/ read-only on localhost (a secure
// context, so crypto.subtle can verify the assets), with the right MIME types. Any static server rooted at proto/
// works the same; this one adds nothing but /__report, where test.html posts its evidence when test.ts runs it.
//
//   bun proto/mayaz.ilk/web/serve.ts [PORT]          then open http://localhost:PORT/mayaz.ilk/web/
//   MAYAZ_WEB_ISOLATE=1 ...                          adds COOP/COEP (cross-origin isolation, for future threads)
import { resolve, sep, extname } from "node:path";

export const ROOT = resolve(import.meta.dir, "..", "..");      // proto/
const TYPES: Record<string, string> = {
  ".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8", ".mjs": "text/javascript; charset=utf-8",
  ".json": "application/json", ".jsonl": "application/jsonl", ".wasm": "application/wasm", ".css": "text/css",
  ".f32": "application/octet-stream", ".svg": "image/svg+xml", ".md": "text/markdown; charset=utf-8",
};

export function serve(port = 0, onReport?: (r: unknown) => void, hostname = "127.0.0.1") {
  const isolate = process.env.MAYAZ_WEB_ISOLATE === "1";
  return Bun.serve({
    port, hostname,
    async fetch(req) {
      const url = new URL(req.url);
      if (url.pathname === "/__report" && req.method === "POST") {
        onReport?.(await req.json());
        return new Response("ok");
      }
      if (req.method !== "GET" && req.method !== "HEAD") return new Response("method not allowed", { status: 405 });
      let path = resolve(ROOT, "." + decodeURIComponent(url.pathname));
      if (path !== ROOT && !path.startsWith(ROOT + sep)) return new Response("forbidden", { status: 403 });
      if (url.pathname.endsWith("/")) path += "/index.html";
      if (path.split(sep).some((p) => p.startsWith(".") && p.length > 1)) return new Response("not found", { status: 404 });
      const f = Bun.file(path);
      if (!(await f.exists())) return new Response("not found", { status: 404 });
      const headers: Record<string, string> = { "content-type": TYPES[extname(path)] ?? "application/octet-stream",
        "cache-control": "no-cache", "x-content-type-options": "nosniff" };
      if (isolate) Object.assign(headers, { "cross-origin-opener-policy": "same-origin", "cross-origin-embedder-policy": "require-corp" });
      return new Response(f, { headers });
    },
  });
}

if (import.meta.main) {
  const s = serve(Number(process.argv[2] ?? 8417));
  console.log(`serving ${ROOT} at http://localhost:${s.port}/mayaz.ilk/web/  (demos and test.html; Ctrl-C to stop)`);
}
