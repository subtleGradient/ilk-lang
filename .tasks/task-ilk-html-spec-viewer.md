---
id: task-ilk-html-spec-viewer
level: low
status: pending
blocked_by: ["task-ilk-html-spec-schema"]
---

# Make the HTML spec viewer work from `file://`

Keep headings, column anchors, signatures, and preformatted laws readable in
the authored HTML. Reference `ilk/spec/ilk-elements.js` from a relative
`<script type="module">` entry point for served pages (from
`proto/common.ilk/`, the script path is `../../ilk/spec/ilk-elements.js`).
Browsers can block external ES modules on local file origins. Provide a
file-compatible loader, such as loading a module-compatible entry file as a
classic script under `file://` and activating the module tag on HTTP(S).
Keep one implementation of custom-element registration and avoid relying on
module imports or `fetch()` for local enhancement. Static relative links
can open other local specs or implementation files.

Done when the same HTML fixture opens by direct file URL in stock Chromium
and Firefox with networking unavailable, keeps its text and anchors
readable with JavaScript disabled, and visibly registers and runs an
enhancement with JavaScript enabled on both the file and served paths.
Record the browser versions and results. Use the enhancement to prove the
loader; code coloring and richer editing can iterate in `ilk-elements.js`.
