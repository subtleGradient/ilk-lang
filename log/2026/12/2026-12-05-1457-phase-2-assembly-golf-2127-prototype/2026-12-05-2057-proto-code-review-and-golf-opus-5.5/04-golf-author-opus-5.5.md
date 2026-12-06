Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-2057-proto-code-review-and-golf-opus-5.5/00-manifest-opus-5.5|review manifest]]

# Golf scoring by the author lane (opus-5.5)

Written at about 21:10, **before reading lane G's scores** and before any prosecution lane reported. It uses the
author's own prosecution (P1 to P7 in `01-private-notes`) and the code. The author scoring its own work biases
scores downward, so the comparison with lane G is the useful output, not either total alone.

## Rubric mapping

**Thing Golf v3.1** was written for TS-monorepo PRs. The mapping here:
- **Exported API:** the `ilk_*`, `mayaz_*` and `mayaz_agx_*` symbols that `libmayaz.so` exports, plus
  `mayaz_ctypes.Model`.
- **CLI:** the `ilk.py` subcommands.
- **Dependency:** the toolchain, libvulkan/mesa and the vendored headers.
- **Tests:** `\ev` lines, the golden set and the ledger.
- **Prod:** any caller of the library.

All Things are NEW, since the whole tree arrived in one commit, so every Thing starts at Burden +2.

**Decision Golf v1.0** was written for negotiation. Its axes are adapted to engineering decisions:
- **Calibration vs Deafness:** decided from measurement and the consumer's stated needs (−), or from assumption (+).
  "Asks the other side to solve your problem" becomes asking the hardware (probes) or an adversary (counsel).
- **Obscurity vs Exposure:** how much unverified claim or brittle surface the decision exposes. "Information
  asymmetry" becomes learning before committing.
- **Sovereignty vs Reactivity:** deliberate, or driven by recency and pressure.
- **Asymmetry vs Ruin:** whether the downside is capped. "Other party acting nicely" becomes relying on undocumented
  behavior or on everyone using the tool correctly.
- **Fluidity vs Rigidity:** reversible, or locked in.

## Thing Golf

Axes: S = Safety, B = Burden, Ch = Chaos, Be = Betrayal, Co = Control-freak.

| # | Thing | S | B | Ch | Be | Co | Total | Main reasons |
|---|---|---|---|---|---|---|---|---|
| T1 | encoder columns (gemm, ln, rope, softmax, colscale, geglu, expneg, gelu × 3 tiers) | 0 | 4 | −1 | −1 | 0 | **2** | runtime +1, laws/evidence/canaries −1; exported `ilk_*` surface; laws document behavior |
| T2 | input and head columns (embed, rope_gather, bias, pool, bilin) | 0 | 4 | −1 | −1 | 0 | **2** | the same shape, simpler cells |
| T3 | `_prelude` (EXPV, GELUV, GEMM_BLOCK, AMX macros, GLSL helpers) | 1 | 4 | 1 | 0 | 1 | **7** | undocumented AMX encodings with no runtime capability check; cross-cutting; one hash for all macros |
| T4 | `_api` (open, close, poison, decide_ids) | 1 | 4 | 0 | 2 | 0 | **7** | public surface; outside every hash (P1), so a broken loader ships green |
| T5 | `decide` (CPU driver) | 0 | 4 | −1 | −1 | 0 | **2** | preconditions, poisoned and pairs evidence |
| T6 | `_agx_host` + `decide_agx` (GPU runtime) | 1 | 6 | 0 | −1 | 0 | **6** | new surface plus a libvulkan/mesa dependency; same evidence as the CPU |
| T7 | `decide_auto` (routing at 289) | 1 | 4 | 1 | 0 | 0 | **6** | a magic constant from one machine, one session |
| T8 | `ilk.py` check/ledger/binding (the trust chain) | 1 | 6 | 1 | 2 | 1 | **11** | P1 to P5: green ledger with a broken artifact; three identity mechanisms; central gate |
| T9 | `ilk.py` agx generator and wrappers | 0 | 4 | 1 | −1 | 0 | **4** | string codegen; the "big" test written in two languages; canaries −1 |
| T10 | `ilk.py` lenses (align, view, across, extract, profile, cap) + `bud.py` | 0 | 4 | −1 | 0 | 0 | **3** | they make the store legible; `cap` proves less than "cage" suggests |
| T11 | `ledger.json` (history, toolchain pin) | 0 | 2 | 0 | −1 | 0 | **1** | honest history; non-atomic writes (P7) |
| T12 | `mayaz_ctypes.py` boundary | 0 | 4 | 0 | 0 | 1 | **5** | int32 and temperature guards −1; hardcoded model path |
| T13 | `ref/spec.py` + `ref/golden.py` (float64 spec, golden generation) | −1 | 2 | −1 | −1 | 0 | **−1** | an independent oracle |
| T14 | golden data (22 items, 70 MB `weights.f32`, taps) | 0 | 4 | 0 | 0 | 0 | **4** | 70 MB in history for good; no content hash for the weights |
| T15 | committed build products and binaries (`build/`, `.so`, `.spv`, executables, `__pycache__`) | 0 | 2 | 2 | 0 | 0 | **4** | generated files mixed into sources |
| T16 | vendored Vulkan headers 1.4.363 | 0 | 4 | 0 | −1 | 0 | **3** | pinned, permissively licensed, maintained by hand |
| T17 | `bench/bench.c` + `notes/*.txt` | 0 | 2 | −1 | −1 | 0 | **0** | measurements honestly labeled (energy "indicative") |
| T18 | `probes/` (AMX, Vulkan, GPU peaks, GEMM variants, stages) | 0 | 2 | −1 | −1 | 0 | **0** | hardware facts pinned before use |
| T19 | `counsel/` (report, attack scripts, frozen rebuild) | 0 | 2 | 0 | −1 | 0 | **1** | adversarial evidence kept |
| T20 | `\ane` written in every column though blocked | 0 | 2 | 0 | −1 | 0 | **1** | an honest gap, but dead text in 16 columns |

**Total: 68 ThingBadness.** 40 of that is the NEW baseline (20 Things × 2). The 28 that discriminates sits in four
Things:

1. **T8, the trust chain: 11.**
   - **Lowered by:** one identity for what ships. Per bound cell `(tier, hash)`, plus a runtime hash covering `_api`,
     plus the tool's hash.
   - `check` never writes the shipped library.
   - Zero-case or unrun evidence is `unchecked`.
   - Would drop it to about 5.
2. **T3, the prelude: 7.**
   - **Lowered by:** a runtime AMX check in `mayaz_open` (`apple_amx` is in `/proc/cpuinfo`) that falls back to the
     `\c99` binding.
   - Per-macro hashing.
   - Would drop it to about 4.
3. **T4, `_api`: 7.**
   - **Lowered by:** a hash over `_api` and a content hash for the weights file.
   - Would drop it to about 4.

## Decision Golf

Axes: De = Deafness, Ex = Exposure, Re = Reactivity, Ru = Ruin, Ri = Rigidity.

| # | Decision | Stakes | De | Ex | Re | Ru | Ri | Total | Band |
|---|---|---|---|---|---|---|---|---|---|
| D1 | ILK (one store, interlinear tiers) as the notation | HIGH | −1 | 0 | 0 | −1 | 1 | **−1** | Masterstroke (barely) |
| D2 | fp32 everywhere, fp16 deferred | HIGH | −1 | 0 | 0 | −1 | 0 | **−2** | Masterstroke |
| D3 | AMX assembly against undocumented encodings | HIGH | −2 | 3 | 0 | 4 | 0 | **5** | Weak |
| D4 | a GPU tier through Asahi Vulkan | MEDIUM | −2 | 0 | 0 | −1 | 0 | **−3** | Masterstroke |
| D5 | `decide_auto` hardcoded at 289 tokens | LOW | 0 | 3 | 0 | 0 | 1 | **4** | Weak |
| D6 | bind only cells that passed (as implemented) | HIGH | −1 | 3 | 0 | 0 | −1 | **1** | Solid |
| D7 | opposing counsel on a frozen snapshot | HIGH | −2 | −2 | 0 | −1 | −1 | **−6** | Masterstroke |
| D8 | vendoring Vulkan headers when sudo wasn't available | LOW | −1 | 0 | 0 | 0 | 1 | **0** | Solid |
| D9 | build products and the derived 70 MB weights inside the source tree with no ignore file | MEDIUM | 2 | 1 | 0 | 0 | 2 | **5** | Weak |
| D10 | `\in` and `\law` left unratified | HIGH | −1 | 0 | 0 | 0 | −1 | **−2** | Masterstroke |
| F1 | ILK 0.2 #1: buffers with owners and lifetimes, first | HIGH | 0 | 0 | 1 | 0 | 2 | **3** | Solid |
| F2 | ILK 0.2 #2: fused columns with composite laws | MEDIUM | −1 | 1 | 0 | 0 | 1 | **1** | Solid |
| F3 | ILK 0.2 #3: a batch dimension in laws | MEDIUM | −1 | 0 | 0 | 0 | 1 | **0** | Solid |

### Reasons and corrections

**D1, ILK as the notation:** chosen by two raters plus mutations, and its deficiencies were the ask. Rigidity +1:
code lives in ILK text, though `extract` emits plain C, assembly and GLSL.

**D2, fp32 everywhere:** measured (fp16 cost about 3e-3 in logits), and the ask puts fidelity first. It's a deferral,
not a rejection.

**D3, AMX assembly: Weak.**
- **Why:** probing first was calibrated (−2). But the decision bets on undocumented behavior (+3), and nothing caps
  the runtime downside (+4).
- A kernel without userspace AMX turns the first decision into SIGILL inside the caller's process. The fallback
  exists only at build time.
- **Correction:** check `apple_amx` at `mayaz_open`, and on failure point the handle at the `\c99` cells. The
  dispatch is a table in the handle.
- With that, Ruin goes from +4 to −1, and the total to 0.

**D4, the GPU tier:** the user asked for it. Crossover and duo throughput were measured. It's optional, on a
separate handle.

**D5, `decide_auto` at 289: Weak.**
- **Why:** measured once, on one machine, at one thermal state, with the GPU's wake cost included (+3 exposure for a
  constant that silently claims to hold elsewhere). It's a compile-time constant.
- **Correction:** keep the default, but record its provenance (machine, mesa version, date) in `\bud`, and let
  `mayaz_agx_open` take the crossover as an argument. Total becomes 1.

**D6, bind only what passed:** the right decision (it lets evidence move first). The exposure is that the notes
present it as complete while P1 to P4 show it leaks. The correction belongs to the implementation (T8), not the
decision.

**D7, opposing counsel on a frozen snapshot:** asked an adversary to find the problems, and learned before
committing. The same-lineage caveat is real but doesn't change the sign.

**D8, the vendored headers:** respected "no sudo" without asking for a password. The version is pinned and the
license is compatible.

**D9, the source-tree layout: Weak.**
- **Why:** the author put generated products and derived weights where any `git add -A` captures them (+2 deaf to
  version control, +2 rigid since history keeps them).
- The commit itself was the user's call. The layout that made it easy was the author's.
- **Correction:**
  - a `proto/.gitignore` for `build/`, `__pycache__/` and the probe and bench executables
  - regenerate `weights.f32` from the ONNX file with `ref/spec.py`, and store its sha256 in `weights.toml`
  - Rewriting history is the user's decision.

**D10, `\in` and `\law` unratified:** correct deference to the intent holder. Nothing is lost by waiting.

**F1, owners and lifetimes first: Solid, but ranked first on recency.**
- **Why:** it is the change F1's NaN bug made vivid (+1 reactivity), and it is heavy (+2 rigidity: a region system
  in the notation).
- This review's evidence says the cheaper and more fundamental 0.2 change is **one identity for what ships** (P1 to
  P5). The lessons note does not list it.
- **Correction:** put identity first and ownership second.

**F2, fused columns:** grounded in the profile and in GPU split-K. It enlarges the checker's surface.

**F3, a batch dimension:** grounded in the measured dispatch and barrier costs. A modest rigidity cost.
