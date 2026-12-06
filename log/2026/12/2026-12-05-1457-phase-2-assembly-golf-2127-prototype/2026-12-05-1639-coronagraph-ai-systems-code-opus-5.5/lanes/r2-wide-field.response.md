Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5|coronagraph: AI systems code]]

# r2 observer: Wide Field

Filter: delete O2 ("a slow trusted reference defines correct") and put nothing back. These glimpses run on an M1 with an audio resampler or an image downscaler. In each one, the only judgment of the code is how it goes in use, and the people it acts on can see the method running.

## Open Kitchen Kernels

**Sketch:** Cafés cook the house resampler where everyone can see it. A local model on the counter Mac mini writes the NEON for the 44.1→48 kHz path on a wall screen, and the kernel goes live on the next track. Any patron who doesn't like how the room sounds can send it back.

**Specimen:** The wall screen reads `kernel 31 · plating` above scrolling `ld1 {v4.4s-v7.4s}, [x1], #64` / `fmla v0.4s, v4.4s, v16.s[0]`, and a bell rings when it goes live. A patron walks up and says "the piano went glassy." The barista taps SEND BACK, and the screen changes to `31 sent back by table 4: "glassy piano" · 32 on the stove`. Nobody plays the original track for comparison, and nobody asks for it. Kernel 29 ran all Saturday because nobody sent it back.

**Aimed at:** O2 deleted. The only judges are the people in the room, and they can watch the cook work. This sits in the thin cell S5=T × S9=T (the optimizer ships, and a human is on every iteration) and on the S12 dark side (patrons are independent parties).

## Pinch Means No

**Sketch:** A rotating population of AI-written NEON downscalers makes the thumbnails in a photo library. Each tile carries a small glyph naming the kernel that made it. When someone pinches a tile open to see it bigger, that counts against the kernel, because they wanted more than it gave them.

**Specimen:** The grid holds 4,000 tiles at 256 px, some marked `ʞ7` and some `ʞ12`. The user pinches a beach photo, and a strip at the bottom flashes `ʞ12 −1`. Overnight the local model reads `ʞ12: 4113 shown, 61 pinched` and `ʞ7: 3980 shown, 12 pinched`. It keeps ʞ7 and writes ʞ13 from ʞ7's assembly: "drop the second-pass sharpen; `urshr` instead of `ushr` on the box sum." No thumbnail is ever compared with a Lanczos version, and Lanczos isn't installed on the machine.

**Aimed at:** No reference: the person's own zoom gesture is the verdict. Thin cell S5=T × S9=T.

## Find-Time Downscaler

**Sketch:** Thumbnail kernels are bred for how fast a person finds the photo they want. The winning downscale pushes faces and horizons forward and crushes everything else, and the picker says so in its header.

**Specimen:** The picker header reads "Thumbnails tuned for finding · median find 1.9 s." The AI-written kernel opens with `; skin-tone lanes weighted 3× in the 4:1 average; sky lanes averaged 8:1, quantized to 5 bits`. A user looking for the dog photo taps it in 1.2 s, and the log records `ʞ44 find 1.2s`. The thumbnails look nothing like shrunken photos. People call it "the finding look."

**Aimed at:** No equivalence to any image. Behavior is defined by the task people do with the output, so this is the S2 dark side with no tolerance at all.

## What-Count

**Sketch:** A local model rewrites the voice-call resampler (16 kHz mic ↔ 48 kHz device) between calls. Its only score is how often anyone on the call says "sorry, what?" On-device speech recognition counts these, and the count is shown on the call screen to both ends.

**Specimen:** The call footer reads `resampler r-208 · whats this call: 0`. After a train call with two "come again?"s, the menu bar shows `r-208: 2 whats in 31 min`. The next draft prompt to the 14B model says: "r-208 got 2 whats on a train. Fewer taps above 6 kHz were fine last week. Try a 10-tap polyphase on the 3:1 branch, NEON, ≤ 40 instructions in the inner loop."

**Aimed at:** No reference output. Use is the judge, and both people on the call can see the counter running.

## Kernel Film Stocks

**Sketch:** Camera originals are thrown away at import. The library copy made by the AI-written downscaler is the only image that will ever exist, and each kernel has a name and is chosen the way you'd choose a film stock.

**Specimen:** The import dialog offers: "Develop with: Qwen Velvet 26-11 (warm edges, 3.1 GB/s) · Gemma Grit 26-10 (hard, 4.8 GB/s) · house stock of the week." Every file's EXIF says `DevelopedBy: gemma-grit-2610 on M1 Air`. In 2031 someone flips through an album and says "that was the winter we shot on Grit." The 48 MP original is gone, so there is nothing to compare against. The stock is the photo.

**Aimed at:** O2 deleted at the root: the input any reference would need is destroyed. What's kept is the consequence, not the winner and not the derivation.

## Sitter's Kernel

**Sketch:** In a family library, each person who appears in the photos chooses, by living with it, the downscaling kernel used on their own face in every thumbnail. So grandma's tiles come from a different NEON routine than the kids' tiles.

**Specimen:** Settings › People › Grandma shows "Your face thumbnails: ʞ-soft-19 (chosen 14 Nov, after 3 weeks)." The downscaler dispatches on each face rectangle: `ldr x10, [x11, w9, uxtw #3]` / `br x10` jumps into that sitter's kernel. When Grandma says "I look grey in those," a new candidate starts running on her face only, and her tiles carry the badge "trying ʞ-soft-20 on you."

**Aimed at:** The people the output acts on, the ones pictured, are the only judges. This is the S12 dark side (many independent parties each own a slice of one kernel) and an inverse of S11 (many owners on one box).

## Artist's Resampling Rider

**Sketch:** Released tracks carry a rider stating what kind of AI-written resampler may touch them, and players honor it. The artist knows the method is running on their record and sets its terms.

**Specimen:** The FLAC tags include:
```
RESAMPLE_RIDER=kernels with ≥ 90 days of listening; nothing from the train tier; wild ok on the B-side
```
The M1 player reads the rider, skips kernel 77 (11 days of listening), and uses 52. The artist's dashboard reads: "Your album was heard through 6 kernels this week. 0 broke your rider."

**Aimed at:** No reference sound. The people acted on include the maker of the input, whose terms of use stand where a spec would be. S12 dark side.

## Audience Clause

**Sketch:** Kernel sources in this notation never say what the correct output is. They say who will see or hear it and what those people will be doing, and the AI lane writes instructions to fit that clause.

**Specimen:**
```
downscale 4032x3024 -> 512x384
  for:     people scrolling on a train, one thumb, sun glare
  known:   they see the "fast thumbs" badge
  budget:  0.9 ms on one Icestorm core
  emit:    neon
```
`asm2127 build` hands the clause to a local model, which returns 63 lines of NEON headed `; assumed glare: dropped low 2 bits of chroma; 2x2 box then 2x2 box`. The grammar has no `expect:` field.

**Aimed at:** A designed notation (S14 dark side) with O2 removed from the syntax itself: there is nowhere to write a postcondition.

## Hours-on-the-Line Assembly

**Sketch:** Every instruction line in the house resampler carries the number of listening hours it has survived since it was written. The AI lane may rewrite a line only in inverse proportion to those hours.

**Specimen:**
```
ld1   {v0.4s-v3.4s}, [x1], #64     ; 18,204 h
fmla  v8.4s, v0.4s, v20.s[0]        ; 18,204 h
fmla  v8.4s, v1.4s, v20.s[1]        ;     41 h  <- new Tue, rewritable
st1   {v8.4s}, [x0], #16            ;  9,770 h
```
Tonight's edit budget lets the model change lines under 500 h freely. Lines over 10,000 h need a person's yes. The hours come from players reporting "this line ran while someone was listening." Nothing is ever compared.

**Aimed at:** Thin cell S5=T × S14=T (shipped and tuned live, in a designed notation). Lived duration is the only fact the notation records.

## Grievance Book

**Sketch:** The resampler's only spec is a book of complaints in users' own words. Only the person who wrote a grievance can close it, by living with the next kernel. There are no tests.

**Specimen:**
```
#14  2026-12-01  ana    "hi-hats turn to sand on the subway"        open
#15  2026-12-02  ji-ho  "voice notes sound like a tin can at 2x"    closed by ji-ho 12-04 (k-61)
```
The local model reads the open grievances and writes k-62 with `; for #14: keep 16 taps above 8 kHz, 8 below`, then ships it to ana alone. Ana's player shows "k-62 is trying to fix #14." When a grievance's writer stops using the player, the entry fades to grey, and it leaves the prompt after 30 days.

**Aimed at:** No reference and no regression suite, only words that came out of use. Unlike the Class-killing ratchet, no grievance ever becomes a lint or a bench.

## Kernel Diet

**Sketch:** Each morning the AI lane cuts instructions from the household downscaler and shows the count like a bathroom scale. It keeps cutting until someone in the house notices, then puts back the last cut.

**Specimen:** The menu bar reads `downscaler · 212 instr (−9 since Mon)`. On Thursday at dinner someone says "the slideshow looks sandy" and taps "noticed." The bar changes to `214 · put back Wed cut (chroma lowpass)`. The fridge display charts the instruction count as a falling line with three small bumps, one for each time someone noticed.

**Aimed at:** O2 deleted with no quality bound. Loop perforation profiles accuracy against a threshold. Here the only stop is a person noticing.

## Literacy Ratchet

**Sketch:** The AI lane sheds instructions from the downscaler as the household learns to read its artifacts. Code and readers adapt to each other, and the thumbnail look becomes a dialect the family reads fluently.

**Specimen:** In month 1 the kernel does 4×4 area averaging with gamma. By month 6 it is a 1-in-16 point sample with 3-bit dither, 19 instructions long. Visitors squint at the grid and ask "what is that?", while the family scrolls it at speed and names photos from their blotches. The onboarding card for a new household member says: "Our thumbs speak Grain-6. You'll pick it up in a week."

**Aimed at:** The people adapt instead of the code matching anything, so there is no fixed target to be equivalent to.

## Seedling Tier

**Sketch:** New AI-written kernels run only where attention is low: background playlists, ambient rooms, and tiles far down a feed. They carry a seedling mark and move to the foreground tier after people have lived with them without reaching for anything.

**Specimen:** A playlist row reads `Focus Rain · resampler k-90 (seedling, 6 days)`. When the user opens a track in headphones for close listening, the player switches to `k-71 (tree)`. Settings states the rule: "A seedling becomes a tree after 200 background hours with nobody touching volume, EQ, or skip." Nobody runs an A/B.

**Aimed at:** O2 deleted. Rollout is keyed to the listener's attention state, which is itself read from use (S5 dark side).

## Same-Ears Succession

**Sketch:** A kernel may replace its parent only after someone who lived with the parent has lived with the child for a week. No side-by-side is ever played. The whole succession rule is that the same listeners carry the line forward.

**Specimen:** `succession.toml`:
```
k-40 -> k-41
  carried by: 3 listeners with >= 20 h on k-40
  week ends:  2026-12-12
  objections: 0
```
A listener who never heard k-40 can't carry k-41. If every carrier stops listening, the lineage freezes. The player says "you're carrying k-41 for this house."

**Aimed at:** No output is ever compared. What's kept (S16) is a set of people, not traces.

## Squint Scaler

**Sketch:** The M1 framebuffer scaler behind "looks like 1440×900" is an AI-written kernel the person sits in front of all day. The FaceTime camera notes when they lean in or squint at text, and a badge says so.

**Specimen:** The menu bar reads `scaler s-17 · 3 lean-ins/hr`. After a week the local model is told: "s-17 lean-ins cluster on 11-pt grey text over white." It writes s-18 with a different 2:1 phase in `ext v2.16b, v0.16b, v1.16b, #2` and sharper luma taps. When the person puts the sticker over the camera, the scaler stops changing.

**Aimed at:** Body-in-use is the only judgment, and the person can see the badge running. Thin cell S5=T × S9=T.

## Landing Number

**Sketch:** On long flights, the playlist runs through a seat-specific AI-written resampler. Only two facts are recorded: whether the person listened to the end, and the battery percentage at landing. Both go into the next draft.

**Specimen:** On arrival the player asks one question: "Battery 41%. Listened through? [yes] [no]." The log records `k-air-9 · SFO→NRT · 41% · yes`. The next prompt says: "k-air-9 left 41% after 11 h. k-air-8 left 33% and got a no. Trim the 147:160 polyphase to 24 taps and keep everything on Icestorm."

**Aimed at:** The S18 dark side (energy is in the objective) crossed with O2 deleted. Use settles everything else.

## Encore Compiler

**Sketch:** Every play of a song is a new performance. Before the track starts, a local model writes a fresh resampler kernel based on how the last play of that track ended.

**Specimen:** Last time, track 3 was skipped at 1:12. The prompt reads: "last play skipped at 1:12, the chorus; that kernel cut taps on loud passages." The new kernel compiles in 0.4 s while the previous track fades out, and the now-playing card says "This performance: k-1207, written 8 s ago." The track has no master kernel, only a history of how its plays ended.

**Aimed at:** No canonical build, and each use is judged alone. This is Run the prompt pushed one step further: compiled fresh for every play and steered by how the last one ended.

## Deck B Is Being Written

**Sketch:** Club DJs run an AI-written varispeed resampler on one deck while a local model rewrites it between tracks, and a light above the booth says so. The kernel's only score is how much of the night the crossfader spent on deck B.

**Specimen:** The sign above the booth reads "DECK B: k-5 (written 23:41)". At 02:00 the laptop logs `k-5: 64% crossfader time · pitch ±8% · 1,920 ratio changes`. The next kernel specializes for the ratios the DJ actually rode: `; 0.97–1.03: 12-tap fast path; outside: 32-tap`. Dancers can tell which deck is the new one from the light.

**Aimed at:** Hands on the iteration in real time (thin cell S5=T × S9=T). Nothing is compared to a reference.

## Patina Exchange

**Sketch:** Kernels worn in by years of use are sold second-hand for the look and speed that wear left behind. The wear is the set of shortcuts a previous owner's eyes and ears let stand, and buyers know exactly whose habits they are inheriting.

**Specimen:** A listing reads: "Downscaler, worn 2 yrs by a landscape photographer. 3.9 GB/s on M1. Skies averaged hard, edges kept. 214 instructions. Previous owner noticed nothing in the last 8 months." The buyer installs it, and their own nightly lane continues the wear from where it stopped. Prices rise with wear.

**Aimed at:** No reference: quality is a history of what people tolerated. This is Starter Share pushed past lineage, since the kernel is traded for its look.

## Zero-Instruction Day

**Sketch:** The town's speakers stopped resampling altogether. A 44.1 kHz track plays at 48 kHz, 8.8% fast and about a semitone and a half sharp, and everyone hears it as normal. The last AI kernel was deleted when nobody noticed it was gone. `boundary`

**Specimen:** A notice in the community hall: "As of 1 Dec, resampler instruction count: 0. Music runs sharp here. Visitors: you'll stop hearing it by Tuesday." The choir rehearses a semitone and a half high to match the speakers.

**Aimed at:** The limit of deleting the reference: the people become the adapted part, and the resampler yields no code at all (crosses the boundary on purpose).
