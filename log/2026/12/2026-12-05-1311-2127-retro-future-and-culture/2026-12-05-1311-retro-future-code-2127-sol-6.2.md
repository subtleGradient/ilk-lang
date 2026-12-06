Source: [[log/2026/12/2026-12-05-1220-software-engineering-class-elimination/2026-12-05-1220-software-engineering-class-elimination-hyperslice-sol-6.2|Software engineering class elimination hyperslice]]

# 2127: writing new software for old machines

**Least unlikely:** A 2081-born hobbyist drops two native binaries into a 2026 thread. On a Mac somebody in the replies already owns, one of them runs an actual late-2026 model offline. The future's editable project stays in the future. The past gets something it can run, measure, and disassemble, but no source tree to argue over. Naturally it argues about the absence of a source tree anyway.

**The scene.** I was born in 2081. It's 2127 and I want to spend the weekend turning a Mac mini into an audiovisual instrument with its own resident model. I don't want to roleplay a 2026 maintainer, and installing a 2127 operating system would erase the thing I most want to play with: the limits of the original machine. My AIs can do expensive work elsewhere before the release. Once it's installed, the mini should play on its own.

This is one plausible future history, not a prediction. It assumes major progress in cheap translation, formal checking, preservation, and collaboration. It doesn't assume infinite compute on either target, perfect specifications, or the end of disagreement.

## The launch thread, 2026

*Fictional scene. The results below are what the release has to earn inside the story.*

I don't announce that I'm from the future. I post a twenty-second clip of a Mac mini under a desk, making music. The prompt is **“play something that sounds like a printer trying to keep a secret.”** The model takes its time. The printer is already tapping its foot.

The caption says: **runs offline; the M1 demo is stock hardware; Intel build below. Bring your own copy of the weights.**

The first HN comment asks why I wrote a model runner to make a mediocre drum machine. The second: **“Source?”** Somebody on X screenshots the download: ARM64, x86-64, model fingerprints, a short note on how to make it fail. “Right, so a closed-source demo.” That's a fair objection. I don't tell them the binary is open just because it has pleasant symbol names. I tell them which claims they can test, then stop replying until somebody tries.

Then someone quite reasonably asks for the unplugged test. They want to see it cold-booted with Wi-Fi off, generating from a prompt I haven't seen. So we do that. They ask for the same weights and tokenizer as their baseline, because otherwise “faster” means nothing. They get separate profiles for the exact-weight comparison and the quantized instrument release. Someone else says not to boast about token throughput if the audio is starved. I give them a log that shows both, and the script that generated it. The instrument is still a mediocre drum machine. It has stopped being a fake.

The benchmark person comes back with a better baseline and takes away most of my speed lead. In their own run, though, the old runner still has to choose between uninterrupted audio and a long prompt; this one finishes the prompt while the beat holds. They quote their original comment and add: **“Updated. It does the stupid thing I said it couldn't do.”**

The best comment comes from somebody who hasn't liked a single thing about the repository all afternoon:

> I still want source. But I ran it on mine, forced the model to time out every time, and the audio didn't miss a block. I also spent half an hour in the disassembly trying to figure out what the hell made this.

An Intel owner shows up later: **“Mine's slow. It works, but it's slow. Stop linking the M1 numbers.”** They're right. The older profile gives the model fewer chances to change the score. The instrument's interface treats that as normal instead of showing a beach ball. The Intel owner posts a clip anyway.

The next morning somebody finds a real bug: canceling twice in quick succession can let the first proposal through. I preserve their repro, state which proposal is still allowed to land, then publish a patch. They try their own nastier version of the repro. **“Okay, that one’s fixed. The old keys still work.”** At this point they're contributing to the drum machine in the course of trying to win an argument about it.

Nobody has to believe in time travel. The worst thing I can do to the thread is ask for their exact machine and give them something else to try.

### What makes the dunk land

| Razor | Weak version | Version that gets under 2026's skin |
|---|---|---|
| **Compatibility vs. familiarity** | A future download needs a new loader, protocol, repository service, or model. | Ordinary executables and data files, with behavior that looks stranger the more familiar the tools you use to inspect it. |
| **Claim vs. witness** | “AI wrote it in an hour” or a smooth clip with no accounting. | A skeptic runs the published binary, supplies a prompt, breaks a path deliberately, and measures on their own hardware. This reproduces the behavior, not the build or the claimed development process. |
| **Visible feat vs. hidden substitution** | Faster because the future secretly supplied a model or a faster machine. | Period weights actually run on the box. Compare like for like; label changes to weights, context, latency, or quality as different profiles. |
| **Alien syntax vs. alien priorities** | The release is weird because it needs a reader from the next century. | The disassembler shows ordinary instructions. What people encounter is the footprint, the explicit failure behavior, and a fix that doesn't bring the old bug back. The reader gets to see the future's editable view; the forum does not. |
| **One lucky demo vs. a different way to work** | A single polished release can be dismissed as a stunt. | A critic supplies a new case and the tiny, reproducible follow-up fixes it without returning the old failure. The second result makes the first harder to wave away. |

There are **no 2127 weights, runtimes, protocols, services, build tools, or editable project files in the 2026 release**. Alongside the native executables, publish model fingerprints, machine profiles, sample inputs, and plain instructions for repeating the measurements. Include symbols or a symbol map for curious readers. If redistribution isn't permitted, tell people exactly which historical weights to supply and how to check them. The visible flex is “you already have the tools you need to call my bluff.” It isn't “you can audit every dependency and reproduce my build.” Someone can credit the observed feat and still decline to trust or adopt a binary-only release.

## What stays old

- **Two actual targets, not one retro aesthetic.** For the Intel case, read “late-2015 Mac mini” as a unit acquired then; identify the exact machine and capabilities rather than assuming a distinct Late 2015 model. The other case is a 2020 M1 Mac mini. Keep separate profiles for CPU features, memory, OS build, driver and graphics support, storage, and measured thermals.
- **The end-of-2026 software environment is frozen.** “Late 2026 OS” means the specific bootable OS image and API set chosen from that period for each target. It doesn't mean the same official macOS release ran on both. If no suitable period macOS image exists for a given pairing, a period Linux configuration is a separately named target, not evidence for macOS compatibility.
- **The model is an actual archived late-2026 open-weights model.** Its architecture, tokenizer, weights, license, and available reference fixtures are pinned. Quantization may alter its behavior and is labeled as a derivative. A 2127 distilled substitute, remote inference, or prerecorded demo can be a comparison, not the claimed native run.
- **The host may be new; the target interface is old.** I can search, prove, synthesize kernels, and compile elsewhere. The result still has to fit the filesystem, executable format, ABI, loader, deployment target, and any signing requirements the old OS actually checks. Modern conveniences in the toolchain don't extend those interfaces.

## Hyperslice: where the newness lives

| Razor | First half | Mirror half | Least-unlikely placement; what would falsify it |
|---|---|---|---|
| **Where intelligence runs** | AI helps author and validate before release | AI must participate at runtime to keep the product alive | The 2127 collaborators are part of the workshop; the archived model is part of the instrument. Disconnect the network and run a fresh, unrehearsed session on the old hardware. |
| **Where the source of truth lives** | Machine-facing source alone is the master record | Human-legible intent, effect contracts, and machine-facing source are linked and can each be inspected | The second dominates the project. A programmer can still pin one instruction or edit a target's assembly. The linked view shows which boundary and evidence the edit affects. If a human cannot explain or reconstruct a shipping edit from the retained materials, the build record is incomplete. |
| **How intent becomes code** | A description is interpreted anew whenever the program runs | A description constrains instruction-level implementations that the target already knows how to assemble and run | Mostly the second. Real-time audio doesn't wait for a model to decide what `add` means. Improvisation is reserved for behavior whose variations are the intended experience. |
| **How correctness is judged** | Candidate passes examples | Candidate satisfies a stated obligation, with evidence matched to its boundary | Use both. Prove what can be stated and modeled; run old-binary, backend, and interactive checks on what cannot. A model can satisfy every permitted output constraint and still make boring music. |
| **Where portability resides** | On-target universal runtime absorbs all differences | Build tooling lowers shared semantics to target-specific paths | Favor lowering when a universal runtime costs RAM or hides ISA/API constraints. A small interpreter is still rational for the instrument's music notation if live edits are the point. |
| **How representation relates to behavior** | One blessed textual style carries both meaning and presentation | One reviewed meaning has different faithful views | Project the same contracts as prose, diagrams, code, or terse machine views. Views must preserve meaningful edits or say they are read-only. Disagreements about behavior don't vanish when indentation does. |
| **How model uncertainty enters effects** | Model output can directly act on the machine | Suggestions enter a checked, bounded interface before effects happen | The old model suggests tempo, palette, or a short score. A deterministic component validates the score and schedules audio. A malformed prompt response cannot turn into an arbitrary OS operation through this interface. |
| **What “faithful” means** | Exact historical output, down to token or bit pattern | Faithful architecture and weights within a declared approximation | Preserve exact reference cases where attainable. Use approximate kernels and smaller contexts as separately labeled profiles. If the aim is historical token behavior, reject a fast variant that fails the reference criteria. |
| **How resource shortages resolve** | Succeed on average and hope the unusual load is brief | Make degradation an explicit behavior with budgets and fallback | Bound peak memory and inference queues, and let audio continue when model generation is slow. If the smallest acceptable profile doesn't fit, say so or choose another archived model. No notation makes the original RAM larger. |
| **What an independent check can see** | Recent emulators and translators supply the whole verdict | Emulation is evidence, followed by old-OS and physical-machine checks | Reproduce semantic cases cheaply in the workshop; validate loader/API behavior, long-run heat, live audio, and speed on the actual box. Historical devices can surprise a perfect model of the instruction set. |

### Mirror square: old-machine self-sufficiency × new-workshop dependence

| | Ordinary code is the principal editable source | A 2127 environment maintains intent and evidence |
|---|---|---|
| **Runs offline on the old box** | A fine recreation of 2026-era development. It may be the right approach for a tiny driver adapter. | **Target cell:** a future-authored project with a historical-native release. The period machine runs it without access to the project or its workshop. |
| **Needs another computer at runtime** | Thin client talking to a modern model server; authentic machine as terminal. | Future orchestrator uses retro hardware as a display or controller. Could be an excellent art piece, but doesn't meet the native-model challenge. |

**Second cut: editable publication vs. artifact-only publication.** Exporting buildable assembly would let 2026 hackers fork the implementation and argue with the actual mechanics. Keeping the editable project in 2127 makes the story sharper: they can reproduce or disprove the result, but they can't reconstruct the workshop from its output. This version takes the latter route. Withholding the project is a tradeoff, not evidence of the future's technical superiority.

## What I would actually find in the project

Names below are descriptive placeholders, not predictions about 2127 file extensions.

| Artifact | What it carries |
|---|---|
| **Intent and examples** | “Turn local keystrokes and timing into a changing soundscape. The ancient model proposes short scores. Sound and controls keep working while the model thinks.” Include desired interactions and anti-examples, such as no surprise lengthy silence after a model failure. |
| **Behavior and authority contracts** | Score grammar, limits on duration and voices, clipping rules, allowed model effects, context trimming behavior, cancellation, and policy for saving local state. These apply to candidate implementations, regardless of who or what writes them. |
| **Target and model profiles** | Each hardware/OS combination; exact model and tokenizer revision; pack format and weight provenance; quantization recipe, accepted approximation, memory budget and chosen backend; observation conditions for performance. |
| **Reference implementation and evidence** | A straightforward scorer and inference reference, tokenizer/logit fixtures where available, proof obligations for finite or compositional pieces, differential kernel checks, old-OS compatibility runs, physical measurements, and explicit items still based on judgment. |
| **Specialized realizations** | Assembly implementations of the target runtime, optional accelerated kernels, and thin ABI adapters. Routine boundaries name effects and costs. Keep byte-for-byte listings where exact encoding matters and symbolic forms where relocation is the useful abstraction. |
| **Portable release** | Native binaries, inert model data or exact identifiers for it, readable symbol maps, and a support profile that says what was actually demonstrated. The workshop keeps the material needed to reconstruct the build. |

A slice of the *editable* description might read like this:

```text
instrument
  model result: candidate score, never a direct device command
  accept a score only if:
    events are within the declared duration and voice budget
    every event belongs to the supported score vocabulary
  while inference is pending, late, or rejected:
    continue the current pattern; local controls stay responsive

model profile
  load: preserved weights + matching tokenizer
  bound: context, work queue, and resident memory
  declare: exact reference operations and tolerated approximations
  fallback: smaller supported profile, or instrument without model improvisation

evidence
  check: accepted scores never schedule events outside the declared window
  compare: tokenizer and model fixtures against the archived reference
  measure: actual target under sustained play, not just a cold-start run
  demonstrate: pull the network; improvise a fresh session
```

This is neither a wish-only prompt nor a promise that every line is a theorem. The score window can be a property of the checked scheduler. On-time audio is an old-OS, hardware, and load measurement. Whether the improvisation is fun remains an experience to judge. The useful norm is that these three claims do not get merged into one green “AI verified” indicator.

**What makes the assembly strange:** A routine can show its purpose, allowed effects, inputs, and instruction sequence in the same view. Machine details stay visible where they matter. For example, the model worker mustn't publish a score from a canceled generation. A tiny part of the consumer's check could have this 2127 assembly view (invented notation):

```text
score.generation.matches(published: aligned.u32.addr, wanted: u32) -> bool
  reads acquire published; writes no memory; calls none
  arm64.darwin:
    ldar  w8, [x0]          # published generation
    cmp   w8, w1            # requested generation
    cset  w0, eq            # Boolean in result register
    ret
  x86_64.darwin:
    movl   (%rdi), %eax     # aligned load; acquire on this x86 target
    cmpl   %esi, %eax
    sete   %al
    movzbl %al, %eax
    retq
```

The 2127 workshop can inspect or pin either instruction sequence. A 2026 disassembler can recover those instructions from the binary, but not the checked effects or the reasons for them. The snippet only checks a generation. It assumes a compatible publication protocol and unambiguous live generation IDs; it doesn't prove queue lifetime, cancellation, or audio timing. Those checks live next to the implementation in the future, while the published fixtures let past users try to make its external promises fail.

The taller view lets you ask, “Does this path wait on the model?” The shorter view lets you ask, “Which register and which load?” At the audio boundary, both questions matter. On the inference path, a different view can show where tensor tiles sit in memory and annotate the actual vector instructions. In the story we can show this from the traveler's end and then cut to the forum trying to infer it from ordinary machine code.

### The translation and run

1. I author the behavior and a handful of sessions with my collaborators. They surface conflicting outcomes: e.g., large prompts are useful for historical fidelity but can stall the instrument. I choose what must stay responsive and what is allowed to degrade.
2. A collaborator selects an archived model and converts its inert tensor data into shapes and encodings the available kernels can read. We keep the original hashes, tokenizer, and conversion recipe. No one has to install the model publisher's period Python environment to load the weights.
3. A simple reference defines contracts for meaningful model operations. The workshop emits native arithmetic/scheduling code, tests alternatives against that reference, and bundles explicit approximations. On Intel, check available vector features before selecting a kernel; keep a CPU path. On M1, a CPU path may be the cleanest reference, and a compatible Metal path is worth selecting only if measurements on the installed stack justify it. No presumed CUDA, later SDK feature, or automatic access to the Neural Engine.
4. Profiles fail early if incompatible. Then we run cold load, prompt processing, steady generation, interruption, restarts, and sustained play. Record time to first token, generation during the actual instrument load, peak memory, and audible dropouts separately. One happy prompt and one peak tokens-per-second number don't cover the experience.
5. On the machine, the model proposes a constrained score. The instrument consumes only validated scores, keeps sound and input on their own path, and makes slow inference a visible part of the interaction. It can feel like a collaborator that takes a breath instead of an app that has frozen.

**The physics that keep this honest.** At four bits per parameter, a dense 1B-parameter model has a weight-data floor of about 0.5 GB and a 7B model about 3.5 GB before quantization metadata, model state, activations, the KV cache, and the OS. For ordinary uncompressed KV caching, the relevant scale is `2 × layers × cached tokens × KV heads × head width × bytes per element`, with implementation details determining actual residency. Unified memory does not add another pool of free VRAM; paging weights is not the same as keeping them resident. For large dense models at batch one, reading active weights every generated token can itself dominate. The least-unlikely release may therefore use a smaller historical model on the Intel machine and a larger one on an M1 with more RAM. If the experiment requires the **same** weights on both, choose a common feasible model first, then compare backends. Better synthesis reduces waste; it doesn't repeal memory bandwidth.

## Which old arguments have lost their recurring force?

This is how the *imagined 2127 status quo* got there. In each row the convention, incentive, or tool that used to reproduce the problem has changed. Look at what's left to see whether the conflict was actually eliminated or merely renamed.

| Familiar pre-AI / early-AI norm | Why it no longer reproduces the same problem | What still matters |
|---|---|---|
| **Tabs, spaces, brace placement, line width, house formatting** | Editable views can differ without changing the versioned meaning; conventional source exports have deterministic formatting. Review records meaning and renders it per reader. | Newlines or indentation with semantic meaning still matter; faithful import and export must preserve them. |
| **JS semicolons as a standing political argument** | When targeting JavaScript, a semantics-preserving emitter chooses a consistent spelling and checks the parse accepted by the frozen engine. A view preference can't change that tree. | ASI is still part of the historical parser. Reporting it as abolished on the old target would be false. Hand imports and unfamiliar dialects still deserve checks. |
| **Monorepo vs. multi-repo as a universal identity** | Shared versioned interfaces and a change bundle with explicit compatibility and review scopes let a change span stores. A workspace view can span projects without giving every contributor the same permissions. | Ownership, access, release coordination, and real atomicity remain design choices. A logical change bundle can't conjure simultaneous deployment or agreement. |
| **DI everywhere vs. DI nowhere** | Dependencies, lifetimes, and effects are inspectable in the maintained model; a build can wire the chosen boundary directly. Substitution for an external effect doesn't require a fashion choice throughout the codebase. | Which effects can be substituted, what isolation means, and where a real integration is essential are substantive. |
| **Default review of every generated or hand-edited line** | The normal review surface is what promise, authority, dependency, cost bound, or checked behavior changed, with a route into implementation when the evidence warrants it. Routine changes avoid repetitive stylistic review. | Novel algorithms, boundary code, toolchain errors, and suspicious unchanged promises can still justify reviewing instructions or raw diffs. |
| **“Fixed the ticket,” followed by a silent regression elsewhere** | A change carries its impacted contracts and known examples. Intended breakage needs an explicit compatibility decision; unknown surfaces stay unknown and can trigger broader testing. Humans can question the impact estimate or the oracle. | Missing promises, weak specs, real environment variation, and unknown consumers remain possible. A proof retains a claim, not every behavior anyone ever relied on. |
| **Unit tests vs. integration tests vs. proofs as rival creeds** | Each release claim asks for fitting evidence: a law for a modeled invariant, a witness for an old bug, a real seam test for platform behavior, measurement for timing, and observation for what users actually experience. Evidence carries its scope and assumptions. | Nobody can test a missing requirement into existence. Evidence can be wrong or share the implementation's misconception. |
| **“Works on my machine” as a weekly ritual** | Environment and compatibility profiles travel with artifacts; old-system checks are easy to run and report under the actual assumptions. Build variation becomes a comparison across named configurations. | Saved environments cannot reconstruct an unknown firmware revision, aging storage, bad ports, or missing proprietary behavior. Test the box. |
| **Dependency archaeology and ambient installer trust** | Build inputs and grants are explicit, small ports can vendor or replace narrow pieces, and model packs are inert content with a recorded transformation chain. The boring case doesn't require reenacting the original installer ecosystem. | A provenance record doesn't make an original release good. Missing archives, licenses, and trusted references still matter. |
| **Docs rot or live in someone’s head** | Stable claims and examples remain with the artifact; evidence and views are regenerated from the active contract. Failed assumptions are visible, and a cold handoff is a normal test. | Tacit aesthetic and hardware judgment still need practice and contact with the world. A generated explanation can be beautiful and wrong. |
| **Human estimates treated as promises** | Observed build and validation histories can forecast routine work; unknown hardware, ambiguous goals, and new domains are explicitly discovery work. Commitment and forecast are separate records with different owners. | Power can still punish bad news. It's a changed norm only if people can renegotiate without retaliation, not because the date picker looks smarter. |
| **Product via ticket telephone; maintenance by heroics** | Intent, examples, user evidence, and disagreement are kept at the decision site. Small runnable prototypes make conversation concrete. Restore, handoff, and exit are conditions of release, not favors asked of a single expert. | People can disagree about what is worth building. Someone still pays for upkeep and chooses whom to inconvenience when obligations conflict. |
| **Early-AI prompt roulette and giant plausible patches** | Conversation is a work surface, not the only durable spec. A candidate is replayed against independently maintained constraints, alternatives can be compared, and accepting one records evidence and the right to back out. | Independent checking takes work. Letting the proposing AI quietly change the oracle brings prompt roulette back with a nicer transcript. |

**What peace and joy look like in this version of the future:** I can get from an uncertain idea to a reversible, observable experiment without negotiating formatting or trusting a huge unreviewable patch. I can also keep the historically awkward parts that make the project fun: small memory, distinct architectures, a recognizable old model, and the satisfaction of persuading an actual machine to do something surprising. The workshop eliminates incidental uncertainty while preserving chosen difficulty. A future that inexpensively smooths out the visible rituals but centralizes veto power, hides evidence, or requires a subscription to run the surviving binary is the same technical story with an uglier distribution of fear.

## What could make this guess wrong?

- **Semantic round-trip is harder than assumed.** If writable views repeatedly lose intent or alter behavior, one well-defined editable language plus excellent exports is more likely than universal view editing. Nothing about the native result requires many writeable notations.
- **Build evidence is too expensive or too correlated.** A small proven runtime plus transparent tests on physical machines may outperform bespoke verified kernels. The 2127 norm might be reuse of well-characterized components, not proving each hobby project from scratch.
- **The archives are incomplete.** Missing tokenizer details, a driver unavailable for the selected frozen OS, or an undescribed timing dependency becomes a preservation problem. Label reconstructed behavior. Don't blur an emulator run or a substitute model into success on the real box.
- **The ancient model is the bottleneck, not the old engineering ritual.** If acceptable behavior doesn't fit memory or run within the interaction budget, use a smaller genuine archived model, make the interaction asynchronous, or change the project. If the project requires exact behavior from the large model, report that the hardware misses the bar.
- **The 2127 future merely automated the old politics.** If passing the gate requires institutional permission nobody can contest, project intent is locked to one service, or a maintainer can't export or run their own code, those problems did not go away. The peace comes from who can see, verify, change, and leave the system, as much as from the generated code.

**The durable claim:** Interesting 2127 authorship need not look futuristic in the disassembler. The same old branch, vector load, and OS call can be the last mile of software made in a radically different way. The strongest sign of the future is how little of the old recurring fear and coordination the human had to reenact to put those instructions there—and how well the little machine runs after the future has disconnected.
