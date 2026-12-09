---
id: task-ilk-html-spec-viewer
level: low
status: stale
blocked_by: ["task-ilk-html-spec-schema"]
---

> Stale (2026-12-09): superseded by [the multi-file layout](task-ilk-multifile.md); the user chose several files with their own extensions over one HTML contract.

# Load the HTML spec viewer locally or from a tagged CDN URL

Keep headings, column anchors, signatures, and preformatted laws readable in
the authored HTML. Load the same `ilk/spec/ilk-elements.js` entry from two
locations, in this order:

1. **Relative path** (e.g. `../../ilk/spec/ilk-elements.js` from
   `proto/common.ilk/`). Use a module script on HTTP(S). Since browsers can
   block external ES modules on local file origins, use a file-compatible
   loader there, such as loading the same module-compatible file as a
   classic script. A successful local load must not contact the CDN.
2. **Tagged GitHub source via CDN** if the local entry cannot load. Use a
   versioned URL such as
   `https://cdn.jsdelivr.net/gh/subtleGradient/ilk-lang@<release-tag>/ilk/spec/ilk-elements.js`.
   Pin to a published tag that contains the compatible viewer. Verify that
   the CDN serves JavaScript with the MIME type and CORS headers needed for
   a module loaded from `file://`. Keep one implementation of custom-element
   registration across both paths.

Done when the same HTML fixture visibly registers and runs an enhancement
in stock Chromium and Firefox in each case:

- Open via `file://` inside a checkout with networking unavailable: the
  relative viewer works without a CDN request.
- Copy only the `.ilk` folder elsewhere and open it via `file://` with
  networking available and an empty browser cache: the relative path is
  missing and the pinned CDN viewer works.
- Serve the checkout over HTTP(S): the relative module works.

With JavaScript disabled or with neither viewer source available, text and
anchors remain readable. Record the browser versions, tested tag, and
results. Code coloring and richer editing can iterate in `ilk-elements.js`.
