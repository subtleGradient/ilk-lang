# Needs attention — 2026-12-08

Blocker ID: `task-needs-attention-2026-12-08`

- [ ] `task-continuum-wallchart-public`: **Approve publishing the wall chart on the open internet?** Proposed: Tailscale
  Funnel on gold (`https://gold.tailb4944b.ts.net/`; gold has the funnel capability, ports 443/8443/10000). Anyone with
  the link can open it and it may be cached or indexed. Say:
  - Which URL do you want, the Tailscale name or a custom domain of yours?
  - Whole site, or only some pages (the poster and detail pages, but not `/zoo` archives or the mp4)?
  - Should it be searchable (no `noindex`), or unlisted?
  - May the agent run `loginctl enable-linger` on gold so the service survives logout?
  - Is gold allowed to stay on as the host, or should the site be a static export on a separate host?
