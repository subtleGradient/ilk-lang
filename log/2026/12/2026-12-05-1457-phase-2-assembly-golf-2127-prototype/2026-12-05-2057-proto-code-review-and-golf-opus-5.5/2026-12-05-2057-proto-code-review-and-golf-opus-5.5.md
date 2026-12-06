Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-2051-ilk-lessons-learned-opus-5.5|2026-12-05-2051-ilk-lessons-learned-opus-5.5]]

# Code review and golf of `proto/` (HEAD 3fd3d5b), against the ILK lessons note

The user asked: “run @code-review and @golfing against the @proto/ and reference [the ILK lessons note] … use
@dated-log-notes to track your notes and conclusions”.

**Method:**
- **Code review:** the code-review skill's three phases (prosecution, then defense, then verdict).
  - The prosecution ran in four independent lanes, each on a frozen copy of HEAD: A (tool and trust chain), B (CPU
    tiers), C (GPU tier) and D (boundary, claims and hygiene).
  - The author lane (opus-5.5) also prosecuted its own code, then wrote the defense and the verdict.
- **Golf:** Thing Golf and Decision Golf, scored twice:
  - by the author, before any lane reported
  - by an independent lane G, blind to the prosecution
- **Lineage:** every lane is the same model lineage as the author. That limits what their shared silence means.
- **No file under `proto/` was changed.** All experiments ran in copies in the session scratchpad.

## Conclusions

1. **The primitive is right.** Four lanes, working independently, found no wrong answer on any input `decide`
   accepts:
   - lengths 1 to 1,536 and 1 to 64 options
   - real and unicode text
   - hostile arena contents
   - both engines

   Max |Δlogit| against onnxruntime ranged from 7.4e-6 to 8.9e-6, and GPU against CPU agreed to within 1.1e-5. The
   AMX, NEON and Vulkan machine-level discipline held under attack.
2. **The notation's guarantee does not hold yet.** There are four latent blockers, all in `ilk/ilk.py`:
   - **TC1:** `_api` is unhashed.
   - **TC2:** diagnostic commands rewrite the shipped library.
   - **TC3:** driver evidence pins CPU cells by name.
   - **TC4:** evidence that never ran counts as a PASS.

   Each was reproduced to the point of a shipped library that changes golden answers while the ledger says PASS. At
   HEAD, nothing shipped is wrong: the committed library equals a fresh build.

   **One rule closes all four:** `build` alone writes the artifact, after re-running the 3-second driver evidence on
   it.
3. **The GPU runtime and the Python boundary need a failure and threading contract before anything long-lived embeds
   them:**
   - any Vulkan error aborts the host process
   - all GPU handles share one command buffer
   - `Model().decide()` fails without a `sys.path` setup
   - use after close segfaults
   - two threads on one handle return wrong logits with status 0
4. **The golf agrees with the review** about where the risk is: plumbing, not the hard code. The two raters agreed
   within 1 point on 7 of 12 decisions. The prosecution resolved the 4 large gaps. In the clearest case (the GPU
   tier, D4), the author's own score was 6 points too lenient. **Weak in both scorings:**
   - the 289-token constant (4)
   - generated products and the weights in the source tree (5)
5. **The ILK 0.2 list needs a new first item:** "one identity for what ships", ahead of buffers with owners and
   lifetimes.

**Verdict: REQUEST CHANGES.** Approve the numerics. Request changes on the trust chain (blocking), and on the GPU
runtime and boundary (before embedding). Whether and when to make the changes is the user's decision.

## Files in this bundle

- [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-2057-proto-code-review-and-golf-opus-5.5/00-manifest-opus-5.5|00 manifest]]:
  commits, the frozen snapshot, who reviewed what
- [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-2057-proto-code-review-and-golf-opus-5.5/01-private-notes-opus-5.5|01 private notes]]:
  the author's prosecution (P1–P7), with reproductions
- [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-2057-proto-code-review-and-golf-opus-5.5/02-defense-brief-opus-5.5|02 defense brief]]:
  every blocker and risky item from all lanes merged, attacked and given a verdict, plus the claims the defense
  concedes
- [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-2057-proto-code-review-and-golf-opus-5.5/03-public-response-opus-5.5|03 public response]]:
  the verdict, the fix list, and what the review says about the lessons note
- [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-2057-proto-code-review-and-golf-opus-5.5/04-golf-author-opus-5.5|04 golf (author)]]:
  scored before any lane reported
- [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-2057-proto-code-review-and-golf-opus-5.5/05-golf-agreement-opus-5.5|05 golf agreement]]:
  the two raters compared and checked against the prosecution
- Lanes:
  - [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-2057-proto-code-review-and-golf-opus-5.5/lanes/lane-a-tool-trust-chain-prosecution|A: tool and trust chain]] (A1–A10)
  - [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-2057-proto-code-review-and-golf-opus-5.5/lanes/lane-b-cpu-tiers-prosecution|B: CPU tiers]] (B1–B8)
  - [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-2057-proto-code-review-and-golf-opus-5.5/lanes/lane-c-gpu-tier-prosecution|C: GPU tier]] (C1–C10)
  - [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-2057-proto-code-review-and-golf-opus-5.5/lanes/lane-d-boundary-claims-hygiene-prosecution|D: boundary, claims, hygiene]] (D1–D16, with a claims-audit table)
  - [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-2057-proto-code-review-and-golf-opus-5.5/lanes/lane-g-golf-rater|G: independent golf]]

The lanes' harness scripts live in session scratchpads, and those may be cleared. Each lane file inlines its minimal
reproductions.

## Corrections to earlier notes

These are recorded here, and the earlier notes are left as written.

**The lessons note (20:51):**
- **"gcc, binutils, numpy, scipy, the kernel and the `ilk.py` hash go into every check record"** is false. It is one
  ledger-wide field, overwritten by every run, and it omits glslc, Mesa and onnxruntime.
- **"The ledger now records the binding (and the GPU cell hashes) … and `build` refuses when they differ"** is true
  as written, but it is not the complete rule the note implies:
  - CPU cells are pinned by tier name
  - `_api` is in no hash
  - `check`, `cap` and `bud` rewrite the library anyway (TC1 to TC3)
- **"Binding only what passed meant the library was always shippable"** is overstated. After a check with an
  unpassed column, `build/libmayaz.so` holds an unchecked `\c99` fallback (TC2).
- **"The lens showed DRAM-bound weight streaming"** is overstated. Memory matters, but GEMM time grows 2.2× for 2.5×
  the columns with the same weights, which is not flat (lane D).
- **"Interleaved, they're identical"** (`decide_auto` against `decide`) was measured in the session (816 against
  814 µs) but is in no committed file. The ledger's `bud` rows show +7.5%.
- **The §9 order** gains item 0 (see conclusion 5), and the checklist gains five lines (`03`).

**The GPU note (20:47):**
- **"`ln`: 178 → 47 µs"** is contradicted. The committed `agx-stages-565.txt` reads 54.2 µs.
- **"At 71 tokens the CPU is cheaper: 9.3 mJ against 13.6 mJ"** is not established. The idle drift of 1.9 W puts the
  two ranges in overlap.
- **"123 decisions/s together, 2.3× the CPU alone"** has the right arithmetic, but the baseline is one core and
  there is no two-core control.
- **The long-input rows (307 to 1,535 tokens) and the "6 new rendered items"** are uncommitted. Lanes C and D
  independently reproduced the fidelity claim to 1,536 tokens.

**The prototype index (18:45):**
- **"Each record carries … the toolchain pin"** is false, as above.
- **The text-level demo's "max |Δprob| ≤ 1.1e-6"** reads 1.4e-6 at HEAD. It was true when written, before the GELU
  erfcc change.

**The store:** `mayaz.ilk:1495` cites `notes/bench-latency-*.txt` for numbers those files don't contain. That is
finding EV1, and it is left unfixed with the rest of the code.
