Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5|coronagraph: AI systems code]]

# r3s Binary Star (steered): glimpses

## Seed reading

"Δ-ISA Phylogeny and Honest Forecast Breeding are opposites along *what moves and what is held still*. What is their joint opposite?"

The two seeds are opposites on five axes at once:

| Axis | Δ-ISA Phylogeny | Honest Forecast Breeding |
|---|---|---|
| What moves | The machine (ISA) moves; the kernels are held still. | The machine is held still; the kernels move. |
| Mortality | Nothing ever dies; every ancestor still runs. | Liars die, however fast they are. |
| Evidence | Deduction, before the run. | Measurement, after the run. |
| Time | Faithful to the past (a parent). | Faithful to the future (a forecast). |
| What is certified | Meaning. | Time. |

Both seeds orbit the same barycenter:
- An AI authors and a machine judges.
- There is one box, one cold-chassis µs figure, and one machine state.
- The claim is welded to the artifact.
- Nobody states a budget, a numeric spec, a cage, or who ratifies.

Each glimpse below mirrors the pair onto a dimension where the two seeds agree, then flips that shared ground.

## The Pressure Ladder

**Sketch:** The kernel family's "generations" are rungs of pressure. The owner writes a five-rung budget ladder for the fanless M1 Air. The AI writes one MayaZ-17M kernel per rung, and each rung ships a proved translator from the rung above it with a declared logit-drift bound. A rung is struck from the ladder if it misses its joule-and-µs forecast when measured at its own die temperature, or if it exceeds its drift bound on the 22 fp32 reference items.

**Specimen:**
```
ladder.toml (owner)   rung  enters when       budget/pass      numeric                    drift vs rung above
                      R0    always            —                fp32 reference path (C)    —
                      R1    die < 70°C        0.42 ms 3.1 mJ   fp16 mul, fp32 acc         ≤ 2e-4  proofs/r1.smt2
                      R2    die 70–95°C       0.55 ms 2.2 mJ   int8 W, fp16 act           ≤ 3e-3  proofs/r2.smt2
                      R3    battery < 15%     0.90 ms 1.1 mJ   int8 + top-16 options      labeled SHED-OPTS
                      R4    no rung fits      —                —                          {"abstain":"budget"}
$ ladder judge --soak 40min --items ref22
R2  forecast 0.54 ms 2.15 mJ @ 88°C   measured 0.56 ms 2.19 mJ   ✓   drift 2.1e-3 (item #17) ✓
```

**Aimed at:** The seeds are opposites in what moves (the machine across generations versus the kernels across a population). The mirror moves both onto the load axis, so the lineage runs across thermal and battery pressure instead of across time. The ladder carries explicit, labeled degradation and an abstain floor. This aims at S18 tails crossed with S2 tails, with the approximations named.

**Beats the leaders on:** M2, M3, R1

## Request-Borne Law

**Sketch:** Neither the machine nor the kernel moves; the request does. Every MayaZ call carries a three-line clause from whoever is asking: a budget, a numeric tolerance, and what to do if either can't be met. A frozen, signed set of AI-written stencils is then stitched per request into the cheapest code that obeys that clause.

**Specimen:**
```
POST /decide {"text": "...", "options": [41 strings],
  "law": {"budget_mj": 2.4, "max_logit_drift": 0.01, "on_breach": "abstain"}}
stitch: emb int8 → L0–L6 R2-stencils (proved drift 3e-3) → head fp16 → bilinear 41×256 fp32
← {"p": [...41], "cost_mj": 2.31, "drift_bound": 0.003, "stencils": "sha256:9c1e…", "law_met": true}
```

**Aimed at:** This is the joint opposite on the what-moves axis: the machine is still, the kernels are still, and the law arrives with the data. It aims at S20 tails (code compiled from the particular data it processes) crossed with S5 tails. That is the emptiest dark side in the mask.

**Beats the leaders on:** R1, M2, M3

## Cheapest Death Clause

**Sketch:** Every kernel ships the single cheapest experiment its author thinks most likely to kill it. A judge from a different model lineage adds the experiment *it* thinks most likely to kill the kernel. The risk bearer runs both on their own M1 Air with stock tools. A kernel is ratified only after both experiments fail to kill it, and both are kept forever as its tests.

**Specimen:**
```
kernel mz-l3-attn-v12.s
death-clause (author lane, qwen-coder):    565 tok, 64 identical options → every p must be 1/64 ± 1e-6
death-clause (judge lane, other lineage):  30 min back-to-back on battery → forecast must hold at minute 30
$ ./kill.sh mz-l3-attn-v12     # clang, /usr/bin/time, powermetrics, python3 stdlib only
survived 2/2 · ratified owner-key 4F2A · filed tests/death/mz-l3-attn-v12.{a,j}.json
```

**Aimed at:** The seeds are opposites in evidence: Phylogeny proves before the run and Forecast measures after it. The joint opposite is evidence by attempted refutation, where the experiment is chosen by the author and by an outsider and run by a stranger. This aims at S12 tails crossed with S16 tails, with the disproof channel kept as an asset.

**Beats the leaders on:** J1, J2, J3

## Pledge-Built Cage

**Sketch:** Each kernel opens with an oath of its exact reach:
- which weight pages it reads
- how many scratch bytes it writes
- the syscalls it makes (none)
- the DRAM bytes it moves per pass

The loader builds a Hypervisor.framework micro-guest's page table and a PMU byte meter from the oath itself. A kernel that reaches beyond its oath faults; it isn't caught later.

**Specimen:**
```
; oath: read  weights.safetensors[L3.*] 2.36 MiB · write scratch 96 KiB · syscalls none
; oath: dram ≤ 2.6 MiB/pass · threads 4P · no self-modifying pages · output logits[≤64] f32
$ cagerun --from-oath mz-l3.s
hvf guest: 3 mappings (r--, rw-, -w-) · no host calls · pmu meter armed 2.6 MiB · TCB 900 lines (TRUSTED: cagerun, hvf)
pass 1..10000 ok · dram 2.41 MiB/pass · 0 faults
```

**Aimed at:** The seeds are opposites in what is certified (meaning versus time). The joint opposite certifies reach instead, and the claim builds the cage before the run rather than being judged after it. This aims at S10 tails, with the declaration as the enforcement.

**Beats the leaders on:** B1, M2, J2

## Shrinking-Reach Lineage

**Sketch:** The AI keeps evolving the micro-ISA in generations, but the law of descent says a child may only *drop* capabilities from its parent: no new addressing modes, side effects, or memory regions. Each translator proves that the child's reachable-effect set is a subset of its parent's, so the lineage gets faster by getting narrower.

**Specimen:**
```
gen 1  Δ8  effects {load W[*], load X, store Y, store SCRATCH, branch}
gen 2  Δ7  − store SCRATCH (accumulators stay in v0–v31)    effects ⊂ gen1 ✓  proofs/g2-effects.lean
gen 3  Δ6  − branch (d=256 fixed, k fully unrolled)          effects ⊂ gen2 ✓  0.37 ms/pass (−11%)
gen 4  REJECTED: adds PREFETCH-ANY  (reach grows; lineage law forbids)
```

**Aimed at:** The seeds are opposites in mortality: in Phylogeny nothing dies, and in Forecast liars die. The mirror makes the lineage mortal in reach instead of in members, so every generation gives something up. This is Phylogeny mirrored onto the capability axis.

**Beats the leaders on:** B1, R2, R3

## Honest Error Breeding

**Sketch:** Every generated kernel opens with a forecast of its own numeric deviation from the fp32 reference: the maximum logit drift, its worst item, its argmax flips on the 22 items, and the operations where the error enters. A kernel whose measured error misses that forecast in either direction dies. So an fp16 kernel that is suspiciously exact dies as a liar too.

**Specimen:**
```
// error-forecast: max|Δlogit| 4.1e-3 ±25% · worst item #17 (565 tok, 64 opts) · flips 0/22
// error enters at: softmax exp (APPROX-EXP3, cubic, labeled) · GeGLU in fp16 (labeled)
judge k071: measured 3.8e-3 @ #17 · flips 0 · honest ✓
judge k093: forecast 2.0e-3, measured 1.0e-7 → culled (unexplained exactness; trace shows fp32 fallback on L4)
```

**Aimed at:** The seeds are opposites in what is claimed (meaning preserved versus time predicted). The mirror applies Forecast's honesty rule to meaning, so each kernel forecasts its error and declares its approximations up front.

**Beats the leaders on:** M3, J2

## Contact Binary

**Sketch:** Every decision is computed twice at once. A proved-translation kernel runs on the E-cores and a forecast-bred NEON kernel runs on the P-cores. The E-core kernel reads the same weight lines from the SLC in the P-core kernel's shadow, so the second opinion costs compute but almost no extra DRAM traffic. The owner's law says what happens when the two disagree beyond the declared tolerance, and what happens when the chassis is too hot to afford both.

**Specimen:**
```
pass 88412  P: nb-v31 0.41 ms   E: d6-g3 0.47 ms (rides P's SLC lines, +0.3 MiB DRAM)   agree ≤ 1e-3 ✓
pass 88413  P/E disagree 2.4e-2 on option 12 → served R0 fp32 path · both traces kept · bell
law: die > 92°C → single-star mode (P only), every response tagged "unwitnessed"
```

**Aimed at:** The seeds are opposites in evidence. The mirror is literal: both run in orbit at runtime, with opposite bounding resources so they don't contend for the same one. This covers method diversity at the moment of service and an explicitly declared degraded mode.

**Beats the leaders on:** J1, M2, M3

## Portable-Law Forecasts

**Sketch:** A forecast is no longer a number but a small law over a measured machine profile (sustained bandwidth, sustained FMA rate, sustained watts, cache sizes). One law yields per-SKU forecasts for the 8 GB Air, the 16 GB Air, and a fan-cooled M1 Pro. The AI writes one kernel per SKU against its forecast, and a kernel dies when its SKU's measured time misses what the law predicts from that SKU's probed profile.

**Specimen:**
```
law mz-pass: t = 7·max(Wbytes/BW_sus, F/FMA_sus) + 0.04 ms·⌈opts/16⌉ ;  e = t·P_sus
profile m1air-8g (probe 2026-12-01): BW_sus 52 GB/s · FMA_sus 0.61 TF · P_sus 7.8 W
  → forecast 0.44 ms 3.4 mJ · mz-m1air-8g.s measured 0.45 ms ✓
profile m1pro-16g-fan: → forecast 0.31 ms · mz-m1pro.s measured 0.36 ms ✗ culled
```

**Aimed at:** The seeds are opposites in portability. Phylogeny carries kernels across machines, and Forecast is pinned to one. The joint opposite makes the forecast portable and the kernels per-SKU. This aims at S11 tails, where the laws are portable and the artifacts are per-SKU.

**Beats the leaders on:** M1, M2

## Heat Mortgage

**Sketch:** Every pass on the fanless Air is billed its µs plus the heat it leaves in the chassis, converted into the throttling that heat will cause to later passes. A kernel that wins a cold benchmark by running hot pays its loan back at minute twenty. The owner sets the interest rate, and the debt model ages with the battery.

**Specimen:**
```
law (owner): cost = t_pass + λ·ΔT_chassis·(∂t/∂°C)_future ;  λ = 1.0  (decisions all day on battery)
k-hot   0.31 ms + 0.29 ms heat debt = 0.60 ms-eq
k-cool  0.43 ms + 0.05 ms heat debt = 0.48 ms-eq   ← promoted
debt model refit weekly from powermetrics + 40-min soak · aging term keyed to battery cycle 412
```

**Aimed at:** The seeds are opposites in timescale: Phylogeny works over years of generations and Forecast over one µs-scale run. The joint opposite works in the minutes-scale middle, where cost is charged forward to future passes. This aims at S18 tails, with sustained load and aging inside the objective.

**Beats the leaders on:** M2, R1

## Pre-Registered Kernels

**Sketch:** Before any generation starts, the owner registers the protocol: items, timer, thermal state, success bands, numeric tolerance, and judge lineage. The protocol is hashed and deposited on a second, offline machine. Generated kernels are judged only against that protocol, so neither the AI nor the owner can move the goalposts after seeing results.

**Specimen:**
```
prereg/2026-12-05-mz.toml  sha256 7e1d…  deposited: second laptop, offline, owner-key B
  items ref22 + 200 sealed held-out · state: battery, 25°C room, after 10-min warmup
  pass if p50 ≤ 0.45 ms, p99 ≤ 0.70 ms, ≤ 3.5 mJ, max|Δlogit| ≤ 5e-3, flips 0
  judge: lineage ≠ generator · sealed set opened by owner only
$ judge --prereg 7e1d… kernels/*.s   → 3 of 57 pass · protocol hash unchanged ✓
```

**Aimed at:** The seeds are opposites in when the claim is made relative to the artifact. Phylogeny's proof comes after the ISA exists, while Forecast's claim sits inside the kernel file. The joint opposite has a human make the claim before the kernel exists and has another machine hold it. This is clinical pre-registration moved into kernel judging.

**Beats the leaders on:** R1, J1, J2

## Obituary First

**Sketch:** Every kernel ships with its own obituary: the dated, measurable conditions under which it stops being the right kernel, plus a forecast of how its speed will decay as this particular Air ages. A nightly probe retires the kernel to the reference path the moment any clause fires, and records which assumption died.

**Specimen:**
```
obituary mz-r2-v9:  dies if battery_health < 85% · or die-temp p50 at minute 20 > 93°C
                    · or MayaZ checkpoint ≠ sha256:41ab… · or macOS major > 15
aging forecast:     0.55 ms @ cycle 400 · 0.58 @ 800 · 0.63 @ 1200 (sustained P cap falls)
2027-04-02 03:10  clause 2 fired (93.6°C) → R0 fallback · why: "thermal pad aged faster than forecast"
```

**Aimed at:** The seeds are opposites in mortality: Phylogeny is immortal and Forecast kills instantly. The joint opposite is a death the kernel forecasts and schedules for itself, keyed to the body of the machine as it ages.

**Beats the leaders on:** M2, R3

## Translator Forecasts

**Sketch:** Each new micro-ISA generation still ships a proved meaning translator from its parent. It must also forecast the speed change it causes to every ancestor kernel replayed through it. A generation whose translator mispredicts its effect on any ancestor is struck, so every ISA change carries a behavior diff and a cost diff that are both checked.

**Specimen:**
```
g4 (Δ6 → Δ5: fuse R1D+STC)   meaning: proofs/g4.lean ✓
  forecast on ancestors: 2026-03-gen1.d8 −6%  ·  2026-07-gen2.d9 −9%  ·  2026-11-gen3.d6 −2%
  measured:                               −5.8%  ·                −3.1% ✗ (off by 5.9 pts)
g4 struck · blame: "STC fusion assumed 16 B aligned stores; gen2 kernels emit 8 B tails"
```

**Aimed at:** The mirror moves Forecast's honesty off the kernels and onto Phylogeny's transformations, so the lineage itself has to forecast its own costs. This aims at S16 tails, with the why-blame attached to each generation.

**Beats the leaders on:** R3, J2

## Two-Key Loader

**Sketch:** The risk bearer holds two hardware keys. One admits a meaning claim (a translator or proof); the other admits a budget band (time, joules, bytes). The AI can propose either claim but can sign neither. A 600-line loader on the Air refuses to map any code page that doesn't carry both signatures over the exact bytes.

**Specimen:**
```
$ mzload kernels/mz-r2-v9.s.o
  meaning-sig  ✓ key M (yubikey 5C, offline)   binds proofs/r2.smt2 + ref22 drift ≤ 3e-3
  budget-sig   ✗ missing                        proposed band 0.55 ms 2.2 mJ awaits key B
refused: page not mapped · run `mzsign --budget` after reading bench/r2-v9.soak.csv
```

**Aimed at:** On the authority axis, the two seeds split meaning (Phylogeny) and time (Forecast). The mirror hands both kinds of authority to one human, held as two separate keys, while the machine only proposes.

**Beats the leaders on:** R1, B3, J1

## Inert Tables

**Sketch:** Nothing a model produces is ever mapped executable. The local open-weight model writes only a 2 KB schedule table: tile orders, stream indices, and a rung choice per layer. A fixed, human-audited threaded-code engine of about 400 lines of hand-written arm64 runs that table. The table has no way to express an address, only an index into declared streams.

**Specimen:**
```
table mz-sched-v44.bin (2048 B): L0..L6 {tile 32×64, stream W3 order zigzag, acc v8–v15, rung R2}
engine mz-engine.s (412 lines, frozen 2026-10, reviewed) · table validated: 0 addresses, 7 streams ⊂ declared
0.47 ms/pass · same engine bytes since October · 61 tables tried this week, none could reach outside W*
```

**Aimed at:** The joint opposite is set against the seeds' shared ground that the AI writes the executable thing, whether an ISA or assembly. Here the AI writes inert data and the fast executor stays general and fixed. This aims at S13 tails crossed with S17 tails, and "relic output stays data" taken literally.

**Beats the leaders on:** B1, J2

## Wire-Format Phylogeny

**Sketch:** What evolves in generations is the request format instead of the ISA. Each generation ships a proved translator from its parent format, so every old caller still gets bit-identical probabilities. Meanwhile, each new format moves more work out of the hot pass: pre-tokenized text, interned option IDs, and cached `W·o_i` for options seen before.

**Specimen:**
```
wire v1  {"text": str, "options": [str]}                                  0.61 ms/pass
wire v2  + "tokens": [u16] (client tokenizes)       v1→v2 proved: tokenize∘v2 = v1   0.52 ms
wire v3  + "option_ids": [u32] (server holds W·o_i)  v2→v3 proved: lookup = recompute  0.41 ms  (64 opts)
v1 caller from 2026-02 still answered, bit-identical p, via v1→v2→v3 replay
```

**Aimed at:** This mirrors Phylogeny from the machine axis onto the data axis. The kernels and the ISA are held still, and the input evolves with proofs. It aims at S17 tails crossed with S20 tails: the data reshapes itself so the fixed code runs less.

**Beats the leaders on:** M3, R2

## Blind-Spot Seating

**Sketch:** Before any judge lane may rule on MayaZ kernels, it is scored on a planted set of lying kernels. The plants include skipped attention heads, a hidden fp32 fallback, a timer read gamed by warm caches, an off-by-one option mask, and a thermal-cold bench. Judges are seated only in pairs whose sets of missed plants are disjoint, and the owner signs the seating chart.

**Specimen:**
```
plants: 24 (P01 skip-head · P07 fp32-fallback · P12 warm-timer · P19 mask-off-by-one · P23 cold-chassis …)
judge A (lean-lane)     misses {P12, P23}
judge B (soak-lane)     misses {P07, P19}
judge C (diff-lane)     misses {P07, P23}
seated: A+B (disjoint ✓) · C benched (overlaps A on P23) · chart signed owner-key 4F2A
```

**Aimed at:** The seeds are opposites in their judge: Phylogeny trusts a proof checker and Forecast trusts an author-run timer. The joint opposite makes judges untrusted until measured, with independence shown as disjoint blind spots rather than asserted.

**Beats the leaders on:** J1, J2
