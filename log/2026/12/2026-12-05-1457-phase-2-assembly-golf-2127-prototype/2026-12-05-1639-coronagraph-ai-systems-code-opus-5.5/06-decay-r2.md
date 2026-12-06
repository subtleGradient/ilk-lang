Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5|coronagraph: AI systems code]]

# Decay log, round 2 (spectroscopist)

All 56 round-2 glimpses from three lanes (role-reversal 19, zoom 17, wide-field 20) are placed in `sky-r2.toml`. The sky now has 20 slices: S19 and S20 were added this round (see New slices), and every star and glimpse is placed on them. Distances and nearest stars below come from [`05-darkness-r2.md`](05-darkness-r2.md), the output of `darkness.py --top 20` on that sky. Glimpses that S19 or S20 split from their neighbors sat at distance 0 on the old 18 slices; their reasons say so.

**Tally (56):** 36 satellites · 4 halos · 3 ghosts · 3 hot pixels (1 hallway) · 2 new slices · 7 candidates · 1 stacked candidate. 23 carry the echo flag.

**How prior art was checked.** The web search tool returned HTTP 402 again, so every prior-art call below comes from memory of published systems and papers, not from a fresh search. Verify a citation before the ranker leans on it, especially ZPAQ's JIT, Oodle's space-speed tradeoff, Suh et al. 2003, Levitt 1971, and IEC 61508's proven-in-use route.

**Same weights.** All three observers are one model lineage. Every stack below is "same weights" evidence first.

**Embers.** Role Reversal was handed the round-1 residue list. About 12 embers were relit there, and 10 of them decayed straight back into the round-1 glimpse they came from (marked "echo"). Zoom and wide-field got no embers, so their echoes are unprompted re-findings.

## Classification table

Classes: satellite = it already exists; halo = a near copy of a masked star; ghost = house glare; hot pixel = ludicrous; hallway = it crossed the unit's boundary; new slice = the slices were missing a dimension; candidate = still dark after the check. "Echo" flags a re-find of a round-1 glimpse. "Whole glimpse" in the Residue column marks a candidate. Stack letters L, M, and N are new this round; B, D, and K are round-1 stacks that were found again.

| # | Glimpse | Distance | Nearest | Class | Stack | Reason | Residue |
|---|---|---|---|---|---|---|---|
| 1 | role-reversal: Reader-Worn Archive | 2 | Copy-and-patch stencils (+3) | satellite, echo | — | Oodle's Kraken and Leviathan encoders already price every parse with a per-platform decode-time model (the space-speed tradeoff). Freezing the decoder and editing the data is the Hymn Loop ember, and relaying out around live use echoes Tide Layout. | Re-parsing the user's own files each night from that machine's sampled decode counters, so the archive wears to its reader. |
| 2 | role-reversal: Blocks That Write Themselves | 1 | JIT and tiered runtime specialization | satellite | — | Compiled sprites (1990s games turned bitmaps into straight-line store code) already make the data the program, and background JIT threads already compile on one core for another. It sat at distance 0 to JIT until S20 split them. | The little core compiles each block for the big core, and hot blocks stay in a code cache keyed by block hash. |
| 3 | role-reversal: Found Decoder | 3 | r1 empty-cell: Reference Derby (+1) | candidate | — | Decoder-first design exists (Oodle fixes a fast decoder, then writes optimal parsers for it), and so does compression by inverting a fixed generator (GAN-inversion codecs). A search-found branch-free loop chosen for speed and surjectivity, whose format is named only afterward, is unclaimed. It needs a corpus term in the fitness, since memcpy is also fast and surjective. | whole glimpse |
| 4 | role-reversal: Downhill from memcpy | 0 | r1 empty-cell: Reference Derby (+1) | satellite | N | Massalin's superoptimizer enumerates cheapest-first and keeps the first correct program, and CEGIS returns one counterexample at a time; adding the smallest fix per failure is TDD's step rule. Distance 0 to Reference Derby because no slice records the direction of the walk (see New slices). | memcpy, the roofline, as candidate zero, and the reference as a stingy teacher that only names the first wrong byte. |
| 5 | role-reversal: Bulls and Cows Against the Champion | 1.5 | r1 rorys-six: Explain-or-Delete | candidate | — | Clean-room reimplementation hides the original from the implementer, but shipping only a person's reconstruction, scored by bulls and cows against a sealed machine champion that is then deleted unread, is unclaimed. It relights the ember "Losers are not oracles", reversed. | whole glimpse |
| 6 | role-reversal: Surprise Sieve | 1 | r1 rorys-six: Glance Reward (+2) | new slice (S19); satellite, echo | cluster: S19 | At distance 0 to Glance Reward on 18 slices, though the roles are reversed: people draft and the model filters. S19 now records that. The filter itself is novelty search (Lehman & Stanley 2011) using the naturalness-of-software surprisal (Hindle 2012) that decayed Boredom Gradient. | A room of people as the bulk generator, with the model's own perplexity keeping only what it couldn't have written. |
| 7 | role-reversal: Parse Bee | 3 | r1 rorys-six: Glance Reward (+2) | satellite | cluster: S19 | Foldit distilled players' hand strategies into Rosetta's algorithm (Khatib et al. 2011), and pricing parses by decode cost is Oodle's space-speed tradeoff. | Hand parses ranked by cycles through the frozen decoder, not by size, and a printed slip naming which matches cost the cycles. |
| 8 | role-reversal: Pencil Decode | 1 | Hardware-aware algorithm redesign (+1) | hot pixel | — | A person's hesitation measures how hard a rule is to recall, not how unpredictable its branch is on the M1. It profiles the spec's prose, not the machine. | Listing a format's data-dependent decisions before any code exists, and making those branch-free first. |
| 9 | role-reversal: Copy-Typist's Gate | 1 | r1 distant-organ: Shed and Pen (+3) | halo, echo | M | Glance Reward with the latency moved from approving a diff to retyping one line; refactoring for legibility under a no-slower rule is Boredom Gradient's residue. | Retyping as forced review, with hesitation pinned to a single line. |
| 10 | role-reversal: Testimony-Only Author | 0 | LLM-driven evolutionary search (+7) | halo | L | An agentic kernel benchmark loop with the author's own previous code withheld; no slice separates them. | A counter readout plus one correctness bit as the entire prompt. |
| 11 | role-reversal: Committer: thermalmonitord | 2 | r1 fish-water-flip: Tide Layout | satellite, echo | D (echo) | A feedback controller turning knobs to hold a power target is PowerDial and Green (spot 1). Auto-revert when a counter-reading reason fails is Expiring Reasons, and bots with commit rights are Renovate and Dependabot. | An `expires-if:` clause written, and later reverted, by a sensor rather than a person. |
| 12 | role-reversal: The Dictionary Brings Its Own Loop | 1 | Polyhedral loop optimization (+2) | new slice (S20); satellite, echo | — | At distance 0 to the all-heads stars on 18 slices. ZPAQ archives already carry their own decompressor as ZPAQL bytecode, which libzpaq can JIT to x86, and self-extracting archives ship the decoder in the file. The kernel stored in the model file was Kernel Layer's ember. | One train command that fits both the dictionary and a loop specialized to its offset and length statistics, with a generic fallback when the CPU id differs. |
| 13 | role-reversal: The Constants Desk | 2 | r1 distant-organ: Shed and Pen (+3) | satellite, echo | cluster: S19 | Live-tweakable constants re-timed on every change are a game-dev staple and the subject of Bret Victor's "Inventing on Principle" (2012). Sketching with the roles swapped is still sketching, and the immediates-only partner is The Feed Partner. | Format-fixed constants (15, 255, MINMATCH) shown as locked, so only true tunables are holes. |
| 14 | role-reversal: Paged Mutator | 1 | r1 distant-organ: Shed and Pen (+3) | satellite, echo | cluster: S19 | People as mutation operators are the human-based genetic algorithm (Kosorukoff 2001), and allocating calls by survival rate is adaptive operator selection (Fialho et al. 2010). Neglect raising temperature was Kernel Tamagotchi's residue. | A survival table in which "page:human" competes with "swap" and "model-rewrite" for its share of the next generation. |
| 15 | role-reversal: Human Drafter | 2 | Hardware-aware algorithm redesign (+5) | halo, echo | cluster: S19 | Eval Bar's per-move cycle verdict on typed assembly, hardened into accept or bounce. Accepted-prefix scoring is Prefix-Merge Review's residue. | Mean accepted prefix per day as the human-model pair's number. |
| 16 | role-reversal: Human Assembler Desk | 3 | Roofline-first targeting (+1) | satellite | cluster: S19 | Hand assembly from opcode cards is how early and hobbyist 6502 code was written, and stage0's hex0 is still hand-encoded. A byte cap is demoscene practice. | The encoder's afternoon as the code-size budget: "budget today: 60 instructions. Make it fit." |
| 17 | role-reversal: Hardware-Named Mnemonics | 1 | r1 rorys-six: Grammar Fitted to the Drafter | halo, echo | — | Spec-derived namespaced syntax fed by measured classes instead of XED data. Measured port and latency classes come from uops.info, PMEvo (Ritter & Hack 2020), and llvm-exegesis, and quarantine on a failed probe is Cited Silicon. | Instructions the chip can't tell apart share one name, so the notation merges what the silicon merges. |
| 18 | role-reversal: Work Orders from the Model | 1 | r1 distant-organ: Shed and Pen (+3) | satellite | cluster: S19 | Optimization advisors already hand people short work orders (clang's -Rpass-missed remarks, Intel Advisor, Arm Performance Advisor), and suggestion acceptance rate is standard telemetry (Tab-to-Mismatch). | A model too weak to write the code, scored only by the share of its orders that people accept. |
| 19 | role-reversal: Cost Portrait | 0.5 | r1 fish-water-flip: Whiteboard Repo | satellite, echo | — | Data-centric profiling attributes cost to data objects (HPCToolkit), and per-pixel bit-cost maps are routine in codec work. Review by diffing two images is Whiteboard Repo's residue. | The workload's own content as the review surface, and circling a region as the work order. |
| 20 | zoom: Rumor of a Faster Neighbor | 2 | r1 distant-organ: Starter Share | stacked candidate | L | Crowd-tuning across phones exists (Fursin's cTuning and Collective Knowledge), but it shares the winning flags or code. Gossip that carries only a claimed number, which a device may retell only after its own model re-achieves it, is unclaimed. | whole glimpse |
| 21 | zoom: Moon Lap | 1 | Empirical autotuning (+2) | satellite | cluster: S11×S12 | An island-model GA with ring migration, run on idle volunteer fleets (BOINC) and scheduled to follow the night (follow-the-moon scheduling). | A variant ships only after surviving every fleet's own daytime workload in one 24-hour lap. |
| 22 | zoom: Hand-Me-Down Forecast | 1 | Plural-mind role table | satellite | cluster: S11×S12 | Hardware makers seed early units to software makers so builds are ready at launch, and OEM imaging pre-stages per-SKU builds. | The second-hand lease-return market as the forecast of tomorrow's fleet. |
| 23 | zoom: Last Rites Bench | 2 | Empirical autotuning (+5) | candidate | cluster: S11×S12 | Device farms (Firebase Test Lab, AWS Device Farm) and recyclers' diagnostic harnesses exist. Timing code once on every long-tail SKU on the recycler's conveyor before it is shredded, and pulling a variant fleet-wide on one mismatch, is unclaimed. | whole glimpse |
| 24 | zoom: Sortition Bench | 4 | Plural-mind role table (+4) | satellite, echo | D (echo) | Crowdtesting platforms (Applause, formerly uTest) already recruit testers by device model; a draw by lot changes only the selection. | A palm on the keyboard deck as a signed heat verdict. |
| 25 | zoom: Call-In Bench | 2 | r1 distant-organ: Grade Rules over the Size Chart | satellite | cluster: S11×S12 | Programs went out over broadcast radio in the 1980s (BASICODE), and listeners phoning in results is a call-in show. The spoken edit is voice-control glare. | A per-SKU build table assembled live from listener reports. |
| 26 | zoom: Bezel Stickers | 3 | r1 distant-organ: Starter Share (+3) | satellite, echo | B (echo) | Programs printed as scannable strips (Cauzin Softstrip in 1980s magazines), and per-machine tuning that lives with the machine (FFTW wisdom, ATLAS install-time tuning). | The binary survives nightly reimaging because it lives on the hardware, and the sticker strip is that machine's history. |
| 27 | zoom: Bucket Brigade Filter | 4 | r1 empty-cell: Histogram-First Casting | hot pixel | — | One radio hop costs far more than the whole nine-instruction filter on one core, so the split can't be fast. Chaining stages across devices is NFV service function chaining. | A per-hop contract (declared inputs, next-or-drop outputs, a µs budget) under which each owner rewrites only their own instructions. |
| 28 | zoom: Dialect Builds | 0.5 | ULP-tiered math built-ins | satellite | cluster: S11×S12 | Per-deployment PGO on the local workload, and per-tenant automatic tuning of database engines (Azure SQL automatic tuning). | Geography as a specialization axis, and binaries that carry a place name. |
| 29 | zoom: Bell-Schedule Compiler | 4 | Plural-mind role table (+4) | satellite, echo | D (echo) | Crowd workflows that split work into staged human passes (CrowdForge 2011, Soylent 2010), laid over a CI pipeline. | Children's hand-drawn packet paths as an oracle that flags the code when a drawing disagrees. |
| 30 | zoom: Slowest-Seat Veto | 1.5 | ULP-tiered math built-ins | satellite | cluster: S11×S12 | Minimum-spec regression gates exist (Chromium perf bots on low-end Android, game min-spec targets), and a Pareto rule over a fleet is standard. | A real owner holds the veto and the seat passes on automatically: "Find the version that helps everyone above the seat without costing the seat a cycle." |
| 31 | zoom: Recess Chaos Bench | 5 | Empirical autotuning (+11) | satellite, echo | D (echo) | Chaos engineering (Netflix Chaos Monkey) plus sustained testing under throttling and contention; burst versus soak was Fanless Soak Tournament. | The p01 under abuse as the score, and the rubric "Make it slow. Don't break the screen." |
| 32 | zoom: Laundromat Hotspot | 1 | r1 distant-organ: Starter Share | satellite, echo | B (echo) | Traffic-aware firewall rule reordering (Hamed & Al-Shaer 2006) and profile-guided classifier reordering on live traffic. | Same-model hotspots in different cities swapping builds weekly. |
| 33 | zoom: Cross-Family Phrasebook | 3 | Empirical autotuning (+5) | candidate, echo | — | Superinstructions are old (Proebsting 1995; Ertl & Gregg's vmgen), and compiler defaults are tuned across platforms. Admitting a fused phrase only when owners on five unrelated chip families each report it faster, and never shipping a per-machine build, is unclaimed. It echoes Specialization Sunset's residue (the generic path as incumbent). | whole glimpse |
| 34 | zoom: Serial-Number Draft | 2 | Empirical autotuning (+5) | satellite, echo | B (echo) | Per-install diversified binaries are the multicompiler (Franz 2010), and the deployed fleet as a search population is fleet-scale bandit or A/B experimentation. | Anyone can recreate a stranger's variant from the serial sticker under their laptop. |
| 35 | zoom: Sister-City Kernels | 0.5 | ULP-tiered math built-ins | satellite | cluster: S11×S12 | Porting studios write for platforms they don't use day to day and are judged by that platform's users and certification; cross-compiling for hardware you don't own is routine. | Pairing institutions by maximal fleet dissimilarity: "Neither system has ever run its own sorter." |
| 36 | zoom: Opcode Allotments | 1.5 | ULP-tiered math built-ins | satellite, echo | K (echo) | Per-handler ownership is CODEOWNERS at opcode grain, and an interpreter assembled from the best handler per ISA is function multiversioning plus per-arch VM handlers (LuaJIT). | A plot lost to the waitlist after a fallow season, with a generic C handler standing in. |
| 37 | wide-field: Open Kitchen Kernels | 3 | Plural-mind role table (+6) | satellite | cluster: no reference | Public taste steering evolving media is DarwinTunes (MacCallum et al. 2012) and Electric Sheep (Draves 1999), and code shown to the room while it runs is algorave live coding. | Send-back as the only verdict, with no original track ever played for comparison. |
| 38 | wide-field: Pinch Means No | 2 | Self-rewriting binary (+5) | satellite, echo | M | Online controlled experiments with implicit-feedback metrics (Kohavi et al.); implicit human reaction as reward was Glance Reward. | A glyph on every tile naming the kernel that made it. |
| 39 | wide-field: Find-Time Downscaler | 2 | Self-rewriting binary (+5) | satellite | M | Thumbnails judged by visual search time are Suh, Ling, Bederson & Jacobs (UIST 2003), and saliency-aware thumbnails are standard. | A picker header declaring "tuned for finding", and a look its users named. |
| 40 | wide-field: What-Count | 2 | Self-rewriting binary (+5) | candidate | M | Call-quality surveys and model-based speech-quality scores exist. Counting conversational repairs ("sorry, what?") with on-device speech recognition, shown to both ends, as the only fitness for an AI-written resampler is unclaimed. | whole glimpse |
| 41 | wide-field: Kernel Film Stocks | 1 | LLMs trained on compiler IR and assembly | satellite | cluster: no reference | Film simulations (Fujifilm) and JPEG-only shooting that discards the raw already make the processing the photo. | An EXIF `DevelopedBy:` naming the AI kernel, with the original destroyed so no reference can exist. |
| 42 | wide-field: Sitter's Kernel | 3 | Plural-mind role table (+6) | ghost | cluster: no reference | "Personalized" glare; per-face processing exists (face-aware ISP tuning such as Google's Real Tone, per-person retouch presets). | The person pictured, not the user, judges the kernel that renders them. |
| 43 | wide-field: Artist's Resampling Rider | 1 | r1 distant-organ: The Feed Partner | satellite | cluster: no reference | Rights-expression metadata that tells players what they may do (ODRL) and authenticated playback chains (MQA) already carry the maker's terms in the file. | Kernels credentialed by days of listening, and an artist's dashboard of which kernels touched the record. |
| 44 | wide-field: Audience Clause | 3 | r1 empty-cell: Histogram-First Casting (+3) | satellite | cluster: no reference | Run the prompt (catalog), plus viewing-condition tuning that already exists as x264's --tune presets and VMAF's phone model. | A grammar with nowhere to write a postcondition: "The grammar has no `expect:` field." |
| 45 | wide-field: Hours-on-the-Line Assembly | 2 | r1 fish-water-flip: Session-Grown Kernel | candidate, echo | K (echo) | "Proven in use" arguments count operating hours for whole components (IEC 61508), and code-age maps exist (CodeScene). Per-line hours of lived use that ration an AI's edit rights line by line are unclaimed. | whole glimpse |
| 46 | wide-field: Grievance Book | 3 | Ask the chatbot to rewrite the loop (+2) | satellite | cluster: no reference | Issue trackers in which only the reporter verifies the fix (Bugzilla's VERIFIED state), plus per-user canary builds. | Grievances fade when their writer stops using the player, and none ever becomes a test: an anti-ratchet. |
| 47 | wide-field: Kernel Diet | 2 | Self-rewriting binary (+5) | satellite | N | An up-down psychophysical staircase (Levitt 1971) driving loop perforation (spot 1): step down until someone detects it, then step back once. | Instruction count on a bathroom-scale display, with the household as the detector. |
| 48 | wide-field: Literacy Ratchet | 3 | Self-rewriting binary (+5) | satellite | cluster: no reference | Palm's Graffiti changed users' handwriting so the recognizer could stay simple; co-adaptive interfaces are an HCI staple. | The kernel sheds instructions only as fast as its readers learn: "Our thumbs speak Grain-6." |
| 49 | wide-field: Seedling Tier | 1 | Self-rewriting binary (+1) | satellite | cluster: no reference | Staged rollouts and dark launches, keyed to attention the way background-tab throttling and foveated rendering already lower quality where nobody is looking. | Promotion after untouched background hours, with any touch of volume, EQ, or skip counted as an objection. |
| 50 | wide-field: Same-Ears Succession | 3 | r1 fish-water-flip: Session-Grown Kernel (+2) | candidate, echo | B (echo) | Trained sensory panels and longitudinal within-subject studies exist. A succession rule in which only listeners who lived with the parent may carry the child, and the lineage freezes when they leave, is unclaimed. The carriers' memory is a reference in costume. | whole glimpse |
| 51 | wide-field: Squint Scaler | 2 | Self-rewriting binary (+5) | ghost | M | "Adaptive, learns from you" glare; camera-watched displays exist (Samsung Smart Stay, text resized by viewing distance). | A sticker over the camera that freezes the kernel: consent you can touch. |
| 52 | wide-field: Landing Number | 3 | Self-rewriting binary (+5) | satellite, echo | M; D (echo) | Energy-quality runtime knobs (Green, PowerDial; spot 1) with a one-question survey as the quality signal. | Battery left at landing as the only energy reading. |
| 53 | wide-field: Encore Compiler | 2 | r1 fish-water-flip: Session-Grown Kernel | satellite | M | Run the prompt recompiled per play; per-play generative music (Eno's Reflection, 2017) already makes every play a new performance. | The track has no master kernel, only a history of how its plays ended. |
| 54 | wide-field: Deck B Is Being Written | 2 | Self-rewriting binary (+5) | satellite | M | Value profiling (Calder et al. 1997) specializes for the ranges actually used, and crossfader share is an implicit A/B metric. | A light above the booth so dancers know which deck is new. |
| 55 | wide-field: Patina Exchange | 2 | r1 fish-water-flip: Session-Grown Kernel (+2) | ghost, echo | B (echo) | "A marketplace for X" glare over Starter Share; preset markets (Lightroom presets) already sell a look. | Wear as the set of shortcuts a previous owner's eyes let stand. |
| 56 | wide-field: Zero-Instruction Day | 2.5 | Strike where incumbent kernels are young (+1) | hot pixel (hallway) | — | No code runs, by its own boundary label; playing 44.1 kHz audio at 48 kHz is the classic sample-rate mismatch. | The people as the adapted part: the choir rehearses sharp. |

## Stacks

A stack needs two or more lanes that reached the same core through different filters and different aims. The aims, from the lane request files: role-reversal reversed who generates and who judges (LZ4/zstd on the M1); zoom aimed at S11=T × S12=T with real strangers and their mixed machines (packet filter or SQLite operator); wide-field deleted O2 and put nothing back (resampler or downscaler on the M1).

| Stack | Core idea | Members (lane: aim) | Verdict |
|---|---|---|---|
| L | Only the number travels. The author receives performance testimony, never code, and rebuilds the code from it. | role-reversal: Testimony-Only Author (aim: hardware counters as author) · zoom: Rumor of a Faster Neighbor (aim: S11=T × S12=T) | **stacked candidate** (Rumor). Testimony-Only is a halo member, like the license in round 1's stack K. |
| M | Behavioral exhaust is the fitness: an unconscious human reaction (typing slowdown, pinch, squint, "sorry, what?", crossfader, skip, battery at landing) is the only score for AI-written code. | role-reversal: Copy-Typist's Gate (aim: keystroke timing as author) · wide-field: Pinch Means No, Find-Time Downscaler, What-Count, Squint Scaler, Landing Number, Encore Compiler, Deck B Is Being Written (aim: delete O2) | Stack on satellites (implicit-feedback online experiments). This is an **attractor**: round 1's Glance Reward found it first, so three lanes over two rounds have landed here. What-Count is the one candidate inside it. Role reversal's aim named keystroke timing, so part of this convergence was planted. |
| N | Walk one way along the speed-correctness line and stop at the first crossing. | role-reversal: Downhill from memcpy (starts fast and wrong, adds correctness) · wide-field: Kernel Diet (starts correct, cuts until someone notices) | Stack on satellites (Massalin's cost-ordered enumeration; Levitt's staircase). They mirror each other: one walks up from the fast side, the other down from the correct side. Round 1's One Cycle and Done is a cousin. |
| B (r1) | A living lineage per unit, carried by the unit or by its people. | zoom: Bezel Stickers, Serial-Number Draft, Laundromat Hotspot · wide-field: Patina Exchange, Same-Ears Succession | **Attractor**, re-found by two lanes that had no embers. Same-Ears Succession is the only new light: people carry the lineage, not traces. |
| D (r1) | Heat or energy is in the objective. | role-reversal: Committer: thermalmonitord (relit ember) · zoom: Sortition Bench, Recess Chaos Bench, Bell-Schedule Compiler · wide-field: Landing Number | **Attractor** on satellites. Round 1 suspected the fanless-Air test-bed caused it, but zoom re-found it on Chromebooks and wide-field on a plane, so the pull is the observers', not the laptop's. |
| K (r1) | A per-instruction record decides what may change. | zoom: Opcode Allotments · wide-field: Hours-on-the-Line Assembly | Attractor. Hours-on-the-Line is a candidate; Opcode Allotments is a satellite. |

These convergences came from shared aims, so they're clusters, not stacks:

- **S19 tails (role-reversal).** The lane was aimed at "people generate, the machine judges", and 11 of its 19 glimpses landed there (Surprise Sieve, Parse Bee, Constants Desk, Paged Mutator, Human Drafter, Human Assembler Desk, Work Orders, and others). Most decayed into known human-computation practice: the human-based genetic algorithm, Foldit, hand assembly, and optimization advisors.
- **S11=T × S12=T (zoom).** All 17 glimpses sit in the aimed cell. Two sub-clusters formed: long-tail SKU coverage (Last Rites Bench, Hand-Me-Down Forecast, Sortition Bench), and an institution's calendar used as the pipeline (Moon Lap, Bell-Schedule Compiler, Call-In Bench, Opcode Allotments).
- **No reference (wide-field).** All 20 glimpses are on S2 tails, and 6 share one identical placement string (S2, S4, S5, S9, and S15 tails). Stack M is the cross-lane part of this cluster.

## Candidates

They're ordered by darkness, not value: distance, then rare sides, then surprising cells, then stacking. Stacked candidates go to the top of their darkness tier. Each Sketch and Specimen is copied verbatim from its lane file. Discount the S19 rare-side credit on Found Decoder and Bulls and Cows: S19's tails are thin because no surveyor looked there, not because the region is empty (see Instrument notes).

### 1. role-reversal: Found Decoder

*candidate · distance 3 · nearest r1 empty-cell: Reference Derby (+1) · rare sides S13, S19 · cells 4*

**Sketch:** A search on the M1 finds the fastest 48-instruction branch-free loop that maps random input bytes onto every possible 64-byte output window. Only afterwards do people and a local model write an encoder that finds the input bytes that make that loop print your file.

**Specimen:**
```
found/0007.S   38 GB/s on random input · surjective onto 64B windows: yes
encoder (beam search, qwen-coder, day 3): enwik8 -> 41% of original via 0007
standup: "0007 turns out to be an LZ with a 2-slot offset cache and XOR'd literals. Nobody designed that."
```

### 2. zoom: Cross-Family Phrasebook

*candidate · distance 3 · nearest Empirical autotuning (+5) · rare sides S13 · cells 1*

**Sketch:** The SQLite operator stays a plain, generic bytecode interpreter everywhere. Strangers propose fused "phrases" that run fast on their own machines, but a phrase enters the shared phrasebook only when owners of at least five unrelated chip families each report it faster.

**Specimen:**
```
phrase  Column+Ne+Next  "scan-filter-step"
  Cortex-A53 (phone, Lagos) · Zen 2 (library, Gent) · Ivy Bridge (donated, Ohio)
  Apple M1 (student, Seoul) · Celeron N4020 (Chromebook, Moab)   5/5 ✔ admitted
phrase  Column+Column+Lt                                        2/5 → stays local
```
The phrasebook ships as one file, and no device ever runs a binary specialized to itself.

### 3. wide-field: Same-Ears Succession

*candidate, stack B (echo) · distance 3 · nearest r1 fish-water-flip: Session-Grown Kernel (+2) · rare sides — · cells 1*

**Sketch:** A kernel may replace its parent only after someone who lived with the parent has lived with the child for a week. No side-by-side is ever played. The whole succession rule is that the same listeners carry the line forward.

**Specimen:** `succession.toml`:
```
k-40 -> k-41
  carried by: 3 listeners with >= 20 h on k-40
  week ends:  2026-12-12
  objections: 0
```
A listener who never heard k-40 can't carry k-41. If every carrier stops listening, the lineage freezes. The player says "you're carrying k-41 for this house."

### 4. zoom: Rumor of a Faster Neighbor

*stacked candidate, stack L · distance 2 · nearest r1 distant-organ: Starter Share · rare sides — · cells 0*

**Sketch:** Devices that meet on the same LAN or over Bluetooth trade only claims, such as "on a Cortex-A53, `tcp dst port 443` filters at 41 ns/packet", and never code. Each device's local model has to rediscover a variant that meets the rumored number on its own chip before the device may repeat the rumor.

**Specimen:**
```
heard   a53 · filter "tcp dst port 443" · 41ns/pkt · heard-from 3 · age 6d
local   a53 (Moto G5, Lakeview Library lobby) · best 58ns · chasing
retold  a53 · 40ns/pkt · heard-from 4 · age 0d      ← only after local beat it
```
A rumor that nobody re-achieves within 30 days dies quietly. A rumor re-achieved on five unrelated owners' phones becomes "folk truth" and is printed in the next library newsletter, next to the knitting circle schedule.

### 5. wide-field: Hours-on-the-Line Assembly

*candidate, stack K (echo) · distance 2 · nearest r1 fish-water-flip: Session-Grown Kernel · rare sides — · cells 1*

**Sketch:** Every instruction line in the house resampler carries the number of listening hours it has survived since it was written. The AI lane may rewrite a line only in inverse proportion to those hours.

**Specimen:**
```
ld1   {v0.4s-v3.4s}, [x1], #64     ; 18,204 h
fmla  v8.4s, v0.4s, v20.s[0]        ; 18,204 h
fmla  v8.4s, v1.4s, v20.s[1]        ;     41 h  <- new Tue, rewritable
st1   {v8.4s}, [x0], #16            ;  9,770 h
```
Tonight's edit budget lets the model change lines under 500 h freely. Lines over 10,000 h need a person's yes. The hours come from players reporting "this line ran while someone was listening." Nothing is ever compared.

### 6. wide-field: What-Count

*candidate, stack M · distance 2 · nearest Self-rewriting binary (+5) · rare sides — · cells 1*

**Sketch:** A local model rewrites the voice-call resampler (16 kHz mic ↔ 48 kHz device) between calls. Its only score is how often anyone on the call says "sorry, what?" On-device speech recognition counts these, and the count is shown on the call screen to both ends.

**Specimen:** The call footer reads `resampler r-208 · whats this call: 0`. After a train call with two "come again?"s, the menu bar shows `r-208: 2 whats in 31 min`. The next draft prompt to the 14B model says: "r-208 got 2 whats on a train. Fewer taps above 6 kHz were fine last week. Try a 10-tap polyphase on the 3:1 branch, NEON, ≤ 40 instructions in the inner loop."

### 7. zoom: Last Rites Bench

*candidate, cluster: S11×S12 · distance 2 · nearest Empirical autotuning (+5) · rare sides — · cells 0*

**Sketch:** At the e-waste depot, every phone and laptop on the conveyor gets clamped by a pogo-pin harness and booted into a tiny image for forty-five seconds. There it times the current SQLite operator population before it drops into the shredder bin, so rare SKUs that nobody tunes for leave their numbers behind.

**Specimen:** The belt clacks, a harness clamps, a green LED blinks forty-five times, and a thermal printer chatters:
```
SM-J320 (Exynos 3475, Cortex-A7 ×4) · serial ••••8812 · donor bin 7
merge_join v3a1  912µs · v3a4  655µs · v3b0  MISMATCH row 4,117 → quarantined
last words logged · 1 of 1 ever seen
```
That same afternoon, v3b0 is pulled from every Cortex-A7 build in the world.

### 8. role-reversal: Bulls and Cows Against the Champion

*candidate · distance 1.5 · nearest r1 rorys-six: Explain-or-Delete · rare sides S19 · cells 0*

**Sketch:** When the overnight search finds a zstd sequence-execution loop that nobody can explain, the loop is sealed. A person plays bulls and cows against it: they submit their own loop and get back only bulls (right instruction in the right slot) and cows (right instruction in the wrong slot). What ships is the human's reconstruction, once it matches the champion's speed.

**Specimen:**
```
guess 6: 41 instr · bulls 22 · cows 11 · 0.83x champion
guess 7: 40 instr · bulls 29 · cows  9 · 0.97x
guess 9: 40 instr · bulls 31 · cows  9 · 1.00x  -> ships as g9.S with all 9 guesses attached
champion.S: deleted unread
```

## Biases revealed

1. **Time × resource grid (r1 bias 1): broke by absence.** No glimpse drew a reservation table this round. That isn't a new non-text form, though. Only 3 of 56 glimpses leave linear text at all (S6 tails): Cost Portrait (the workload's own image), Call-In Bench (speech), and Bezel Stickers (a barcode on the machine). Once no lane was aimed at form, form stopped moving.
2. **AI proposes, human disposes (r1 bias 2): broken on purpose, persisting underneath.** Role Reversal put 11 glimpses on the new S19 tails, and zoom and wide-field added 5 more. Three things persisted.
   - The reversals landed on known human-computation practice: the human-based genetic algorithm, Foldit, crowdtesting, clean-room work, and hand assembly.
   - When the machine judges, it still judges only speed or correctness. Taste stayed human in all 20 wide-field glimpses.
   - The engine underneath is unchanged. In 36 of 56 glimpses a learned process authors the code (S15 tails), and 37 of 56 generate and then filter (S4 tails). A single local model writing whole kernels in a loop is the default, and no glimpse has the AI derive or prove code.
3. **Renegotiate, then re-pin (r1 bias 3): mutated.** Wide-field obeyed the letter: there's no hash, ε label, golden output, or vote in its 20 glimpses. But the reference came back in two costumes.
   - **A scalar of use.** In 7 wide-field glimpses (stack M), the reference became a pinch count, find time, "what" count, lean-ins, crossfader share, or battery at landing. O2 moved from "equal to an output" to "maximize one number read off people's behavior", which is O3's single benchmark scalar relocated into the user's day.
   - **Memory.** Same-Ears Succession and Grievance Book judge the child against what someone remembers of the parent.

   Only Literacy Ratchet and the hallway (Zero-Instruction Day) dropped every target, and both did it by changing the people instead of the code.
4. **One laptop, one model family (r1 bias 5): the test-bed half broke.** No glimpse targets LLM inference, and zoom ran on phones, Chromebooks, library PCs, and Atom boxes. But the M1 stayed the only machine in the two lanes told to use it, and every observer is again one model lineage.
5. **Parties are model weights (r1 bias 6): broken, with a new costume.** Zoom brought real strangers: libraries, schools, a recycler, a radio station, laundromats, sister cities, and households. Every one is a friendly civic volunteer, though. No vendor, competitor, regulator, attacker, or paid contractor appears, and the only adversaries are children at recess. The commons is always warm.
6. **New: notation and scope went quiet.** In a category that names "new syntaxes and notations", only 4 of 56 glimpses design a notation (S14 tails), and only 2 of 56 work at global scope (S8 tails). With no lane aimed at notation, the observers defaulted to process (who judges, who generates, where it runs) and left the program's form and scope alone.
7. **New: test-bed bleed, again.** LZ4's framing ("the compressed stream is a program for a copy machine") became the method five times: Blocks That Write Themselves, The Dictionary Brings Its Own Loop, Reader-Worn Archive, Parse Bee, and Found Decoder. Zoom turned each institution's calendar into the pipeline: the night in Moon Lap, class periods in Bell-Schedule Compiler, the weekly hour in Call-In Bench, and seasons in Opcode Allotments.

## New slices

Nine role-reversal glimpses sat at distance 0 on the 18 slices, and several were clearly different from their nearest stars. Two dimensions were missing. Both slices are added to `sky-r2.toml` before `[stars]`, and all 284 stars and 56 glimpses are placed on them.

| id | razor | heads (lit) | tails (dark) | Revealed by | Stars on tails | Glimpses on tails |
|---|---|---|---|---|---|---|
| S19 | who serves whom (O9, O13; r2 new) | the machine serves people: it drafts, searches, or measures, and a person or a person's rule decides | people serve the machine: a model, search, game, or the hardware sets the task; people generate, execute, fill in, or guess; the machine decides what is kept | Surprise Sieve (distance 0 to Glance Reward with the roles reversed); also Work Orders from the Model, Paged Mutator, Copy-Typist's Gate, and Pencil Decode, all at 0 before | 10: Zachtronics assembly games; Gate-up curricula; r1 Juggling the Loads, Calling the Tip, Truth of the Touch, Cadence Rule, Labanotation Score, Plainsong Runtime (the human oracles of round 1's medium lanes); r1 Explain-or-Delete; r1 Lemma Bounty Board | 16 (11 role-reversal, 3 zoom, 2 wide-field) |
| S20 | where the code lives (r2 new) | the code ships as its own artifact, apart from the data it processes | the code is carried inside, or compiled from, the particular data it processes: the archive, stream, or model file brings or becomes its own code | The Dictionary Brings Its Own Loop (distance 0 to the all-heads stars) and Blocks That Write Themselves (distance 0 to JIT) | 5: Learned systems components; r1 The Kernel Layer; r1 Format Descriptors, Not Kernels; r1 Sand Mandala Loader; r1 Conversation Fingerprint Bitmap | 2 |

No star or glimpse was left at `?` on either slice. Both slices are now the two least-visited dark sides (S20 at 2%, S19 at 4%, both "faint"). Four new surprising cells appear: S4=T × S19=T (empty, 2.7 expected), S8=T × S20=T (empty, 2.0), S2=T × S19=T (empty, 1.8), and S7=T × S20=T (empty, 1.2). The thinness is partly the instrument: no surveyor looked for either side. Treat it as a survey gap first and a dark region second.

**Named, not added.** Two more dimensions showed up but each split only one glimpse or none at distance 0, so they're recorded for the next sky rather than placed:

- **Direction of the walk.** Most stars start correct and get faster. Downhill from memcpy starts fast and wrong and adds correctness, and Superoptimization's cheapest-first enumeration already lives there. This would split Downhill (distance 0 to Reference Derby) from its neighbors, and pair it with Kernel Diet as mirror images.
- **Who judges.** Is the judge a check, a metric, or a reference, or the people the output acts on, in use? This would split wide-field's identical six-glimpse signature from Self-rewriting binary and Shed and Pen.

## Further regions and instrument notes

**Darkest regions for a further round:**

1. **S6=T × S11=T**: a non-text program form, fanned out to many ISAs, SKUs, or units. It's empty among the 284 stars (6.6 expected), the deepest empty cell on the chart. Only two satellites visited it this round (Call-In Bench, Bezel Stickers). Aim it with a filter that changes who reads the form, not one that says "make it visual".
2. **S2=T × S19=T**: people serve the machine while the behavior is renegotiated. Here the machine sets tasks for people whose judgments become the approximation, or the machine judges taste. It's empty among stars (1.8 expected), and only Literacy Ratchet and the hallway reached it. Bias 2 (the machine never judges taste) and bias 3 (re-pin to a scalar) both sit at its edge.
3. **S13 tails × S11 tails**: one generic artifact, kept general on purpose across a varied fleet. S13 is still dim (7%), and Cross-Family Phrasebook is its only candidate. S20 tails is also dark, but survey it before aiming. It likely holds TrueType hinting bytecode, PostScript and PDF, ZPAQ, compiled sprites, regex and query JIT, and eBPF, and a lane aimed there now would re-find them.

**Instrument problems that most limited this round:**

1. **Stale aim.** Zoom's target cell S11=T × S12=T already held 8 stars when the lane ran: 6 spot-survey standards stars (ULP-tiered math built-ins, Normative bit-exact basic operators, Statistical IDCT accuracy conformance, Conformance bitstream suites, Microscaling formats, Optimistic fraud-proof inference) plus Pilot Boards and Starter Share promoted from round 1. The aim came from the round-1 report, written before the spot surveys landed. That's why ULP-tiered math built-ins is the nearest star to four zoom glimpses. Re-run `darkness.py` after spot surveys and before writing aims.
2. **Embers fell back.** Of about 12 relit embers, 10 decayed into their source glimpse:
   - Committer → Expiring Reasons
   - Constants Desk → The Feed Partner
   - Human Drafter → Eval Bar
   - Hardware-Named Mnemonics → Cited Silicon
   - Cost Portrait → Whiteboard Repo
   - Copy-Typist's Gate → Glance Reward
   - Paged Mutator → Kernel Tamagotchi
   - The Dictionary Brings Its Own Loop → The Kernel Layer
   - Reader-Worn Archive → The Hymn Loop
   - Surprise Sieve → Boredom Gradient

   Only "Losers are not oracles" yielded a candidate (Bulls and Cows), and the hand-dealt-games ember became a hot pixel (Pencil Decode). Changing who the idea is built around wasn't enough when the ember already named its own mechanism. Hand on embers as constraints, not mechanisms.
3. **Blind slices.** The 18 slices couldn't see role direction or code-in-data, so nine role-reversal glimpses read as distance 0. S19 and S20 fix that, but their tails are thin by construction (10 and 5 stars). Their rare-side credit flatters Found Decoder, Bulls and Cows, Human Assembler Desk, and the whole S19 cluster.
4. **One-signature collapse.** Wide-field's aim pushed its glimpses into one placement: 6 share an identical string, and most of the rest differ by one slice. Distance can't rank within the cluster.
5. **Same weights and no search.** One model lineage wrote and checked everything, and prior art came from memory (HTTP 402).

## Favorite hot pixels

- **Bucket Brigade Filter:** nine BPF instructions split across three neighbors' phones on a radio mesh. "When the Okafors' phone dies, the brigade re-splits the nine instructions over two hops overnight."
- **Pencil Decode:** a stopwatch on four people with pencils, used as a branch profiler. "Step 'which repeat offset applies when LL=0?': median 14 s, 3 of 4 asked a neighbour."
- **Zero-Instruction Day** (hallway): "The choir rehearses a semitone and a half high to match the speakers."
- Honorable ghosts:
  - **Squint Scaler:** "When the person puts the sticker over the camera, the scaler stops changing."
  - **Patina Exchange:** "Previous owner noticed nothing in the last 8 months."
- Honorable satellite, **Human Assembler Desk:** `desk:   "budget today: 60 instructions. Make it fit."`

What the mask taught us: both rounds' hallways leave the unit the same way. Round 1's Plainsong Runtime and round 2's Zero-Instruction Day each make the people the runtime, or the part that adapts, and then no code runs.
