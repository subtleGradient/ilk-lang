# Production kit · Loose Board, V1 "Show-off" (25 s, 9:16)

Backstage prep, not yet produced. Sources: [C · The Squeak Test](../challengers.md#c--the-squeak-test--silent-night-nurse-short), [rendered frame](../C.png), [three 25-second versions](../loose-board-versions.md) (V1 cut here; V2/V3 deltas in §5), [backstage science check](../../2026-12-07-1158-villa-four-commissions/science-check.md).

## 1 · Cast continuity (matched to C.png)

| | **Ari** (bed) | **Wes** (coat) |
|---|---|---|
| Silhouette | Lies on his side at the bed's edge, cheek on the pillow, right arm hanging to the floor; the quilt is pulled up over his shoulder | Tall and upright in a long coat that reaches his calves; seen mostly in profile or from behind, framed against the lit doorway |
| Face/hair | Twenties; dense dark-brown curls falling over his brow; freckles; dark eyes that slide toward the door without his head moving | Thirties in C.png; dark swept-back wavy hair, short stubble, straight nose |
| Wardrobe | Oatmeal-grey ribbed knit sweater, sleeves at the wrist. Patchwork quilt (navy, rust, brown plaid squares); pale grey pillow and sheet | Charcoal-brown wool overcoat, oxblood scarf, grey trousers, brown leather lace-ups |
| Props | **The sock**: cream with navy stripes, ribbed, folded once (twice in the second fitting) | Brown leather satchel with brass buckles, strap across his body from his right shoulder. Keep the same strap side every shot |
| Signature gesture | Fingers pinch the folded sock and push it under the board end; he freezes mid-push | Half-turn at the threshold; later, crouches with a forearm on his knee |
| Face register | Watchful, guilty-still; never smiles | Tired, private; says his one line to the floor |

**Set:** dark-stained wide-plank floor, worn and glossy. A low dark-wood bed frame with a steel end rail. Window frame-left with black mullions, bare trees, dusk-blue sky. Grey steel locker with a grey towel on its hook, and a pothos and a cardboard box on top. A panelled wood door opens inward, hinged on the frame-left side, brass knob. Beyond it, a warm amber hall with a dome ceiling light. Lighting: cool blue room, hot amber spill through the door. Low camera, near floor level.

**Where C.png drifts from the script (fix in production):**
- (a) **Aspect.** C.png is 3:4. Outpaint top and bottom to 9:16 and keep the hand, sock and board in the lower third, clear of captions and platform UI.
- (b) **The board is a lid.** In C.png the board end is curled up several centimetres and looks split, as if there were a hiding place under it, which the versions rule out. Regenerate it nearly flush, with a gap of about 1 cm at its end and an intact plank. The sock slides into that gap.
- (c) **"Face-down."** The script says face-down, but C.png has him on his side with his eyes on the door. Keep C.png, since the eyes carry the question.
- (d) **"Older man."** Wes reads as about Ari's age. That's fine for V1 roommates, but wrong for V2 (see §5).
- (e) **No clock.** C.png has no clock, and V1 needs a 4:07 clock to make the return the same night. Plant a plain wall clock above the locker in shot 1, readable at roughly 7:40.
- (f) **Window.** The dusk-blue sky is right for Wes leaving for a night shift. At 4:07 it must be black.
- (g) **The original script C** is a different scene (a woman lifting her heel, a chair, a hand from the duvet). V1–V3 already follow C.png. Treat the challenger text as superseded.
- (h) **Script conflict inside V1.** The beats have Wes return "in socks, shoes in hand" at 10–16 s, while the failure list says "keep his feet in shoes until 18 s." Resolution: he comes back in socks, but they are backlit and unreadable (dark shapes against the hall light) until the 18.5 s crouch. Also drop "same coat on the hook", which can't be shown in 25 s. The clock plus the same coat and satchel on him carry "same night".

## 2 · Shot list and generation prompts

**Style prefix (prepend to every image prompt):** `Vertical 9:16 photoreal still, cinematic low floor-level camera, quiet indie drama, cool blue night room with warm amber hallway light through an inward-opening wooden door, dark worn wide-plank wood floor, low dark-wood bed with steel rail, patchwork quilt, grey steel locker with towel and pothos, shallow depth of field, 35mm. ARI: man in his twenties, dense dark-brown curls, freckles, oatmeal-grey ribbed knit sweater. WES: man in his thirties, dark swept-back wavy hair, stubble, long charcoal-brown wool overcoat, oxblood scarf, brown leather satchel strap across body from right shoulder. One floorboard near the bed has a ~1 cm gap at its end; it is flush and intact, not curled.` Use [C.png](../C.png) as the face and wardrobe reference for shots 1, 3, 6 and 9.

Feed each still as the first frame to image-to-video. Keep each clip ≤ 4 s and the motion small. Generate the room dark (shots 2–9) from the same layout as shot 1. Don't relight shot 1.

| # | Time | Frame (image prompt, after prefix) | Motion (video prompt) |
|---|---|---|---|
| 1 | 0.0–4.0 | C.png, outpainted to 9:16, board fixed per (b), clock above the locker. Ari on his side at the bed edge, hand pushing the folded striped sock into the board gap, eyes on the door. Wes in the lit doorway stepping out, one brown shoe on the threshold. | Ari's fingers freeze mid-push. Wes half-turns, looks back at the room without focusing on Ari, reaches back for the knob and pulls the door shut. The amber light narrows to a strip under the door. |
| 2 | 4.0–6.5 | Dark. Floor-level insert: Ari's hand has drawn the sock out and lies flat on the bare board, the sock beside it. A thin amber strip under the door in the background. | The palm presses down and the board dips a few millimetres. The palm lifts and the board springs back: one sharp creak with a short rattle in its gap. The hand jerks away. |
| 3 | 6.5–8.0 | Close-up of Ari in the dark, cheek on the pillow, wincing, eyes cut toward the door strip. | He holds his breath. No movement. |
| 4 | 8.0–10.0 | Insert: Ari folds the sock once more and pushes it fully into the gap; the board end rests on the cloth. | Palm presses: the board dips. Palm lifts: the board rises with the sock still touching its underside and settles. No rattle. A small nod at the board, head barely moving. |
| 5 | 10.0–12.0 | Wall clock reading **4:07**, then (second still, cut) Ari lying facing the door in the dark, one eye open. The window is black. | Clock: the second hand ticks once. Ari: hold; the eye catches the light when the door strip brightens. |
| 6 | 12.0–16.0 | The door opening inward; Wes silhouetted against amber light, coat and satchel on, strap held against his chest, shoes dangling from one hand. Feet are dark shapes. Board in foreground. | Wes eases in and lifts one long step over where he thinks the board is. He lands short, with his full weight on the board. |
| 7 | 16.0–18.5 | Floor-level insert: a backlit sock foot on the board, the board flexing slightly under it, the striped sock visible in the gap. Socks unreadable. | The foot lifts. The board rises with the sock touching it and settles with a cloth-soft *fff* and no creak. Wes's foot hangs in the air, then plants on the far side. |
| 8 | 18.5–21.0 | Wes crouched by the board, forearm on knee, pulling out one corner of the striped sock. Below, his own feet are readable for the first time: one cream-and-navy striped sock, one plain grey. | He looks at the sock corner, then down at his feet. Just a small turn of the head. |
| 9 | 21.0–25.0 | Low two-plane frame: Wes in the foreground tucking the sock corner back exactly as it was; Ari behind and soft on the bed, one eye open. | Wes tucks it and doesn't look at the bed. Lip-sync, barely voiced: "Show-off." Ari's eye closes (no smile). Wes takes a second step, silent, and cut on the foot landing. |

## 3 · Sound and captions

| Time | Sound | Caption (burned-in, 9:16 safe area, lower third above UI) |
|---|---|---|
| 0–4 | Room tone, faint hall hum, Wes's shoe on the threshold, the latch **click** at 4.0 | none |
| 4–6.5 | Dry room. The release creak: a stick-slip squeal from the nail plus a wooden rattle, ~0.4 s, loud enough to make the audience wince | none |
| 6.5–10 | Ari's held breath, quilt rustle. The second press gives only a muffled cloth contact | none |
| 10–12 | One clock tick | none (the clock is diegetic; no "4:07" text) |
| 12–16 | Door sliding over the latch, hall light hum, soft sock steps | none |
| 16–18.5 | Hold two beats of silence where the creak would be, then the cloth *fff* | none |
| 18.5–25 | Sock fabric, a knee crack on the crouch, the line, one silent footstep, cut dry | Wes: "Show-off." |

No score, no narrator. Wes's line is near-whispered and mixed under room tone; Ari has no lines. Use one dialogue caption style: white with a soft shadow. No caption names the relationship. Optional end card (outside the 25 s): none needed. If one is required, write `Folded wool damps the board's vibration`, and don't link it to any nucleus.

## 4 · Physics checklist (must stay correct)

- [ ] The creak happens **on release** (when the load comes off), not on the press: the board springs back and rubs its nail or the board beside it (stick–slip) and rattles in its gap.
- [ ] The loud test plays in full **before** the quiet one. Without it, the silence proves nothing.
- [ ] On every quiet lift the sock **stays in contact with the board as it rises**, and the board settles without the rattle (science check, row C).
- [ ] The sock damps the noise; it doesn't stop the bending. Slight flex under Wes's weight in shot 7 is correct, so keep it.
- [ ] The sock doesn't hold the board down, glue it, or work from a distance. Wes pulling a corner out and tucking it back leaves the fitting the same.
- [ ] The board is a loud floorboard and nothing else. Nothing is hidden under it, and it is never a lid.
- [ ] No line, caption or end card connects the board to a nucleus or neutron.
- [ ] Shot 2 and shot 7 show the same board, in the same position relative to the bed rail.

## 5 · V2 and V3: what changes

**V2 · The Tripwire (father–son):** Recast the coat man older (late forties, greying temples) and age Ari down to about 16. The face reference changes, so regenerate shot 1 rather than reusing C.png faces. Shot 1 adds one frame of the father stepping around a spot by the door, mostly hidden by the coat. Add a low heist bass with one pluck per beat. The son's feet stay under the quilt until 9 s, then they're bare. New sets: a window latch, and a hall landing with a top stair step and a **second, unpadded board** whose heel-release creak is the same kind of release creak as the first (not a hinge or a stair groan). The father must look pleased, not angry. The matching sock appears in his fingers at 20 s, and the line is "You're short one."

**V3 · Crossing the Plank (co-parents):** Keep C.png's casting. The window reads pre-dawn (deep blue, matches). The door eases shut **without** a click because he holds the latch. Add narrator VO in hushed nature-documentary register: the first line is played straight, with no joke before 4 s. The crib stays behind the camera or frame-left until 16 s, so keep the camera low and pointed away from the room. Add a floor-level crawl dolly, crib bars, and a tiny fist. The final loud **CREAK** comes from a separate, unpadded hall-threshold board as the coat man's weight comes **off** it, so it can't read as the sock failing. Freeze on the bed man's face and cut before the baby cries or stays quiet.
