# Deck audit

A picture editor's pass over every image in the [ballot deck](ballot-deck.md) (15 pairs, as of the working tree on 2026-12-07). Each flag below names something that could make Tom's vote measure the wrong thing: a reused actor, a style or render gap, a brightness or busyness gap, a giveaway, or a confusing composition. Each pair gets at most one fix. No images were regenerated, and [`ballot-deck.md`](ballot-deck.md) is unchanged.

## Summary of recommended fixes

| Fix | Pairs touched | Why |
|---|---|---|
| Swap **H.png ↔ birthday-table.png** | 2, 7 | Matches style and light in both pairs |
| Swap **night-shift.png ↔ laced-mask.png** | 3, 10 | Removes a cross-image wrestler link in 3, and pairs each image with one that has similar light and readable faces |
| Swap **witness-mic.png ↔ corner-stool.png** | 4, 5 | Removes a lookalike lead in 5 and evens out brightness |
| Re-crop **long-runner.png** to `764x620+0+270` | 14 | Hides a celebrity-lookalike face |
| Reorder: show pair 9 after pair 10 | 9 | Keeps two broom-and-moustache caricature scenes from showing back to back |

After the swaps, the pairs would be: 2 Birthday Table / Wax Seal · 3 House Left / Laced Mask · 4 Witness Mic / Cake Knife · 5 Plaid Handle / Corner Stool · 7 Dry Shoulder / Brass Bell · 10 Four Riders / Night Shift.

Cost to weigh: the witness-mic ↔ corner-stool swap breaks the designed status-queue axis ("intimacy against combat"; both a whispered or fed secret) for Corner Stool / Cake Knife. If that axis matters more than a clean comparison in pair 5, skip that swap and accept pair 5's flags.

## Per pair

**1. Live Mic (E) / Hold the Line (F)**: same stylized 3D look and landscape size, so it's a fair match. F is much busier (crowd, float, glitter) and shows its lead mostly in profile. E's faces read faster. This is mild. **Fix: none.**

**2. Brass Bell (H) / Wax Seal (G)**: big style and light gap. H is a dark teal-and-orange graphic-novel night scene. G is a warm, bright painterly illustration. A vote here could just mean "I like painted parlours" or "I like moody comics." **Fix: swap H ↔ birthday-table.** That gives Birthday Table / Wax Seal (both illustrated, bright interiors) and Dry Shoulder / Brass Bell (both night scenes in teal and green with a quiet secret at the centre).

**3. House Left / Night Shift**: the signed photo on Night Shift's table shows a gold-and-teal peacock-style mask very close to the left wrestler in House Left. Tom may read the two as one show and vote on continuity. House Left also has small cartoon "sweat" tick marks over the heads, which is a slight style break. **Fix: swap night-shift ↔ laced-mask** → House Left / Laced Mask (two dim backstage scenes with gold masks, different wrestlers).

**4. Corner Stool / Cake Knife**: both photoreal with grizzled older men, and the men's faces are different. Corner Stool is darker, tighter and shows more skin. Cake Knife is bright and wide, and the groom's raised knife can read as a threat rather than a cake knife. That is borderline but on-label. **Fix: taken by pair 5's swap** (→ Witness Mic / Cake Knife: two bright photoreal scenes where someone else holds the key object).

**5. Plaid Handle / Witness Mic**: **the leads look like the same actress** (brunette, same face shape, olive work clothes), but they come from different shows (motorpool vs daytime). There is also a large light gap: dark rainy night vs a flat, bright grey studio, and Witness Mic's empty, unbalanced frame reads as unfinished. **Fix: swap witness-mic ↔ corner-stool** → Plaid Handle / Corner Stool (both dim, wet or sweaty, photoreal, a woman at the centre, different faces).

**6. Paper Crown / Lost Song**: same 3D lucha look. Lost Song is much busier (crowd, tuba player, laundry-room doorway, blood on the lip). The busy doorway carries the pitch (the song that follows Luz), so cropping it would cut the idea. A varsity-jacket teen appears in both, but the two images come from one show, so that's acceptable. **Fix: none.**

**7. Dry Shoulder / Birthday Table**: the largest style gap in the deck: moody photoreal night rain vs a flat, bright 90s cartoon. **Fix: the pair-2 swap** (→ Dry Shoulder / Brass Bell).

**8. One Each / The Smalls**: well matched. Same caricature render, warm Italian alley, and both have a stern older woman and a moustached man, but different people. **Fix: none.**

**9. The Cape / The Bow**: a moderate style gap. The Cape is broad caricature 3D, while The Bow is close to photoreal and cleaner. The bigger issue is order: The Cape's broom and twirled moustache follow The Smalls' broom and moustache straight away, which may make it feel like a repeat. **Fix: reorder so pair 9 comes after pair 10.**

**10. Four Riders / Laced Mask**: big light gap: bright desert noon vs a dim locker room. Laced Mask also has no readable faces (two masks, the técnico's head bowed), which the brief asks for. The rudo's black-and-silver flame mask is the same one in Night Shift, and his flame tights reappear on the old wrestler in Empty Chairs. **Fix: the pair-3 swap** (→ Four Riders / Night Shift: two warm, readable faces, each with an object of value).

**11. Last Wrap / Near Side**: well matched in light (warm lamp) and theme (an elder trusting a junior, by design). The two curly-haired young women look somewhat alike, but they're in the same queue on purpose. **Fix: none.**

**12. Halftime Burial / Dry Bay**: both are photoreal comedies with adults in animal suits. Dry Bay is darker (rain at night). Halftime Burial is confusing: the buried tooth shows only as a tiny lipstick-coloured sliver, so the stakes don't read and the plush owl looks like the point. Dry Bay's Kit is the Plaid Handle lead in a suit, but she's in a different pair. **Fix: none (crop can't add the missing tooth).**

**13. Seat F12 / Empty Chairs**: same 3D look and the same campus bell tower in both, which is fine because they're one show. Empty Chairs' gym matches Paper Crown's. Both are fair. **Fix: none.**

**14. Long Runner / Top Step**: **the standing host in Long Runner strongly resembles a real, famous British panel-show host.** Tom may vote on recognising him. There's also a genre-built tone gap (flat blue studio vs telenovela storm-and-tears melodrama), which is intended. A large empty desk front fills Long Runner's lower third. **Fix: re-crop long-runner.png to `764x620+0+270`.** This cuts his face (about y 110–260), leaving his torso behind the chair, and trims the empty desk. It keeps the laughing panellist, the woman, the hourglass and the hand-over-mouth panellist.

**15. Ninth Girl / Hard Hat**: both busy, sunlit or stage-lit photoreal crowd scenes. Ninth Girl's soft pink and the near-identical idol faces make it hard to tell who outranks whom. Hard Hat's kneeling heir, staff and hard-hatted stranger read at once. That gap is in the content, not the rendering. **Fix: none.**

## Deck-level notes

- Recurring people across pairs: the black-and-silver rudo (Night Shift, Laced Mask, and the tights in Empty Chairs); Kit (Plaid Handle, Dry Bay); varsity-jacket teens (Paper Crown, Lost Song, Empty Chairs). With the swaps above, none of them faces themselves inside a pair.
- Four of 15 pairs are lucha (3, 6, 10, 13). Spread out as they are now, this is acceptable.
- Image sizes are matched within every pair (E/F 1254×627, H/G 887×887, the rest about 760×1024). After the pair-14 crop, Long Runner becomes 764×620 next to Top Step's 764×1024, so show both at equal width.
