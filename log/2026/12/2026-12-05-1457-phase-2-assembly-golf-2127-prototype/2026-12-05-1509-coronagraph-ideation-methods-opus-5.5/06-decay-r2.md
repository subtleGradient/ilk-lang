Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5|coronagraph: ideation methods]]

# Decay log, round 2 (spectroscopist)

The r2 spectroscopist lane checked 54 glimpses from three observer lanes (alien-eye 17, wide-field 19,
binary-star 18). Section-divider headings were skipped. Every glimpse is placed on all 18 slices in
`sky-r2.json` under `glimpses`, as `<lane>: <glimpse name>`. Any `boundary` tag is dropped from the key and kept
in the table below. The `darkness.py --top 20` output from that placement is saved verbatim in
[05-darkness-r2.md](05-darkness-r2.md). Two new slices (S19, S20) were then added to `sky-r2.json`, with every
star and glimpse placed on them, and `darkness.py` reran cleanly (248 stars · 20 slices · 54 glimpses). That
output is in [05-darkness-r2b.md](05-darkness-r2b.md). `stars` was otherwise left as it was. The column
**d18→20** gives the nearest-star distance before and after the new slices. **Nearest** is the 20-slice nearest
star; names that start with `r1` are round-1 glimpses, which are now part of the mask.

Prior-art checks: the web-search tool returned HTTP 402 again, so two references were fetched directly (Wikipedia:
Future Library; arXiv: Creative Adversarial Networks). All other citations come from memory and should be read
as "nearest known neighbor", not as verified sources.

## Tally

| Class | alien-eye | wide-field | binary-star | total |
|---|---|---|---|---|
| stacked candidate | 1 | 1 | 2 | 4 |
| candidate | 3 | 8 | 0 | 11 |
| new slice + candidate | 1 | 0 | 0 | 1 |
| satellite | 9 | 4 | 14 | 27 |
| satellite + new slice | 2 | 0 | 1 | 3 |
| halo | 1 | 0 | 0 | 1 |
| ghost | 0 | 0 | 0 | 0 |
| hot pixel · hallway | 0 | 6 | 1 | 7 |
| **all** | 17 | 19 | 18 | 54 |

16 of the 54 glimpses survive as candidates (4 of them stacked). 8 glimpses re-found a round-1
glimpse (marked "r1 echo"). Wide Field supplies 9 of the 16 candidates and 6 of the 7 hallways. That
isn't a sign of value: deleting O7 and O8 puts a glimpse far from every star by construction, and the
boundary sits right next to it. Binary Star decayed almost entirely into design-research satellites (see
Biases, item 6). Darkness is not value.

## Classification table

Stack letters continue from round 1 (N to T; O is skipped so it isn't confused with the O-numbers) and are
explained under **Stacks** below. A letter followed by `·` marks a sighting: the glimpse touches the stack's
core but is classed on its own merits. "Cluster" marks a same-lane group, which isn't a stack.

| # | Glimpse | d18→20 | Nearest (20 slices) | Class | Stack | Reason | Residue |
|---|---|---|---|---|---|---|---|
| 1 | alien-eye: Hydrograph Submissions | 4→5 | Service blueprint and journey map, r1 fish-water-flip: Lighthouse Clause, r1 empty-cell: Single-Song Village (+2) | satellite |  | Inverse design: state the target response (here a runoff curve, as in drainage-design runoff targets) and solve for what produces it. The naming room is the solver. | The beneficiary's only language is the submission format, and nouns come after the curve. |
| 2 | alien-eye: Return-Period Zoning | 3→3 | Bisociation and forced mashup, Imposed constraint, Random stimulus oracle (+22) | satellite (r1 echo: Port Idea Tables) |  | Port Idea Tables' strangeness dial and low-water slots, with the printed schedule swapped for focusing events (Kingdon's policy windows: a disaster opens room for radical proposals). | An idea must share the event's return period: a 1-in-37 flood licenses only what happens once in 37 years. |
| 3 | alien-eye: Fractional Resident | 0→1 | Backcasting, Value engineering FAST, Personas | new slice + candidate | cluster X | d=0 to Personas, yet its beneficiary is an aggregate who is nobody, so S19 was added. The 1943 Norma statue and Daniels' 1952 no-average-pilot finding treat the mean as a failure, not a brief. | Rounding is a foul. |
| 4 | alien-eye: The One-Face Rule | 0→1 | Morphological box | satellite + new slice | cluster X | Rose's population strategy (shift the whole distribution, 1985) with Deming-style "bring data" rules on what may be submitted. d=0 to Morphological box until S19. | A singular pronoun voids the card. |
| 5 | alien-eye: Truant's Commission | 0→1 | Complaint and returns mining | satellite + new slice | P | Harm reduction (make the evasion safer, never harder) plus paving desire paths. d=0 to Complaint and returns mining, whose signal is voice, not exit, so S20 was added. | Forbidden verbs: catch, prevent, enforce, deter. |
| 6 | alien-eye: Ransom Refund Ledger | 2→3 | Contextual inquiry and shadowing, r1 fish-water-flip: Drawer of Disappointments, r1 empty-cell: Losers Legislate (+3) | satellite (r1 echo: Counterparty Reconciliation) |  | Administrative-burden accounting (Herd & Moynihan's "time tax") and treatment-burden counts in minimally disruptive medicine, kept on r1's reconciliation ledger. | An uncleared debit is the next brief. |
| 7 | alien-eye: Uninstall First | 0→1 | Biomimicry, Role-splitting council, SCAMPER (+2) | satellite | N | Working backwards from a downstream document (press-release-first, README-first) plus design for disassembly. S19 separates it from SCAMPER. | Infer the object from its removal sheet. |
| 8 | alien-eye: Ghost Supplier Pass | 1→2 | Backcasting, Value engineering FAST, Multi-agent debate swarm (+1) | satellite |  | Collapse informatics and permacomputing dependency stripping, plus Value engineering FAST's function substitution, iterated. It's also this project's own assembly-golf-2127 premise (local glare). | Stop when the bill of materials reads "sun, water, gravity, hands, this building". |
| 9 | alien-eye: Mislead the Excavator | 2→4 | Kano model, r1 distant-organ: Gap Commission | satellite |  | Breaking category conventions (TBWA's Disruption: convention, disruption, vision), seen through *Motel of the Mysteries* (Macaulay 1979) and garbology (Rathje). | Read the category's conventions only from what it throws away today. |
| 10 | alien-eye: Diff of Twins | 1→2 | r1 rorys-six: Shrinking Alphabet | satellite |  | Query-by-committee keeps the points where models disagree (Seung et al. 1992). LLM ideation studies dedupe parallel samples and report how much repeats (Si et al. 2024). | Agreement between blind twins measures the request's own glare. |
| 11 | alien-eye: Lane Sulk Docket | 3→4 | r1 empty-cell: Losers Legislate, r1 empty-cell: Keeper by Defeat | candidate |  | The workers' refusals, each with a reason, redraw the category and fire the next round. The andon cord and Open Space's law of two feet stop or leave a session, but neither redraws its category. | A refusal is an event that carries a boundary. |
| 12 | alien-eye: Customs Hold | 2→3 | Hyperslice, Hyperslice-jr greedy diversity | stacked candidate | Q | Creative Adversarial Networks (Elgammal et al. 2017) push work away from every known style class but never name a new one. Here the missing heading becomes the next category. | Import the neighbouring chapter's rejected classifications. |
| 13 | alien-eye: Coin-Flip Judge Mining | 0→1 | Pol.is opinion mapping | candidate |  | A machine judge's exact ties are read as a missing axis, and generation aims there. Uncertainty sampling queries a model's 50/50 points for labels, and the repertory grid draws axes out of people; neither generates on the gap. d=0 to Pol.is until S19. | Look for where the judge can't see, not where it's saturated. |
| 14 | alien-eye: Missing Column Census | 1→2 | Blue Ocean ERRC grid, Hyperslice | halo (of Hyperslice; r1 echo: Gap Commission) | cluster X | Adding a census column is adding a razor, and the items it implies are Hyperslice's hallway. The aggregate framing is the only change (d=1 before S19). | Amend the form that counts the beneficiary. |
| 15 | alien-eye: Birth Register Tick | 2→3 | Generate-N-and-cull, Six Thinking Hats, Brainwriting 6-3-5 (+3) | satellite |  | Katie Paterson's Future Library (one manuscript a year from 2014, unread until 2114) and cohort time capsules. The birth carries no content, so it works as a metronome. | The beneficiary's own arrival is the trigger. |
| 16 | alien-eye: Refuser Bot Walk | 2→3 | Critical incident technique | satellite | P· | Dark-pattern crawlers (Mathur et al. 2019, about 11,000 shopping sites) and monkey testing held to the unhappy path. | A ticket for a person who wants nothing but the ride. |
| 17 | alien-eye: Fabric-Pinned Ideas | 4→5 | r1 empty-cell: Tenants' Atlas of Failed Fixes | candidate |  | A Slip-box whose address space is the building's own surface, kept across tenancies, with novelty judged only against what is written at that spot. Builders' pencil notes in roofs exist; nobody runs them as a catalog with an adjacency rule. | The object outlives its ideators and holds the catalog. |
| 18 | wide-field: Ghost Facing | 4→4 | Evolutionary ideation, Derive and detournement | satellite (r1 echo: The Blank Button) |  | A fake door that is never counted and never taken down. Mendeleev's gaps with predicted properties (1871) are the older form. | A priced, dimensioned hole that must not be described. |
| 19 | wide-field: Pigeon Applause | 4→4 | Automatism and mediumship, Event scores and instruction art, Be-obvious spontaneity (+4) | candidate | cluster V | Random reinforcement grows private hypotheses in the players (Skinner's 1948 superstition experiment, run as a method). Pryor's creative porpoise (1969) rewarded novelty, not chance. | The clapper faces the back wall. |
| 20 | wide-field: Reasonless Return Desk | 4→5 | Dogfooding and field testing to failure, r1 empty-cell: Users' Salvage Yard, r1 distant-organ: Composite Cross in the Field (+1) | candidate | cluster V | Content-free random culling from the buyers' side: pressure with no brief. It's the same-lane twin of Pigeon Applause with the sign flipped. | Cut the reason field off at intake. |
| 21 | wide-field: Reference Swap | 5→5 | Automatism and mediumship | hot pixel · hallway |  | The new master is lot 7718 from last year's run, so the category recenters on a member it already had. Edge: moving the zero point to a known member is curation, a production-side Palate Fast. | Colorists are not told it changed. |
| 22 | wide-field: Slack Gauge | 5→5 | Morphological box, Affinity diagram KJ, Event scores and instruction art (+1) | satellite |  | Loosening a standard's tolerance is routine standards revision, and as a lever it is Protected slack granted to a whole category (compare regulatory sandboxes). | "Rationale: —": loosen without a target, so no brief leaks. |
| 23 | wide-field: Tilted Floor | 3→3 | Protected slack, Derive and detournement, r1 fish-water-flip: Idea Orchard | candidate | cluster W | A covert, cumulative bias in the making conditions, drawn by lot and never read. Sutherland context shift holds the substance fixed and reads the effect; this does neither. | "Notify staff: NO." |
| 24 | wide-field: Unreasoned Admission | 5→5 | Counterinduction | candidate |  | A standing gatekeeper rule admits one plain outsider a year and never explains, so practitioners re-infer the edge. Duchamp's *Fountain* (1917) was one entrant's provocation, and the Salon des Refusés was a separate show. | A precedent with no reasons belongs to each reader. |
| 25 | wide-field: Tool Fostering | 2→3 | Thinking with the hands, r1 wrong-medium: Skin Dry-Down Panel | stacked candidate | T | The practitioner's own tools come back carrying an unrelated trade's wear, unexplained and unreset. Band members swapping instruments is a known trick; lending the whole kit out of the trade is not. | Two items the owner doesn't recognize. |
| 26 | wide-field: Nameless Season | 1→2 | Participatory design and generative toolkits, Positive deviance | candidate | S· | A naming taboo for one season, after which the names are burned. Linguistic name taboo drives vocabulary replacement and omakase drops the menu, but nobody runs either to reshape a category. Not cosmetic, despite d=1 at 18 slices. | "Like that, but" as the only ordering grammar. |
| 27 | wide-field: The No Vote | 3→3 | Delphi method | hot pixel · hallway |  | A tally with nothing on the ballot ratifies dissatisfaction and generates nothing. Edge: dissatisfaction has to attach to something before it becomes a candidate. | "0 for, 9 against." |
| 28 | wide-field: Witness Residency | 3→3 | Event scores and instruction art | hot pixel · hallway (`boundary`) |  | An observer effect with no output, so the method can't tell generating from nothing (its observer said so). Body doubling and the Hawthorne effect are the neighbors. | "Exit interview: not held." |
| 29 | wide-field: Unrecorded Retirement | 4→4 | Protected slack | satellite (r1 echo: stack D) | R | Deliberate loss, with the reconstruction left to the trade. This is r1's lossy-memory drift (Marking Drift, Misremember on Purpose), produced by withholding instead of forgetting. | "Apprentices are asked not to ask how." |
| 30 | wide-field: JND Creep | 3→3 | Evolutionary ideation | candidate | cluster W | Neutral drift (Kimura 1968) run as a practice on the category's own members, below notice, with no selection and no log. Generative-art systems vary where people can see it; this stays hidden. | `--log /dev/null` |
| 31 | wide-field: Blind Merge | 3→3 | Generate-N-and-cull, Hackathon and jam, Evolutionary ideation (+8) | satellite (r1 echo: Composite Cross in the Field) |  | Unselected recombination released into the population, minus the census. | Isolate the lineage for ten years before the coin merge. |
| 32 | wide-field: Unwitnessed Batch | 2→2 | Derive and detournement | candidate | cluster W | One blind variant a year is hidden in the regular run, so the population drifts with no candidate ever named or claimed. | "Drinkers are not told which kegs." |
| 33 | wide-field: Index Burning | 3→4 | Lead-user method, Protected slack, r1 wrong-medium: Acequia Turn | hot pixel · hallway (`boundary`) | S | It reorders known members, and the new adjacencies are retrieval (Warburg's law of the good neighbour, left to handling). | "Staff will not reshelve." |
| 34 | wide-field: Unread Steering | 3→3 | Morphological box | candidate | cluster W | A random walk of the generator itself: unselected, uninterpreted steering that accumulates in a shared model. Temperature cranking loosens one sample, and nothing in the mask lets the generator drift as a lineage. | `accumulate: true`, `interpret: false` |
| 35 | wide-field: Silent Spectroscopist | 3→3 | Blue Ocean ERRC grid | hot pixel · hallway (`boundary`) |  | It edits a map of the known and generates nothing itself; any novelty happens in later lanes. Edge: perturbing the instrument is instrument work. | An unexplained razor edit unfixes the sky between rounds. |
| 36 | wide-field: The Holding | 3→3 | Be-obvious spontaneity | hot pixel · hallway (`boundary`) |  | Nothing in the category moves except the copy designation. Edge: a relationship change with zero content is the floor of S14 tails. | A passer-by chosen at the gate holds the founding text. |
| 37 | binary-star: Fallow Brigade | 1→2 | Hackathon and jam, Lead-user method | satellite | T· | A deprivation study (take the category away and log the substitutes), run on the house's own staff under an Imposed constraint. | The insiders lose their own category. |
| 38 | binary-star: Blackout Parish | 2→2 | Lead-user method | satellite |  | Deprivation research at town scale, by agreement with the council. | The substitutes that leave people unwilling to buy again. |
| 39 | binary-star: Rearguard Harvest | 1→2 | Contextual inquiry and shadowing, r1 empty-cell: Broke-Bring Night, r1 rorys-six: Grievance Lipogram | satellite |  | Non-use and lagging-user research (Satchell & Dourish 2009), plus extreme-user design at the trailing end. | "A version that doesn't need the year." |
| 40 | binary-star: Raccoon Desk | 1→2 | Complaint and returns mining | satellite | P | Misuse and abuse cases (Sindre & Opdahl 2005) and bear-proof bin design. Turning the exploit toward another user is Reverse brainstorming's flip. | An adversary's exploit becomes an affordance for someone else. |
| 41 | binary-star: Prank Ledger | 1→2 | Contextual inquiry and shadowing, r1 fish-water-flip: Tenant Ballot on Method, r1 distant-organ: Counterparty Reconciliation | satellite | P· | Design for appropriation (Dix 2007) and misuse studies, read for hostile intent. | Read an affordance from the intent to embarrass. |
| 42 | binary-star: Knockoff Bench | 1→1 | Contextual inquiry and shadowing | satellite |  | Competitive teardown aimed at your own copies: *The Knockoff Economy* (Raustiala & Sprigman 2012) and shanzhai iteration. | The copier's shortcut becomes a new product. |
| 43 | binary-star: Estate Jig Auction | 2→3 | Service blueprint and journey map, Contextual inquiry and shadowing, Diary study and experience sampling (+1) | satellite |  | Reverse engineering and experimental archaeology of a dead maker's tools. r1 Wild Relative Backcross is the nearest echo. | Decoding needs the maker's house. |
| 44 | binary-star: Last Hands | 1→2 | Contextual inquiry and shadowing, r1 empty-cell: Broke-Bring Night, r1 rorys-six: Grievance Lipogram | satellite | N | Design for disassembly and recycling, with end-of-life handlers interviewed as users. | "A motor that wants to leave." |
| 45 | binary-star: Apocryphal Menu | 1→1 | Kaizen suggestion scheme | satellite (r1 echo: stack D) | R | Lossy-memory drift with the guests doing the forgetting; the archive certifies the memory as false. | "Archive check: no such dish." |
| 46 | binary-star: Phantom Feature Register | 2→2 | Diary study and experience sampling, Kaizen suggestion scheme, r1 distant-organ: Counterparty Reconciliation (+1) | satellite (r1 echo: stack D) | R | Mental-model research already turns features users believe in into roadmap items. This is r1 stack D with the users doing the forgetting. | 41 tickets for a setting that never existed. |
| 47 | binary-star: Weeds Ledger | 3→3 | r1 wrong-medium: Marking Drift | satellite |  | Safety-II's study of work-as-done under load (Hollnagel 2014), plus Kaizen. | The overload threshold fires the camera. |
| 48 | binary-star: Warranty-Void Docket | 3→3 | r1 empty-cell: Users' Salvage Yard | satellite |  | The Lead-user method, fired by warranty denials. Firms adopting user mods and hiring modders is old practice. | The denial letter waits on the design review, and the part carries the owner's name. |
| 49 | binary-star: Callus Census | 0→1 | Lead-user method, Diary study and experience sampling, Focus group | satellite + new slice |  | Occupational-marks studies (Ronchese 1948) and ergonomics, with r1 stack H's wear-as-brief moved from the object to the body. d=0 to Focus group and Diary study, whose signal is voice, so S20 was added. | The product's hacks on the user, read as briefs. |
| 50 | binary-star: Amputation Register | 1→2 | r1 empty-cell: Apology Archive, r1 distant-organ: Counterparty Reconciliation | satellite | N· | The Lead-user method held to subtractive hacks (Adams et al. 2021 on overlooked subtraction; SCAMPER's Eliminate). | The amputated parts are mailed in. |
| 51 | binary-star: Key-Swap Season | 4→4 | Forum theatre, r1 empty-cell: Complainant's Chavruta | stacked candidate | T | Insiders generate sealed in a customer's home while the customer generates in theirs. Chef swaps trade kitchens between chefs, and shadowing visits without sealing anyone in. | "The airing cupboard is the oven." |
| 52 | binary-star: Plongeur's Season | 3→4 | Participatory design and generative toolkits, Participatory budgeting, Positive deviance (+1) | satellite |  | Chefs reading returned plates is ordinary kitchen practice (plate-waste audits formalize it), and giving the dishwasher the catalog is r1 Night-Shift Primacy's inversion. | "Nobody wants the foam." |
| 53 | binary-star: Orphan Hack Shelter | 3→3 | r1 empty-cell: The Already-Tried Shelf | stacked candidate | Q | The hack every category refused founds a new line. Erecting a new taxon for an unplaceable specimen is taxonomy, not ideation. | List the categories that refused it. |
| 54 | binary-star: Jubilee Return | 1→1 | r1 fish-water-flip: Keeper of the Week | hot pixel · hallway (`boundary`) | S | Returning the catalog generates nothing; it clears ground (its observer said so). Zero-based budgeting and elBulli's never-repeat rule are the neighbors. | "Cook as if we never had one." |

## Stacks (same core, reached by two or more lanes through different filters)

All three lanes share one model lineage (frame: the "same weights" rung), so stacking here is weak evidence.
"Lanes" counts lanes with a full member, then lanes including sightings.

| Stack | Core | Members by lane | Lanes | Class | Nearest known neighbors |
|---|---|---|---|---|---|
| N | Exit-first design: generate from how the thing leaves (its removal, its disassembly, its last handlers), not from its use | **alien-eye**: Uninstall First; **binary-star**: Last Hands, Amputation Register (sighting) | 2 / 2 | stacked satellite | design for disassembly and recycling; r1 Flotsam Jetsam Lagan Derelict, whose residue Alien Eye held as an ember |
| P | The unwilling or hostile party's workaround is the brief | **alien-eye**: Truant's Commission, Refuser Bot Walk (sighting); **binary-star**: Raccoon Desk, Prank Ledger (sighting) | 2 / 2 | stacked satellite | harm reduction; desire paths; misuse and abuse cases; design for appropriation |
| Q | The item every category refuses founds a new category | **alien-eye**: Customs Hold; **binary-star**: Orphan Hack Shelter | 2 / 2 | stacked candidate | Creative Adversarial Networks (deviate from every style, name none); erecting a new taxon; r1 Tenants' Atlas residue "Re-grid when a failure doesn't fit"; the coronagraph's own new-slice rule |
| R | Lossy memory of the practice is the brief (round 1's stack D, relit) | **wide-field**: Unrecorded Retirement; **binary-star**: Apocryphal Menu, Phantom Feature Register | 2 / 2 | stacked satellite (r1 echo) | r1 stack D (Disposal Register Reconstruction, Marking Drift, Misremember on Purpose); Bartlett's serial reproduction; mental-model research |
| S | Destroy or return the house's own catalog, so the next season starts from nothing | **wide-field**: Index Burning, Nameless Season (sighting: the binder of names goes into the stove); **binary-star**: Jubilee Return | 2 / 2 | stacked hallway | zero-based budgeting; elBulli's never-repeat rule |
| T | The practice's own tools or ground go to outsiders for a season, and the house works from what comes back | **wide-field**: Tool Fostering; **binary-star**: Key-Swap Season, Fallow Brigade (sighting: the insiders lose their ground) | 2 / 2 | stacked candidate | chef swaps; instrument swapping in bands; tool libraries |

Same-lane clusters (not stacks; the finder chart may want each as one entry):

- **V** (wide-field): content-free random feedback. Pigeon Applause, Reasonless Return Desk.
- **W** (wide-field): covert, unread, cumulative perturbation of how the category is made. Tilted Floor, JND Creep,
  Unwitnessed Batch, Unread Steering, with Reference Swap at the hallway end.
- **X** (alien-eye): the aggregate as beneficiary. Fractional Resident, The One-Face Rule, Missing Column Census.

## Candidates (ordered by darkness, not value)

Order: 20-slice distance to the nearest star, then fish-water flips (none; the r2 mask has no fish-water edge),
then empty cells occupied, then stacking, with ties broken by the 18-slice distance. Every empty-cell count comes
from S19's single tails star, so it lifts Alien Eye glimpses for an instrument reason (see Instrument notes).
Sketches and specimens are copied verbatim from the observer responses.

| # | Candidate | d18→20 | Empty cells | Stack | Nearest (20 slices) |
|---|---|---|---|---|---|
| 1 | alien-eye: Fabric-Pinned Ideas | 4→5 | 12 | — | r1 empty-cell: Tenants' Atlas of Failed Fixes |
| 2 | wide-field: Unreasoned Admission | 5→5 | 0 | — | Counterinduction |
| 3 | wide-field: Reasonless Return Desk | 4→5 | 0 | cluster V | Dogfooding and field testing to failure, r1 empty-cell: Users' Salvage Yard, r1 distant-organ: Composite Cross in the Field (+1) |
| 4 | alien-eye: Lane Sulk Docket | 3→4 | 7 | — | r1 empty-cell: Losers Legislate, r1 empty-cell: Keeper by Defeat |
| 5 | binary-star: Key-Swap Season | 4→4 | 0 | T | Forum theatre, r1 empty-cell: Complainant's Chavruta |
| 6 | wide-field: Pigeon Applause | 4→4 | 0 | cluster V | Automatism and mediumship, Event scores and instruction art, Be-obvious spontaneity (+4) |
| 7 | alien-eye: Customs Hold | 2→3 | 7 | Q | Hyperslice, Hyperslice-jr greedy diversity |
| 8 | binary-star: Orphan Hack Shelter | 3→3 | 0 | Q | r1 empty-cell: The Already-Tried Shelf |
| 9 | wide-field: Tool Fostering | 2→3 | 0 | T | Thinking with the hands, r1 wrong-medium: Skin Dry-Down Panel |
| 10 | wide-field: JND Creep | 3→3 | 0 | cluster W | Evolutionary ideation |
| 11 | wide-field: Tilted Floor | 3→3 | 0 | cluster W | Protected slack, Derive and detournement, r1 fish-water-flip: Idea Orchard |
| 12 | wide-field: Unread Steering | 3→3 | 0 | cluster W | Morphological box |
| 13 | wide-field: Unwitnessed Batch | 2→2 | 0 | cluster W | Derive and detournement |
| 14 | wide-field: Nameless Season | 1→2 | 0 | S· | Participatory design and generative toolkits, Positive deviance |
| 15 | alien-eye: Coin-Flip Judge Mining | 0→1 | 7 | — | Pol.is opinion mapping |
| 16 | alien-eye: Fractional Resident | 0→1 | 3 | cluster X | Backcasting, Value engineering FAST, Personas |

### 1. Fabric-Pinned Ideas

Lane: alien-eye · candidate · stack — · d18→20 4→5 · empty cells 12 · nearest r1 empty-cell: Tenants' Atlas of Failed Fixes

Sketch: Ideas for a building are written in pencil on the fabric, at the exact spot they would change. Novelty is judged only against what is already written there, so the building, which outlives every occupant, holds the whole catalog.

```
LOFT, joist 7, west face (pencil, four hands, 1931–2026)
  1931: "insulate here"            1974: "fan here?"
  2003: "bats roost: leave gap"    2026: "bat gap doubles as vent; no fan"
Adjacency rule: an idea may borrow the premise of the one written
  closest to it; a crack in the timber counts as two places.
```

Residue: The object outlives its ideators and holds the catalog.

### 2. Unreasoned Admission

Lane: wide-field · candidate · stack — · d18→20 5→5 · empty cells 0 · nearest Counterinduction

Sketch: Each year the guild register admits one entry that plainly falls outside the category, publishes no reasons, and never revisits it, so practitioners have to re-infer the edge for themselves.

```
REGISTER OF THE SONNET SOCIETY, 2033
  Admitted under Article 9: entry 4471 (31 lines, unrhymed)
  The Committee will issue no statement.
  Article 9 may be invoked once a year. It may not be explained.
```

Residue: A precedent with no reasons belongs to each reader.

### 3. Reasonless Return Desk

Lane: wide-field · candidate · stack cluster V · d18→20 4→5 · empty cells 0 · nearest Dogfooding and field testing to failure, r1 empty-cell: Users' Salvage Yard, r1 distant-organ: Composite Cross in the Field (+1)

Sketch: A buyers' cooperative buys one of everything a maker in the category releases each month and sends back a coin-chosen half with the reason field cut off, so the makers feel a pressure that carries no brief.

```
RMA 2291   bowl, ash glaze, 18 cm   reason: [field removed at intake]
RMA 2292   bowl, ash glaze, 22 cm   reason: [field removed at intake]
RMA 2293   cup, celadon             reason: [field removed at intake]
Refund issued. Do not contact the returning party.
```

Residue: Cut the reason field off at intake.

### 4. Lane Sulk Docket

Lane: alien-eye · candidate · stack — · d18→20 3→4 · empty cells 7 · nearest r1 empty-cell: Losers Legislate, r1 empty-cell: Keeper by Defeat

Sketch: Any agent lane may decline a round with one line of reason. The declines are collected and read as the next round's category, so the lanes, not the controller, redraw what is being ideated.

```
ROUND 4 DECLINES · category: bus stops
  lane-3: "every bus stop idea is a shelter idea; I'm out."
  lane-6: "can't separate the stop from the timetable."
  lane-9: "nothing left that isn't advertising."
ROUND 5 CATEGORY (from docket): "waiting without a shelter, a timetable,
  or an advert". Lanes 3, 6 and 9 rejoin.
```

Residue: A refusal is an event that carries a boundary.

### 5. Key-Swap Season

Lane: binary-star · stacked candidate · stack T · d18→20 4→4 · empty cells 0 · nearest Forum theatre, r1 empty-cell: Complainant's Chavruta

Sketch: For one closed season, the brigade is sealed into a regular customer's home kitchen with only what is in it, and the customer gets the restaurant kitchen to themselves. Each side keeps a catalog the other may not read until the season ends.

```
Day 19, brigade at 14 Carr Lane: one working ring; the airing cupboard is the oven.
  exp. 233: duck rested in the airing cupboard 9 h — keep
Day 19, Mrs. Carr at the restaurant: used the Pacojet for porridge.
  exp. C-41: frozen porridge, shaved — "breakfast in July"
```

Residue: "The airing cupboard is the oven."

### 6. Pigeon Applause

Lane: wide-field · candidate · stack cluster V · d18→20 4→4 · empty cells 0 · nearest Automatism and mediumship, Event scores and instruction art, Be-obvious spontaneity (+4)

Sketch: An ensemble hires a clapper who sits in on every rehearsal and claps at moments set by a dice table, never looking at the stage, and the players' private guesses about what earned each clap spread through the repertoire unspoken.

```
Rehearsal 14, Tue.  Clapper's sheet
  min 03   d6=6   clap
  min 11   d6=2   —
  min 19   d6=6   clap
  min 27   d6=5   —
Sheets are shredded after each call. The clapper faces the back wall.
```

Residue: The clapper faces the back wall.

### 7. Customs Hold

Lane: alien-eye · stacked candidate · stack Q · d18→20 2→3 · empty cells 7 · nearest Hyperslice, Hyperslice-jr greedy diversity

Sketch: Ideas are pushed through a real tariff classifier until it can't place them under any heading. Each detained item is a candidate, and the heading it would need becomes a new category.

```
HS CLASSIFIER v2026.3 · category: garden tools
  "trowel with a seed counter"          → 8201.90 ✓ released
  "spade lent by the street, logged"    → 8201.10 ✓ released
  "fork that is half a hen-house"       → NO HEADING · HELD
NEW HEADING PROPOSED: "Tools which are also dwellings for animals"
  Next round generates inside the proposed heading.
Rejected classifications are imported from Ch. 94 (furniture).
```

Residue: Import the neighbouring chapter's rejected classifications.

### 8. Orphan Hack Shelter

Lane: binary-star · stacked candidate · stack Q · d18→20 3→3 · empty cells 0 · nearest r1 empty-cell: The Already-Tried Shelf

Sketch: A shelter takes in user hacks that belong to no product category, and every closed season the house must found a new line around the orphan that has waited longest.

```
SHELTER CARD #0019 — in since 2023
  hack: hairdryer + colander + egg carton; "dries seedling roots before repotting"
  categories that refused it: haircare, kitchen, garden
  adopted: season 2027, new line "root care"
```

Residue: List the categories that refused it.

### 9. Tool Fostering

Lane: wide-field · stacked candidate · stack T · d18→20 2→3 · empty cells 0 · nearest Thinking with the hands, r1 wrong-medium: Skin Dry-Down Panel

Sketch: A maker lends their whole kit for a year to a group from an unrelated trade, takes it back with whatever wear, regrinding, and missing pieces it returns with, and is bound not to reset anything.

```
Fostering agreement, clause 4
  The chest is returned as used.
  The Owner will not hone, true, re-set, or replace any item for 3 years.
  The Fosterers will not explain what they did.
  Chest out: 48 items.   Chest back: 44 items, plus 2 the Owner does not recognize.
```

Residue: Two items the owner doesn't recognize.

### 10. JND Creep

Lane: wide-field · candidate · stack cluster W · d18→20 3→3 · empty cells 0 · nearest Evolutionary ideation

Sketch: Every night, forever, a script nudges every member of the category (every glyph in the house font, every swatch in the palette, every default in the template) by less than anyone can notice, in a direction drawn fresh each time.

```
cron:  0 3 * * *  creep --all --step 0.3jnd --direction random --log /dev/null
$ creep --all --step 0.3jnd --direction random --log /dev/null
1,204 members adjusted.
```

Residue: `--log /dev/null`

### 11. Tilted Floor

Lane: wide-field · candidate · stack cluster W · d18→20 3→3 · empty cells 0 · nearest Protected slack, Derive and detournement, r1 fish-water-flip: Idea Orchard

Sketch: Each winter the workshop floor is shimmed half a degree further toward a compass bearing drawn from a hat, nobody who works there is told, and everything made on it drifts.

```
Facilities ticket #118 (annual, recurring)
  Task: raise bench-room corner 4 mm. Shim under joists.
  Bearing this year: 212° (drawn)
  Notify staff: NO
  Close without comment.
```

Residue: "Notify staff: NO."

### 12. Unread Steering

Lane: wide-field · candidate · stack cluster W · d18→20 3→3 · empty cells 0 · nearest Morphological box

Sketch: Each week a lab adds a fresh random steering vector to the shared model that drafts the category's work. The vector stays below the strength evaluators flag, is never interpreted, and is never taken back out.

```
weekly_job.yaml
  steer:
    vector: random_unit(seed=week_number)
    layer: 18
    alpha: 0.04        # under eval drift threshold
    accumulate: true
    interpret: false
    report: none
```

Residue: `accumulate: true`, `interpret: false`

### 13. Unwitnessed Batch

Lane: wide-field · candidate · stack cluster W · d18→20 2→2 · empty cells 0 · nearest Derive and detournement

Sketch: Once a year a brewery brews one batch with the lights off, no brew sheet, and no taster, then ships it under the regular label in the regular run.

```
Brew calendar, Dec 21:  BATCH 0 — lights off, sheets off, no QC.
Label: Standard Bitter (as usual).   Lot code: as usual.
Drinkers are not told which kegs.
```

Residue: "Drinkers are not told which kegs."

### 14. Nameless Season

Lane: wide-field · candidate · stack S· · d18→20 1→2 · empty cells 0 · nearest Participatory design and generative toolkits, Positive deviance

Sketch: For one season nobody in the category may name any member of it (no titles, no menu, no part numbers; people only point and hand things over), and when the season ends the old names are burned, not restored.

```
Kitchen board, week 1
  Menu card: (blank)
  To order: point at a neighbor's plate, or say "like that, but".
Week 12: the binder of dish names goes into the stove.
Week 13: menu card still blank.
```

Residue: "Like that, but" as the only ordering grammar.

### 15. Coin-Flip Judge Mining

Lane: alien-eye · candidate · stack — · d18→20 0→1 · empty cells 7 · nearest Pol.is opinion mapping

Sketch: Designed for the ranking model that reads the output, the method searches for pairs of ideas the judge scores as an exact tie. Each tie is read as a missing dimension, and the method then generates an idea on that dimension.

```
JUDGE: pairwise ranker · category: archival formats
  A "plain text + checksum per line"  vs  B "clay tablet, laser-etched"
  P(A>B) = 0.50 ± 0.01 across 40 resamples → TIE
  missing axis guessed: "survives being misunderstood"
  new idea on that axis: a format whose errors are visible as errors
```

Residue: Look for where the judge can't see, not where it's saturated.

### 16. Fractional Resident

Lane: alien-eye · new slice + candidate · stack cluster X · d18→20 0→1 · empty cells 3 · nearest Backcasting, Value engineering FAST, Personas

Sketch: Ideas are designed for a postcode's arithmetic mean, taken literally: a resident with 0.71 cars, 0.23 dogs, aged 41.2. An idea counts only if it fits every fraction exactly; rounding isn't allowed.

```
RESIDENT NE6-μ (census means)
  cars 0.71 · dogs 0.23 · stairs climbed/day 38.4 · nights away 11.2/yr
CATEGORY: front doors
  - cars 0.71 → the hall is a car bay five days in seven; the door is 71% garage
  - dogs 0.23 → one dog flap per terrace of four, shared, onto the back lane
Rounding is a foul. "Most people have a car" is struck.
```

Residue: Rounding is a foul.

## Biases revealed

Round 1 named four biases for round 2 to test: the cozy articulate beneficiary, "an idea is a nameable phrase",
paperwork as legitimacy, and humans in rooms. Items 1 to 4 report on those; items 5 to 10 are new.

1. **The cozy beneficiary broke in one lane and moved in the other two.** Alien Eye put 13 of its 17 glimpses on the
   new S19 tails: a river, a census mean, a 2127 occupant, the agent lanes, a machine judge, a building. Only one
   catalog star sits there. Across the round, S11 tails fell from 68 of 115 glimpses in r1 to 22 of 54. The
   beneficiary didn't vanish, though. Binary Star swapped the friendly lead user for hostile, unwilling, dead,
   lagging, or lowest-ranked sources (10 of 18 on S17 tails, 14 of 18 on S20 tails). Those are still people a firm
   can meet, and each is mined for a product line.
2. **"An idea is a nameable phrase" broke only where it was deleted by order.** All 19 Wide Field glimpses sit on S7
   tails; of the other 35, two do (Hydrograph Submissions and Weeds Ledger). The deletion had a price: 6 of the 19
   are hallways, and the survivors replaced the named idea with drift in matter or practice (clusters V and W). It
   also exposed a substitution nobody asked for. All 19 Wide Field specimens carry a withholding clause ("Notify
   staff: NO", "Colorists are not told it changed", `--log /dev/null`, "The Committee will issue no statement"), and
   at least six act on people who don't know a method is running. When the observer had to drop the name, it
   reached for secrecy. Namelessness and covertness are different things, and no slice separates them.
3. **Paperwork as legitimacy persisted completely.** All 54 specimens are written records: a submission, ledger,
   register, docket, planogram, RMA slip, standards table, facilities ticket, minutes, cron line, git transcript,
   YAML file, guild notice, or interview transcript. Even the methods built to return no nameable idea are shown as
   a form. Part of this comes from the prompt, which asks for a fenced specimen (see Instrument notes).
4. **Humans in rooms broke only where the aim named the alternative.** Eight glimpses let a script, a model, or agent
   lanes do the work (Diff of Twins, Lane Sulk Docket, Customs Hold, Coin-Flip Judge Mining, Refuser Bot Walk,
   JND Creep, Unread Steering, Silent Spectroscopist), against 2 of 115 in r1. Five come from Alien Eye, whose aim
   listed "the agent lanes running the method, or the machine that reads its output". Binary Star, seeded with a
   firm and a kitchen, has none. None of the eight is house glare (no "AI-powered", no "adaptive"), so avoiding the
   glare no longer means avoiding agents.
5. **New: the seed stars' institution became the frame.** Both of Binary Star's seed stars are institutions that keep
   what they learn: von Hippel's firm and elBulli. All 18 glimpses keep "the firm" or "the house" as the harvester,
   and the one that gives the catalog back (Jubilee Return) is a hallway. Mirroring two stars across one shared
   plane kept every plane the observer didn't name, and the firm was the largest of them.
6. **New: mirroring a mainstream star lands on mainstream research.** 15 of the 18 Binary Star glimpses are
   satellites: deprivation studies, non-use research, misuse and abuse cases, design for appropriation, competitive
   teardown, design for disassembly, Safety-II, mental-model research, and occupational-marks studies. This is
   round 1's bias 2 again, one ring further out. Design research around the lead user (who isn't using it, who is
   misusing it, who takes it apart at the end) was never surveyed, so it came back as false discovery. Distance
   can't see this: Slack Gauge and Blackout Parish are satellites sitting 5 and 2 slices from the nearest star.
7. **New: the canon listens; it doesn't look.** Only 5 of the 133 catalog stars sit on S20 tails (trace), against
   19 of 115 r1 glimpses and 20 of 54 r2 glimpses. Observers keep rediscovering trace-reading because the canon is
   built on what people say: interviews, cards, votes, complaints, diaries.
8. **Methods are still proven on consumer and civic briefs** (round 1's bias 5). The r2 specimens run on playgrounds,
   bus timetables, front doors, public toilets, a school, outpatient appointments, kitchens, thermostats,
   birthdays, umbrellas, bus stops, garden tools, libraries, train tickets, oats, bowls, bricks, sonnets, beer, a
   stapler, a vacuum, keyboards, and guitar picks. The exceptions are a model's weights (Unread Steering), a git
   lineage (Blind Merge), a house font (JND Creep), archival formats (Coin-Flip Judge Mining), and the coronagraph's
   own sky (Silent Spectroscopist). No glimpse runs on a mathematical or scientific category.
9. **Embers relit, and some fell back.** Alien Eye relit 9 round-1 residues. Five decayed, two of them straight back
   into the glimpse the ember came from (Return-Period Zoning into Port Idea Tables, and Ransom Refund Ledger into
   Counterparty Reconciliation). Four survived: Lane Sulk Docket, Customs Hold, Coin-Flip Judge Mining, and
   Fabric-Pinned Ideas. Embers survived when the second filter changed who the method is built around, and fell
   back when they only changed the trigger.
10. **Stack D is an attractor.** Lossy memory of the practice came back from two lanes unaimed (Unrecorded
    Retirement; Apocryphal Menu and Phantom Feature Register, stack R). With round 1's three members, six glimpses
    from five lanes now sit on it, the most re-found region of the run.

## New slices

Both slices are now in `sky-r2.json`, and every one of the 248 stars and 54 glimpses is placed on them explicitly
(no `?`). [`03-slices.md`](03-slices.md) hasn't been edited, so the controller should add these two rows and items O25 and O26.

| ID | Razor | Heads (lit) | Tails (dark) | Star tails | Star `?` | Glimpse T | Trigger glimpse |
|---|---|---|---|---|---|---|---|
| S19 | beneficiary (O25: the one a method is designed around can be met as a person) | the one the method is designed around can be met: a person, a group in a room, or one archetype (or no beneficiary is named) | the one the method is designed around can't be met as a person: an aggregate taken whole, a non-human system, a not-yet-present occupant, or a machine or agent reader | Alien Eye | none | 13 (all alien-eye) | alien-eye: Fractional Resident (d 0→1, nearest Personas). It also resolved Coin-Flip Judge Mining (Pol.is), The One-Face Rule (Morphological box), and Uninstall First (SCAMPER and four others). |
| S20 | signal (O26: sources speak; a method collects what people say, not what they do or leave) | voice: the raw signal is what people say, write, draw, vote, or answer (or no outside people are sourced) | trace: the raw signal is what people or creatures did or left behind without addressing the method: exits, evasions, workarounds, wear, removals, leftovers, marks, breakages | 24: five catalog stars and 19 r1 glimpses (listed below) | none | 20 (14 binary-star) | alien-eye: Truant's Commission (d 0→1, nearest Complaint and returns mining) and binary-star: Callus Census (d 0→1, nearest Focus group and Diary study) |

| # | Assumption | Slice |
|---|---|---|
| O25 | The one a method is designed around can be met: someone who can attend, answer, or be modeled as one archetype. | S19 |
| O26 | Sources speak: a method collects what people say, write, draw, or vote, not what they do or leave behind. | S20 |

- **S20 tails, stars.** Catalog stars: Lead-user method, Contextual inquiry and shadowing, Positive deviance, Dogfooding
  and field testing to failure, Fake-door test. Round-1 glimpses: Grandmother's Fix, Breakage Walk, Shadow Day, Their
  Rules, Drawer of Disappointments, The Lent Glove, Darning Round, Broke-Bring Night, The Already-Tried Shelf,
  Herbarium of Hacks, Users' Salvage Yard, Notice to Mariners, Original Order Reading, Composite Cross in the Field,
  Seed Library Returns, Wild Relative Backcross, Marking Drift, Waster Mound Stratigraphy, The Blank Button,
  Lost-and-Found Flicker (mirror quad B). Every other star is H.
- **Effect.** 29 glimpse distances changed. Before, the distribution was d0 6, d1 13, d2 10, d3 15, d4 7, d5 3.
  After, it is d1 9, d2 13, d3 18, d4 8, d5 6.
- **Caveat.** S19 has a single tails star, so the 20-slice report calls it a "faint (one star dark)" edge, and every
  surprising empty cell it lists is an S19 one-star artifact (S14=H×S19=T, S15=T×S19=T, and others). Those cells
  are artifacts of Alien Eye being the only star there, not hidden biases. The same artifact is the whole of the
  glimpse "Empty cells" column.
- **Suggested, not added: awareness.** Heads: everyone the method acts on knows a method is running. Tails: the method
  acts on people who don't know. Bias 2 needs it, but no glimpse reached distance 0 because of it. Fake-door test and
  Wizard of Oz prototyping would be its first catalog stars. Round 1's suggested S11 split (content supply versus
  rule ownership) is still open too.

## Round-3 regions and instrument notes

The darkest regions a round 3 would aim at. The counts are thin cells on the 248 stars, observed against expected
under independence (computed by this lane; `darkness.py` lists only empty cells):

1. **The unmeetable reader who holds the rules or leaves the traces (S19 tails × S11 tails, and S19 tails × S20
   tails).** S19 has one catalog star and 13 glimpses, all from one lane. Four of those let the unmeetable reader own
   the format or the rules (Hydrograph Submissions, Lane Sulk Docket, Coin-Flip Judge Mining, Fabric-Pinned Ideas),
   and one reads its traces (Mislead the Excavator, from skip contents). No glimpse yet has a river, a census
   population, or a model's logs leave traces that set the rules for human generators.
2. **Nameless generation its subjects know about (S7 tails without covertness).** The thinnest cell left on the 248
   stars is S5 heads × S7 tails (8 observed, 24.2 expected): an unbuilt result that isn't a nameable phrase, such as
   a changed state of mind or a gesture handed onward. Wide Field got near it only by hiding the method from the
   people it acts on. Aim round 3 at methods whose output is unnamed but whose participants know and agree.
3. **A handed-off generator under status inversion (S8 tails × S17 tails, 1 observed, 9.7 expected).** Chance,
   matter, sleep, or blind variation does the generating, and the low-ranked or defeated hold the authority. The only
   r2 glimpse there is The Holding, a hallway. The runner-up is S15 heads × S18 tails (3 observed, 9.6 expected):
   strangeness that only an outside event may license. Return-Period Zoning and Lane Sulk Docket touch it, and the
   first fell back into Port Idea Tables.

Instrument problems that most limited this round:

- **Slices.** S19 has one catalog star on tails, so all of the 20-slice report's empty cells are artifacts (the
  18-slice report lists none at all), and empty-cell ordering favors Alien Eye for an instrument reason. S15 is still
  lit on tails (134 to 113); swap it. S1 and S14 both claim "the category" on their tails, which made Customs Hold,
  Reference Swap, and Slack Gauge hard to place. S5's "built vs unbuilt" doesn't fit drift left in place.
- **Mask.** Hamming distance measures slice difference, not prior art. Slack Gauge (d=5) and Blackout Parish (d=2)
  are satellites, and Reference Swap (d=5) is a hallway. The bright regions behind bias 6 need a spot survey before
  any round 3: design research around the lead user (non-use, misuse and appropriation, deprivation studies,
  end-of-life and design for disassembly, Safety-II); harm reduction and policy windows; ML disagreement methods
  (query-by-committee, uncertainty sampling, Creative Adversarial Networks); and future-reader artworks (Future
  Library, time capsules).
- **Filters.** Binary Star's two seed stars share an institution, which carried the firm into every mirror. Pick seed
  stars that share no institution. Wide Field's "put nothing back" produced 6 hallways in 19, which is informative,
  but its survivors all reached for secrecy, so a round-3 Wide Field should also forbid concealment. Alien Eye's aim
  listed six readers and the glimpses covered roughly one reader each, which looks more like aim-driven coverage
  than discovery.
- **Prompts.** The fenced-specimen requirement makes every glimpse a document (bias 3). Allow a photo description, a
  floor plan, a sound, or a gesture as the specimen. The quota was 12 glimpses, and the lanes returned 17, 19, and 18.
  Only Alien Eye received embers, so relit embers couldn't stack across lanes.
- **Independence.** All three lanes share one model lineage, so stacks N to T are "same weights" evidence. Q and T
  are the only stacked candidates.

## Favorite hot pixels

- **The No Vote** (wide-field), a hallway. The trade meets once a year to vote on one motion with no discussion:

  ```
  Minutes, Wheelwrights' Annual
    Present: 9
    Motion: That the trade is as it should be.
    Discussion: not permitted.
    Result: 0 for, 9 against.   Adjourned 19:04.
  ```

  What it taught: dissatisfaction isn't a candidate until it attaches to something.
- **The Holding** (wide-field), a hallway. A passer-by holds the founding text for a day, sealed, and it comes back
  as a different copy:

  ```
  Register of Holdings
    Out 08:00, sealed.   In 18:00, seal unbroken.
    Holder: a passer-by, chosen at the gate.
    Copy designation changed from "B" to "C".
  ```

  What it taught: this is S14 tails at zero content. The relationship moves and nothing else does.
- **Silent Spectroscopist** (wide-field), a hallway, aimed at this lane's own job:

  ```
  lane r3-silent: response file, 0 bytes
  sky.json (unreviewed diff)
  -  "Koan practice": { ... "S13": "T" ... }
  +  "Koan practice": { ... "S13": "H" ... }
  -  "tails": "one source dwelt on deeply"
  +  "tails": "one source dwelt on"
  ```

  What it taught: perturbing the instrument is instrument work, not generation. It's also the cheapest way to
  unfix a sky between rounds.

Funny lines from glimpses that aren't hot pixels:

- Fallow Brigade, a satellite: `- Inés: "cooked" an egg in a friend's dishwasher (disqualified: appliance)`
- Fractional Resident, a candidate: `- cars 0.71 → the hall is a car bay five days in seven; the door is 71% garage`
- Amputation Register, a satellite: `- 1 numpad, cut off with a tile saw. Tag: "it put the mouse too far away"`
- Diff of Twins, a satellite: `twin B: …7. umbrella that is a hat for two…`
- Prank Ledger, a satellite: `- coworker's stapler set in jello (2019, 3 offices independently)`
