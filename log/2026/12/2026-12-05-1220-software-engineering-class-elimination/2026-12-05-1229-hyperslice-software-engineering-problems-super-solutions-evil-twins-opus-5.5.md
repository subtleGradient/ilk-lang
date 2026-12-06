Source: [[log/2026/12/2026-12-05-1159-human-needs/2026-12-05-1204-hyperslice-human-needs-certainty-novelty-growth-contribution-opus-5.5|2026-12-05-1204-hyperslice-human-needs-certainty-novelty-growth-contribution-opus-5.5]]

# Hyperslice: pre-AI software engineering problems, their super solutions, and the evil twins (opus-5.5)

- Date: 2026-12-05 12:29
- Model: claude-opus-5-5 (suffix `opus-5.5`)
- Variant: Junior speed with Pro hooks (§16).
- Lineage: fourth note in the series. Earlier notes:
  - [[log/2026/12/2026-12-05-1116-assembly-syntax-and-ai-fitness/2026-12-05-1122-hyperslice-assembly-syntax-space-opus-5.5|syntax]]
  - [[log/2026/12/2026-12-05-1116-assembly-syntax-and-ai-fitness/2026-12-05-1129-hyperslice-ai-assembly-fitness-opus-5.5|AI-asm fitness]]
  - the human-needs note linked above
- Lenses: spirit-vector (nine fruitage dimensions plus the reliance test) and golfing (Thing Golf, Decision Golf), used as inspiration. §8 and §9 apply them directly.
- Independence: the folder now also holds [`2026-12-05-1220-software-engineering-class-elimination-hyperslice-sol-6.2.md`](2026-12-05-1220-software-engineering-class-elimination-hyperslice-sol-6.2.md) and two `m1-open-weight-model` notes. I haven't opened any of them, or any other sol-6.2 note.
- Revision (same day, after a user follow-up): added
  - §1.13 package ecosystem attacks
  - §1.14 holy wars (tabs vs spaces, ASI vs semicolons, braces, monorepo vs multi-repo, DI, and more)
  - §1.15 regressions ("fix one thing, break another")
  - assurance razors S25–S29: hope → QA → unit and integration tests → laws and proofs (Bend `LAWS.bend` / `PROOF.bend`, Lean)
  - squares Q7–Q9, wall W7, three new vector pairs, and §13.1 (a recipe for killing regressions as a class)

  Bend facts come from the local checkout at `repos/bend` (README, `guide/GUIDE.md`, `WONTFIX.txt`, and the demos).
- Seed (user, abridged): "my favorite kinds of solutions are bug genocide solutions. instead of whack-a-mole fixing each instance of an issue one by one, we resolve entire classes of issues forever. let's hyperslice all the problems with pre-AI software engineering. no limits. include social problems, cultural problems, internalization problems externalization problems, devops, product team problems, estimation, code review, etc … suppose for the sake of argument that there is a non-zero number of these super solutions in latent space somewhere and let's hyperslice all of them and their evil twins. … A side would maximize universal fear and pain, and B side would minimize it … think about it like vectors … A-ward is towards more and more fear and/or pain. B-ward is towards more and more peace and joy."

## 0. Hyperblobs and orientation

There are two blobs:

- **Problem blob**: everything that hurt in pre-AI software engineering, whether technical, social, cultural, psychological, or economic.
- **Solution blob**: every possible "super solution" at the low-level programming layer, both the partial ones that exist and the ones that would only exist with infinite time and money. Each one comes with its evil twin.

Supposition (the user's): a non-zero number of super solutions exist. I don't argue with it. I slice for the properties those solutions must have, and for the walls they run into.

Orientation (the user's rule): every razor is a vector.

- **A-ward** means more universal fear and pain.
- **B-ward** means more peace and joy.
- "Universal" means summed over everyone affected and over time, not just over the team making the change.

Each razor is written as a ladder from the A pole to the B pole: `A ← … · … · … → B`.

Score convention (borrowed from spirit-vector): **−3** is far A-ward and **+3** is far B-ward. Golf's "higher is worse" convention is flipped here so the signs match spirit-vector.

**Bug genocide** (the user's term): resolving an entire class of issues forever instead of fixing instances one at a time.

Target **T**: super solutions, meaning bug genocide at the largest scale, plus the razors that separate them from their evil twins.

## 1. Problem catalog: where each class lives

Organizing claim: **every bug class lives in a degree of freedom.** That's a choice the system allows someone to make even though nothing needed it. Whack-a-mole fixes the instances. Genocide removes the degree of freedom or makes it unnecessary.

Columns:

- **Degree of freedom**: the choice the bug class lives in
- **Whack-a-mole**: the pre-AI status quo
- **Genocide move**: the class-level fix
- **Evil twin**: the same move done in a way that adds pain
- **Reach**: can a low-level programming (substrate) change get at it?
  - ● directly
  - ◐ indirectly, through Conway's law (the shape of the tools changes the shape of the org)
  - ○ not at all

### 1.1 Correctness

| Problem class | Degree of freedom | Whack-a-mole | Genocide move | Evil twin | Reach |
|---|---|---|---|---|---|
| Null dereference (Hoare's "billion-dollar mistake") | any reference may be absent | null checks, review | non-null by default; Option types | `unwrap()` everywhere; nested-Option bureaucracy | ● |
| Memory unsafety (use-after-free, overflow) | manual lifetimes, unchecked indexing | sanitizers, fuzzing, CVE patches | GC or ownership; bounds checks | `unsafe` sprawl; GC pauses moved onto ops; borrow-checker priesthood | ● |
| Data races | shared mutable state | locks, review, TSan | ownership rules, actors, immutability | deadlock-prone actor meshes; performance cliffs push people back to `unsafe` | ● |
| Injection (SQL, shell, XSS) | code assembled from strings | escaping, WAFs, review | typed queries, parameterization, auto-escaping templates, Trusted Types | `raw()` becomes a habit; a WAF badge as a false guarantee | ● |
| Unit and overflow confusion | bare numbers | review | checked arithmetic; units-of-measure types | cast noise; people cast to escape | ● |
| Time zones and text encoding | naive timestamps; bytes passed as text | case-by-case fixes | distinct types for instants vs local times (java.time, Temporal) and for str vs bytes (Python 3) | the migration itself (Python 2→3 took about a decade) | ● |
| Swallowed errors | handling errors is optional | lint, review | Result types that must be used; tracked effects | `?` with no context; `let _ =` as the new empty `catch` | ● |
| Leaked and orphaned tasks | unstructured spawn | review | structured concurrency (Trio, Swift, Java scopes) | — | ● |
| Cache invalidation, stale views | derived data stored apart from its source | TTLs, manual busting | derive instead of store; incremental computation (Salsa, Adapton) | opaque recomputation; performance mysteries | ● |
| Invalid data deep inside the system | validation scattered everywhere | defensive checks everywhere | parse, don't validate, at the boundaries; DB constraints | constraints so rigid that migrations stall | ● |

### 1.2 Distributed systems

| Problem class | Degree of freedom | Whack-a-mole | Genocide move | Evil twin | Reach |
|---|---|---|---|---|---|
| Partial failure, duplicate effects | retries with no idempotency | dedupe hacks | idempotency keys; durable execution | workflow-engine lock-in; replay-nondeterminism traps | ● |
| Heisenbugs, ordering, clock skew | real nondeterminism inside tests | retries, sleeps | deterministic simulation (FoundationDB / TigerBeetle style) | the simulation drifts from reality, giving false confidence | ● |
| Hyrum's law (every observable behavior gets depended on) | unspecified but stable behavior | deprecation warnings | shrink the observable surface; randomize unspecified behavior (Go's map iteration order) | chaos injected into prod without consent | ● |

### 1.3 Security

| Problem class | Degree of freedom | Whack-a-mole | Genocide move | Evil twin | Reach |
|---|---|---|---|---|---|
| Confused deputy, ambient authority | any code can do anything the process can | permission audits | object capabilities; least authority by default (WASI-style) | the platform holds the capabilities: DRM, walled gardens | ● |
| Leaked secrets | secrets as plain strings | scanners, rotation | secret types that refuse to print or serialize; workload identity with no static secrets | the identity provider as a single point of failure and lock-in | ● |
| Supply-chain attacks (broken out in §1.13) | transitive ambient trust | audits, SBOMs | capability-scoped dependencies; reproducible builds | frozen dependencies; signed-but-malicious packages | ● |
| Authorization bugs | checks scattered across handlers | review, pentests | deny-by-default central policy; authorization carried in types | a god policy engine nobody can change | ● |

### 1.4 DevOps

| Problem class | Degree of freedom | Whack-a-mole | Genocide move | Evil twin | Reach |
|---|---|---|---|---|---|
| "Works on my machine" | freedom in the environment | setup docs | hermetic, reproducible builds (Nix, Bazel); dev containers | Nix-style learning cliff; build priesthood | ● |
| Config drift, snowflake servers | mutable infrastructure | manual audits | immutable infrastructure; declarative reconciliation (GitOps) | YAML engineering; the reconciler fights humans during incidents | ● |
| Deploy fear, Friday freezes | big, irreversible releases | change boards, freezes | small batches, trunk-based development, progressive delivery, instant rollback | flag debt; prod as a test environment for users | ● |
| Flaky tests | nondeterministic time, network, ordering | retries, quarantine | injected clock and randomness; hermetic tests; simulation | retries that hide real races | ● |
| Slow CI | rebuilding everything | cache hacks | content-addressed incremental builds | cache poisoning; build-system priesthood | ● |
| Alert fatigue | alerting on causes | threshold tuning | alerting on user-facing symptoms against SLOs; error budgets | SLOs gamed; the error budget used as a weapon | ◐ |
| On-call pain | humans as the runtime's error handler | heroics, runbooks | eliminate known failure modes; executable runbooks | automation surprise; deskilled responders (Bainbridge) | ◐ |
| Risky DB migrations | schema and code changed together | careful choreography | expand/contract built into the tooling; versioned schemas | — | ● |
| Dependency hell | version ranges in one global namespace | pinning, manual resolution | lockfiles; content-addressed dependencies where versions coexist | bloat; old vulnerable versions live forever | ● |
| Backups that don't restore | recovery never exercised | audits | restore as part of the normal path (rebuild from backup routinely) | — | ● |

### 1.5 Code review

| Problem class | Degree of freedom | Whack-a-mole | Genocide move | Evil twin | Reach |
|---|---|---|---|---|---|
| Style nitpicks | freedom in whitespace and style | review comments | one formatter, no config (gofmt) | config knobs creep back; formatter-config wars | ● |
| Review latency | a synchronous human gate on every change | SLAs, pinging | small diffs; ship/show/ask; pairing; post-merge review for low-risk changes | nobody reviews at all | ◐ |
| Rubber-stamp LGTM | review as ritual | checklists | tools take the mechanical checks, humans review intent | tools certify and humans disengage | ◐ |
| Review as gatekeeping, power, ego | a veto without accountability | etiquette guides | author-owned merge with tool-enforced invariants; reviewers accountable for latency | everyone approves everything | ◐ |
| Giant PRs | freedom in change size | asking nicely | stacked-diff tooling; size budgets | budgets gamed with meaningless splits | ● |

### 1.6 Estimation

| Problem class | Degree of freedom | Whack-a-mole | Genocide move | Evil twin | Reach |
|---|---|---|---|---|---|
| Estimates turned into commitments | estimate and promise conflated | padding, sandbagging | forecasts as distributions from throughput history; scope as the variable | forecasts used for surveillance | ◐ |
| Planning fallacy | the inside view | buffer rules of thumb | reference-class forecasting from your own history | — | ◐ |
| Velocity theater, point inflation | a measure turned into a target | recalibration | stop reporting points upward; measure flow (cycle time) | cycle time becomes the next target | ○ |
| Unknown unknowns | big up-front scope | risk registers | spikes, walking skeletons, thin vertical slices | — | ◐ |

### 1.7 Product team

| Problem class | Degree of freedom | Whack-a-mole | Genocide move | Evil twin | Reach |
|---|---|---|---|---|---|
| Building the wrong thing | no validation against users | longer requirement docs | continuous discovery, prototypes, cheap experiments | A/B tests tuned for engagement, against users | ○ |
| Feature factory / build trap | teams measured on output | OKR reshuffles | teams own outcomes; unused features get deleted | outcomes gamed | ○ |
| HiPPO decisions | authority decides | politics | decision records with evidence; disagree and commit | data theater | ○ |
| Silos and handoffs | the product / design / engineering split | more meetings | cross-functional teams that own one outcome | everyone in every meeting | ◐ |
| Feature creep | additive bias: people overlook subtraction (Adams et al., 2021) | roadmap fights | subtraction as a first-class change; each feature's running cost visible | user value stripped out in the name of "simplification" | ◐ |

### 1.8 Architecture and legacy

| Problem class | Degree of freedom | Whack-a-mole | Genocide move | Evil twin | Reach |
|---|---|---|---|---|---|
| Big ball of mud | any module may call any other | architecture reviews | boundaries enforced by the compiler or build (visibility, dependency rules as code) | rigid layering bureaucracy | ● |
| Leaky abstractions | hidden costs and failure modes | docs, folklore | abstractions whose types expose cost and failure | — | ● |
| Over-engineering, premature abstraction | speculative generality | YAGNI reminders | the rule of three; designs that are cheap to delete | under-engineering justified as YAGNI | ○ |
| Rewrite temptation, second-system effect | big-bang replacement | — | strangler fig; incremental migration paths | endless half-migrations (two systems forever) | ◐ |
| Bit rot | the platform moves under you | upgrade marches | stable ABIs; content-addressed dependencies; automated upgrades | frozen on vulnerable versions | ● |

### 1.9 Social and cultural

| Problem class | Degree of freedom | Whack-a-mole | Genocide move | Evil twin | Reach |
|---|---|---|---|---|---|
| Blame culture | the person as root cause | punishment, PIPs | blameless postmortems; Just Culture (Dekker); system fixes | blamelessness as unaccountability | ◐ |
| Hero culture, bus factor of 1 | capability concentrated in one head | "document it" mandates | rotation, pairing, team ownership; invariants in tools | heroics replaced by process theater | ◐ |
| Bikeshedding, taste wars (catalog in §1.14) | contested low-stakes choices | debate | a default that removes the choice | defaults imposed on high-stakes choices | ● |
| Tool tribalism, language wars | identity fused to tools | flame wars | interoperable substrates (WASM, FFI, protocols); invariants rather than brands | monoculture | ◐ |
| Hype- and resume-driven development | incentives reward novelty | architecture boards | a boring-technology budget (McKinley's "innovation tokens") | innovation frozen | ○ |
| Gatekeeping, credentialism, toxicity | scarce status | codes of conduct | gentle-slope tools; structured mentoring | conduct rules used as weapons | ◐ |
| Maintenance undervalued, promo-driven architecture | promotions reward launches | — | count deletion and maintenance as impact | deletion gamed | ◐ |
| Crunch, death marches | scope, date, and staff all fixed | heroics | scope as the variable; sustainable pace as an invariant (XP) | slack read as slacking | ○ |
| Meetings and interrupts | synchronous by default | no-meeting days | async-first written culture; maker's schedule | isolation behind async walls | ◐ |

### 1.10 Internalized pain (psychological and knowledge)

"Internalization" has two meanings, and both produce pain:

- **Psychological**: pain turned inward, such as shame, anxiety, or burnout.
- **Knowledge**: Nonaka's SECI model, where *externalization* turns tacit knowledge into explicit knowledge and *internalization* turns explicit knowledge back into tacit skill.

The word collision is itself a hazard. You want to externalize *knowledge* and to stop externalizing *cost*.

| Problem class | Degree of freedom | Whack-a-mole | Genocide move | Evil twin | Reach |
|---|---|---|---|---|---|
| Impostor feelings, shame | invisible competence; comparison | pep talks | legible progress; pairing; failure treated as data | toxic positivity | ◐ |
| Burnout | unbounded demand with no recovery | wellness perks | WIP limits; on-call limits; an error budget for humans | — | ◐ |
| Fear of touching code | unknown blast radius | heroically careful edits | types + tests + small reversible deploys make change safe | a false sense of safety from shallow tests | ● |
| Tacit knowledge never written down (SECI externalization) | knowledge lives in heads | wiki mandates | docs tested with the code (doctests, ADRs beside the code); invariants in tools | docs as a ritual nobody reads | ◐ |
| Written knowledge never absorbed (SECI internalization) | docs unread; cargo cult | training | learning by doing in safe sandboxes; worked examples; compiler errors that teach | — | ◐ |

### 1.11 Externalized pain (pushed onto others)

| Problem class | Degree of freedom | Whack-a-mole | Genocide move | Evil twin | Reach |
|---|---|---|---|---|---|
| Throwing code over the wall to ops | an ownership boundary | handoff docs | you build it, you run it | dev burnout from the ops load | ◐ |
| Tech debt pushed onto future maintainers | deferred cost is invisible | debt sprints | cost visible at decision time (fitness functions, debt recorded in the code) | debt metrics used as weapons | ◐ |
| Bugs and privacy harms pushed onto users | users absorb the failures | apologies, credits | data minimization by construction; local-first; privacy by design | consent theater (cookie banners) | ● |
| Dark patterns, enshittification | incentives reward extraction | regulation | user-held capabilities; real exit (portability) | — | ◐ |
| Open-source free-riding | a commons with no return channel | donation buttons | funding routed along the dependency graph | relicensing rug-pulls | ◐ |
| Moral crumple zones (Elish): humans blamed for automated failures | blame flows to the nearest human | firing the operator | automation that keeps humans in the loop and records its own decisions | the human kept around as a blame sponge | ◐ |
| Energy and hardware cost | compute treated as free | — | efficiency as a budgeted constraint | — | ● |

### 1.12 Hiring and management

| Problem class | Degree of freedom | Whack-a-mole | Genocide move | Evil twin | Reach |
|---|---|---|---|---|---|
| Interview theater | proxies that don't predict the job | more rounds | work samples and structured interviews (Schmidt & Hunter 1998, revised by Sackett et al. 2022) | unpaid take-homes as free labor | ○ |
| Metrics abuse (LOC, commits, velocity) | measurement used for control | rotating metrics | measure systems, not people (team-level delivery metrics) | delivery metrics as leaderboards | ◐ |
| Conway mismatch, reorgs | an org chart drawn without the architecture | reorgs | inverse Conway (Team Topologies) | perpetual reorg | ◐ |
| Stack ranking, layoffs as a fear tool | scarcity imposed from above | — | none at the substrate level (W6) | — | ○ |

### 1.13 Package ecosystem attacks

Pre-AI package ecosystems give every dependency four freedoms by default. Every attack class below lives in at least one of them:

1. **mutable, free-form names**
2. **instant publish to every dependent**
3. **code execution at install time**
4. **ambient authority at runtime**

| Problem class (example) | Degree of freedom | Whack-a-mole | Genocide move | Evil twin | Reach |
|---|---|---|---|---|---|
| Typosquatting (crossenv on npm, 2017) | free-form global names | takedowns, scanners | scoped namespaces; verified publishers; installs pinned to content hashes | the registry as gatekeeper; names sold as real estate | ● |
| Dependency confusion (Birsan, 2021) | the resolver may prefer a public name over a private one | config hardening | scoped registries with no fallback across registries; resolution pinned by hash | — | ● |
| Maintainer takeover, malicious update (event-stream 2018, ua-parser-js 2021) | any maintainer can publish anything to every dependent at once | 2FA mandates, malware scanners | hash-pinned lockfiles; staged adoption (new versions wait in quarantine); capability-scoped dependencies (a date library can't open sockets) | 2FA burden drives off lone volunteer maintainers; frozen dependencies miss security fixes | ● |
| Install-time code execution (postinstall scripts) | the package manager runs arbitrary code at install | `--ignore-scripts` advice | no dependency lifecycle scripts by default, with an explicit allowlist (the direction pnpm 10 and Bun took) | the allowlist gets rubber-stamped | ● |
| Long-con maintainer social engineering (xz-utils, 2024) | trust in one overloaded maintainer; release tarballs that differ from the repo | a heroic catch (an engineer chasing an SSH latency anomaly) | reproducible builds where tarball == repo; bootstrappable builds; funded co-maintainers | suspicion of every new contributor, which closes the commons | ◐ |
| Protestware, sabotage by the author (node-ipc, colors/faker, 2022) | a minor version can change behavior arbitrarily | pinning | capability-scoped dependencies; semver checked by API diff *and* effect diff (a new network capability counts as a major change) | — | ● |
| Unpublish and disappearance (left-pad, 2016) | the registry allows removing depended-on packages | registry policy changes | immutable, content-addressed registries and mirrors; vendoring | — | ● |
| Build and CI pipeline compromise (SolarWinds 2020, Codecov 2021, tj-actions/changed-files 2025) | CI steps referenced by mutable tags while secrets are in scope | "pin by SHA" advice | content-pinned steps; least-privilege CI tokens; hermetic builds; build provenance (SLSA-style) | attestation as lock-in: only blessed builders allowed | ● |
| Trojan Source (Unicode bidi controls, 2021) and homoglyphs | source can display differently from what compiles | editor warnings | compilers reject bidi controls and confusables in code; canonical rendering | legitimate non-Latin code broken | ● |
| Abandoned-package takeover (expired maintainer email domains) | ownership recovery by email | ad hoc | key-based publisher identity; dependents notified on any transfer | — | ● |
| Dependency sprawl (trivial packages, huge transitive trees) | adding a dependency feels free | audits | dependency budgets; each dependency's cost visible (S16); a broad standard library | NIH: everything rewritten in-house | ◐ |

Post-AI note, out of scope: "slopsquatting" (registering package names that models hallucinate) is the same class as typosquatting, with a new source of typos.

**Finding:** the class-level answer is to remove all four freedoms at once:

- content-addressed identity
- staged propagation
- no install-time execution
- per-dependency capabilities

The evil twins all centralize the keys: a walled-garden registry, attestation that only the platform owner can issue, or a commons closed to newcomers. This is Q3 again.

### 1.14 Holy wars

A holy war usually bundles up to four components, and each needs a different genocide move:

| Component | What it is | Genocide move |
|---|---|---|
| **Taste** | no difference in outcomes | one default with no config (the gofmt rule), or store canonical and render personal (each reader's editor shows their preference) |
| **Hazard** | a real bug class hidden inside the taste fight | a lint or compiler rule that kills the hazard *whichever side wins* |
| **Trade-off** | the right answer depends on context | make the choice cheap to reverse, or turn it into a view instead of a commitment; record the context |
| **Identity** | tribal | nothing at the substrate level; dissolve it by treating the tool as an instrument (P23) |

Legend: ● major component, ◐ minor component, ○ absent.

| War | Taste | Hazard hiding inside | Trade-off | Genocide move | Evil twin |
|---|---|---|---|---|---|
| Tabs vs spaces | ● | mixed indentation breaks alignment, and is a hard error in Python 3 (`TabError`) | ◐ **accessibility**: tabs let each reader pick the width (low-vision developers) | the formatter stores a canonical form and each editor renders its own width | one width forced on everyone shifts pain onto the readers who needed their own |
| JS semicolons vs ASI | ◐ | ASI hazards: a line starting with `(`, `[`, or a backtick joins the previous line; `return` followed by a newline returns `undefined` | ○ | a lint rule (no-unexpected-multiline) plus a formatter. The hazard dies whichever style wins, and what's left is pure taste. | — |
| Brace placement (K&R vs Allman) | ● | in JS, Allman after `return` hits the same ASI trap; in C, braceless `if` produced Apple's 2014 `goto fail` | ○ | a formatter plus mandatory braces (Go and Rust require them) | — |
| Quotes, trailing commas, line length | ● | trailing commas: diff noise and merge conflicts | ○ | a formatter with no config | config knobs creep back in |
| Naming case (camel / snake / kebab) | ● | mapping bugs at language boundaries (JSON ↔ DB ↔ code) | ○ | per-language convention enforced by a linter; boundary mappings generated | — |
| `==` vs `===`; `null` vs `undefined` | ○ | type-coercion bugs; two different "nothings" | ○ | a lint ban on `==`; a single absent value in the type system | — |
| Default vs named exports, barrel files | ● | missed renames, circular imports, broken tree-shaking | ○ | a lint rule | — |
| Merge vs rebase vs squash; trunk vs gitflow | ● | merge hell from long-lived branches; lost history | ◐ integration frequency | trunk-based development with small diffs; history policy enforced by the tool | — |
| Monorepo vs multi-repo | ◐ | multi: version skew, non-atomic cross-repo changes. Mono: build-scale collapse and accidental coupling. | ● atomic change and one version policy vs independent release and access control | make the repo boundary a permission and release policy rather than a storage choice (content-addressed graph); tools that move the boundary cheaply; draw boundaries along team lines (Conway) | mono mandated for everyone, or per-team repo sprawl; a priesthood around the meta-tooling |
| DI container vs no DI | ◐ | without DI: hidden globals, untestable side effects. With containers: runtime wiring errors, reflection magic. | ● testability and substitution vs indirection | make effects explicit parameters (capability passing, algebraic effect handlers). "DI" becomes ordinary function arguments checked at compile time, and the war dissolves. | container magic: "where does this come from?" |
| Static vs dynamic typing | ◐ | runtime type errors vs ceremony | ● exploration speed vs safety at scale | gradual typing and inference: types as an optional, checked layer | type astronautics; `any` everywhere |
| Exceptions vs error values | ◐ | swallowed exceptions; ignored error codes | ◐ | errors in the type (Result, checked effects) that must be used | `catch (e) {}`; `?` with no context |
| OOP vs FP | ◐ | shared mutable state | ◐ per domain | ADTs and immutability by default, objects where identity matters | purity cult; AbstractSingletonProxyFactoryBean |
| ORM vs raw SQL | ◐ | N+1 queries (ORM); injection (raw strings) | ● | typed queries checked against the schema at compile time | — |
| REST vs GraphQL vs RPC | ◐ | over- and under-fetching; N+1 resolvers; unbounded queries | ● | schema-first contracts with generated clients on both sides | — |
| Microservices vs monolith | ◐ | distributed monolith; network partial failure | ● (Conway) | a modular monolith with enforced boundaries, split only when deploy needs differ | microservice mandates |
| TDD vs not; mocks vs fakes (London vs Chicago school) | ◐ | tests that only test the mocks | ● | fakes verified against the real thing (contract tests); laws instead of mock expectations (S25–S28) | coverage theater |
| Comments vs self-documenting code | ◐ | stale comments that lie | ◐ | doc comments that run (doctests); laws as checked comments (Bend's `LAWS.bend`) | — |
| Editor wars (vim / emacs / IDE) | ○ | none | ○ | **already dissolved by LSP**: language smarts moved into servers that any editor can use | — |
| Package manager wars (npm / yarn / pnpm) | ◐ | phantom dependencies from hoisting; lockfile incompatibility | ◐ | strict dependency isolation; one lockfile format | — |

**Findings:**

- Most holy wars smuggle a hazard inside a taste fight. That's why they never end: one side is defending against a real bug.
- The genocide sequence:
  1. Kill the hazard by tool, so the rest is pure taste.
  2. Kill the taste by default, or by rendering it per person. "Store canonical, render personal" is the syntax note's lens store (its E5) applied to whitespace.
  3. Make the real trade-offs cheap to reverse.
- LSP is the proof that a substrate change can end a tribal war. It didn't pick an editor; it made the choice of editor not matter.
- Evil twins:
  - settling a real trade-off by mandate (a joy-shift)
  - killing a taste war by forcing one rendering on everyone, which turns out to be an accessibility shift for tabs

### 1.15 Regressions: "fix one thing, break another"

The shape of the problem: someone fixes A and breaks B. Nobody had pinned B with a test, and the "required exhaustive QA" never happened, because no human can do it.

The degree of freedom is **behavior that someone relies on but nobody pinned**: Hyrum's law crossed with a missing oracle. Regressions live in the gap between what the system does and what anything checks.

| Problem class | Degree of freedom | Whack-a-mole | Genocide move | Evil twin | Reach |
|---|---|---|---|---|---|
| Regression in an unpinned behavior | relied on, never checked | "be careful", manual QA | before changing, pin current behavior with characterization or golden-master tests (Feathers); state invariants as laws; diff old vs new on real inputs | snapshots updated with `-u` without reading the diff | ● |
| Exhaustive QA is impossible | a combinatorial state space (features × configs × platforms × flags) | QA teams, regression checklists, release freezes | shrink the state space (types, fewer modes, fewer flags); make exhaustiveness the machine's job (properties, bounded model checking, proofs) | **QA as blame sponge** ("QA should have caught it"): a moral crumple zone | ● |
| Feature-flag combinatorics | 2^n configurations | test the defaults only | flags with expiry dates; declared flag interactions; pairwise or property-sampled matrices | flags that are never removed | ● |
| Tests pass while prod breaks | mocks drift from reality | more mocks | contract tests; fakes verified against the real component; integration tests at the seams | an integration suite so slow nobody runs it | ● |
| Coverage theater | coverage measures execution, not checking | coverage targets | mutation testing: does any test fail when the code is wrong? | mutation score as the next target | ● |
| The expected value was wrong | the oracle problem: expected output copied from buggy output | review | independent oracles: laws, reference implementations, metamorphic relations | — | ● |
| A refactor changes behavior | equivalence never checked | review and hope | refactoring tools that preserve semantics; differential testing; proofs of equivalence | — | ● |
| Performance regressions | performance not pinned | profiling after the complaints arrive | perf gates against pinned baselines (Bend's `gates/perf.ts` checks benches against per-hardware pins) | flaky perf gates that block everything | ● |
| The fixed bug comes back | the fix shipped without a regression check | — | the ratchet: every fix lands with a test or law that fails without it | — | ● |
| The same bug in copied code elsewhere | duplicated logic | grep | turn the fix into a pattern rule (a semgrep-style rule from the fix) that finds every clone, now and later | — | ● |

The assurance ladder that cuts across all of these is S25–S29 in §3. The recipe is §13.1.

**Reach finding.** The substrate reaches nearly every technical class directly (●). It reaches many social classes indirectly (◐). It does that by removing a contested freedom, as gofmt did, or by making a blame question mechanical, as CI does with "what broke?". A hard remainder is out of reach (○): validation, incentives, scarcity, and hiring. That remainder sits behind the walls in §6.

The three sections added in the revision (§1.13–§1.15) are almost all ●. Package attacks, the hazard parts of holy wars, and regressions all feel social ("who let that in?", "who broke it?", "why do we keep arguing?"), but they live in technical freedoms. They're among the best-value genocide targets in the whole catalog.

## 2. Problem razors (P01–P32)

Format: **Razor**, then the ladder from A (pain) to B (peace), then notes.

### P01 Feedback latency
`A ← users find it months later · prod alert · staging · CI · editor squiggle · can't be written → B`
- Bug genocide is the B-limit of this razor: feedback arrives before the bug can exist.

### P02 Failure visibility
`A ← silent corruption · wrong but plausible · logged and ignored · alert · crash · compile error → B`
- Loud is kind.

### P03 Blast radius and reversibility
`A ← irreversible and global (data loss, breach) · global but reversible · one tenant · one request · local dev → B`
- Bezos's one-way vs two-way doors. Most pain comes from misclassifying which kind of door you're at.

### P04 Complexity kind (Brooks)
`A ← accidental complexity dominates · mixed · only essential complexity remains → B`
- *No Silver Bullet* (1986) names four essential difficulties: complexity, conformity, changeability, invisibility.
- *Out of the Tar Pit* (2006) names state, control, and code volume as the main accidental sources.
- Genocide only works on the accidental part (W1).

### P05 Pain fate
`A ← the fix multiplies pain · pain moved elsewhere · pain contained · pain dissolved → B`
- See §5 (the six shifts). This is the evil-twin detector.

### P06 Knowledge state (SECI)
`A ← tacit, in one head that's leaving · tacit in a few heads · written but unread · written and practiced · embodied in the tool → B`
- "Embodied in the tool" is genocide applied to knowledge: the invariant lives in the compiler, not in a wiki.

### P07 Blame topology
`A ← public scapegoat · private blame · "human error" as root cause · contributing factors · system redesigned → B`
- Dekker's Just Culture; Reason's Swiss cheese model.

### P08 Coordination cost
`A ← everyone must agree with everyone (n²) · committees · approval hierarchies · interfaces and contracts · independently deployable → B`
- Brooks's law (adding people to a late project makes it later) and Conway's law.

### P09 Change-cost curve
`A ← exponential ("don't touch it") · rising (Lehman's laws) · flat · falling (each change makes the next one easier) → B`
- XP's claim was to flatten this curve (Beck).

### P10 Uncertainty honesty
`A ← false precision treated as a commitment · padded estimates · ranges · probabilistic forecasts · decisions designed not to need precision → B`
- The B-limit is genocide applied to estimation: small reversible bets don't need estimates.

### P11 Measurement honesty
`A ← metrics as weapons against people · metrics as targets · metrics as diagnostics · system metrics used for private learning → B`
- Goodhart's law; Campbell's law.

### P12 Power gradient
`A ← arbitrary, unaccountable gate · HiPPO · reviewer veto with no accountability · accountable gates · author-owned, with tools enforcing invariants → B`

### P13 Attention
`A ← constant interrupts, always on call · chat-driven · meeting-heavy · protected blocks · flow by default → B`

### P14 Toil
`A ← manual, repeated, error-prone · hand-run scripts · automated · eliminated (the need is gone) → B`
- "Automated" vs "eliminated" is the whack-a-mole vs genocide distinction, applied to toil.

### P15 Trust model
`A ← ambient total trust (any dependency can do anything) · trust but audit · allowlists · least authority by default · capability by construction → B`

### P16 Environment determinism
`A ← snowflakes · documented setup · scripted setup · containerized · hermetic and content-addressed → B`

### P17 Spec fidelity (validation)
`A ← the wrong thing built confidently · an ambiguous thing · spec reviewed · prototype validated · continuous discovery with users → B`
- Boehm: verification asks "am I building the product right?", validation asks "am I building the right product?". No substrate does validation (W3).

### P18 Incentive alignment
`A ← rewarded for launching and leaving · rewarded for output · rewarded for outcomes · stewardship and deletion rewarded → B`

### P19 Pace
`A ← death march · crunch phases · deadline-driven · sustainable · slack built in (DeMarco) → B`

### P20 Psychological safety
`A ← afraid to speak up · silent about risks · selectively honest · safe to report · errors treated as learning → B`
- Edmondson.

### P21 Pain direction (internalized vs externalized)
This razor is **V-shaped**: there are two A-ward branches and one B-ward direction.

- A-branch 1, **internalized**: shame, impostor feelings, burnout, anxiety
- A-branch 2, **externalized**: blame, flame wars, contempt, cost dumped onto users
- B, **metabolized**: pain named, shared, and turned into system data

Both A branches are the same failure: pain treated as the property of a person.

### P22 Taste conflict
`A ← holy wars over contested low-stakes choices · recurring bikesheds · local style guides · one default, no config → B`

### P23 Identity coupling
`A ← identity fused to a tool ("I'm a Java dev") · tribal · preference · tool as instrument → B`
- Same as the human-needs note's S18 (label vs practice).

### P24 Ownership
`A ← orphaned, a commons tragedy · ambiguous · one hero · team-owned with rotation · owned and designed to be handed off → B`

### P25 Externality pricing
`A ← cost pushed invisibly onto users, society, or maintainers · visible but unpriced · priced · prevented by construction → B`

### P26 Abstraction honesty
`A ← leaky abstraction that lies about cost or failure · leaky but documented · honest about cost · no abstraction needed → B`

### P27 Time decay
`A ← bit rot · periodic upgrade marches · automated upgrades · stable substrate (frozen ABI, content-addressed) → B`

### P28 Fear calibration
`A ← terror of safe things and complacency about dangerous ones · miscalibrated · roughly calibrated · fear proportional to real risk → B`
- This clarifies the user's B pole. B-ward is not zero fear. It's peace that coexists with respect for what can really hurt.

### P29 Pinned behavior (regression habitat)
`A ← relied on and unpinned · pinned only in people's memory · pinned by examples · pinned by laws · not relied on at all (unspecified and randomized) or pinned by construction → B`
- "Fix one thing, break another" lives at the A pole (§1.15).

### P30 State-space size
`A ← 2^n flags × platforms × configs, untested · defaults tested only · pairwise-sampled · property-sampled · state space shrunk by types and fewer modes → B`
- Exhaustive human QA is an A-ward fiction. The B-ward moves either shrink the space or hand it to a machine.

### P31 Dependency authority
`A ← every dependency can run code at install, publish to everyone instantly, and do anything at runtime · install scripts off · pinned by hash · capability-scoped · reproducibly built, with staged propagation → B`
- §1.13.

### P32 War composition
`A ← taste, hazard, trade-off, and identity fused into one fight · hazard separated out · taste settled by default · trade-off made reversible · only real trade-offs left, decided locally → B`
- §1.14.

### Rejected or merged
- **R1** Frontend vs backend: paint.
- **R2** Language choice in itself: merged into S10 (plurality) and S17 (tribe effect).
- **R3** Agile vs waterfall: a cargo-cult label. The real razors underneath are P09, P10, and P19.
- **R4** Big vs small company: merged into P08.
- **R5** Open vs closed source: merged into P24 and S06.

## 3. Super-solution razors (S01–S29)

Each razor runs from **A, the evil-twin direction**, to **B, the genuine super solution**.

### S01 Hierarchy of controls
`A ← hope · heroic vigilance ("be careful") · administrative (policy, checklist, review rule) · engineering (guard, sandbox, CI linter) · substitution (a safer component) · elimination (the bug can't be expressed) → B`
- This is the industrial-safety hierarchy (NIOSH), applied to software. Bug genocide is its B-limit.
- Merged into this razor: *where the invariant lives* (heads → wiki → checklist → tests → types → substrate).

### S02 Which freedom is removed (the gofmt rule)
`A ← removes freedom people valued (expression, autonomy) · removes freedom some valued · removes freedom nobody valued (bikesheds) · removes freedom only bugs lived in → B`
- Rob Pike's Go proverb: "Gofmt's style is no one's favorite, yet gofmt is everyone's favorite."

### S03 Pain fate
`A ← shifts pain (see §5) · contains it · dissolves it → B`

### S04 Truthfulness of the guarantee
`A ← false guarantee (unsound, a "secure" badge that isn't) · partial and unlabeled · partial and labeled · sound within a stated scope → B`
- **Veto razor**: a lying guarantee is worse than no guarantee. This is Thing Golf's Betraying axis.
- "Sound within a stated scope" requires stating what's still trusted. Bend is a worked example. Its README Limitations and `WONTFIX.txt` say:
  - the main checker has no proof
  - `--verdict` re-checks with a small kernel that does have a proof in Lean
  - the parser and the translation into that kernel are not proven
  - laws are proven about Bend's semantics, and the backends can still differ (F32 NaN)
  - F32 is axiomatic

  That's a partial guarantee manifest (H3) in the wild. Its marketing headline ("rejoice as your app never again breaks") claims more than its manifest does. The gap between headline and manifest is exactly what this razor measures.

### S05 Escape hatch
`A ← none (a prison, which breeds forks and shadow IT) or ambient (any everywhere, so no guarantee) · hidden · explicit · explicit, scoped, greppable, and counted → B`
- Examples: `unsafe {}`, or a lint disable that requires a written reason.
- Proof systems at the B pole:
  - Lean's `sorry` warns that a declaration uses `sorry`.
  - Bend's `@unsafe` (or `def f?`) skips the termination check, and the proof check then prints SOME PROOFS FAIL and names every def that relies on it. The escape is allowed, and its spread is counted.

### S06 Key holder
`A ← a remote owner holds the keys over the user (DRM, attestation, kill switches) · the vendor · a central team · the person bearing the risk holds the keys → B`
- The same mechanism can serve either pole (capabilities vs DRM; "treacherous computing").
- **Veto at −3.**

### S07 Adoption mode
`A ← imposed by mandate on the unconvinced · mandated with reasons · opt-in · adopted by pull because it removes pain the adopter feels → B`

### S08 Slope
`A ← a cliff (priesthood, months to productivity, a moat) · steep · gradual (gradual typing, --strict flags) · invisible (the default does the right thing) → B`

### S09 Incrementality
`A ← totalizing (rewrite the world first) · a big migration · strangler-compatible · works on one file today → B`
- Gall's law: a complex system that works evolved from a simple system that worked.

### S10 Plurality
`A ← monoculture (one substrate everywhere, correlated failure) · dominant · a standard interface with many implementations · shared invariants with diverse implementations → B`

### S11 Skill effect
`A ← deskills and leaves humans the hard residue (Bainbridge, Ironies of Automation) · deskills · neutral · teaches the invariant through its errors · frees skill for essential problems → B`

### S12 How the solution itself fails
`A ← fails open and silent · fails open and logged · fails closed and loud · fails into a known safe mode, with guidance → B`

### S13 Spec dependence
`A ← perfectly verifies a wrong spec (confidence in the wrong thing) · verifies a hidden spec · the spec is visible · the spec is executable and tested against the world → B`
- This is the trap of formal methods. It ties to P17.

### S14 Observation target
`A ← watches people (bossware, keystroke metrics) · person-level metrics · team metrics · system metrics · the system observes itself and humans see what they ask for → B`

### S15 Evolvability
`A ← freezes everything (immutability as a cage, Hyrum-locked) · change takes heroics · change is cheap with migrations · change is the normal path (expand/contract built in) → B`

### S16 Cost bearer
`A ← paid by the weakest (users, juniors, maintainers, the future) · paid by others · shared · paid by the beneficiary, at the point of benefit → B`

### S17 Tribe effect
`A ← starts a holy war and an in-group ("real programmers") · a status marker · neutral · ends a holy war (gofmt) → B`

### S18 Reliance (from spirit-vector)
`A ← pride (my cleverness, my vigilance) · reliance on control (rules, enforcers) · reliance on mechanism · humility designed in (assumes everyone errs, including the designers) → B`

### S19 The solution's own bus factor
`A ← needs its founder or priest forever · a small priesthood · documented · outlives its makers and explains itself → B`

### S20 Scope discipline
`A ← becomes a platform or a religion (second-system and inner-platform effects) · grows features · stays a tool · shrinks over time as classes die → B`

### S21 Determinism
`A ← hidden nondeterminism · flaky · mostly deterministic · deterministic by construction, with time, randomness, and IO passed in as explicit inputs → B`

### S22 Expressiveness budget (principle of least power)
`A ← everything Turing-complete (unanalyzable) · analyzable with effort · least power by default, with an escape · decidable by construction (total languages, Dhall/Starlark-style config, the eBPF verifier) → B`
- B-ward is limited by Rice's theorem wherever real expressiveness is needed (W2).

### S23 Ratchet direction
`A ← scar-tissue ratchet (each incident adds a human gate that's never removed) · rules with sunset dates · incidents become lint or type rules · incidents become eliminated freedom, and gates retire as their classes die → B`
- This is the meta-solution (§13).

### S24 Can the solution be questioned?
`A ← dogma · changed through politics · an RFC process · changed by evidence, with probes → B`

### The assurance cluster (S25–S29)

The user's spectrum runs "hoping and praying → unit tests → integration tests → laws and proofs". Sliced, it turns out to be **five independent razors**, not one ladder.

### S25 Assurance quantifier: how much of the input space is checked
`A ← hope (nothing checked) · manual QA (a few paths, by humans, once) · example tests (fixed points) · property tests and fuzzing (sampled ∀) · bounded exhaustive checks and model checking (∀ within a small scope) · proof (∀ over all inputs: Lean, Bend laws) · unrepresentable (no input can violate it) → B`
- **Finding:** unit tests and integration tests sit on the *same* rung. Both check fixed examples (∃). The "unit vs integration" debate belongs to S26, not to this razor. "Tests vs proofs" is this razor.

### S26 Seam realism: how much of the real system the check runs through
`A ← everything mocked (checks your assumptions about others) · fakes · fakes verified by contract tests · real components in-process · full integration · production traffic (shadowing, canaries) → B`
- Proofs are often *low* on this razor. A Bend law is proven against Bend's semantics, while the C, Metal, CUDA, and JS backends can still differ, and the parser and translation into the proven kernel are unproven (S04 note). Assurance is two-dimensional (Q7).

### S27 Oracle source: where "expected" comes from
`A ← current output copied into the test (snapshotting today's bugs) · a human's expected value per example · a reference implementation (differential) · metamorphic relations · a law or property (an equation that must hold) · a formal spec, with proof → B`
- Snapshot and golden tests have the weakest oracle but are the best *change detectors*. They pin everything, bugs included. That makes them good against "fix one, break another" and blind to whether the change was right. Their real oracle is whoever approves the diff (S28).
- Bend's own test suite uses this shape: every test is a Bend file that ends with the `#|` lines its run must print.

### S28 Oracle authority: who may edit "expected"
`A ← the implementer, after the fact (tests edited until they pass, snapshots regenerated) · the implementer, beforehand (TDD) · a different person · a different person, and the implementer *can't* edit it → B`
- Bend's convention is the B pole: "`LAWS.bend` … the human writes it, the AI does not touch it. `PROOF.bend` … the AI writes it, along with the code. `bend PROOF.bend` is the gate."
- This is S06 (key holder) applied to assurance: the risk bearer holds the key to *intent*, and the implementer holds the key to *code*. The evil twin is any setup where the implementer can quietly move the goalposts: weakening a law, adding `sorry`, running `-u`.

### S29 Spec completeness: does the law capture the intent?
`A ← one law that a degenerate program satisfies · several laws that together pin the intent · laws plus examples a human checked · laws validated against users → B`
- Two worked examples from the Bend demos:
  - **The insertion-sort demo** states *two* laws, `sort_sorted` and `sort_perm`. "Sorted" alone is satisfied by returning `[]`, and only the permutation law (stated by counts) pins the intent.
  - **The game demo's** README is candid. The law "winning is impossible" was kept by adding a wall, but "it could have moved the flag, made the room kill you, or whatever." The proof pins the *law*, and whatever freedom the law leaves open is where intent bugs live. This is the validation wall (W3) inside formal methods.

## 4. Squares

### Q1 S01 × S02: control level × which freedom is removed

| | Removes only freedom nobody valued | Removes freedom someone valued |
|---|---|---|
| **Elimination** | **bug genocide**: gofmt, non-null, memory safety for most code | **straitjacket**: the language can't say what you need → forks, shadow IT, `unsafe` everywhere |
| **Vigilance / administration** | dignified whack-a-mole: review norms, checklists | **bureaucracy**: change boards, approvals on everything |

Finding: genocide's evil twin is the straitjacket, and vigilance's evil twin is bureaucracy. Both twins are joy-shifts (§5).

### Q2 S04 × S12: truthfulness × failure mode

| | Fails loud | Fails silent |
|---|---|---|
| **Sound guarantee** | genuine super solution | sound in scope, silent at the boundary (FFI, `unsafe`, untyped JSON) |
| **Lying guarantee** | noisy liar: a flaky gate that blocks at random | **worst cell**: a false guarantee that fails silently (retries hiding races, skipped tests showing green, "secure" badges) |

### Q3 S01 × S06: control level × key holder

| | The risk bearer holds the keys | Someone else holds the keys |
|---|---|---|
| **Elimination by construction** | object capabilities, local-first, user-held keys | DRM, attestation lock-in, remote kill switches: "eliminates" users modifying their own machines |
| **Vigilance** | personal responsibility | surveillance plus policy |

### Q4 S11 × S08: skill effect × slope

| | Gentle slope | Cliff |
|---|---|---|
| **Upskills** | **teacher tools**: Elm- and Rust-style error messages, gradual typing | a priesthood that teaches (Haskell, Coq): deep but elite |
| **Deskills** | magic that works until it doesn't (Bainbridge) | **worst cell**: hard to learn, and leaves you worse off when it fails |

### Q5 Problem layer × solution layer

| | Technical problem | Social problem |
|---|---|---|
| **Substrate solution** | classic genocide (Option types) | **the gofmt crossing**: a substrate kills a social class (formatting wars, "works on my machine" blame, "who broke the build?") |
| **Social solution** | **the whack-a-mole quadrant**: asking people to be careful about memory, nulls, injection | culture work: psychological safety, Just Culture |

Findings:

- Pre-AI software engineering spent most of its effort in the bottom-left: social fixes for technical classes, such as code review to catch memory bugs. Genocide moves a class from the bottom-left to the top-left.
- Low-level super solutions reach social problems through the top-right crossing. The mechanism is always one of two moves:
  1. remove the contested freedom, or
  2. make the blame question moot by making the answer mechanical.
- The second move has an evil twin: CI as a blame machine (the "who broke the build" lamp).

### Q6 P21 × P07: pain direction × blame topology

| | Internalized | Externalized |
|---|---|---|
| **Person-blame** | shame, impostor feelings, burnout | scapegoating, flame wars, contempt |
| **System learning** | reflection without shame | blameless postmortem with a system fix |

Finding: B-ward isn't "neither internal nor external". It's pain *metabolized* into system data.

### Q7 S25 × S26: assurance quantifier × seam realism

| | Model or mocked seams | Real seams (real components, prod traffic) |
|---|---|---|
| **∀ (properties, proofs)** | proofs about a model: Bend laws over Bend's semantics, TLA+ specs. The trust gap sits at the backend and translation. | rare and expensive: proofs down to the binary (seL4, CompCert); property tests against real systems (Jepsen-style) |
| **∃ (unit or integration examples)** | unit tests with mocks: cheap, and often only test the mocks | integration and E2E tests, canaries: real but sparse |
| **None** | hope | **prod as the test suite**: users as unpaid QA |

Findings:

- "Unit vs integration" moves along the columns. "Tests vs proofs" moves along the rows. They're orthogonal debates.
- The far-B corner (∀ × real) costs the most. A practical layered design:
  - **∀ on the core**: laws over pure logic
  - **∃ but real at the seams**: contract and integration tests where the core meets IO, backends, and other teams
  - **change detection everywhere else**: characterization snapshots

### Q8 S27 × S28: oracle source × oracle authority

| | The implementer can't edit the oracle | The implementer can edit it |
|---|---|---|
| **Law or spec oracle** | **T-cell**: Bend's `LAWS.bend` / `PROOF.bend` split; a human-owned spec | laws weakened until they pass; `sorry` left in |
| **Copied-output oracle** | approval testing with an independent approver: detects every change, with a human as the oracle | **worst cell**: snapshots regenerated with `-u` and committed without reading. Green, meaningless, and a sight-shift. |

### Q9 S25 × S29: quantifier × spec completeness

| | Complete spec | Degenerate-satisfiable spec |
|---|---|---|
| **Proof (∀)** | the intended program, proven (sort: sorted ∧ permutation) | **confidently wrong**: proven to satisfy a law that `[]` also satisfies. The proof makes the result *more* trusted and no more correct. |
| **Examples (∃)** | well-chosen examples catch some intent bugs | weak tests on a weak spec: at least nobody overtrusts them |

Finding: a stronger quantifier *amplifies* whatever the spec says, including its holes. That's why S29 sits next to S04 as a truthfulness razor. A proven-but-incomplete law is the most persuasive kind of false guarantee.

## 5. The six shifts: how evil twins fake genocide

Tesler's law says complexity can only be moved, never removed. Pain often behaves the same way. An evil twin lowers *visible local* pain by moving it along one of six ledgers. A genuine super solution lowers the **universal pain integral**: pain summed over people, time, visibility, tail risk, joy, and power.

| Shift | Where the pain goes | Example evil twin | Detector question |
|---|---|---|---|
| **Space** | to other people: users, ops, juniors, other teams, maintainers | GC pauses moved onto ops; velocity bought by using prod as the test environment; "QA should have caught it" | "Who feels this now that I don't?" |
| **Time** | to the future | lock-in; flag debt; immutability that blocks patches; proofs that make every later change expensive | "Who feels this in two years?" |
| **Sight** | out of measurement | retries hiding races; skipped tests; green dashboards; snapshots regenerated with `-u`; laws weakened until they pass | "What stopped being measured?" |
| **Tail** | from frequent small pain to rare catastrophe | monoculture; automation surprise; retry storms | "What's the worst day now, and how often does it come?" |
| **Joy** | into the loss of freedom someone valued | straitjacket languages; approval gates | "What can nobody do anymore that they loved doing?" |
| **Power** | to whoever now holds the keys | DRM; bossware; a vendor-owned substrate | "Who can hurt us now that couldn't before?" |

Rule: **a super solution dissolves pain on at least one ledger and shifts none.** At minimum, it never shifts pain onto the tail or power ledgers, because those are where ruin lives.

## 6. Walls and the hallways behind them

- **W1 Brooks's wall: essential complexity.** Genocide kills accidental complexity, but essential complexity belongs to the problem domain. The hallway is **subtraction at the requirements layer**: the best genocide is deleting the need. Additive bias (Adams et al., 2021) is why this hallway is so rarely used.
- **W2 Rice's wall.** No general static analysis can decide every nontrivial semantic property, so complete static genocide needs restricted expressiveness. The hallway is **least power in layers**: a decidable core with an expressive shell, joined by explicit escape hatches (S05, S22). The eBPF verifier from the earlier notes is the working example.
- **W3 The validation wall.** No substrate knows what the right thing to build is. The hallway is **the world as oracle**: users, cheap experiments, discovery. It's slow and noisy. Applying the fitness note's rule, the oracle for "the right product" is people.
  - The wall reappears inside formal methods as S29. A proof guarantees the law, not the intent: Bend's game demo could have kept "winning is impossible" by killing the player.
  - Laws move the wall. They don't remove it. They move it from "is the code right?" to "is the law right?", which is a smaller, human-readable question. That's real progress, and it's the reason law-driven development is a strong candidate here.
- **W4 Conservation of pain.** Essential pain can only be moved. The hallway is **justice**: who should carry irreducible pain? S16 says the beneficiary, at the point of benefit. Spirit-vector's agape says the strong carry for the weak. At this wall, engineering becomes ethics.
- **W5 Goodhart's wall.** Any super solution that relies on measurement gets gamed once the measurement becomes a target. The hallway is **character and intrinsic motivation**, which can't be mechanized. This is where the spirit-vector fruits live, especially self-control and goodness.
- **W6 The fear wall.** Scarcity-driven fear (layoffs, status threat) regenerates problems faster than any substrate can kill them. The hallway is the human-needs note's budget slack (S06) and protect/expand tier (S04). A substrate can supply a secure base (certainty from trust), but it can't create slack in an economy.
- **W7 The trusted-base wall.** Every guarantee rests on something unproven: the parser, the translation, the backend, the compiler, the hardware, the spec itself. You can't slice your way to zero trust. The hallway is **shrink the trusted base and publish it**:
  - small proven kernels: Bend's `--verdict` kernel proven in Lean, seL4, CompCert
  - an honest list of what's still trusted (S04, H3)
  - The evil twin is the headline that drops the list.

## 7. Super solutions in latent space, with their evil twins

### 7.1 Existing partial super solutions

| # | Candidate | Classes killed | Evil twin | Shift | Hinge razors |
|---|---|---|---|---|---|
| 1 | Illegal states unrepresentable (ADTs, non-null, newtypes, parse-don't-validate) | null, invalid state, injection, unit confusion | type bureaucracy; unsound casts that lie | joy, sight | S02, S04 |
| 2 | Memory safety by construction | memory corruption (reported at roughly 70% of severe security bugs by Microsoft and Chromium) | `unsafe` sprawl; priesthood; GC pauses moved onto ops | space, joy | S05, S08 |
| 3 | Object capabilities everywhere | confused deputy, ambient authority, supply-chain blast radius | DRM, attestation lock-in, kill switches | power | S06 |
| 4 | Hermetic, content-addressed builds and dependencies | works-on-my-machine, dependency hell, slow CI | build priesthood; hash soup; patches that can't propagate | time, joy | S08, S15 |
| 5 | Deterministic simulation of everything | flaky tests, heisenbugs, distributed bugs | sim-reality gap → false confidence | sight, tail | S04, S13 |
| 6 | Effects and concurrency tracked in types | swallowed errors, hidden IO, leaked tasks | annotation noise; monad-tutorial priesthood | joy | S02, S08 |
| 7 | Formal verification by default | implementation bugs, measured against the spec | the wrong spec proven perfectly; a cost wall | sight | S13 |
| 8 | Least-power layered languages | unanalyzable config, policy bugs | straitjacket; the escape hatch becomes the norm | joy | S02, S05 |
| 9 | One formatter, one default (the gofmt rule generalized) | bikesheds, style review, taste wars | dictatorship of the default on high-stakes choices | joy, power | S02 |
| 10 | Immutable infrastructure plus reconciliation | drift, snowflakes | a reconciler that fights humans mid-incident; YAML engineering | tail | S12 |
| 11 | Progressive delivery plus instant rollback | deploy fear, freezes, blast radius | flag debt; users as test subjects without consent | time, space | S07, S16 |
| 12 | Durable execution, idempotency by construction | partial failure, duplicate effects | engine lock-in; replay traps | power, tail | S06, S10 |
| 13 | Local-first / CRDT data | sync bugs, vendor-held user data | merges that are valid and semantically wrong | sight | S04 |
| 14 | Derived state that's never stored | cache invalidation | opaque recomputation | sight | S12 |
| 15 | Executable specs, docs tested with the code | doc rot, tacit knowledge | spec theater | sight | S04 |
| 16 | System observability (SLOs, traces) | alert fatigue, unknown unknowns | bossware; error budgets as weapons | power | S14 |
| 17 | Probabilistic forecasting from flow data | estimates as commitments | per-person surveillance forecasts | power | S06, S14 |
| 18 | Blameless learning with an incidents → invariants ratchet | blame culture, repeat incidents | scar-tissue ratchet; blamelessness as unaccountability | joy, time | S23 |
| 19 | Boundaries enforced by the build and aligned with teams | big ball of mud, Conway mismatch | layering bureaucracy; reorg by config file | joy | S02, S07 |
| 20 | Hyrum vaccines, chaos engineering | accidental dependencies, latent fragility | chaos in prod without consent | space | S07, S16 |
| 21 | One universal substrate | integration, glue, polyglot friction | monoculture; correlated failure; owner lock-in | tail, power | S06, S10 |
| 22 | Self-healing autonomic ops | on-call toil | automation surprise; moral crumple zone | tail, space | S11 |
| 23 | Requirements subtraction | essential complexity load | value stripped from minority users | space | S16 |
| 24 | Law-driven development: human-owned `LAWS.bend`, implementer-owned `PROOF.bend`, a proof gate before every commit (Bend; Lean or Dafny-style workflows in general) | regressions in any stated invariant; "trust me, it works" | laws weakened until they pass; degenerate-satisfiable laws; proof burden that freezes change | sight, time | S28, S29, S04 |
| 25 | Characterization plus differential testing: pin current behavior, diff old vs new on real inputs | regressions in unpinned behavior; refactor breakage | snapshot `-u` rubber stamp | sight | S28 |
| 26 | A capability-scoped, content-addressed, staged package ecosystem | typosquatting, dependency confusion, malicious updates, install-time execution, unpublishing | walled-garden registry; attestation lock-in; a commons closed to newcomers | power | S06, S10 |
| 27 | Holy-war decomposition: hazard rule, then default, then reversible trade-off; LSP-style decoupling | recurring style and architecture wars | mandates on real trade-offs; one rendering forced on everyone | joy | S02, P32 |
| 28 | Mutation testing as the meta-test | coverage theater; tests that check nothing | mutation score as the next target | sight | S27 |

### 7.2 Hypothetical super solutions (infinite time and money)

- **H1 Total semantic substrate.** Code that's content-addressed, typed, effect-tracked, capability-scoped, and deterministic, with versioned schemas. Evil twin: a vendor-owned monoculture (the twins of rows 3 and 21 combined).
- **H2 Incident compiler.** Every postmortem compiles into a type, lint, or simulation rule. Administrative gates added during the incident retire automatically once that rule lands. Evil twin: the scar-tissue ratchet, with gates that never sunset.
- **H3 Guarantee manifests.** Every tool and library publishes, in machine-checkable form, what it guarantees, the scope of the guarantee, its escape hatches, and who holds the keys. Evil twin: consent theater.
- **H4 Six-ledger pain audit.** Thing Golf extended so that every change declares where pain moves (§5). Evil twin: the ledger used as blame bureaucracy.
- **H5 Debate detector.** The substrate spots recurring bikesheds in review threads and offers a default that ends them. Evil twin: dictatorship of the default.
- **H6 Subtraction engine.** Usage data proposes features to delete. Evil twin: it deletes the rare-but-critical path (accessibility, edge-case users), shifting pain onto the most vulnerable.
- **H7 Forecasts without surveillance.** Team-level throughput forecasting that structurally can't see individuals. Evil twin: per-person productivity scores.
- **H8 Software ASRS.** A confidential near-miss reporting channel built into the tooling, modeled on NASA's Aviation Safety Reporting System. Evil twin: the anonymous channel becomes a harassment vector.
- **H9 Skill-preserving automation.** Automation that rotates humans through the work it does (game days, manual-mode drills), so the residue never lands on someone who has been deskilled. Evil twin: full autonomy, with a human kept around as a blame sponge.

### 7.3 Vectors for representative true/twin pairs

Scores run from −3 (A-ward) to +3 (B-ward). These are judgment calls. **V** marks a veto: S03 = −3 (ruinous tail-shift), S04 = −3 (a lying guarantee), or S06 = −3 (keys held against the people bearing the risk).

| Pair | S01 control | S02 freedom | S03 pain fate | S04 truth | S06 keys | S07 adoption | S10 plurality | S11 skill | Net |
|---|---|---|---|---|---|---|---|---|---|
| Baseline: heroic whack-a-mole | −2 | +2 | −2 | 0 | +1 | 0 | +1 | +1 | **+1** |
| Option types / non-null | +3 | +2 | +2 | +3 | +1 | +1 | +1 | +1 | **+14** |
| twin: type bureaucracy with unsound casts | +1 | −2 | −1 | −3 V | 0 | −1 | 0 | −1 | **−7 V** |
| User-held object capabilities | +3 | +1 | +2 | +2 | +3 | +1 | +1 | 0 | **+13** |
| twin: DRM / attestation lock-in | +3 | −3 | −1 | +1 | −3 V | −3 | −2 | 0 | **−8 V** |
| System observability | +1 | +1 | +1 | +2 | +2 | +1 | +1 | +1 | **+10** |
| twin: bossware | 0 | −3 | −2 | −1 | −3 V | −3 | 0 | −2 | **−14 V** |
| Incident compiler (H2) | +3 | +2 | +2 | +2 | +1 | +2 | +1 | +1 | **+14** |
| twin: scar-tissue ratchet | −1 | −3 | −1 | 0 | −1 | −2 | 0 | −2 | **−10** |
| Shared invariants, plural implementations | +2 | +1 | +2 | +2 | +2 | +2 | +3 | +1 | **+15** |
| twin: one vendor-owned universal substrate | +2 | −1 | −3 V | +1 | −3 V | −2 | −3 | −1 | **−10 V** |
| Skill-preserving automation (H9) | +2 | +1 | +2 | +2 | +1 | +1 | +1 | +3 | **+13** |
| twin: autonomy plus a blame sponge | +2 | 0 | −3 V | −1 | −1 | −1 | 0 | −3 | **−7 V** |
| Law-driven development (row 24) | +3 | +1 | +2 | +2 | +3 | +1 | 0 | +1 | **+13** |
| twin: laws weakened until they pass | +1 | 0 | −1 | −3 V | −2 | 0 | 0 | −1 | **−6 V** |
| Characterization snapshots with an independent approver (row 25) | +1 | +2 | +1 | +1 | +2 | +2 | +1 | 0 | **+10** |
| twin: snapshot `-u` rubber stamp | 0 | +1 | −2 | −3 V | −1 | 0 | 0 | −1 | **−6 V** |
| Capability-scoped, staged package ecosystem (row 26) | +3 | +1 | +2 | +2 | +2 | +1 | +2 | 0 | **+13** |
| twin: walled-garden registry with attestation lock-in | +2 | −2 | −1 | +1 | −3 V | −2 | −3 | 0 | **−8 V** |

### 7.4 Finding: the hinge

In all nine pairs, the biggest gap between a true version and its twin falls on a **relational razor**: freedom (S02), truth (S04), keys (S06), adoption (S07), plurality (S10), or skill (S11). Sometimes pain fate (S03) ties it.

On S01, the mechanism razor, the twins differ by at most 2 points in eight of the nine pairs. The exception is the ratchet pair, where the twin slides down the hierarchy of controls from elimination to administration.

The assurance pairs follow the same pattern. Law-driven development and its twin run the same proof checker. They differ in who may edit the law (S06 / S28) and in whether the guarantee still means anything (S04).

So **the mechanism is mostly morally neutral, and the evil twin lives in the governance.** A super solution has to ship with a governance spec: who holds the keys, which freedoms are removed, how it fails, how you escape it, and who pays. In golf terms, Thing Golf's Trustworthy/Betraying and Freedom/Control-Freak axes detect twins, while its Safe/Explosive and Clear/Chaotic axes only detect mechanism.

Status-quo whack-a-mole nets about **zero**. It's the baseline, the same way 0 is neutral in golf: honest and local, but it burns the heroes.

## 8. Spirit-vector pass

The four archetypal options are scored on the nine fruitage dimensions, from −3 to +3.

| Option | Love | Joy | Peace | Patience | Kindness | Goodness | Faith | Mildness | Self-control | Net |
|---|---|---|---|---|---|---|---|---|---|---|
| A: heroic whack-a-mole (status quo) | +1 | −1 | −3 | −2 | −1 | +1 | −2 | −2 | −2 | **−11** |
| B: scar-tissue control (the bureaucratic twin) | −1 | −3 | −1 | −1 | −2 | 0 | −2 | −3 | −1 | **−14** |
| C: one true substrate (the conquest twin) | −1 | +1 | −2 | −3 | −1 | 0 | −2 | −3 | −1 | **−12** |
| D: consent-based elimination ratchet (H2 + H3 + H9, with S02/S06 discipline) | +2 | +2 | +3 | +2 | +2 | +2 | +2 | +3 | +2 | **+20** |

### Option A: Heroic whack-a-mole
- **Trajectory:** moves toward Love (heroes sacrifice for users) and away from Peace, Faith, and Mildness: anxiety, fear-driven vigilance, and hero ego. It burns Self-control in crunch.
- **Reliance:** self, meaning vigilance and brilliance.
- **The proof:** if it succeeds, it proves that individual brilliance is the key. When the heroes burn out, the system falls.

### Option B: Scar-tissue control
- **Trajectory:** buys calm on the surface (Peace −1, not worse) at the cost of Joy and Mildness. External control replaces self-control, so self-control atrophies.
- **Reliance:** system, meaning rules and their enforcers.
- **The proof:** if it succeeds, it proves that whoever writes the rules should be in charge.

### Option C: One true substrate
- **Trajectory:** early Joy from a unified world. Patience and Mildness are deeply negative, because it's conquest: rewrite everything now and convert everyone. Peace carries a hidden tail-risk debt.
- **Reliance:** system, meaning whoever owns the platform.
- **The proof:** if it succeeds, it proves that whoever owns the platform should rule.

### Option D: Consent-based elimination ratchet
- **Trajectory:** moves toward every fruit, but it **burns a lot of Patience and Self-control.** It's slower than a mandate. During an incident, it requires resisting the frightened urge to add a permanent gate. It needs consent, and it gives the keys to the risk bearer instead of keeping them.
- **Reliance:** humility built into structure. It assumes everyone errs, including its own designers, and it hands control to the people who carry the risk. The spirit-vector skill's final reliance question, whether success points to Jehovah or to self and system, is beyond what an engineering note can score. The observable analog is whether a solution depends on human pride and force; D is the only option here that doesn't.
- **The proof:** if it succeeds, it proves that patience, mildness, and honesty about your own fallibility outperform cleverness and force.
- **Priority check (Phil 1:10):** it frees attention from the machines' failure modes for people and for essential problems, the "more important things".
- **A concrete instance:** law-driven development with separated authority (row 24). The person carrying the risk states the law, and the implementer, human or AI, can't edit it and has to prove it. That's Self-control built into structure: restraint becomes the default path instead of a matter of willpower.

### Final comparative summary
- **Ranking:** D (+20), A (−11), C (−12), B (−14).
- A ranks above the twins because its pain is at least honest and local.
- In the skill's terms, D is the act of faith-like patience: it trusts slow, consented structure over visible force. A, B, and C are acts of sight. Each relies on what can be seen and controlled right now: my vigilance, the rulebook, or the platform.

## 9. Golf mapping

### Thing Golf axes → razors

| Thing Golf axis (bad side) | Razors here | Role |
|---|---|---|
| Explosive | S01, S12, P03 | mechanism |
| Heavier (legacy burden) | S20, S09, P27 | mechanism / time ledger |
| Chaotic | S21, S22, P26 | mechanism |
| Betraying | S04, S12, P11, S28, S29 | **twin detector**, sight ledger |
| Control-Freak | S02, S06, S07 | **twin detector**, joy and power ledgers |

### Decision Golf axes → razors

| Decision Golf axis (bad side) | Razors here | Note |
|---|---|---|
| Deaf | S07, S13, P17 | adopted by mandate, or validated against no one |
| Exposed | — | **inverts here.** Decision Golf assumes an adversarial negotiation, where obscurity is good. Super solutions work in a cooperative domain, where legibility is good (S04, H3). |
| Reactive | S23 | scar-tissue gates are reactions; invariants are designed |
| Ruinous | S03 (tail), S10, S06 | the veto razors |
| Rigid | S15, S09, S05 | a cage with no escape hatch |

### Super-solution golf (quick procedure)
1. Score the eight hinge razors from §7.3, each from −3 to +3.
2. Apply the vetoes: S03, S04, or S06 at −3.
3. Run the six-ledger check from §5.
4. Read the result:

| Net score | Reading |
|---|---|
| ≥ +12 | genuine candidate |
| +4 to +11 | promising; audit the ledgers |
| −3 to +3 | the whack-a-mole zone |
| ≤ −4, or any veto | evil twin |

## 10. Value inversions

- **Genocide**, good → bad: monoculture, deskilling, and loss of the immune system. When a bug class never happens, nobody remembers how to debug it (Bainbridge).
- **Whack-a-mole**, bad → good: it's how you learn that a class exists, because the first instances are the data. Premature genocide kills the wrong class. Sandi Metz: "duplication is far cheaper than the wrong abstraction." Proposed **rule of three for genocide**: whack it about three times before you commit to a class definition.
- **Pain**, bad → good: pain is signal, so the evil twin of pain is anesthesia (the sight-shift). B-ward means calibrated fear (P28), not zero fear.
- **Freedom**, good → bad: unlimited freedom is the space bugs live in, and constraints can liberate (Stravinsky).
- **Control**, bad → good: some freedoms should be removed by mandate, such as memory safety in code that runs on billions of devices. That's the seatbelt case, where the risk bearers are the many and the objectors are the few.
- **Blamelessness**, good → bad: it can turn into unaccountability. Just Culture separates human error, at-risk behavior, and reckless behavior.
- **Externalizing**: good for knowledge (SECI), bad for cost. Same word, opposite vectors.
- **Heroes**, bad → good: heroics carry real Love (§8). Retire the need for heroes, but honor the people.
- **Proofs**, good → bad:
  - When every change needs a re-proof, a proof burden can freeze code (a time-shift on S15).
  - Over-specified laws become a cage (a joy-shift).
  - A proof of an incomplete law is more persuasive than a test of it, and no more correct (Q9).
- **Snapshot tests**, bad → good: they have the weakest oracle and are the best change detector. For "fix one, break another", detecting *any* change is exactly what you want, as long as someone other than the implementer approves the diff.
- **Manual QA**, bad → good: humans can't do ∀, but they're the only oracle for "does this feel right?" (W3). Retire humans from exhaustiveness and keep them for judgment.
- **Holy wars**, bad → good: a war that won't die is evidence of a hidden hazard or a real trade-off (§1.14). Ending it by fiat throws the evidence away.
- **Dependencies**, bad → good: reuse is how the commons compounds. Package genocide that closes the commons to newcomers trades a security pain for a growth pain.

## 11. Adversarial pass

| Claim | Attack | Verdict |
|---|---|---|
| Every bug class lives in a degree of freedom | Some problems live in the world, not in a freedom | Survives with a scope limit: those are the ○ rows, behind W1 and W3. |
| S01 elimination is always best | Premature genocide kills the wrong class | Wobbles. Kept, with the rule of three (§10). |
| S02 valued vs unvalued freedom | Whether a freedom is valued is subjective | Wobbles. It becomes repeatable through the debate test (P3): if removing the freedom ends the debates, nobody valued it; if the debates move into config, someone did. |
| §5 six shifts | By Tesler, everything shifts; nothing dissolves | Partly true. Essential pain only shifts. Accidental pain does dissolve: memory safety dissolved the use-after-free class for GC languages, and the pain moved onto ops was smaller than the pain removed. Survives with net accounting. |
| S06 key holder | This is politics, not engineering | Survives. The same mechanism produces opposite outcomes, and that's exactly where the twin lives. |
| ◐ reach through Conway | Tool shape barely moves culture | Fails as an attack. gofmt, git and pull requests, CI, and lockfiles all changed culture. |
| §7.4 hinge finding | Twins differ in mechanism too | Partly true: one of nine pairs (the ratchet). Kept, with the exception stated. |
| S25 quantifier | Proofs end regressions | Only for what the laws state. Behavior that's relied on but missing from the laws still regresses (P29), and a proof of an incomplete law is confidently wrong (Q9). Survives, scoped. |
| S25/S26 split | Unit vs integration *is* a coverage question | Fails. Both check fixed examples, and they differ in how many real seams they cross. Splitting them out resolves a long-running argument. |
| §1.13 package attacks | 2FA and scanning solve this | Fails. xz was a trusted maintainer, and scanners are whack-a-mole. Capability scoping plus staged, content-addressed propagation is the class-level answer. |
| §1.14 holy wars | They're pure bikesheds; just pick one | Fails for half of them. ASI, braces after `return`, and `==` hide real hazards, and tabs carry an accessibility need. Pure taste is a minority of the catalog. |
| §8 fruit scores | Subjective | Wobbles. P7 tests whether raters agree on the signs. |
| B-ward = zero fear | Some fear is wisdom | Agreed, and folded in as P28. |
| Catalog completeness | Plenty of classes are missing | Certainly. The catalog is open-ended; Pro mode would crowdsource it. |

## 12. Robustness ranking (most cardinal first)

1. S01 Hierarchy of controls
2. S03 / P05 Pain fate (the six ledgers)
3. S02 Which freedom is removed (the gofmt rule)
4. S04 Truthfulness of the guarantee (veto)
5. P01 Feedback latency
6. S06 Key holder (veto)
7. P04 Complexity kind (Brooks)
8. P17 / S13 Spec fidelity (the validation wall)
9. S23 Ratchet direction
10. P07 Blame topology
11. P08 Coordination cost (Conway, Brooks)
12. S11 Skill effect (Bainbridge)
13. S10 Plurality
14. P06 Knowledge state (SECI)
15. S07 Adoption mode
16. P11 Measurement honesty
17. S22 Expressiveness budget
18. P21 Pain direction (V-shaped)

Placement of the razors added in the revision:

- **S28 Oracle authority** sits right after S06 (keys). It's the same razor applied to assurance, and it decides whether every other assurance rung means anything.
- **S25 Assurance quantifier** and **P29 Pinned behavior** sit alongside P01 (feedback latency). Together they describe the regression habitat.
- **S29 Spec completeness** sits beside S04 (truth), as the second veto-grade truth razor.
- **S26 Seam realism**, **S27 Oracle source**, **P31 Dependency authority**, and **P32 War composition** go in the middle of the ranking.
- **P30 State-space size** goes in the lower middle, since it's mostly implied by S25 plus S22.

The rest follow roughly in list order. The least cardinal are P13, P23, S19, and S24.

## 13. Emerging definition

A super solution in this latent space has four parts.

1. **Mechanism.** It removes a degree of freedom that only bugs and bikesheds live in. It does this at construction time, deterministically, with the least power that works (S01, S02, S21, S22).
2. **Governance.** It's sound and honest about its scope. It has explicit, scoped escape hatches. The risk bearer holds the keys, and the beneficiary pays the cost. People adopt it by pull. Its slope is gentle and it teaches. It has plural implementations (S04–S11, S16).
3. **Dynamics.** It's a ratchet:
   - whack-a-mole instances feed an oracle
   - the oracle feeds new invariants
   - each invariant retires an administrative gate (S23)
4. **Audit.** It passes all six ledgers (§5).

What this says about the "100%" supposition:

- The latent space plausibly contains a super solution for every ● row, and, through Conway, for most ◐ rows.
- The ○ rows (validation, incentives, scarcity, hiring) sit behind W1, W3, W5, and W6. A programming substrate can't reach them, because reaching them means changing what people want and fear.

So the closest thing to a single super solution isn't one mechanism. It's **the ratchet itself: a substrate that makes the next genocide cheap and safe**, plus the governance that keeps it from turning into its twin. Its evil twin is the same substrate with the keys held by someone else.

### 13.1 Recipe: killing "fix one thing, break another" as a class

The regression habitat is **behavior that's relied on and unpinned** (P29). The goal is to drive that set to empty, with each step aimed at one part of it:

1. **Shrink what can be relied on.** Use smaller public surfaces, and randomize unspecified behavior in dev and test builds (Hyrum vaccines, E6), so nobody comes to depend on accidents.
2. **Pin the must-never-break with laws (∀).** The human states each law, the implementer proves it, and the proof gate runs before every commit (row 24, S28). For each law, ask what degenerate program would also satisfy it, and add laws until none does (S29: sorted ∧ permutation).
3. **Pin everything else by change detection (∃).** Take characterization snapshots before you touch legacy code, and diff old vs new on real inputs. Someone other than the implementer approves the diff (row 25, Q8).
4. **Make the seams real.** Use contract-verified fakes and integration tests wherever the proven core meets IO, backends, or other teams (S26, Q7). Proofs stop at the trusted base (W7), and tests start there.
5. **Hand exhaustiveness to machines.** Shrink the state space with types, fewer modes, and expiring flags (P30). Sample what's left with properties and fuzzing, and prove what has to hold everywhere. No human is ever asked to do "exhaustive QA", so no human becomes the blame sponge.
6. **Ratchet.** Every fix lands with a test or law that fails without it. Every fix becomes a pattern rule that finds its clones (§1.15). Every incident becomes an invariant, and the gate it spawned retires (S23, H2).
7. **Check the checkers.** Mutation testing confirms that the suite fails when the code is wrong (row 28). For proofs, `--verdict`-style rechecks with a small proven kernel (W7).

Evil-twin watchlist for this recipe:

- snapshots regenerated with `-u` and never read
- laws weakened until they pass, or `sorry` left in
- QA as blame sponge
- a suite so slow nobody runs it (a time-shift)
- a proof burden so heavy nobody changes anything (S15)
- mutation score turned into a target

### 13.2 Recipe: the holy wars and the package ecosystem, in one line each

- **Holy wars:** kill the hazard by rule, the taste by default (or per-person rendering), and the trade-off by making it reversible. Leave identity alone (§1.14).
- **Packages:** remove the four default freedoms (mutable names, instant publish, install-time execution, ambient authority) without centralizing the keys (§1.13).

## 14. Empty cells → hypotheses

- **E1** A substrate fix for social classes that are out of reach today. Candidates: a software ASRS (H8), and deletion credit in version control, so that removed code and retired classes count as impact. Evil twin: deletion gaming.
- **E2** An upskilling tool with a gentle slope for distributed systems (Q4, top-left). Deterministic-simulation tooling with teaching error messages might fill it.
- **E3** Machine-readable guarantee manifests (H3). As far as I know, nothing standard exists. Bend's Limitations section and `WONTFIX.txt` are a human-readable partial example.
- **E4** A six-ledger PR audit (H4) as an extension of Thing Golf.
- **E5** A forecasting tool that structurally can't see individuals (H7).
- **E6** Hyrum vaccines as a default (randomize every unspecified behavior in dev and test builds), generalized beyond Go maps.
- **E7** Gate sunset as a platform feature (H2). Every administrative gate is born with an expiry date and a matching elimination ticket.
- **E8** Effect-diff semver. A package release that gains a capability (network, filesystem, install script) is flagged as breaking, regardless of what its version number says. Per-package capability policies exist in some ecosystems (LavaMoat for JS, for example). Making capabilities part of the version contract seems unoccupied.
- **E9** "Store canonical, render personal" formatting for mainstream languages: the repo holds one form, and each editor renders indentation width, brace style, and quotes per reader. This would end the remaining taste wars and serve the accessibility need behind tabs.
- **E10** A degenerate-witness search for laws. Given a law, a tool searches for a trivial program that satisfies it (`[]` for "sorted"). A hit means the spec is incomplete (S29). It's the spec-side analog of mutation testing.
- **E11** Laws as the comment format. Every invariant a code review comment would state ("this list stays sorted", "balances sum to zero") gets written as a checked law instead of prose. Bend's `LAWS.bend` is a working instance. Mainstream languages have property-based tests but no "laws file" convention that implementers are barred from editing.

## 15. Cross-links to the earlier notes

- **Syntax note:**
  - Syntactic Hamming distance (its S17) is bug genocide at the syntax level: mutations fail loudly.
  - "No modal state" (its S09) is genocide for mode bugs.
  - Verified effects (its S15) are row 6 here.
  - Canonical formatting is the gofmt rule (S02 here).
- **AI-asm fitness note:**
  - You can't genocide what you can't detect, so the oracle is the engine of the ratchet.
  - "Build the oracle first" is S23 in practice.
  - The generator hallway is row 8's layered least-power design.
- **Human-needs note:**
  - Bug genocide is the Steward's work: certainty supplied as a secure base so Explorers can try new things without fear.
  - Its S08 (trust vs control) is S01 here.
  - Its S23 (risk bearer) is S06 + S16 here.
  - Its protect/expand tier is the A-ward/B-ward axis here.
- **Bend (`repos/bend`) and the user's agent instructions** ("use `LAWS.bend` to keep important rules; run `bend PROOF.bend` before committing"). This is the B pole of S28 adopted as a working convention. The note's caveats still apply:
  - S29: the laws have to pin the intent
  - W7: the trusted base is stated but not zero
  - S26: proofs cover Bend's semantics, not every backend's behavior

## 16. Pro-variant probes (falsifiers)

- **P1 Six-ledger retrospective.** Audit ten historical "fixes": microservices, Kubernetes adoption, Python 3, Rust adoption, CI, feature flags, Scrum, GitOps, SLOs, and code review. Prediction: the real wins dissolve pain on four or more ledgers, and none has a ruinous shift.
- **P2 Hinge test.** For more true/twin pairs, list the razors where the two differ. Prediction: the differences cluster in the relational razors (S02, S04, S06, S07, S10, S11), not in S01.
- **P3 Debate test for the gofmt rule.** Measure how often a debate recurs before and after a default is introduced. Prediction: the debate vanishes when the removed freedom was unvalued, and reappears as a config war when it was valued.
- **P4 Ratchet health.** Count the administrative gates an org adds and removes each year. Prediction: healthy orgs remove gates as elimination arrives.
- **P5 Bainbridge test.** Compare on-call game-day performance before and after automation, with and without skill-preserving rotation (H9).
- **P6 Inter-rater.** Compare against [`2026-12-05-1220-software-engineering-class-elimination-hyperslice-sol-6.2.md`](2026-12-05-1220-software-engineering-class-elimination-hyperslice-sol-6.2.md) once both runs are frozen.
- **P7 Spirit-vector replication.** Two raters score §8's four options independently. Check whether they agree on the signs.
- **P8 Regression escape rate.** For the same codebase, compare the regressions that escape to prod under each regime:
  - example tests only
  - examples plus characterization snapshots with an independent approver
  - examples plus laws with separated authority
  - all three

  Prediction: laws cut regressions in the stated invariants to near zero, snapshots catch the unstated ones, and the combination beats either alone.
- **P9 Holy-war decomposition.** For five recurring wars, add only the hazard-killing rule, then measure how often the war comes back. Prediction: it gets shorter and calmer, because one side's real fear is gone.
- **P10 Degenerate-witness audit.** Take ten published law or property suites and search for trivial implementations that pass them (E10). Prediction: a large share admit a degenerate witness on the first try.
- **P11 Package-freedom audit.** For each major supply-chain incident since 2016, record which of the four default freedoms it used (§1.13). Prediction: every incident uses at least one of them, and most use two.

## 17. Open threads

- **What AI moves.** AI makes whack-a-mole cheap at scale. That's a sight-shift twin of genocide: a dashboard full of auto-fixed instances looks like a dead class while the degree of freedom stays open. AI could also make genocide cheap, by drafting the invariant from the incident (H2). Which way the field goes is the post-AI question.
- Can the six ledgers be scored mechanically per PR, as Thing Golf v4?
- What's the social equivalent of a type system? Candidates: ASRS-style near-miss reporting, decision records, error budgets for humans.
- Hand off the problem catalog (§1) to cognitive-cartography as an evidence-labeled atlas, with a probe for each row.
