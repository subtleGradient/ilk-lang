---
id: task-continuum-wallchart-public
level: low
status: pending
blocked_by: ["task-source-release", "task-needs-attention-2026-12-08"]
---

# Publish the wall chart as a public website

The wall chart ([README](../proto/clebsch/wallchart/README.md)) is served by a Bun server on gold (the user's M1
laptop), port 8793, and is reachable only on the tailnet (`http://gold.tailb4944b.ts.net:8793/`). Make it reachable by
anyone on the open internet, without exposing anything else. **Host it on tosh or cake, not gold:** a laptop sleeps,
travels and goes offline, and the zoo drivers on it have already hit an OOM. Gold stays the place the user works.

## Which host (checked 2026-12-08)

| | tosh (Linux, GTX 1080) | cake (M4 Mac, Metal) |
|---|---|---|
| Funnel capability on the node | **No.** It is `tag:homelab` with only `https`. Needs a `nodeAttrs` entry granting `funnel` to that tag in the tailnet policy (a tailnet-admin change; the user is the owner) | **Yes** (`funnel`, `https`, funnel-ports 443/8443/10000) |
| `tailscale` CLI | `/usr/bin/tailscale` (1.104.7) | Not on PATH; use `/Applications/Tailscale.app/Contents/MacOS/Tailscale` (1.104.4) |
| Stays up | Linux desktop, up 3 days, systemd, 825 GB free, 23 GB RAM available | macOS: sleep is on unless prevented, so it needs `caffeinate` or `pmset` settings |
| Already serves | A tailnet-only Tailscale Service (`svc:homelab-storage`) on 443, so the public path must not clash | nothing configured |
| Bun | not checked | not on PATH |
| Load | zoo step jobs (7) and the flow GPU | zoo step jobs (8) |

Recommendation: **tosh**, once the user grants `funnel` to `tag:homelab` in the policy, because Linux with systemd is the
steadiest host and the service unit can be copied from gold's `wallchart.service`. **Cake** works today with no
policy change but needs sleep prevention. Either way, serve with `nice` and a memory cap so the public site cannot
starve the zoo jobs, and the zoo jobs cannot starve the site.

Moving the host means moving the data path too. Gold's two systemd units (`zoo-free`, `zoo-blocks2`) publish
`data/zoo/` and `data/zoo-blocks/` on gold, and the poster captures glyphs with gold's GPU. Decide one of:
- (a) leave publishing on gold and have the public host pull the latest rounds (`rsync` of changed per-nuclide files
  and `best.json`, plus the glyphs and round archives), or
- (b) move the zoo drivers' publish target and the poster's capture to the public host.

Prefer (a) first: it changes the least and keeps gold's captures as the source of truth.

## Use Tailscale Funnel

Funnel serves `https://<host>.tailb4944b.ts.net/` with a Tailscale-issued certificate and needs no router or DNS
changes. Ports allowed: 443, 8443 and 10000.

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
   - Rate limits or a cheap cache in front of the expensive routes.
3. **Set up the host.** Install or locate `bun`, copy the service (systemd user unit on tosh, launchd on cake), get the
   data there as in (a) above, and run the server's own `check.ts` against it.
4. **Serve it.** `tailscale funnel --bg 8793` (use the full CLI path on cake). Record the exact command in the README.
   Keep a tailnet-only port as the private view if the user wants it.
5. **Verify from outside the tailnet.** Fetch the public URL from a machine not on the tailnet (or via a public
   fetcher) and check the poster, a detail page, `/3d/<nuclide>/`, `/morph`, `/zoo`, the mp4 and a permalink. Also
   check pinch zoom on a phone on mobile data.
6. **Keep it running.** Linger on tosh (`loginctl enable-linger`, needs the user's go-ahead), sleep prevention on cake.
   Point the tailnet-only link in the docs at the new host.

## Alternatives, if Funnel does not fit

- A static export (`/zoo`-style, about 400 MB) on a static host: GitHub Pages, Cloudflare Pages or an object store.
  This costs nothing to run and survives gold being off, but it freezes the zoo rounds, so the export would have to be
  re-run on a schedule. Large assets may need git-lfs or an object store.
- A small VPS (the tailnet lists `homelab-vps`) reverse-proxying to tosh or cake over the tailnet.

## Done when

- A public `https://` URL serves the poster, detail pages, 3D pages and `/morph`, checked from outside the tailnet.
- The site is served from tosh or cake (not gold) and survives a reboot of that host.
- The README says how it is served, how to stop it (`tailscale funnel reset`) and what the safety checks found.
- The user has seen the public URL and said it is fine to share.
