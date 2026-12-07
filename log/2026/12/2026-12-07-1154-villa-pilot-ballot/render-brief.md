# Render brief for blind ballot pairs

Tom votes on two separate pictures, a two-word label each, and the question "Which one, and why?". No text beyond that, no synopsis.

**What won:** A (signed card, a furious face, 10 → 100) and C (someone secretly sliding something out from under a creaking floorboard while a roommate leaves). Tom asked *who are these people, what's their relationship, who outranks whom, what is he sneaking?*
**What lost:** B (a waffle monster, an inventory grid, strangers) and D (sumo on wheeled stools with a key). Tom saw them clearly and didn't care.

**Make every picture:** one frozen moment from the first second of a pilot. Adult characters with readable faces. One object of value or secrecy. A relationship or status question a stranger would ask without help. Premium expressive CGI or the genre's own look. No lettering, captions, diagrams, particle graphics or answers in the image.

**Production:** load the `codex-subscription-image` skill. For each pair make exactly ONE native signed-in `codex exec` image_gen call that renders a two-panel diptych, then crop it into two PNGs with ImageMagick. Run one generation at a time. Keep the diptych in your scratch directory. Save to this folder as `<label-slug>.png`. Check that each image decodes and reads at phone size. If a panel bleeds into the other, re-crop; don't re-render unless it's unusable. No SVG or code-drawn art, no other providers, no commits.

**Report back:** for each pair, the two labels and paths, plus one line per pair saved in `queue-<team>.md` in this folder: `Label A | path | Label B | path`. Keep the hidden answers in that file under a `## Backstage` heading. Never put them in your reply.
