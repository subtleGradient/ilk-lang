Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5|coronagraph: ideation methods]]

# Decay log, round 1 (spectroscopist)

The r1 spectroscopist lane checked 115 glimpses from five observer lanes (fish-water-flip 24, empty-cell 26,
distant-organ 23, wrong-medium 18, rorys-six 24). Section-divider headings were skipped. Every glimpse is
placed on all 16 original slices in `sky.json` under `glimpses`, as `<lane>: <glimpse name>` (any `boundary`
tag is dropped from the key and kept in the table below). `darkness.py --top 20` output from that
placement is saved verbatim in [05-darkness-r1.md](05-darkness-r1.md). Two new slices (S17, S18) were then added
to `sky.json`, with every star and glimpse placed on them, and `darkness.py` reran cleanly (103 stars ·
18 slices · 115 glimpses). The column **d16→18** gives the nearest-star distance before and after the new slices.

Prior-art checks: the web-search tool returned HTTP 402, so the spectroscopist fetched a few public reference
pages directly (arXiv: QDHF; Wikipedia: cultural probes, perceptual mapping, molybdomancy, *I Am Sitting in a
Room*, positive deviance, *Alphabetical Africa*, participatory budgeting), using generic terms only. All other
citations come from memory and should be read as "nearest known neighbor", not as verified sources.

## Tally

| Class | fish-water-flip | empty-cell | distant-organ | wrong-medium | rorys-six | total |
|---|---|---|---|---|---|---|
| stacked candidate | 6 | 7 | 5 | 5 | 3 | 26 |
| candidate | 3 | 4 | 5 | 0 | 3 | 15 |
| new slice | 0 | 0 | 0 | 0 | 1 | 1 |
| satellite | 13 | 10 | 9 | 12 | 14 | 58 |
| satellite + new slice | 1 | 0 | 0 | 0 | 0 | 1 |
| halo | 1 | 4 | 3 | 0 | 1 | 9 |
| ghost | 0 | 0 | 0 | 0 | 2 | 2 |
| hot pixel | 0 | 1 | 1 | 1 | 0 | 3 |
| **all** | 24 | 26 | 23 | 18 | 24 | 115 |

41 of the 115 glimpses survive as candidates (26 of them stacked). That's high for a round 1, and it has a cause.
The mask's four surprising empty cells all involved S11 tails, which has only six stars, and the catalog
missed a whole bright region: service design, market research, and civic participation. Many glimpses
rediscovered that region; they are logged as satellites below. Darkness is not value.

## Classification table

Classes and stack letters are explained under **Stacks** below. A stack letter followed by `·` marks a sighting:
the glimpse touches the stack's core but is classed on its own merits. "Nearest" is the r1 (16-slice) nearest star;
stars with many `?` placements act as wildcards there (see Biases, item 8).

| # | Glimpse | d16→18 | Nearest (r1) | Class | Stack | Reason | Residue |
|---|---|---|---|---|---|---|---|
| 1 | fish-water-flip: The Eraser Holder | 2→3 | Synectics, Affinity diagram KJ (+1) | candidate |  | The person the idea is for erodes the brief one word per round while professionals generate. No star hands deletion to the beneficiary. | The brief shrinks to one word, or to nothing. |
| 2 | fish-water-flip: Mutiny Bell | 2→2 | Alien Eye, Role Reversal (+2) | satellite |  | Participants seizing the agenda is Open Space Technology (Owen 1985), or Nomic run inside a facilitated room. | The facilitator's seat moves by bell, one script line per ring. |
| 3 | fish-water-flip: Tenant Ballot on Method | 2→3 | Generate-N-and-cull, Six Thinking Hats (+6) | stacked candidate | C | Beneficiaries vote on which method the professionals may use, splitting process from content along O16. | Residents write their own methods onto the ballot. |
| 4 | fish-water-flip: Grandmother's Fix | 2→3 | Biomimicry, Affinity diagram KJ (+3) | satellite | H· | Growing from a community's existing workaround is positive deviance (Sternin) and the Lead-user method. | Nothing may replace the seed hack; every generation descends from it. |
| 5 | fish-water-flip: Ever-Open Question Wall | 3→4 | Chavruta and pilpul | candidate |  | Public chalk-prompt walls exist (Before I Die, 2011). A question that welds one surviving answer into itself each dawn doesn't. | The category grows out of its own answers. |
| 6 | fish-water-flip: Inherited Itch | 3→3 | Backcasting, Value engineering FAST (+3) | stacked candidate | G | A failed lineage is bequeathed with a duty to add one generation and name an heir. No star moves rejects to a new holder. | "May not begin another idea until…" |
| 7 | fish-water-flip: The Ideation Almanac | 2→2 | Incubation and hypnagogia, Bisociation and forced mashup (+19) | satellite | L | A prompt-a-day calendar, like the Inktober prompt lists or Oblique Strategies dealt by date. | Read aloud the same date's entry from 40 years ago. |
| 8 | fish-water-flip: Minute Zero | 2→2 | Generate-N-and-cull, First-principles teardown (+7) | satellite |  | The safety moment that opens every meeting in process industries, repurposed for ideation. | The 90-second minutes become the firm's oldest continuous document. |
| 9 | fish-water-flip: Provenance Lock | 1→1 | Biomimicry, Hackathon and jam (+1) | halo |  | A Dogme-style vow (Imposed constraint) whose rule happens to be fresh observation. | Every noun needs a citation to an observation timestamped today. |
| 10 | fish-water-flip: Breakage Walk | 2→2 | Hackathon and jam | satellite |  | Field testing to failure: dogfooding, guerrilla usability walks. | Write the candidate on the exact spot where it failed. |
| 11 | fish-water-flip: Blind Assay | 1→1 | Hackathon and jam | satellite |  | Random screening experiments (Baconian tables, high-throughput screening). | Tests are drawn by lot before any hypothesis exists. |
| 12 | fish-water-flip: Eavesdrop Completion | 0→1 | Biomimicry | satellite + new slice |  | Overheard-dialogue prompts are a standard writing exercise. d=0 came from Biomimicry's `?` wildcards, which prompted S18. | The method waits for an unbidden fragment (event trigger). |
| 13 | fish-water-flip: Anomaly Harvest | 1→2 | Biomimicry, Divinatory chance operations (+1) | stacked candidate | I | Seeds come only from readings nobody can explain. It matches the distant-organ residual cluster. | Sensors planted where the category isn't. |
| 14 | fish-water-flip: Hand-me-down Brief | 2→2 | Protected slack | candidate |  | Each recipient becomes the next brief-writer for a stranger: an ownerless, pay-it-forward chain of needs. | Receiving obliges you to ask. |
| 15 | fish-water-flip: Charter of Wants | 2→3 | Protected slack | satellite | C· | Participatory budgeting and petition-response systems already bind officials to residents' amendable text. | Licensed inventors are legally bound to file against the current article. |
| 16 | fish-water-flip: Keeper of the Week | 1→2 | Protected slack | stacked candidate | C | Authority over the rules of staff ideation rotates among care-home residents. | Each Keeper may keep or overturn the previous Keeper's rule. |
| 17 | fish-water-flip: Tide Line Ledger | 2→2 | Pareidolic methods | satellite | J | Outdoor exposure testing plus someone reading the marks: material divination. | A ledger kept since the harbour was founded; the sea co-authors. |
| 18 | fish-water-flip: Idea Orchard | 2→2 | Hackathon and jam | satellite |  | Long-term field experiments that are never concluded (Rothamsted classical experiments, 1843 onward). | "Replant: same plot, add a slug." |
| 19 | fish-water-flip: Lighthouse Clause | 2→2 | Biomimicry, Value engineering FAST | satellite |  | A naturalist's sit-spot journal (Gilbert White's Selborne) with a fixed closing clause. | Every entry must end with "therefore someone could…" |
| 20 | fish-water-flip: Shadow Day, Their Rules | 2→4 | Defamiliarization ostranenie | satellite |  | Shadowing and day-in-the-life immersion are design-thinking staples. | The beneficiary texts new rules in the middle of the day. |
| 21 | fish-water-flip: Kitchen Kit Returns | 2→2 | Hackathon and jam | satellite | K | Cultural probes (Gaver, Dunne & Pacenti 1999). | The inventors may only name what comes back. |
| 22 | fish-water-flip: Their Axes | 1→2 | Affinity diagram KJ | satellite | B | Perceptual-map gap analysis, with axes in users' own words (Kelly's repertory grid, 1955). | none beyond B |
| 23 | fish-water-flip: Drawer of Disappointments | 4→5 | Size-coding and golf contests | stacked candidate | A | The beneficiary's drawer of abandoned gadgets is the prior-art register, and the beneficiary rules "drawer" or "not drawer". | Novelty is measured against the user's own failures. |
| 24 | fish-water-flip: Last Complainer's Bench | 3→4 | Hackathon and jam, Design-thinking loop (+2) | stacked candidate | C | The latest complaint hands over the rulebook, and the complainer picks one real test. | A complaint is the event that transfers authority. |
| 25 | empty-cell: Floor Tape Parliament | 2→3 | Biomimicry, Affinity diagram KJ (+1) | satellite | B | Human-spectrogram floor lines plus perceptual-map gaps. | Anyone may peel up an axis and re-lay it mid-run. |
| 26 | empty-cell: Resident-Defined Distance | 2→3 | Hyperslice-jr greedy diversity | satellite |  | Quality Diversity through Human Feedback (Ding et al., ICML 2024) learns the diversity metric from human similarity calls. | The metric belongs to the beneficiaries, not to hired raters. |
| 27 | empty-cell: Settings Menu Constitution | 4→5 | Biomimicry, Hackathon and jam (+10) | candidate | B· | Stack B's user-drawn axes turned into standing law, where the only legal act is amending the product's dimensions. | Repeal an axis and the corner list is reissued. |
| 28 | empty-cell: Constellation Naming Night | 1→2 | Affinity diagram KJ | halo | B· | Residents cluster survey dots and name the clusters: an Affinity diagram (KJ) with naming. | Name the dark gaps between the constellations, too. |
| 29 | empty-cell: Metagame Cartographers | 3→4 | Hyperslice-jr greedy diversity | satellite | B | Community metagame maps already steer card design. | The designer may print only into the void the players marked. |
| 30 | empty-cell: Blindfold Ballroom (mirror quad A) | 1→1 | Biomimicry, Divinatory chance operations (+1) | halo |  | Bodily collisions serve as random stimuli (Random stimulus oracle), and overnight forgetting does the cull. | "Nothing; the room is bigger than the idea." |
| 31 | empty-cell: The Lent Glove | 2→3 | Biomimicry, Lead-user method (+2) | stacked candidate | H | For a season, one beneficiary's worn object is the whole brief, and the owner holds the rules and the recall. | Read the wear, not the person. |
| 32 | empty-cell: Complainant's Chavruta | 3→4 | Chavruta and pilpul | stacked candidate | C | Chavruta in which the text's living author rules which reading stands, and the ruling becomes the reading rule. | "Read every 'again' as memory." |
| 33 | empty-cell: The Monday Rule Kid | 2→3 | Biomimicry, Defamiliarization ostranenie | stacked candidate | C | The youngest stakeholder sets the weekly rule for how the team may answer. | One question, many rule regimes. |
| 34 | empty-cell: Single-Song Village | 3→4 | Value engineering FAST, Protected slack (+1) | satellite |  | Writing new verses to a known tune is contrafactum (the Contrafact sampling kitbash star), used here for civic proposals. | The choir, not the council, amends the meter. |
| 35 | empty-cell: One-Rule Household | 4→4 | Design-thinking loop, Jobs-to-be-Done (+2) | candidate |  | Rewrite one lived social rule; the ideas are the artifacts each rewrite makes necessary. | "Rule 7 repealed; the hook stays." |
| 36 | empty-cell: Lost-and-Found Flicker (mirror quad B) | 1→1 | Biomimicry, Defamiliarization ostranenie (+4) | halo |  | One-second object flashes used as random stimuli (Random stimulus oracle). | The idea tag travels with the object to its absent owner. |
| 37 | empty-cell: Lay Examiner's Office | 4→5 | Hackathon and jam, Hyperslice-jr greedy diversity | stacked candidate | A | Patients examine clinic proposals against their own registry of workarounds. Peer-to-Patent and patient-innovation registries are neighbors, not matches. | Examiners reclassify the registry so it points at the empty section. |
| 38 | empty-cell: The Already-Tried Shelf | 4→5 | Coronagraph, Fish-water Flip (+3) | stacked candidate | A | A physical census of every fix tried, whose slots the keepers define. | An empty slot must say what kind of nothing it is. |
| 39 | empty-cell: Herbarium of Hacks | 3→4 | Hyperslice-jr greedy diversity | stacked candidate | A | Farmer-curators identify agents' proposals to species. The Honey Bee Network catalogs grassroots fixes but doesn't screen outsiders. | "Genus Wire-bender has no species for water. Collect there." |
| 40 | empty-cell: Fest of the Zero Tags | 1→1 | Hyperslice-jr greedy diversity | satellite |  | Rarepair fic exchanges already cap eligible pairings by archive count. | Readers vote mid-fest on what counts as different, and the zero list is recounted. |
| 41 | empty-cell: Palate Fast (mirror quad C) | 1→1 | Chavruta and pilpul | hot pixel · hallway | F· | It calibrates a judge and generates nothing. The edge: moving the novelty baseline is judging, not generating. | Saturate the judge with X until X stops reading as new. |
| 42 | empty-cell: Users' Salvage Yard | 3→4 | Hackathon and jam | satellite | G· | Open-sourcing killed products to users (an abandonware commons). | The people who rebuild an item hold its naming rights. |
| 43 | empty-cell: Losers Legislate | 3→4 | Delphi method, Multi-agent debate swarm | candidate |  | Each voted-down proposal becomes binding law for the next round, drafted by its own author. | The rejects become the constitution. |
| 44 | empty-cell: Apology Archive | 3→3 | Biomimicry, Affinity diagram KJ (+1) | satellite | K | Complaint and voice-of-customer mining. | Annotate the institution's own apologies with what should have been offered. |
| 45 | empty-cell: Broke-Bring Night | 3→4 | Biomimicry, Hackathon and jam (+4) | satellite | K | Repair Café (2009), with redesign in place of repair. | The owner's veto keeps the beloved flaw ("I like the click"). |
| 46 | empty-cell: Binder of Abandoned House Rules | 3→3 | Hackathon and jam, Feynman's dozen problems | satellite | M | Fusing two shelved pieces is ordinary studio practice, as with two unfinished songs joined into one. | Play until the combination stops failing. |
| 47 | empty-cell: Stove Session (mirror quad D) | 1→1 | Alien Eye, Role Reversal (+3) | halo |  | A ban on burned ideas is the coronagraph mask (Decay-as-instrument), held in memory. | The mask is never read aloud, so you learn it only by hitting it. |
| 48 | empty-cell: Letter-as-Axes | 2→3 | Affinity diagram KJ | satellite | B | A repertory grid built from one person's own constructs. | The complainant picks which of their sentences count as axes. |
| 49 | empty-cell: Tenants' Atlas of Failed Fixes | 5→6 | Coronagraph, Fish-water Flip (+3) | stacked candidate | A | A failure census kept by the users over an explicit grid, which the tenants re-draw. It is the darkest glimpse of the round. | Re-grid when a failure doesn't fit. |
| 50 | empty-cell: Keeper by Defeat | 3→4 | Decay-as-instrument | candidate |  | The last person ruled "not novel" inherits the catalog and may reorganize one section of it. | The novelty reference is always run by its latest failure. |
| 51 | distant-organ: Blue Line Band | 1→1 | Llull combinatorial wheels, Divinatory chance operations (+2) | halo |  | Permutation by place notation is a Llull combinatorial wheel. | Each person follows only their own blue line, so nobody holds the whole. |
| 52 | distant-organ: Conductor's Single | 2→2 | Hyperslice-jr greedy diversity | candidate |  | The unit that has to be new is the whole path: one swap per row, and a falseness table built from the catalog forces a reroute. | Novelty of a trajectory, not of a point. |
| 53 | distant-organ: Counterparty Reconciliation | 2→2 | Lead-user method, Protected slack | satellite | I· | SERVQUAL gap analysis: diary studies set against a service blueprint. | Every unmatched item must be cleared to zero by an entry. |
| 54 | distant-organ: Suspense Account Clearing | 2→2 | Multi-agent debate swarm | stacked candidate | I | Every idea posts a balanced entry, and an unexplained imbalance must be cleared by inventing the entry that explains it. | Conservation as a forcing function. |
| 55 | distant-organ: Goodwill Carve-Out | 2→2 | Affinity diagram KJ | stacked candidate | I | Users value the whole, named features are subtracted, and new assets are carved out of the unexplained remainder. | "A witness to your aging" as a line item. |
| 56 | distant-organ: Unable Log | 4→5 | Biomimicry, Hackathon and jam (+4) | satellite | K | Feature-request triage with a mandatory workaround. | Every "unable" must carry an alternative. |
| 57 | distant-organ: Conflict Probe Vectoring | 1→1 | Hyperslice-jr greedy diversity | candidate |  | It projects each idea's drift over its next revisions and turns it before it loses separation from a star. Not cosmetic, despite d=1. | Steer against regression toward the catalog before it happens. |
| 58 | distant-organ: Holding Stack | 2→2 | Knob-twiddling slippage, Chavruta and pilpul (+1) | satellite |  | Knob-twiddling slippage (Hofstadter), one word per lap, run in a queue. | Time in the queue is the mutation budget. |
| 59 | distant-organ: Information Kilo `boundary` | 2→3 | Biomimicry, How Might We reframing (+4) | hot pixel · hallway |  | Marked `boundary` by its observer. Refiling ideas against a new world-state is maintenance. | A lettered world-state bulletin that forces every idea to be refiled. |
| 60 | distant-organ: Viability Grow-Out | 4→4 | Biomimicry, Hackathon and jam (+3) | candidate |  | The reject bank is germinated on a schedule under today's conditions and regrown when it falls below a threshold. | A germination rate for old ideas. |
| 61 | distant-organ: Seed Library Returns | 4→4 | Hackathon and jam | satellite |  | Remix lineages filed under their parent (Ravelry pattern projects, Thingiverse remix trees), plus cultural probes. | The grower's note says why the strain had to change. |
| 62 | distant-organ: Wild Relative Backcross | 2→2 | Hackathon and jam, Delphi method (+4) | satellite |  | Vernacular precedent study (Rudofsky, *Architecture Without Architects*, 1964). | Backcross until only the one wild trait remains. |
| 63 | distant-organ: Composite Cross in the Field | 3→3 | Hackathon and jam, Design-thinking loop | stacked candidate | E | Known ideas are released to households together, never selected, and the unplanned recombinants are counted. | "No selection made." |
| 64 | distant-organ: Residual Watch | 3→4 | Fish-water Flip, Empty Cell mirror quad (+2) | stacked candidate | I | Fit the category's history, then attend only to observed minus predicted. | A standing gauge for unexplained surges. |
| 65 | distant-organ: Amphidrome Hunt | 2→2 | Morphological box, TRIZ contradiction matrix (+5) | satellite |  | "What's not going to change?" (Bezos) and the Lindy effect. | The invariant sits at the zero-amplitude point of a phase chart of fashions. |
| 66 | distant-organ: Port Idea Tables | 1→1 | Divinatory chance operations, Temperature cranking | halo | L | Temperature cranking with the dial printed on a schedule in advance. | Low-water slots where the obvious is mandatory. |
| 67 | distant-organ: Gap Commission | 2→2 | Lead-user method | satellite |  | Archival documentation strategy, plus diary studies aimed at unrecorded work. | Census the functions that leave no record. |
| 68 | distant-organ: Original Order Reading | 2→2 | Incubation and hypnagogia, Pareidolic methods | satellite | H· | Pocket and bag inventories from design research, read as bisociation pairs. | Never reorder; adjacency is provenance. |
| 69 | distant-organ: Disposal Register Reconstruction | 2→2 | Backcasting, Value engineering FAST (+1) | stacked candidate | D | Rebuild a destroyed series from its register line alone; the reconstruction drift is the idea. | A census of the known-lost. |
| 70 | distant-organ: Derelict Boarding | 4→4 | Hackathon and jam, Protected slack (+1) | satellite | G· | Adopting or forking abandoned open-source projects. | The original crew shares the award. |
| 71 | distant-organ: General Average Adjustment | 2→2 | Pataphysics, Decay-as-instrument | candidate |  | The strongest idea is jettisoned, everyone it saved contributes a piece in proportion, and the compensation is the new idea. | Sacrifice as the generator. |
| 72 | distant-organ: Flotsam Jetsam Lagan Derelict | 1→1 | Pataphysics | halo |  | Typed discards with typed relighting (Decay-as-instrument). | Discards are typed by how they left, not by why they failed. |
| 73 | distant-organ: No Cure, Prevention Pay | 1→1 | Jobs-to-be-Done | candidate |  | It pays only for ideas that stop harm spilling from the category onto bystanders. Consequence scanning names such harms but doesn't aim generation at them. | Sail toward the spill, not the cargo. |
| 74 | wrong-medium: Nose-Blind Census | 3→3 | Derive and detournement | stacked candidate | F | Olfactory fatigue to the canon does the masking, so only the unknown can still register. | Habituation as the coronagraph. |
| 75 | wrong-medium: Skin Dry-Down Panel | 3→3 | Pareidolic methods, Thinking with the hands | satellite | J | Perfumers' skin-panel dry-down tests, read pareidolically. | One idea read as a curve over hours, different on each body. |
| 76 | wrong-medium: Perennial Border, Ten-Year Rota | 4→4 | Enumerate-then-search, Slip-box conversation | stacked candidate | E | Nothing is pulled. Known ideas are divided and replanted beside unlikely neighbours, and volunteers in the gaps get named. | Division replaces culling. |
| 77 | wrong-medium: Allotment Midden | 3→3 | Circuit bending and databending | satellite | J | Material divination over compost. | Canon seed sown into the beneficiaries' composted failures. |
| 78 | wrong-medium: Pick-Up Commons Loom | 3→3 | Hackathon and jam, Combinatorial plot books | satellite |  | Each person's subset selection over the catalog is a woven Morphological box or Llull wheel. | Long floats (runs of skipped known ideas) become readable negative space. |
| 79 | wrong-medium: Darning Round | 3→3 | Jobs-to-be-Done | stacked candidate | H | One user's worn garment is the brief, and each hole marks where the practice wore through. | One hole stays open every round. |
| 80 | wrong-medium: Anagama Reading | 2→2 | Circuit bending and databending | satellite | J | Reading fire marks in the style of molybdomancy (Divinatory chance operations). | Kiln adjacency decides whose premise an idea borrows, and a crack doubles the idea. |
| 81 | wrong-medium: Waster Mound Stratigraphy | 3→3 | Closed-season kitchen lab | satellite | M | Fusing shelved pieces across eras. | The shards must never have coexisted. |
| 82 | wrong-medium: Dry Trap Smell Test | 2→2 | Pataphysics | hot pixel |  | The smell-to-idea mapping can't be read as a procedure; the plumbing is a metaphor. | Import the neighbouring field's rejects, not its successes. |
| 83 | wrong-medium: Acequia Turn | 1→1 | Protected slack | satellite | C· | Participatory budgeting and Ostrom-style commons rules, revised every year. | Unclaimed water still grows a patch at the tail end. |
| 84 | wrong-medium: Sand-Table Watershed | 5→5 | Hackathon and jam, Novelty search and quality-diversity (+2) | satellite | J | Material divination over a terrain of cartography gaps. | The pool that formed where there was no ridge and no hand. |
| 85 | wrong-medium: Marking Drift | 4→4 | Hackathon and jam, Protected slack (+1) | stacked candidate | D | Collective forgetting during uncorrected marking rehearsals produces the drift. | "Everyone does it the same." |
| 86 | wrong-medium: Kinesphere Census | 4→4 | Hackathon and jam, Pareidolic methods (+3) | satellite |  | Laban's kinesphere and Forsythe's *Improvisation Technologies*, aimed at an Empty Cell. | The compensation needed to reach two unlit cells at once is the idea. |
| 87 | wrong-medium: Peal of Faults | 3→3 | Circuit bending and databending | satellite |  | Circuit bending's "keep the accident", applied to a permutation method. | Faults are the only output. |
| 88 | wrong-medium: Indigo Vat Keeping | 2→2 | Thinking with the hands | satellite | J | Material divination kept up as a standing practice. | The vat can refuse ("vat sulking, no flower. No dipping."). |
| 89 | wrong-medium: Notice to Mariners | 4→5 | Enumerate-then-search | stacked candidate | A | Users' groundings are plotted against the chart of known ideas, and new lights go only there. | Each failure records which known lights the vessel was steering by. |
| 90 | wrong-medium: Room-Tone Erosion | 4→4 | Size-coding and golf contests, Thinking with the hands | satellite |  | Lucier, *I Am Sitting in a Room* (1969). | The acoustics of the users' workplace select the phrases. |
| 91 | wrong-medium: Grafting Orchard | 3→3 | Circuit bending and databending | satellite | J | Bisociation (canon × household), read through which grafts take. | A seasonal compatibility test between the canon and the home. |
| 92 | rorys-six: Coat-Check Incubation | 1→1 | Biomimicry, Affinity diagram KJ (+1) | satellite |  | Overnight problem walls and suggestion boards. | A deposited item reads as a trust, so people annotate it. |
| 93 | rorys-six: Foster Problem | 2→3 | Defamiliarization ostranenie | candidate |  | A problem is hosted as a guest with its own chair, so hospitality steers ambient talk toward it. Travelling class-mascot journals are the nearest neighbor. | Nobody feels they're brainstorming. |
| 94 | rorys-six: Misremember on Purpose | 3→3 | Incubation and hypnagogia, First-principles teardown (+7) | stacked candidate | D | Seal the problem, wait, and reconstruct it from a stub; the drift is the idea. | Memory rebuilds toward desire. |
| 95 | rorys-six: Snooze Tithe, Street Edition | 3→3 | Affinity diagram KJ, Multi-agent debate swarm | ghost |  | Gamified and social house glare on an alarm app that makes you do a task to dismiss it. | The half-awake minute as a forced-idea slot. |
| 96 | rorys-six: Night-Shift Primacy | 2→3 | Generate-N-and-cull, Biomimicry (+7) | satellite |  | Reverse-seniority speaking order (juniors go first) is an old council and court-martial practice. | Whoever sees the building empty speaks first. |
| 97 | rorys-six: Pillow Menu | 2→2 | Biomimicry, Affinity diagram KJ (+1) | satellite |  | Temple dream incubation (the Asclepieia) plus guest comment cards. | A checkout line for dreams. |
| 98 | rorys-six: The Blank Button | 2→3 | Hackathon and jam | satellite |  | Fake-door (painted-door) tests. | Ask what people hoped it would do, instead of counting presses. |
| 99 | rorys-six: Patron Saint | 3→4 | Chavruta and pilpul | satellite |  | "Solve for one, extend to many" (inclusive design), and writing for a single reader. | One person's replies are the only feedback for a year. |
| 100 | rorys-six: Monosociation | 1→1 | Incubation and hypnagogia, Bisociation and forced mashup (+19) | halo |  | A Bisociation and forced mashup drawn from the category's own extremes. | Insiders don't reject a pairing from their own lineage. |
| 101 | rorys-six: Divorce Court | 1→1 | Jobs-to-be-Done | satellite |  | Unbundling. | Custody of each half goes to a different user group. |
| 102 | rorys-six: Seating Chart | 1→1 | Biomimicry, Affinity diagram KJ (+1) | satellite |  | Cross-industry roundtables and analogous inspiration (the Medici effect). | Record what each side asks the other for. |
| 103 | rorys-six: Arranged Marriage Bureau | 1→1 | Hackathon and jam | satellite |  | Funded cross-domain residencies (art-science pairings) with a requirement to build. | One collision per quarter, with a dowry. |
| 104 | rorys-six: Poor Relation | 0→1 | Generate-N-and-cull, Six Thinking Hats (+4) | new slice |  | d=0 to Brainwriting 6-3-5 and Nominal Group Technique, yet it gives the déclassé cousin top billing. Added S17. | The embarrassing cousin already found demand the respectable one won't serve. |
| 105 | rorys-six: Roommates | 3→3 | Protected slack | satellite | E· | Engineered co-location (MIT Building 20, the corridors at Bell Labs). | Harvest what migrates; never force a mashup. |
| 106 | rorys-six: Grievance Lipogram | 2→3 | Biomimicry, Affinity diagram KJ (+1) | satellite | C· | Incident-derived design rules ("regulations written in blood"). | The story stays attached to the rule. |
| 107 | rorys-six: Handicap Ideation | 1→1 | Alien Eye, Role Reversal (+2) | candidate |  | Constraints are dealt by rank, and the most senior person carries the heaviest. Not cosmetic, despite d=1. | The handicap is a badge, and it keeps seniors from swamping the floor. |
| 108 | rorys-six: Deed of Constraint | 2→2 | Chaos-magic paradigm shifting, Alien Eye (+3) | satellite |  | A Dogme 95 vow plus a commitment contract. | A bounty for any customer who catches a breach. |
| 109 | rorys-six: Found Constraint | 1→2 | Biomimicry, Affinity diagram KJ (+1) | satellite | C· | Requirements from extreme users, and frugal innovation. | Adopt the constraint verbatim, straight from a text message. |
| 110 | rorys-six: Shrinking Alphabet | 2→2 | Pataphysics | candidate |  | A lipogram that accrues over a studio's whole lifetime. *Alphabetical Africa* (1974) and the coronagraph mask are neighbors. | A word is spent forever once it's published. |
| 111 | rorys-six: Constraint Auction | 1→1 | Bisociation and forced mashup, Imposed constraint (+16) | ghost |  | Gamified-marketplace glare on Imposed constraint. | The price reveals which constraint is feared most. |
| 112 | rorys-six: Users Pick the Axes | 1→2 | Affinity diagram KJ | satellite | B | Perceptual mapping and the repertory grid. | A pin is a cheap confession. |
| 113 | rorys-six: Attic Inventory | 4→4 | Hackathon and jam, Novelty search and quality-diversity (+3) | stacked candidate | A | The users' list of what they tried and abandoned is the negative catalog; "new" means in nobody's attic. | Confessing is easy when everyone lists a gym membership. |
| 114 | rorys-six: Returns Desk Oracle | 2→3 | Biomimicry, Affinity diagram KJ (+1) | satellite | K | Returns-reason analysis. | The refund motive makes the slip candid. |
| 115 | rorys-six: Constraint Sublet `boundary` | 2→2 | Reverse brainstorming, Pataphysics (+3) | stacked candidate | G | A constraint and its dead ends are let, furnished, to the next studio with a duty to extend them. The observer's `boundary` flag is kept. | "Leave the dead ends where they are." |

## Stacks (same core, reached by two or more lanes through different filters)

All five lanes share one model lineage and read the same mask, whose empty cells all pointed at S11 tails.
Stacking here is weak evidence (frame: "same weights" rung), and stacks A, B, C, and K are partly
aim-driven convergence.

Lanes = lanes with a full member / lanes including sightings.

| Stack | Core | Members by lane | Lanes | Class | Nearest known neighbors |
|---|---|---|---|---|---|
| A | Beneficiary-held prior art of their own failures: a census, kept and ruled on by the people the idea is for, of what they already tried, abandoned, or ran aground on, used as the novelty gate | **fish-water-flip**: Drawer of Disappointments; **empty-cell**: Lay Examiner's Office, The Already-Tried Shelf, Herbarium of Hacks, Tenants' Atlas of Failed Fixes; **wrong-medium**: Notice to Mariners; **rorys-six**: Attic Inventory | 4 / 4 | stacked candidate | JTBD switch interviews (what was "fired"); Patient Innovation and Honey Bee Network registries; Peer-to-Patent |
| B | Users draw the axes, and makers fill the quadrant the users point at | **fish-water-flip**: Their Axes; **empty-cell**: Floor Tape Parliament, Settings Menu Constitution (sighting), Constellation Naming Night (sighting), Metagame Cartographers, Letter-as-Axes; **rorys-six**: Users Pick the Axes | 3 / 3 | stacked satellite | perceptual-map gap analysis; Kelly's repertory grid (1955); SenseMaker self-signification |
| C | Beneficiaries write and rotate the process rules (how the professionals must think), while the professionals generate | **fish-water-flip**: Tenant Ballot on Method, Charter of Wants (sighting), Keeper of the Week, Last Complainer's Bench; **empty-cell**: Complainant's Chavruta, The Monday Rule Kid; **wrong-medium**: Acequia Turn (sighting); **rorys-six**: Grievance Lipogram (sighting), Found Constraint (sighting) | 2 / 4 | stacked candidate | requirements elicitation; participatory budgeting; Open Space Technology; design-justice principles |
| D | Lossy-memory drift: let the known decay through forgetting or a stub, and log the reconstruction error as the idea | **distant-organ**: Disposal Register Reconstruction; **wrong-medium**: Marking Drift; **rorys-six**: Misremember on Purpose | 3 / 3 | stacked candidate | Bartlett's serial reproduction (1932) and the telephone game, which are experiments and games, not ideation methods |
| E | An unselected living commons: co-locate known ideas, never cull, and harvest the recombinants nobody planted | **distant-organ**: Composite Cross in the Field; **wrong-medium**: Perennial Border, Ten-Year Rota; **rorys-six**: Roommates (sighting) | 2 / 3 | stacked candidate | evolutionary plant breeding (composite cross populations); engineered co-location (Building 20) |
| F | Habituation mask: saturate the perceiver with the canon until only the unknown still registers | **empty-cell**: Palate Fast (mirror quad C) (sighting); **wrong-medium**: Nose-Blind Census | 1 / 2 | stacked candidate | sensory adaptation and repetition suppression, which are perception science, not a method |
| G | Inherited reject lineage: dead ends pass to a new holder who must extend them before passing them on | **fish-water-flip**: Inherited Itch; **empty-cell**: Users' Salvage Yard (sighting); **distant-organ**: Derelict Boarding (sighting); **rorys-six**: Constraint Sublet | 2 / 4 | stacked candidate | adopting or forking abandoned open-source projects; abandonware |
| H | One beneficiary's worn object is the whole brief, and the wear marks are where the practice failed | **fish-water-flip**: Grandmother's Fix (sighting); **empty-cell**: The Lent Glove; **distant-organ**: Original Order Reading (sighting); **wrong-medium**: Darning Round | 2 / 4 | stacked candidate | use-wear analysis (archaeology); desire paths; artifact walkthroughs |
| I | Residual as brief: model the known and generate only from what the model can't explain | **fish-water-flip**: Anomaly Harvest; **distant-organ**: Counterparty Reconciliation (sighting), Suspense Account Clearing, Goodwill Carve-Out, Residual Watch | 2 / 2 | stacked candidate | positive deviance; Kuhnian anomaly; brand-equity-as-residual measurement |
| J | Material divination: a craft process marks a token standing for an idea, and a reader names the marks | **fish-water-flip**: Tide Line Ledger; **wrong-medium**: Skin Dry-Down Panel, Allotment Midden, Anagama Reading, Sand-Table Watershed, Indigo Vat Keeping, Grafting Orchard | 2 / 2 | stacked satellite | molybdomancy (Bleigießen); pyromancy; tasseography; Divinatory chance operations |
| K | The record of failures, annotated by the people it failed, is the brief | **fish-water-flip**: Kitchen Kit Returns; **empty-cell**: Apology Archive, Broke-Bring Night; **distant-organ**: Unable Log; **rorys-six**: Returns Desk Oracle | 4 / 4 | stacked satellite | complaint and VOC mining; returns analysis; cultural probes; Repair Café |
| L | A printed calendar decides in advance when to ideate and how strange to be | **fish-water-flip**: The Ideation Almanac; **distant-organ**: Port Idea Tables | 2 / 2 | stacked satellite / halo | Inktober prompt lists; Oblique Strategies; temperature schedules |
| M | Fuse two discards from different eras | **empty-cell**: Binder of Abandoned House Rules; **wrong-medium**: Waster Mound Stratigraphy | 2 / 2 | stacked satellite | joining two unfinished songs; designers kitbashing shelved mechanics |

## Candidates (ordered by darkness, not value)

Order: r1 distance to the nearest star, then empty cells occupied, then stacking; ties broken by the 18-slice
distance. No glimpse flipped a fish-water edge, because the r1 mask had none. Sketches and specimens are copied verbatim from
the observer responses.

| # | Candidate | d16→18 | Empty cells | Stack | Nearest (r1) |
|---|---|---|---|---|---|
| 1 | empty-cell: Tenants' Atlas of Failed Fixes | 5→6 | 4 | A | Coronagraph, Fish-water Flip (+3) |
| 2 | empty-cell: The Already-Tried Shelf | 4→5 | 3 | A | Coronagraph, Fish-water Flip (+3) |
| 3 | fish-water-flip: Drawer of Disappointments | 4→5 | 3 | A | Size-coding and golf contests |
| 4 | wrong-medium: Notice to Mariners | 4→5 | 3 | A | Enumerate-then-search |
| 5 | rorys-six: Attic Inventory | 4→4 | 2 | A | Hackathon and jam, Novelty search and quality-diversity (+3) |
| 6 | empty-cell: Lay Examiner's Office | 4→5 | 1 | A | Hackathon and jam, Hyperslice-jr greedy diversity |
| 7 | empty-cell: Settings Menu Constitution | 4→5 | 1 | B· | Biomimicry, Hackathon and jam (+10) |
| 8 | empty-cell: One-Rule Household | 4→4 | 1 | — | Design-thinking loop, Jobs-to-be-Done (+2) |
| 9 | wrong-medium: Marking Drift | 4→4 | 0 | D | Hackathon and jam, Protected slack (+1) |
| 10 | wrong-medium: Perennial Border, Ten-Year Rota | 4→4 | 0 | E | Enumerate-then-search, Slip-box conversation |
| 11 | distant-organ: Viability Grow-Out | 4→4 | 0 | — | Biomimicry, Hackathon and jam (+3) |
| 12 | empty-cell: Herbarium of Hacks | 3→4 | 2 | A | Hyperslice-jr greedy diversity |
| 13 | empty-cell: Keeper by Defeat | 3→4 | 2 | — | Decay-as-instrument |
| 14 | empty-cell: Complainant's Chavruta | 3→4 | 1 | C | Chavruta and pilpul |
| 15 | wrong-medium: Darning Round | 3→3 | 1 | H | Jobs-to-be-Done |
| 16 | empty-cell: Losers Legislate | 3→4 | 1 | — | Delphi method, Multi-agent debate swarm |
| 17 | fish-water-flip: Ever-Open Question Wall | 3→4 | 1 | — | Chavruta and pilpul |
| 18 | distant-organ: Residual Watch | 3→4 | 0 | I | Fish-water Flip, Empty Cell mirror quad (+2) |
| 19 | fish-water-flip: Last Complainer's Bench | 3→4 | 0 | C | Hackathon and jam, Design-thinking loop (+2) |
| 20 | distant-organ: Composite Cross in the Field | 3→3 | 0 | E | Hackathon and jam, Design-thinking loop |
| 21 | fish-water-flip: Inherited Itch | 3→3 | 0 | G | Backcasting, Value engineering FAST (+3) |
| 22 | rorys-six: Misremember on Purpose | 3→3 | 0 | D | Incubation and hypnagogia, First-principles teardown (+7) |
| 23 | wrong-medium: Nose-Blind Census | 3→3 | 0 | F | Derive and detournement |
| 24 | distant-organ: Goodwill Carve-Out | 2→2 | 2 | I | Affinity diagram KJ |
| 25 | empty-cell: The Lent Glove | 2→3 | 1 | H | Biomimicry, Lead-user method (+2) |
| 26 | empty-cell: The Monday Rule Kid | 2→3 | 1 | C | Biomimicry, Defamiliarization ostranenie |
| 27 | fish-water-flip: Tenant Ballot on Method | 2→3 | 0 | C | Generate-N-and-cull, Six Thinking Hats (+6) |
| 28 | distant-organ: Disposal Register Reconstruction | 2→2 | 0 | D | Backcasting, Value engineering FAST (+1) |
| 29 | distant-organ: Suspense Account Clearing | 2→2 | 0 | I | Multi-agent debate swarm |
| 30 | rorys-six: Constraint Sublet | 2→2 | 0 | G | Reverse brainstorming, Pataphysics (+3) |
| 31 | fish-water-flip: The Eraser Holder | 2→3 | 0 | — | Synectics, Affinity diagram KJ (+1) |
| 32 | rorys-six: Foster Problem | 2→3 | 0 | — | Defamiliarization ostranenie |
| 33 | distant-organ: Conductor's Single | 2→2 | 0 | — | Hyperslice-jr greedy diversity |
| 34 | distant-organ: General Average Adjustment | 2→2 | 0 | — | Pataphysics, Decay-as-instrument |
| 35 | fish-water-flip: Hand-me-down Brief | 2→2 | 0 | — | Protected slack |
| 36 | rorys-six: Shrinking Alphabet | 2→2 | 0 | — | Pataphysics |
| 37 | fish-water-flip: Anomaly Harvest | 1→2 | 0 | I | Biomimicry, Divinatory chance operations (+1) |
| 38 | fish-water-flip: Keeper of the Week | 1→2 | 0 | C | Protected slack |
| 39 | distant-organ: Conflict Probe Vectoring | 1→1 | 0 | — | Hyperslice-jr greedy diversity |
| 40 | distant-organ: No Cure, Prevention Pay | 1→1 | 0 | — | Jobs-to-be-Done |
| 41 | rorys-six: Handicap Ideation | 1→1 | 0 | — | Alien Eye, Role Reversal (+2) |

### 1. Tenants' Atlas of Failed Fixes

Lane: empty-cell · stacked candidate · stack A · d16→18 5→6 · empty cells 4 · nearest (r1) Coronagraph, Fish-water Flip, Empty Cell mirror quad (+2)

Sketch: The tenants of one building keep a gridded atlas of every repair the landlord has tried and that failed, mapped by floor and by system. A proposal counts only if it lands on a grid square where the atlas shows no attempt, and the tenants re-grid the atlas whenever a failure doesn't fit the existing squares.

```
ATLAS, Block C, grid: floor (1–9) × system (heat / water / door / light / noise)
  (4, heat):  3 failed fixes — radiator bleed 2021, valve 2022, "wait for spring" 2023
  (7, noise): 0 attempts
  (2, ?):     re-grid motion: add system "smell"; carried by tenants' meeting
New empty square (2, smell): candidate — vent the bin room through the stairwell skylight
```

Residue: Re-grid when a failure doesn't fit.

### 2. The Already-Tried Shelf

Lane: empty-cell · stacked candidate · stack A · d16→18 4→5 · empty cells 3 · nearest (r1) Coronagraph, Fish-water Flip, Empty Cell mirror quad (+2)

Sketch: A library branch keeps a physical shelf holding one example of every fix any neighbor has tried for a neighborhood problem. A new proposal has to fill an empty slot. The volunteer shelf-keepers decide which slots exist and what each empty slot's tag says it is missing.

```
SHELF 3, slot 41: one sock with a bell sewn on (cat that steals the mail) — Pérez, 2022 — "worked 3 days"
SHELF 3, slot 42: EMPTY
  Tag: "mail-related; nobody has tried anything involving the mail carrier"
Keepers' rule (Tuesdays): a slot may stay empty only if its tag says what kind of nothing it is.
```

Residue: An empty slot must say what kind of nothing it is.

### 3. Drawer of Disappointments

Lane: fish-water-flip · stacked candidate · stack A · d16→18 4→5 · empty cells 3 · nearest (r1) Size-coding and golf contests

Sketch: The novelty reference is the beneficiary's actual drawer of gadgets they bought and gave up on. A candidate counts as new only if the beneficiary agrees it doesn't belong in that drawer.

```
Drawer (Joon, kitchen, 3rd down): garlic press, egg-slicer, app-linked scale,
                                  avocado saver x2, spiraliser
Candidate: "smart herb keeper"  -> Joon: "drawer."  rejected
Candidate: "a shelf that tips stale herbs into the stock pot"
                                -> Joon: "not drawer."  new
```

Residue: Novelty is measured against the user's own failures.

### 4. Notice to Mariners

Lane: wrong-medium · stacked candidate · stack A · d16→18 4→5 · empty cells 3 · nearest (r1) Enumerate-then-search

Sketch: Each known idea in a category is a lighthouse with its own flash pattern on a shared chart. The people the idea is for steer their actual work by those lights. Every grounding they report, where they followed the lights and still ran aground, is plotted. The new ideas are the lights that need to be built at those positions.

```
NOTICE TO MARINERS 47
Grounding reported 12 Nov, chart "Onboarding", week-3 shoal.
Vessel was steering on Fl(2) 10s ("checklist") and Oc 6s ("buddy system").
New light established at shoal position: Iso 4s — "a light that shows only in week 3"
```

Residue: Each failure records which known lights the vessel was steering by.

### 5. Attic Inventory

Lane: rorys-six · stacked candidate · stack A · d16→18 4→4 · empty cells 2 · nearest (r1) Hackathon and jam, Novelty search and quality-diversity, Pataphysics (+2)

Sketch: Before anyone generates, the people the idea is for list everything in the category they've tried and abandoned, and a candidate counts as new only if it isn't in anyone's attic.

```
ATTIC · category: "staying fit after 50" · 63 households
 - gym membership (used 4×)          ×38
 - step counter, in a drawer         ×29
 - couch-to-5k, week 3               ×22
 - "walking group, but it was all one woman's politics"  ×1
Candidate (in no attic): a dog-walking rota for the neighbors' dogs
```

Residue: Confessing is easy when everyone lists a gym membership.

### 6. Lay Examiner's Office

Lane: empty-cell · stacked candidate · stack A · d16→18 4→5 · empty cells 1 · nearest (r1) Hackathon and jam, Hyperslice-jr greedy diversity

Sketch: People who live with a condition run a patent-examiner-style office. They keep a registry of every workaround their community has already used, and a clinic's idea counts as new only once an examiner stamps "not in registry". The examiners may reclassify the registry whenever they like.

```
APPLICATION 2026-0412 (from: Riverside Clinic design team)
Claim: "pill organizer that lights up at dose time"
Examiner (T. Moreau, type 1 since 1998): REJECTED
  Prior art: Registry §4.11, "phone alarm taped inside the cupboard door" (Hassan, 2019)
Examiner's note: reclassifying §4 from "reminders" to "things that interrupt you."
  In new §4, nothing interrupts the PHARMACY. Try there.
```

Residue: Examiners reclassify the registry so it points at the empty section.

### 7. Settings Menu Constitution

Lane: empty-cell · candidate · stack B· · d16→18 4→5 · empty cells 1 · nearest (r1) Biomimicry, Hackathon and jam, Morphological box (+9)

Sketch: Users of a piece of software meet each month at a convention whose only legal act is to amend the dimensions of the product's settings panel. The unclaimed corners of each newly amended space are the feature candidates.

```
MOTION 31 (moved by user @ferncastle)
  Split axis "Theme: light | dark" into
    "Brightness: day ↔ night" × "Who's watching: me ↔ shoulder-surfer"
  New corner (night, shoulder-surfer): unclaimed.
  Proposed fill: "panic-dim: names grey out when a second face enters the webcam frame"
CARRIED 212–40. Axis "Theme" repealed. Corner list reissued to the dev team.
```

Residue: Repeal an axis and the corner list is reissued.

### 8. One-Rule Household

Lane: empty-cell · candidate · d16→18 4→4 · empty cells 1 · nearest (r1) Design-thinking loop, Jobs-to-be-Done, Protected slack (+1)

Sketch: A household picks one of its own house rules and spends a year rewriting only that rule. The features of the home (hooks, tiles, schedules) are whatever each rewrite makes necessary.

```
Rule 7 (the only rule in play): "Whoever cooked doesn't wash."
Meeting 4 rewrite: "Whoever cooked chooses who washes."
Meeting 9 rewrite: "Whoever cooked washes only the next cook's knife."
→ candidates: a knife-handoff hook above the sink; a "who cooked" tile by the door
Meeting 12: rule 7 repealed; the hook stays.
```

Residue: "Rule 7 repealed; the hook stays."

### 9. Marking Drift

Lane: wrong-medium · stacked candidate · stack D · d16→18 4→4 · empty cells 0 · nearest (r1) Hackathon and jam, Protected slack, Automatism and mediumship

Sketch: A dance company learns a piece built from the category's known ideas, one movement phrase each. For thirty rehearsals they only "mark" it, rehearsing at half energy with gestures standing in for steps, with no video and no corrections. The rehearsal director notes every place where the company's shared memory has drifted into a phrase nobody taught, and each drift is logged as an idea.

```
Reh. 1:  phrase 12 ("Osborn") = four jumps, arms wide.
Reh. 17: marked as a two-finger flick. Everyone does it the same.
Reh. 30: the flick now happens seated, facing upstage.
Logged #12′: "quantity reduced to one gesture, performed facing away from the judges"
```

Residue: "Everyone does it the same."

### 10. Perennial Border, Ten-Year Rota

Lane: wrong-medium · stacked candidate · stack E · d16→18 4→4 · empty cells 0 · nearest (r1) Enumerate-then-search, Slip-box conversation

Sketch: The category is planted as a perennial border, one bed per known idea, and nothing may ever be pulled. Each spring the gardener only divides clumps and moves the halves beside unlikely neighbors. The new ideas are the volunteer seedlings that come up in paths, wall cracks, and the gaps between beds. Each is named on the April walk and left where it germinated.

```
Yr 4, 12 Apr. Bed 3 (deferred judgment) divided; half moved beside Bed 16 (grids).
Gravel path between 3 and 16: volunteer, low, silver-leaved, smells of neither parent.
Named: "a grid whose axes aren't drawn until the third season."
Leave in place. Do not stake. Mark with slate.
```

Residue: Division replaces culling.

### 11. Viability Grow-Out

Lane: distant-organ · candidate · d16→18 4→4 · empty cells 0 · nearest (r1) Biomimicry, Hackathon and jam, Decay-as-instrument (+2)

Sketch: (Seed banking.) Every accession, including old rejects, is pulled on a fixed schedule and germinated: asked to sprout new ideas under today's conditions. If germination falls below 85%, the accession is regenerated. It is grown out in the current field, and the harvest goes back into storage as a new accession under the parent number.

```
ACCESSION IDA-0193 "fax-to-email for clinics" · banked 2009
Germination test 2026-12: 50 prompts sown, 31 sprouted → 62% < 85% → REGENERATE
Grow-out plot: 2026 clinics (no fax; every patient holds a phone)
Harvest: "the patient's phone is the clinic's fax line"
New accession IDA-0193-R1 · parent kept in base collection
```

Residue: A germination rate for old ideas.

### 12. Herbarium of Hacks

Lane: empty-cell · stacked candidate · stack A · d16→18 3→4 · empty cells 2 · nearest (r1) Hyperslice-jr greedy diversity

Sketch: Farmers press and mount every improvised fix from their fields as specimen sheets in a cooperative herbarium. When an extension agent proposes something, the farmer-curators identify it to genus and species and decide whether it's a new species or a variety of one they already hold.

```
HERBARIUM SHEET 0317
Genus: Wire-bender   Species: W. gatepostus (twisted fence wire as a gate latch)
Collected: Okello farm, 2024.   Determined by: cooperative curators (3)
Agent's submission: "spring-loaded gate latch"
  → det. W. gatepostus var. manufactured. NOT NEW.
Curators' note: genus Wire-bender has no species for water. Collect there.
```

Residue: "Genus Wire-bender has no species for water. Collect there."

### 13. Keeper by Defeat

Lane: empty-cell · candidate · d16→18 3→4 · empty cells 2 · nearest (r1) Decay-as-instrument

Sketch: Whoever is last told "not novel" becomes keeper of the catalog. The new keeper must add their rejected idea to it, and they may reorganize one section before handing it on.

```
Keeper (week 18): Jun, whose "subscription seeds" was ruled not novel (§ Repeat Purchases)
Jun's one reorg: splits § Repeat Purchases into "you re-buy" and "it re-buys itself"
Week 19: "a pot that orders its own soil" — checked against new § "it re-buys itself": empty → NOVEL
Week 19 rejection: Priya's "plant-sitting swap" → Priya becomes keeper.
```

Residue: The novelty reference is always run by its latest failure.

### 14. Complainant's Chavruta

Lane: empty-cell · stacked candidate · stack C · d16→18 3→4 · empty cells 1 · nearest (r1) Chavruta and pilpul

Sketch: Two readers study a single complaint letter line by line for forty days. The letter's writer holds the third seat and rules on which reading stands, and their ruling becomes the reading rule for the rest of the letter.

```
Letter #0884, line 2: "I waited, and then I waited again."
Reader A: two waits → two queues; merge them.
Reader B: "again" → she came back; she expected to be remembered.
Writer (Mrs. L.): "B is closer. New rule: read every 'again' as memory."
→ candidate: the counter keeps your half-finished form under your name for 30 days
Day 23: still on line 4.
```

Residue: "Read every 'again' as memory."

### 15. Darning Round

Lane: wrong-medium · stacked candidate · stack H · d16→18 3→3 · empty cells 1 · nearest (r1) Jobs-to-be-Done

Sketch: The group never weaves new cloth. It works only on a worn garment lent by one of the category's real users. Each hole is where the practice wore through, and each must be darned in a stitch never used on that garment before. The darns are the ideas, and where each sits tells you which wear it answers.

```
Garment: night porter's cardigan, 9 years' wear.
Hole 4, left cuff (rubs the logbook edge): Swiss darn, diagonal, three greys
   → "ideas recorded at the edge of the log, never in it"
Hole 5, right pocket (keys): woven patch, warp taken from the old buttonhole thread
   → "reuse the fastening as the frame"
Hole 6, back of collar: left open. House rule: one hole stays open every round.
```

Residue: One hole stays open every round.

### 16. Losers Legislate

Lane: empty-cell · candidate · d16→18 3→4 · empty cells 1 · nearest (r1) Delphi method, Multi-agent debate swarm

Sketch: The beneficiaries vote each round, and the proposal they vote down becomes a binding rule for the next round. Its author drafts the wording.

```
Round 2, rejected (residents 3–17): "a parking app with live space maps"
  Author drafts Rule 2: "Nothing may need a phone to work."
Round 3 under Rule 2: "curb paint that fades fastest where cars sit longest"
Round 3, rejected: "paid permits for visitors"
  Rule 3 (drafted by its author, sulking): "No one may pay."
```

Residue: The rejects become the constitution.

### 17. Ever-Open Question Wall

Lane: fish-water-flip · candidate · d16→18 3→4 · empty cells 1 · nearest (r1) Chavruta and pilpul

Sketch: A public wall carries one question that is never answered. Passersby add candidates in chalk, and at dawn the caretaker washes the wall except for one line, which gets welded into the question.

```
Day 1:     "What could a bus stop do?"
Day 212:   "What could a bus stop that lends umbrellas back to the rain do?"
Day 4,019: "What could a bus stop that lends umbrellas back to the rain,
            keeps a dog's name, and belongs to whoever waited longest, do?"
```

Residue: The category grows out of its own answers.

### 18. Residual Watch

Lane: distant-organ · stacked candidate · stack I · d16→18 3→4 · empty cells 0 · nearest (r1) Fish-water Flip, Empty Cell mirror quad, Binary Star (+1)

Sketch: (Tide prediction.) The category's known history is fitted as harmonic constituents: recurring fashions, each with its own period and phase. The model is run forward, and only the residual (observed minus predicted) gets attention. Each surge the constituents can't explain is logged at a standing gauge as a seed.

```
GAUGE "home cooking" · constituents fitted 1990–2026
  M7    weekly meal-kit cycle         amp 0.8  phase 212°
  Sa    New Year diet                 amp 1.4  phase   9°
  N18.6 generational nostalgia        amp 2.1  phase 140°
2026-11  predicted 3.2 · observed 4.9 · residual +1.7
Residual note: "strangers cooking for each other's freezers via a building group chat"
```

Residue: A standing gauge for unexplained surges.

### 19. Last Complainer's Bench

Lane: fish-water-flip · stacked candidate · stack C · d16→18 3→4 · empty cells 0 · nearest (r1) Hackathon and jam, Design-thinking loop, Jobs-to-be-Done (+1)

Sketch: A bench has stood in the market for decades. Whoever most recently complained on it owns the rulebook for the week and picks one real test to run among the stalls, and the week's ideas are read off what the test shows.

```
Bench rulebook, week 1,402. Holder: the fishmonger's son
  ("nobody can find the toilets").
Test chosen: hang twelve paper arrows; count which ones people follow.
Read-off: arrows painted on fish-crate ends; toilets announced by the bell
          that announces the fish.
Next complaint on the bench takes the rulebook.
```

Residue: A complaint is the event that transfers authority.

### 20. Composite Cross in the Field

Lane: distant-organ · stacked candidate · stack E · d16→18 3→3 · empty cells 0 · nearest (r1) Hackathon and jam, Design-thinking loop

Sketch: (Seed banking, evolutionary plant breeding.) Twenty parent ideas are mixed into one population and released to a set of households. They are left to cross and self-select under local conditions for several seasons. The breeder's only job is to harvest, count, and re-sow, with no selection.

```
CCP-2019 "after-school hours" · 20 parents · 14 households
Season 1: 20 present
Season 4: 6 parents persist; 3 recombinants nobody released:
  - "homework at the laundromat while the wash runs"
  - "older sibling paid in screen time by the neighbor"
  - "the bus driver's last loop is a reading hour"
Breeder log: harvested, counted, re-sown. No selection made.
```

Residue: "No selection made."

### 21. Inherited Itch

Lane: fish-water-flip · stacked candidate · stack G · d16→18 3→3 · empty cells 0 · nearest (r1) Backcasting, Value engineering FAST, Feynman's dozen problems (+2)

Sketch: An unfinished idea is left in a will. The heir may work on nothing else until they add exactly one generation of variants and name an heir of their own.

```
Will of M. Okafor, clause 9:
"To my niece I leave the self-sorting compost bin and its 41 failed versions.
 She may not begin another idea until she has added a 42nd and named an heir."
```

Residue: "May not begin another idea until…"

### 22. Misremember on Purpose

Lane: rorys-six · stacked candidate · stack D · d16→18 3→3 · empty cells 0 · nearest (r1) Incubation and hypnagogia, First-principles teardown, How Might We reframing (+6)

Sketch: You write the category down, seal it, and after 40 days reconstruct it from a three-word stub; the drift between the original and the reconstruction is the candidate.

```
Day 0  (sealed): "a checkout flow for buying used tools from neighbors"
Day 40 (stub):   tools · neighbors · checkout
Reconstruction:  "a library where you check out your NEIGHBOR for an
                  afternoon, and their tools come with them"
Drift harvested: borrow the person, not the object.
```

Residue: Memory rebuilds toward desire.

### 23. Nose-Blind Census

Lane: wrong-medium · stacked candidate · stack F · d16→18 3→3 · empty cells 0 · nearest (r1) Derive and detournement

Sketch: A house perfumer bottles every known idea in the category as its own scent. The ideator sits in a sealed room with all the canon vials open until olfactory fatigue erases them. They then walk a corridor of unlabeled strips dipped blind from the perfumer's whole organ, and they name an idea for anything that still registers, because a fatigued nose can't perceive anything already known.

```
14:00  vials 1–103 uncapped (the catalog). door shut. no talking.
14:38  "I smell nothing." canon extinguished.
14:39  corridor, strips A–R, dipped blind from the organ.
       A — gone   B — gone   F — "cold iron, then honey"  ← still lit
       F named: "a method where the judge arrives first and leaves before the ideas"
```

Residue: Habituation as the coronagraph.

### 24. Goodwill Carve-Out

Lane: distant-organ · stacked candidate · stack I · d16→18 2→2 · empty cells 2 · nearest (r1) Affinity diagram KJ

Sketch: (Double-entry bookkeeping, purchase-price allocation.) The people who use the category state what they actually "pay" for it in money, time, and loyalty. Every identifiable feature is valued and subtracted, and the remainder is booked as goodwill. Ideation is the auditor's demand to carve named new assets out of the goodwill until little is left.

```
PURCHASE PRICE ALLOCATION · "the corner barbershop" · valued by its regulars
Consideration: $45 + 2 hrs/month + loyalty across 3 house moves = 100 units
Identifiable: haircut 38 · chair 4 · location 9
Goodwill: 49
Carve-outs: "being expected" 17 · "overheard street news" 12 · "a witness to your aging" 11
Goodwill carried forward: 9
```

Residue: "A witness to your aging" as a line item.

### 25. The Lent Glove

Lane: empty-cell · stacked candidate · stack H · d16→18 2→3 · empty cells 1 · nearest (r1) Biomimicry, Lead-user method, Jobs-to-be-Done (+1)

Sketch: A wheelchair user lends one worn glove to a design studio for a season, and every idea has to be read out of that glove. The owner visits weekly and may add one rule, or recall the glove, which ends the run.

```
Week 3 — owner's rule: "No ideas about the chair. Only about the hand."
  Notes: palm seam blown at the base of the thumb, left hand only.
  → candidate: a thumb-heel rail on push-doors, not a better glove
Week 5 — owner's rule: "Read the smell."
  → candidate: wipe stations at the bottoms of public ramps, where rain pools
Week 7 — owner recalls the glove. Run closed. 11 candidates.
```

Residue: Read the wear, not the person.

### 26. The Monday Rule Kid

Lane: empty-cell · stacked candidate · stack C · d16→18 2→3 · empty cells 1 · nearest (r1) Biomimicry, Defamiliarization ostranenie

Sketch: A team works for a month from one question a child asked. Every Monday the child sets the rule for how the team may answer it that week.

```
Source (fixed, from Ada, 6): "Why does the bin eat on Thursdays?"
Mon wk1, Ada's rule: "You have to say it like the bin."
  → "I am hungry on Tuesday too." → candidate: a second, small pickup for food scraps only
Mon wk2, Ada's rule: "No trucks."
  → candidate: bins that roll to the corner on a shared slope, a neighbor's turn each week
Mon wk3, Ada's rule: "It has to be nice to the bin."
```

Residue: One question, many rule regimes.

### 27. Tenant Ballot on Method

Lane: fish-water-flip · stacked candidate · stack C · d16→18 2→3 · empty cells 0 · nearest (r1) Generate-N-and-cull, Six Thinking Hats, Brainwriting 6-3-5 (+5)

Sketch: Residents never propose ideas. Each week they vote on which ideation method the inventors may use, and they can write their own methods onto the ballot.

```
Block 7 Residents' Method Ballot, week 31
[ ] Inventors must live on floor 3 for the week ............ 12
[x] Inventors may only ask questions starting "why not" ...... 31
[ ] Write-in: "No idea that needs a phone to work" ........... 19
Result: "why not" rule in force until Sunday.
```

Residue: Residents write their own methods onto the ballot.

### 28. Disposal Register Reconstruction

Lane: distant-organ · stacked candidate · stack D · d16→18 2→2 · empty cells 0 · nearest (r1) Backcasting, Value engineering FAST, Consult-advisers fan-out

Sketch: (Archival appraisal.) The archive keeps a register of everything it destroyed: title, dates, extent, and the reason for destruction. Ideation means rebuilding a destroyed series from its register line alone and accessioning the rebuild as new.

```
DISPOSAL REGISTER · Parks Dept · 2004
Ref 2004/117  "Proposals: night uses of playgrounds"  1998–2001  0.3 lin m
Reason: superseded, no continuing value · Authority DA-55
Reconstruction 2026: "swings that light the playground as they move" ·
  "adult-only swing hours after 22:00" · "a night custodian who pushes"
```

Residue: A census of the known-lost.

### 29. Suspense Account Clearing

Lane: distant-organ · stacked candidate · stack I · d16→18 2→2 · empty cells 0 · nearest (r1) Multi-agent debate swarm

Sketch: (Double-entry bookkeeping.) Every idea is posted as a balanced entry: it debits what it consumes and credits what it gives back. Any amount that won't balance goes to Suspense. The books roll weekly and never close, but Suspense must be cleared to zero at each cutoff, so someone has to invent the entry that explains the residue.

```
JOURNAL · category: public libraries · period w/e 2026-12-04
#41  Dr Patron attention 3   Cr Quiet          3     balanced
#42  Dr Staff hours      8   Cr Shelved returns 5    diff 3 → Suspense
#43  Dr Late-fee waiver  2   Cr —                    diff 2 → Suspense
Suspense at cutoff: 5
Clearing #44: Cr Suspense 5 · "staff hours are lent out like books, two per card"
```

Residue: Conservation as a forcing function.

### 30. Constraint Sublet

Lane: rorys-six · `boundary` (observer flag) · stacked candidate · stack G · d16→18 2→2 · empty cells 0 · nearest (r1) Reverse brainstorming, Pataphysics, Upside-down Sky (+2)

Sketch: A studio that has finished its constraint year sublets the constraint, with its exhibits and dead ends, to another studio as a furnished flat to live in for the next year.

```
TO LET: "no screens" · furnished · 1 yr remaining on the vow
Includes: 22 exhibits, 140 dead ends (labeled), one half-built cup-thermostat
Tenant obligations: add ≥10 exhibits; leave the dead ends where they are
Prior tenant's note: "don't try light-up anything, we did, it's a screen"
```

Residue: "Leave the dead ends where they are."

### 31. The Eraser Holder

Lane: fish-water-flip · candidate · d16→18 2→3 · empty cells 0 · nearest (r1) Synectics, Affinity diagram KJ, Quads-PREP variable injection

Sketch: The person the idea is for holds the only eraser. Each round they strike one word from the brief, and the inventors generate against whatever is left until the brief is one word long or empty.

```
BRIEF r0: "a quieter, cheaper dishwasher that fits under the sink in a rented flat"
Renter strikes "dishwasher".
r1: steam-sterilising drying rack fed by the kettle; a dish rota with
    a jar of fines; plates that nest wet and drip into the plant pot
Renter strikes "cheaper".
BRIEF r2: "a quieter ___ that fits under the sink in a rented flat"
r2: an under-sink bed for the cat; a sound-dampening cupboard that
    takes the fridge's hum
```

Residue: The brief shrinks to one word, or to nothing.

### 32. Foster Problem

Lane: rorys-six · candidate · d16→18 2→3 · empty cells 0 · nearest (r1) Defamiliarization ostranenie

Sketch: A household adopts an unsolved category for a month as a fostered guest with a fridge card and its own chair at dinner, and the family's offhand remarks are the yield.

```
FOSTER LOG · week 3 · guest: "a funeral that isn't sad"
Tue  Gran: "Mine should be a bring-and-buy. Sell my teapots."
Thu  Dev (9): "the dead person leaves a different voicemail for everyone"
Sat  nobody mentioned it. Guest's chair used for laundry.
Sun  Mum, washing up: "a funeral you RSVP to while you're still alive"
```

Residue: Nobody feels they're brainstorming.

### 33. Conductor's Single

Lane: distant-organ · candidate · d16→18 2→2 · empty cells 0 · nearest (r1) Hyperslice-jr greedy diversity

Sketch: (Change ringing.) Ideation is rung as one continuous touch, with each row one adjacent swap away from the last. A falseness table holds every catalog star and every row already rung. When a lead end comes up false, the conductor must call a Single there, and the band is routed onto a course nobody chose. The unit that has to be new is the whole touch, not the row.

```
Lead 4 end: 1 3 5 2 6 4   ≡ star #19 SCAMPER        FALSE
Conductor: "Single!"  (1234 at the lead end)
Lead 4 end, rerung: 1 3 5 2 4 6 → "a substitution performed by the thing being substituted"
Touch: 288 rows · true · 0 stars revisited
```

Residue: Novelty of a trajectory, not of a point.

### 34. General Average Adjustment

Lane: distant-organ · candidate · d16→18 2→2 · empty cells 0 · nearest (r1) Pataphysics, Decay-as-instrument

Sketch: (Maritime law, York-Antwerp style.) When a session is in peril, the master jettisons one participant's strongest idea to save the voyage. The average adjuster then requires everyone whose idea benefited to contribute a piece of it, in proportion to their benefit. The assembled compensation is the new idea.

```
GENERAL AVERAGE STATEMENT · voyage "rethink the town fair" · hour 2
Sacrifice: R · "the fair runs backwards, cleanup to setup"  (jettisoned)
Contributions:
  A "fair at night"     → 'lanterns'                   share 0.40
  K "fair on a boat"    → 'it can't stay'              share 0.35
  T "fair in winter"    → 'coats stay on'              share 0.25
Award to R: "a winter night fair on a barge that drifts off at the end, taking the mess with it"
```

Residue: Sacrifice as the generator.

### 35. Hand-me-down Brief

Lane: fish-water-flip · candidate · d16→18 2→2 · empty cells 0 · nearest (r1) Protected slack

Sketch: Whoever has just received an idea writes the next brief for a stranger. The chain of briefs written by the people they serve has no end and no owner.

```
#3,118 received: "a bench that remembers who sat on it last" (from #3,117)
#3,118 writes:   "Someone needs: a way to know my neighbour's light being off is fine."
                  -> routed to #3,119
```

Residue: Receiving obliges you to ask.

### 36. Shrinking Alphabet

Lane: rorys-six · candidate · d16→18 2→2 · empty cells 0 · nearest (r1) Pataphysics

Sketch: Each idea a studio publishes permanently retires every content word it used, so the studio's vocabulary for the category shrinks idea by idea for years.

```
LEXICON · studio Minnow · category: chairs
Retired (217): seat, back, leg, comfort, ergonomic, stack, rock, swivel...
Idea #218, using only live words:
 "a felt ledge at knee height running round the room's wall"
Now retired: felt, ledge, knee, wall
```

Residue: A word is spent forever once it's published.

### 37. Anomaly Harvest

Lane: fish-water-flip · stacked candidate · stack I · d16→18 1→2 · empty cells 0 · nearest (r1) Biomimicry, Divinatory chance operations, Temperature cranking

Sketch: Plant cheap sensors for a week in places that have nothing to do with the category. Any reading nobody can explain becomes a seed.

```
Sensor C (vibration, library stairwell): spike at 03:12 every night.
Cause: boiler cycle.
Seed for "library services": a 03:12 service. Book returns drop down a chute
that rings the stairwell, so night-shift readers hear the library breathing.
```

Residue: Sensors planted where the category isn't.

### 38. Keeper of the Week

Lane: fish-water-flip · stacked candidate · stack C · d16→18 1→2 · empty cells 0 · nearest (r1) Protected slack

Sketch: Residents of a care home take turns as Keeper. For one week, the Keeper sets the rules by which staff must generate ideas about the home, and each Keeper may keep or overturn the previous Keeper's rules.

```
Keeper wk 48: Mr Dube.  Rule: "Every idea must work for someone who can't stand up."
Keeper wk 49: Ms Arlo.  Rule: "Keep Dube's rule. Add: and it must make a sound."
Staff log wk 49: tea trolley that chimes at each door; a seated-height doorbell
                 that plays the resident's chosen note.
```

Residue: Each Keeper may keep or overturn the previous Keeper's rule.

### 39. Conflict Probe Vectoring

Lane: distant-organ · candidate · d16→18 1→1 · empty cells 0 · nearest (r1) Hyperslice-jr greedy diversity

Sketch: (Air-traffic control.) Each idea is traffic with a heading: where it will drift over its next three revisions. A conflict probe projects every track forward and alerts when two ideas, or an idea and a known star, will lose separation. The controller issues a heading change before the conflict happens. The sector is staffed continuously.

```
STCA ALERT  IDEA-07 hdg 040 "subscription repair kits"
            vs STAR-24 Blue Ocean ERRC · loss of separation in 2 revisions
CTL:     "IDEA-07, turn right heading 110, climb to 'kits are inherited, not sold'."
IDEA-07: "Right 110, 'kits are inherited', IDEA-07."
```

Residue: Steer against regression toward the catalog before it happens.

### 40. No Cure, Prevention Pay

Lane: distant-organ · candidate · d16→18 1→1 · empty cells 0 · nearest (r1) Jobs-to-be-Done

Sketch: (Maritime salvage law, special compensation.) Salvors are paid for any idea that stops harm from spreading out of the category into its surroundings, even if nothing in the category itself is saved. So ideation sails toward the spill, not toward the cargo.

```
SPECIAL COMPENSATION CLAIM · category: food delivery apps
Property saved: none
Harm prevented: courier double-parking blocking the bus lane on Elm St, 18:00–20:00
Measure: "orders on Elm queue at the bus shelter; the courier rides the bus the last 200 m"
Tariff: 2.1 × effort expended
```

Residue: Sail toward the spill, not the cargo.

### 41. Handicap Ideation

Lane: rorys-six · candidate · d16→18 1→1 · empty cells 0 · nearest (r1) Alien Eye, Role Reversal, SDEE role-casting mutation (+1)

Sketch: Constraints are handed out like golf handicaps, so the most senior or successful ideator carries the most rules and the newcomer carries none.

```
ROUND 3 · category: "a better hospital discharge"
Dr Hale (chief, 31 yrs): no paper · no app · no staff time · ≤20 words · must work at 3am
Priya (porter, week 2):  no constraints
Hale:  "a wristband that turns green when pharmacy's done"
Priya: "the family books the discharge slot online, like a haircut"
```

Residue: The handicap is a badge, and it keeps seniors from swamping the floor.

## Biases revealed

These are the "of course" items that showed up in the decay and that nobody had said out loud.

1. **The beneficiary became the universal solvent.** 68 of 115 glimpses sit on S11 tails, against 6 of 103
   stars. All five lanes routed through "the people the idea is for", including Distant Organ (ledgers, salvage
   law, seed banks) and Wrong Medium (looms, acequias, sand tables). The mask caused part of this, because its
   four empty cells all involved S11=T. Under it sits an assumption nobody stated: the beneficiary is one local,
   articulate, benign, available human who can hold a pen, show up on Monday, and rule "drawer" or "not drawer".
   The examples are an 81-year-old, a six-year-old, a night nurse, a tenant. No glimpse imagined a beneficiary who
   is absent, aggregate, future, non-human, hostile, or unable to speak.
2. **A bright region was never surveyed, so it came back as false discovery.** Most of the 58 satellites are
   mainstream service-design, market-research, and civic-participation practice: cultural probes, perceptual-map
   gaps, the repertory grid, fake-door tests, complaint and returns mining, Repair Café, participatory budgeting,
   Open Space Technology, shadowing, field testing, and positive deviance. The S3×S11, S11×S12, and S11×S16 cells
   looked empty partly because the surveyors took "ideation canon" to mean creativity techniques, not research
   methods. Stacks B and K should be bright stars before round 2.
3. **O7 and O8 survived every flip.** All 18 Wrong Medium specimens end by translating the medium back into a
   quoted English idea ("→ "…"", "Named:", "Logged:", "Kept:"), and only 16 of 115 glimpses sit on S7 tails. The
   medium worked as a scrambler with a sentence read off the result, which is why 6 of the 18 wrong-medium
   glimpses decayed into stack J (material divination). The assumption that an idea is a nameable phrase is the
   strongest unsaid one in this round.
4. **Paperwork as legitimacy.** The dark sides of S4 and S11 were mostly reached by inventing an institution and
   drafting its form: a charter, deed, will, ballot, ledger, register, examiner's stamp, notice to mariners,
   salvage claim, general-average statement, or constitution. The method still travels as text (O19 kept), even
   where S9 says it's bound to a venue.
5. **Methods are proven on consumer and civic briefs.** Almost every specimen tests its method on a bus stop, a
   kettle, a parking ticket, a clinic, or a school lunch. None tests one on a scientific, mathematical, artistic,
   or software category, and only Wild Relative Backcross runs a method on "ideation methods" itself. The unsaid
   assumption: a method is shown to work by producing a gadget or a service.
6. **Humans in rooms.** The unit allows "a set of agent lanes", but only two glimpses let a model or an agent lane
   do the work: the "designer or model" in Resident-Defined Distance, and the "Lane-3" salvor in Derelict
   Boarding. Avoiding the "AI-powered" house glare seems to have pushed observers away from agent-native methods
   altogether.
7. **Two unsaid assumptions, now slices.** One is that authority follows rank (proposed **O23**, now S17: 35
   glimpses against 2 stars on the status-inverted side). The other is that the runner decides when generation
   happens (proposed **O24**, now S18: 15 glimpses against 1 star on the event-fired side).
8. **Instrument glare: `?` placements act as wildcards.** 62 of 115 glimpses list a `?`-heavy star among their
   nearest stars: Hackathon and jam has 5 `?`s, and Protected slack, Biomimicry, Affinity diagram KJ, and
   Pataphysics have 3 each. Both distance-0 hits came from wildcards or a missing dimension. Distances are
   deflated unevenly, so the controller should resolve those `?`s before the r2 mask or read their nearest-star
   hits with suspicion. This lane left the stars as they were, per the request.
9. **Mirror quads went back to the light.** All four mirror-quad glimpses decayed: Blindfold Ballroom,
   Lost-and-Found Flicker, and Stove Session became halos, and Palate Fast became a hallway. Pushing an H×H cell
   into one extra dark slice doesn't escape the lit side.

## New slices

Both slices are now in `sky.json`, and every one of the 103 stars and 115 glimpses is placed on them explicitly.
[`03-slices.md`](03-slices.md) hasn't been edited, so the controller should add these two rows and items O23 and O24 when preparing
round 2.

| ID | Razor | Heads (lit) | Tails (dark) | Star tails | Star `?` | Glimpse T | Trigger glimpse |
|---|---|---|---|---|---|---|---|
| S17 | status (O23: authority follows rank or expertise, and respectable sources get top billing) | status-neutral: authority and billing follow the runner, expertise, peers, or a flattened procedure; sources are respectable | status inverted on purpose: the low-ranked, defeated, harmed, or déclassé (people or sources) get authority, the first word, or top billing | Counterinduction, Upside-down Sky | Rorys Six, Pataphysics, Sutherland context shift, Role Reversal, Chindogu, Be-obvious spontaneity | 35 | rorys-six: Poor Relation (d 0→1, nearest Brainwriting 6-3-5 / Nominal Group Technique) |
| S18 | trigger (O24: the runner decides when generation happens; methods are called, not triggered) | on demand: the runner starts each generating step (calls a session, draws a card, fetches an input) | event-fired: the method waits, and an unbidden outside event (an overheard fragment, a failure, a complaint, a return, an anomaly) fires each step | Feynman's dozen problems | Incubation and hypnagogia, Protected slack | 15 | fish-water-flip: Eavesdrop Completion (d 0→1, nearest Biomimicry) |

Every star not listed is H. (The JSON spells it "declasse" in plain ASCII.)

- **Effect.** 43 glimpse distances changed. Before, the distribution was d0 2, d1 26, d2 43, d3 27, d4 15, d5 2.
  After, it is d1 22, d2 33, d3 30, d4 22, d5 7, d6 1.
- **Caveat.** With a single tails star, the report now calls S18 a "faint (one star dark)" edge and lists several
  S18-tails cells as surprising empties (S4=H×S18=T, S3=H×S18=T, and others). Those are one-star artifacts of
  Feynman's dozen problems, not hidden biases.
- **Suggested, not added: split S11.** Its tails merge two things: the people the idea is for supply the content
  (Lead-user method, Jobs-to-be-Done), and players rewrite the rules (Nomic). Stack C sits in the gap, with
  beneficiaries owning the process rules and professionals owning the content. No glimpse reached distance 0
  because of this, so the slice wasn't added. It's worth adding if round 2 should measure C properly.

## Next filters

| # | Filter | Aimed at | Aim (filled in) | Seed |
|---|---|---|---|---|
| 1 | **Alien Eye** (receives embers) | Bias 1, the cozy, articulate, local beneficiary; also bias 6 | Design the method first for a beneficiary who can't attend, speak, vote, or hold a pen: a river catchment, the tenant who moves in in 2127, an aggregate (all 30,000 people in a postcode, none of them individually), someone the category serves against their will, the agent lanes running the method, or the machine that reads its output. No single, named, sympathetic person. | "Designed first for <reader>, what does the method look like, and how does everyone else cope?" |
| 2 | **Wide Field** | Bias 3: O7 and O8 survived every flip, and every specimen ends in a quoted, nameable idea | Remove "the method returns a nameable idea" (O7 + O8) and put nothing back: no sentence, no named artifact, no "Logged: …" line. The method still has to take a category and leave it changed. Hallways are expected; they mark the edge. | "Remove 'a candidate is a nameable phrase' and don't put anything back. What's left?" |
| 3 | **Binary Star** | Bias 2, the clustering on Lead-user method and Jobs-to-be-Done (S6, S11, and S15 tails) | Lead-user method (harvest outsiders' hacks: open, user-sourced, fit-seeking) and its farthest star, Closed-season kitchen lab (closed for months, insiders only, every experiment cataloged; 10 differing slices from both Lead-user and JTBD). Infer the dimension that joins them, then mirror both on some other dimension. | "Lead-user method and Closed-season kitchen lab are opposites along <dimension>. What is their joint opposite?" |

**Embers go to Alien Eye.** Most of the residue carries the cozy-beneficiary flavor: the owner's veto, the
grower's note, "I like the click". Relighting it for absent, aggregate, or non-human readers is the likeliest way
to push it out of that cluster. Wide Field and Binary Star should get only the mask. A shortlist of the strongest
residues, all from glimpses that decayed:

- Import the neighbouring field's rejects, not its successes (Dry Trap Smell Test).
- The vat can refuse: no dipping on sulking days (Indigo Vat Keeping).
- Kiln adjacency decides whose premise an idea borrows, and a crack doubles the idea (Anagama Reading).
- The compensation needed to reach two unlit cells at once is the idea (Kinesphere Census).
- Every "unable" must carry an alternative (Unable Log).
- Every unmatched item must be cleared to zero by an entry (Counterparty Reconciliation).
- Saturate the judge with X until X stops reading as new (Palate Fast).
- Discards are typed by how they left, not by why they failed (Flotsam Jetsam Lagan Derelict).
- The mask is never read aloud, so you learn it only by hitting it (Stove Session).
- Each person follows only their own line, so nobody holds the whole (Blue Line Band).
- Every noun cites an observation timestamped today (Provenance Lock).
- Every entry ends "therefore someone could…" (Lighthouse Clause).
- Find the invariant at the zero-amplitude point of the fashion cycle (Amphidrome Hunt).
- Long floats, runs of skipped known ideas, read as negative space (Pick-Up Commons Loom).
- Low-water slots where the obvious is mandatory (Port Idea Tables).
- The idea tag travels with the object to its absent owner (Lost-and-Found Flicker).
- A world-state bulletin that forces every idea to be refiled when its letter rolls (Information Kilo).

## Favorite hot pixels

- **Dry Trap Smell Test** (wrong-medium). Each "of course" assumption is a P-trap, so let one dry out and smell
  what comes up the drain:

  ```
  Day 9, tenant in 3B: "it smells like the courthouse downstairs."
  Logged → "the verdict comes first; ideas are appeals"
  ```

- **Palate Fast (mirror quad C)** (empty-cell), a hallway. A month of narrow reading moves the judge's memory, and
  "new" moves with it:

  ```
  Jan 1, re-judging the same list: "a social network for gardeners" — OLD (yawned)
  ```

  What it taught: reshaping the novelty reference is judging. The category edge sits between moving the baseline
  and generating against it.
- **Information Kilo** (distant-organ), a hallway. Refiling every idea when the world-state letter rolls is
  maintenance, and it generates only when the world changes. The edge it shows: a method that only re-expresses
  old ideas under a new state has left the unit.

Funny decays that aren't hot pixels:

- Snooze Tithe, a ghost: `06:40  you: "ticket is a haiku"` → `👍 2  👎 9   → GET UP`
- Constraint Auction, a ghost: `LOT 8  "Team A's idea must include a goat"               → SOLD to B, 55`
- Stove Session, a halo: `Facilitator: "That one burned." Card goes in.`
- Lost-and-Found Flicker, a halo: `Tag on 211: "Your umbrella invented rent-by-the-raindrop. You may claim both."`
