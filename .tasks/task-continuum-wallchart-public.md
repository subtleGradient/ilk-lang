---
id: task-continuum-wallchart-public
level: low
status: pending
blocked_by: ["task-needs-attention-2026-12-08"]
---

# Publish the wall chart as a public website

The wall chart ([README](../proto/clebsch/wallchart/README.md)) is served by a Bun server on gold, port 8793, and is
reachable only on the tailnet (`http://gold.tailb4944b.ts.net:8793/`). Make it reachable by anyone on the open internet,
without exposing anything else on gold.

## Start with Tailscale Funnel

Gold's node already has the `funnel` capability and the `https` capability. Funnel ports allowed: 443, 8443 and 10000.
`tailscale serve` and `tailscale funnel` are both unconfigured today. Funnel serves
`https://gold.tailb4944b.ts.net/` with a Tailscale-issued certificate and needs no router or DNS changes.

Do these, in this order:

1. **Decide with the user (human blocker).** The decisions are listed in
   [needs-attention-2026-12-08](blocked-by-user/needs-attention-2026-12-08.md). Do not run `tailscale funnel` before they
   are answered. Funnel publishes to the whole internet and may be cached or indexed.
2. **Make the site safe to publish before turning it on.** Check each of these and fix what fails:
   - Read-only: no route changes state; any admin or capture endpoints are not reachable from outside.
   - Nothing reserved leaks: lockbox and holdout values must not appear in any served page, JSON or tooltip
     (the poster hatches reserved cells; confirm the numbers behind them are not shipped to the browser).
   - No private paths, host names, emails or tokens in served HTML, JSON, video or page source.
   - Every page carries the labels the project requires (OURS, tier, confidence badge, "artistic and approximate" on
     `/morph`, "zoo search, round N").
   - Size and load: pages are about 13 MB each and the full static export is about 400 MB. Add caching headers and
     compression, and measure a cold load. The detail pages and `/morph` read per-nuclide files, so confirm the server
     cannot be made to read all 92 MB at once.
   - Rate limits or a cheap cache in front of the expensive routes. Gold has had an OOM incident, so a flood must not
     take down the zoo drivers.
3. **Serve it.** Use Funnel in the background so it survives a reboot:
   `tailscale funnel --bg 8793`, or `tailscale serve --bg` with a path-restricted proxy if only part of the site goes
   out. Record the exact command in the README. Keep the tailnet-only port as the private view if the user wants it.
4. **Verify from outside the tailnet.** Fetch the public URL from a machine not on the tailnet (or via a public
   fetcher) and check the poster, a detail page, `/3d/<nuclide>/`, `/morph`, `/zoo`, the mp4 and a permalink. Also
   check pinch zoom on a phone on mobile data.
5. **Keep it running.** The service runs as a systemd user unit and lingering is off, so it dies at logout. Either
   `loginctl enable-linger` (needs the user's go-ahead) or move the server to a host that stays up.

## Alternatives, if Funnel does not fit

- A static export (`/zoo`-style, about 400 MB) on a static host: GitHub Pages, Cloudflare Pages or an object store.
  This costs nothing to run and survives gold being off, but it freezes the zoo rounds, so the export would have to be
  re-run on a schedule. Large assets may need git-lfs or an object store.
- A small VPS (the tailnet lists `homelab-vps`) reverse-proxying to gold over the tailnet.

## Done when

- A public `https://` URL serves the poster, detail pages, 3D pages and `/morph`, checked from outside the tailnet.
- The README says how it is served, how to stop it (`tailscale funnel reset`) and what the safety checks found.
- The user has seen the public URL and said it is fine to share.
