Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-2057-proto-code-review-and-golf-opus-5.5/00-manifest-opus-5.5|review manifest]]

# Golf: two raters compared, then checked against the prosecution

## The raters

- **The author lane (`04-golf-author-opus-5.5`):** scored first, before seeing lane G's file or any lane's findings.
  It drew on its own prosecution, P1 to P7.
- **Lane G (`lanes/lane-g-golf-rater`):** scored from the code and the notes, blind to every prosecution finding.

The prosecution lanes (A to D) reported afterwards. Where their evidence bears on a disagreement, the "after review"
column records what the evidence supports. The raters share a lineage, so agreement between them is weaker evidence
than agreement with a reproduction.

## Thing Golf

| | Author | Lane G |
|---|---|---|
| Things | 20 | 25 |
| Total | 68 | 92 |
| NEW floor (Things × 2) | 40 | 50 |
| Discriminating part (total − floor) | 28 | 42 |

Neither total means much on its own: the rubric has no PR-level bands, and most of each total is the size of the
surface. The per-Thing scores are what the comparison is for.

| Thing (matched across raters) | Author | G | After review | Why |
|---|---|---|---|---|
| GPU runtime (`_agx_host` + `decide_agx`) | 6 | 12 (10 + 2) | **about 11** | G was right. C and D reproduced the abort (exit 134). C proved the shared command buffer and computed the handle-pairing hazard. The author hadn't read `_agx_host`'s failure paths as a prosecutor. |
| the trust chain (`ilk.py` check, build, cap) | 11 | 12 (5 + 5 + 2) | **about 12** | Agreement. A turned P1 to P4 into four reproduced blockers. |
| `_api` and the exported surface | 7 | 8 | **8** | Agreement. TC1 confirms the author's reason, and G's (90 exports, no header) stands. |
| store format + `_prelude` | 7 | 7 | **7** | Exact agreement: one hash for all macros, and a bespoke format. |
| committed build products | 4 | 7 | **7** | G was right. B confirmed the stale all-C `bind.s`, and TC2 confirms that callers load whatever `build/` holds. |
| Python boundary (`mayaz_ctypes`, `demo.py`) | 5 | 6 | **about 8** | Both too low. D1 (`decide` fails without a `sys.path` setup) and D4 (use after close segfaults) were missed by both raters. |
| `decide_auto` | 6 | 3 | **about 5** | Split. Routing is exact at 288/289 (D). The magic constant and the unreachable fallback (C2) support the author. |
| `decide` (CPU driver) | 2 | 3 | **3** | G was right. B reproduced silent wrong results from two threads. |
| input and head cells | 2 | 1 | **3** | Both too low. `bias` at Lq = 0 writes into the caller's frame (B1). |
| encoder cells | 2 | 6 (gemm 4 + NEON 2) | **about 5** | Closer to G. Zero-extent writes (B1), the `ln/c99` stack bound (B2), and the gemm block that never runs (B3). |
| `ledger.json` | 1 | 3 | **3** | G was right. The toolchain claim is false (D12), and writes aren't atomic. |
| bench and notes | 0 | 3 | **2** | Closer to G: a dead `gpu µs` column, energy within drift, no `duo` control (D8 to D10). |
| `\agx` generator | 4 | 4 | **5** | Agreement, plus C3 (canaries blind to over-reads) and C4 (no glslc or Mesa pin). |
| lenses, `bud`, `profile` | 3 | 6 (3 + 3) | **about 5** | `bud` can't fail (A9). |
| spec, golden, weights | 3 (−1 + 4) | 6 (2 + 4) | **6** | G was right. The GPU route rests on one golden item, and the long items aren't committed (EV1). |
| vendored headers | 3 | 1 | **1** | G was right. Pinned and licensed, and no lane found a problem. |
| probes, counsel | 1 (0 + 1) | −1 (0 + −1) | **0** | Agreement within 2. |

**Where the raters were each too lenient:**
- **The author** was too lenient on everything it had not prosecuted itself: the GPU runtime, the artifacts, the
  boundary.
- **Lane G** was too lenient where only running code finds the defect: the boundary, the cells' zero extents, the
  trust chain's semantic consequences.
- **Neither caught D1.** Five rating and prosecution passes read `mayaz_ctypes.py`, and only the lane that *called*
  `decide()` from a clean import found it.

## Decision Golf

| Decision | Author | G | Gap | After review | What resolved it |
|---|---|---|---|---|---|
| D1, ILK as the notation | −1 | 0 | 1 | **0, Solid** | agreement |
| D2, fp32 everywhere | −2 | −2 | 0 | **−2** | agreement. D15's float64 flaw makes the 3e-3 estimate a lower bound, so the deferral stands. |
| D3, AMX through undocumented encodings | **5** | **−1** | 6 | **about 1, Solid** | The author overweighted Ruin (+4), because the kernel advertises `apple_amx` explicitly and B found AMX robust under signals and preemption. G underweighted the missing runtime gate (CPU4). The cheap correction, a capability check at open, satisfies both. |
| D4, the GPU tier | **−3** | **3** | 6 | **3, Solid (upper edge)** | G was right. Its "new surface that nobody attacked" (+3 Exposure) was borne out: C and D found GPU1 to GPU3. The author rated its own most recent work a Masterstroke, which is the self-scoring bias `04` warned of, made concrete. |
| D5, `decide_auto` at 289 | 4 | 4 | 0 | **4, Weak** | Exact agreement. Both corrections: a parameter with provenance, and cold measurement. |
| D6, bind only what passed | 1 | −2 | 3 | **about 0, Solid** | Both called the decision right and the implementation leaky. The review confirmed the leak (TC1 to TC4), so the Exposure bump for an absolute claim stands. |
| D7, counsel on a frozen snapshot | −6 | −4 | 2 | **−5, Masterstroke** | Agreement. This review is the same move again, and it found four blockers. |
| D8, vendored headers | 0 | (inside D4, no bump) | 0 | **0** | agreement |
| D9, artifacts and weights in the tree | 5 | 5 | 0 | **5, Weak** | Exact agreement. Both note that the commit itself was the user's act; the layout was the lane's. |
| D10, laws unratified | −2 | −2 | 0 | **−2** | Exact agreement. G adds that nothing makes ratifying tractable (no `ilk ratify`). |
| F1, ILK 0.2 #1: owners first | 3 | −1 | 4 | **about 1, Solid** | Both want the order changed. The prosecution settles it: **"one identity for what ships" goes first** (TC1 to TC4, about 40 lines), and owners and lifetimes come after it. |
| F2, fused columns | 1 | 0 | 1 | **1** | agreement |
| F3, a batch dimension | 0 | 1 | 1 | **1** | agreement |

**Agreement:** 12 decisions were scored by both raters. D8 is excluded, because lane G folded it into D4.
- 7 within 1 point: D1, D2, D5, D9, D10, F2, F3.
- 1 within 2: D7.
- 4 apart by 3 or more: D3, D4, D6, F1.
- The prosecution resolved all four. D4 went to lane G, D6 toward lane G, and D3 and F1 to the middle.
- Bands agree on the two Weak decisions (D5, D9) and on the best one (D7).

## What the golf adds beyond the code review

- **The worst Things are not where the code is hardest.** The AMX GEMM, the hardest code in the tree, scores low on
  both raters and survived every lane. The worst scores sit in plumbing:
  - the GPU runtime's error and threading contract
  - the trust chain's identity rules
  - the boundary
  - committed artifacts

  That is where the next hour of work pays most.
- **Both Weak decisions are cheap to correct:**
  - D5: a parameter plus provenance
  - D9: a `.gitignore`, a weights hash, and a regeneration step. Rewriting history stays the user's call.
- **The self-scoring bias is measurable here.** On the decision the author made most recently and was proudest of
  (D4), its score was 6 points more lenient than the independent rater's, and the prosecution sided with the
  independent rater.
