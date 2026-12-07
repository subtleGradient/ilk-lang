# Production kit · Ten / Hundred (24 s, 9:16)

Backstage prep, not yet produced. Sources: [A · The only-proton photocard](../A.md), [four-panel board](../A.png), [three other versions](../ten-hundred-versions.md) (cut A only here), [backstage science check](../../2026-12-07-1158-villa-four-commissions/science-check.md).

## 1 · Cast continuity (matched to A.png)

| | **Letty** (proton, stays proton) | **Odd** (neutron → proton) | **Rue** (neutron, stays neutron) |
|---|---|---|---|
| Silhouette | Sharp chin-length black bob with a blunt fringe swept left; upright, shoulders square, head tilted down to work | Tousled copper-auburn hair, boyish face; leans in behind and between the two women, chin on fist | Huge wine-velvet wide-brim hat with a ruched rosette on the crown; the hat is the widest shape in every frame |
| Materials | Cream/champagne satin: peak-lapel suit, satin shirt, satin tie (tone-on-tone) | Bottle-green crushed velvet suit, black open-collar shirt | Wine velvet throughout: hat, draped one-shoulder dress, shawl-wrap, opera gloves above the elbow |
| Badge | Gold beveled plus, left lapel, ~5 cm. Never changes | Small brushed **silver disc**, left lapel, until the flip; then a gold plus **identical to Letty's** in size and position | Brushed silver disc, left chest/strap. Stays silver every shot it shows |
| Jewelry | Gold sculpted drop earrings; thin gold ring on the right ring finger | None | Gold cluster drop earrings |
| Props | Black fine-tip marker (one pen, same barrel in every shot) | Paper receipt ribbon curling up past his left shoulder from the printer | The photocard (holo-foil border, Letty's portrait in her suit with a tiny gold plus on it) |
| Signature gesture | Pen down, eyes on the card; at the end one palm turned up at Odd | Chin on fist (before); both fists gripping his lapel to look down at the plus (after) | Gloved index finger hooked under the foil corner; pursed-lip blow over the wet ink |
| Face register | Composed, then side-eye, then flat disbelief | Delighted, then wide-eyed, then sheepish | Serene, half-lidded, smiling at the lens; the only one playing to camera |

**Set:** blush-pink salon wall with gold-framed arches; deep-green tufted velvet banquette (the "bench"); polished dark-bronze tabletop with reflections; gold-framed tent card, serif black numerals (**10**, later **100**). Warm, soft-key, glossy K-drama home-shopping look.

**Board drift to fix in production:** (a) A.png's arrows sit in empty frame-right air; they must visibly leave Odd's badge. (b) The board shows no bench kick; add it. (c) Panel 4 has Rue's eyes closed in a laugh; the script says she holds the buyer's eye, so her eyes are open on lens. (d) The holo seal on the card appears only after signing in the board. Pick one: it is on the card from shot 1.

## 2 · Shot list and generation prompts

**Style prefix (prepend to every image prompt):** `Vertical 9:16 photoreal still, glossy Korean home-shopping-channel broadcast, warm soft key light, blush-pink salon wall with gold arches, deep-green tufted velvet banquette, polished dark-bronze table with reflections, shallow depth of field, 35mm look. Characters: LETTY, East Asian woman, sharp black chin-length bob, cream satin suit and tie, gold beveled plus badge on left lapel, gold drop earrings, thin gold ring. ODD, East Asian young man, tousled copper hair, bottle-green crushed-velvet suit, black shirt, [BADGE] on left lapel. RUE, Black woman, enormous wine-velvet wide-brim hat with rosette, wine velvet draped dress and opera gloves, silver disc badge, gold cluster earrings.` Set `[BADGE]` to `small brushed silver disc` for shots 1–3 and `gold beveled plus badge identical to Letty's` from shot 4 on.

Feed each still as the first frame to image-to-video; keep every clip ≤ 4 s and make the motion small. Use [A.png](../A.png) panels as reference images for faces and wardrobe.

| # | Time | Frame (image prompt, after prefix) | Motion (video prompt) |
|---|---|---|---|
| 1 | 0.0–3.0 | Medium three-shot. Letty seated front-left signing a holographic photocard of herself; Odd leaning between and behind, chin on fist, smiling; Rue front-right under the huge hat, gloved finger hooked under the card's foil corner. Gold tent card reading **10** at lower right. | Slow push-in. Letty's marker touches the card. Odd talks to the lens (lip-sync to VO). Rue's finger stays put. |
| 2 | 3.0–6.0 | Insert, top-down: Letty's hand and gold ring, black marker mid-signature on the glossy card; Rue's wine gloved fingertip under the foil edge at frame top. | Marker draws two strokes of a cursive signature; ink visibly wet and glossy. Static camera. |
| 3 | 6.0–7.5 | Medium close-up on Odd, framed under the bench back; silver disc on his lapel sharp; Letty's shoulder and pen soft in the foreground left. | Hold, near-still; a slight breath. Ends on a hard cut. |
| 4 | 7.5–10.0 | Same framing as 3, but the badge is now a gold plus. Two thin white straight arrows starting at his badge and pointing frame-right; the banquette a few cm further frame-left than in 3. | One cut does three things: the arrows streak off frame-right, Odd and the banquette jolt slightly frame-left (small recoil, one jolt, no wobble), and then, a beat later, Odd grabs his lapel with both fists and looks down, delighted. Letty's pen stays down in the foreground the whole time. |
| 5 | 10.0–12.0 | Close-up Odd, gold plus in frame, auction smile restored, looking into lens. | Lip-sync "Correction. *Helium* House Three." Tiny tug on the lapel. |
| 6 | 12.0–15.0 | Two-shot: Letty raising the marker toward the card, mouth open to object; Rue lifting the card just out of reach of the pen tip, card tilted to the lens showing the wet signature. | Rue lifts the card ~5 cm as the pen approaches; the pen stops short in the air. |
| 7 | 15.0–18.0 | Close-up Rue in profile-to-three-quarter, lips pursed blowing on the signature, eyes half-lidded toward Letty; card foreground with holo seal and fresh signature. | Gentle blow, the card's foil glints; the receipt ribbon behind sways once. Ends on the *krrt* of the printer. |
| 8 | 18.0–21.0 | Wide-ish two-shot: Odd behind, sheepish, gold plus visible; Rue front holding the card upright to the lens with gloved fingertips. | Odd lip-syncs "We can refund the ten." Rue turns the card squarely to camera. |
| 9 | 21.0–24.0 | Final: Rue front-right grinning straight into the lens, eyes open; card upright center; tent card now reading **100** lower right; behind, Letty turning one palm up at Odd, Odd's gold plus and Letty's gold plus both in frame, Rue's silver disc visible at her chest. | Rue lip-syncs "Refund? It's a pre-debut." Letty's palm turns up. Rue never looks away from the lens. Hold the last 1.5 s still. |

The **100** card: either generate shot 9 with it or comp it over shot 8's 10; do not animate the 10 turning into 100 on screen (nobody touches the card in A).

## 3 · Sound and captions

| Time | Sound | Caption (burned-in, 9:16 safe area, lower third above UI) |
|---|---|---|
| 0–6 | Bright shopping-channel bed, light; room tone; marker squeak on gloss | Odd: "Hydrogen House Three. Ten for a signed photo of the only proton in the house." · Rue: "I'll take the original." |
| 6–7.5 | Bed dips | none |
| 7.5 | One sound on the flip cut: soft *tick* plus a thin double whoosh exiting right, with a low velvet-bench thump. No sustain. | none (no "beta decay" text on screen) |
| 10–12 | Bed returns | Odd: "Correction. *Helium* House Three." |
| 12–18 | Bed out. Two tender glass notes under the blow; receipt printer *krrt* at 18.0 | Apricot fansub (top third, apricot text, fansub font, translator-note feel): *She lost her title before the ink dried.* |
| 18–24 | Bed back for a short sting on **100**, then cut dry | Odd: "We can refund the ten." · Rue: "Refund? It's a pre-debut." |

Voices: Odd is a smooth home-shopping host; Rue low and amused; Letty has no lines. Dialogue captions white with a soft shadow, separate from the apricot fansub style. Optional end-card (outside the 24 s): one line of science in small type, `³H → ³He + e⁻ + ν̄ₑ`.

## 4 · Physics checklist (must stay correct)

- [ ] Exactly one decay: Odd's badge flips silver → gold plus once. Letty stays gold, Rue stays silver in every shot she shows a badge.
- [ ] Count after the flip: two gold pluses (Letty, Odd), one silver disc (Rue). All three remain in the house/frame; nobody leaves.
- [ ] The flip is spontaneous. Nothing triggers it: not the ink, the sale, a touch, a look. Letty's pen is already down before the cut and stays down through it.
- [ ] Two arrows (electron and antineutrino) leave **from Odd's badge** on the flip cut, both going the same general way (frame-right).
- [ ] The bench and Odd recoil the **opposite** way (frame-left) on the same cut. Small, single jolt.
- [ ] Odd's lapel grab comes **after** the flip: a reaction, not a cause.
- [ ] No second flip, no flicker back, no "it might change again". Helium-3 is stable; Odd's plus is gold for the rest of the cut.
- [ ] Rue is not shown as "next" or about to change.
- [ ] No on-screen time claim. If one is ever added, it is statistical (tritium half-life ≈ 12.3 years for a population; says nothing about when this house goes).
- [ ] Arrows don't return, hover, or reconnect to anyone.
