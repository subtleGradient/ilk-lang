# Needs attention — 2026-12-08

Blocker ID: `task-needs-attention-2026-12-08`

- [ ] `task-continuum-wallchart-public`: **Approve publishing the wall chart on the open internet, hosted on tosh or cake
  (not gold)?** It would be served by Tailscale Funnel at `https://<host>.tailb4944b.ts.net/`. Anyone with the link can
  open it and it may be cached or indexed. Say:
  - Which host? **tosh** (recommended; needs you to add a `nodeAttrs` entry granting `funnel` to `tag:homelab` in the
    Tailscale policy, since tosh has only `https` today) or **cake** (Funnel already allowed, but the Mac needs sleep
    prevention).
  - Which URL: the Tailscale name, or a custom domain of yours?
  - Whole site, or only some pages (poster and detail pages, but not the `/zoo` archives or the mp4)?
  - Searchable, or unlisted (`noindex`)?
  - May the agent run `loginctl enable-linger` on tosh (or change sleep settings on cake)?
  - Data path: leave the zoo drivers and glyph capture on gold and have the public host pull the latest rounds
    (recommended), or move them?
