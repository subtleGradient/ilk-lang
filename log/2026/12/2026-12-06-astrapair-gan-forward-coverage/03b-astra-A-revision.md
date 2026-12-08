<!-- openai/gpt-6.2-astra#high · revise · ses_db2a19cd5ffeNcuMZpT1skswV2 · 70 s -->

**Objection ledger**

- **Fitted-control key — conceded and fixed.** Schedule exactly six atomic case/method keys per host. The neutral-He fit is **not scheduled**: no target packet, coefficient, receipt or agreement claim.
- **Launcher cost — conceded.** Charge one interpreter launch and packet round trip per evaluation, including warm repeats. The cake M03 timing is not a verifier estimate.
- **Verification scope — conceded.** Use rational arithmetic and hexadecimal parity for atomic outputs; use branch verification and a bounded radius interval for M03. Neither test reverses prior exposure.

**Decision: expand the contract to six observables, not the prediction claim.** H-A6’s 4- and 12-gas forms both missed 1 GHz. The clean D branch requires an adjustment demonstrably excluding the isotope-shift observation; adding the shift to H does not create another measurement. M03 printed ³H, ³He and ⁴He energies and radii beside comparators. Keep these development results. No new residual was calculated for this plan.

| Forward cell(s) | Frozen methods, comparison and reopening condition |
|---|---|
| ³He⁺ and ⁴He⁺, separately | Positive rest-frame \((E_{2S}-E_{1S})/h\), Hz; ³He⁺ spin centroid, not one hyperfine component or one photon’s frequency. Compare upstream isotope-invariant Bohr and conventional reduced-mass forms to `he3plus.1s2s` and `he4plus.1s2s` (Yerokhin et al., 2019, Table VIII). Public theory checks at the inherited 1 GHz budget; empirical accuracy **not applicable**. The theory’s H-derived Rydberg scale is excluded from its quoted uncertainties. Reopen each with a pinned independent measured frequency, matching reduction and uncertainty. No third isotope-shift score. |
| Neutral ⁴He | Positive first ionization energy divided by \(h\), MHz, from \(1\,{}^1S_0\) to ⁴He⁺(1S) plus a resting free electron. Conventional screened-orbital null versus the `d2bda8d` correlation ansatz. `he4.ie` = 5945204212(6) MHz: [Kandula et al., v1, 15 Sep 2011](https://arxiv.org/abs/1109.3228v1) derive **one** threshold from two measured lines and calculated upper-state bindings. ASD repeats it. The [prior comparison](../../../../nuclear/upstream/changes-cb149d3-to-d2bda8d.md#52-routes-to-roster-items-13) predates the 1000 MHz tolerance: descriptive only, formal accuracy **invalid for both**. The unscheduled alternative \(k_{\rm fit}=10^6 I_{\rm ref,MHz}/(rE)\) would be target-adjusted, not a third forward method. Reopen empirical testing on independent evidence under the already frozen requirement. |
| ³He and ⁴He, separately | Positive ground-state rms **charge** radius, fm. Original `muhe3.rh` (Schuhmann et al., 2025) and `muhe4.ralpha` (Krauth et al., 2021) are muonic-shift extractions with nuclear theory, not direct lengths. Conditional paired comparison: M03 correlated Gaussians versus the invariant null returning only `mud.rd` (2016 extraction). Audit both ancestries. The [printed comparisons](../../../../nuclear/upstream/history-light-results.md#p-d-and-helium-where-the-numbers-enter) exposed the agreement scale even though the grader rows differ. Both methods: 0.01 fm descriptive only, formal accuracy **invalid** if compared. No LOCV substitution. A certificate reopens numerical verification; a fresh independent test is needed for physical-method credit. |
| ⁶He | Ground-state natural **half-life**, not width or mean life. `nubase20.he6.halflife` = 806.92(24) ms is a finite NUBASE2020 evaluation. Neither route has a registered calculation: unsupported, accuracy not applicable, no solver inputs. Reopen at 10 ms with a pinned lifetime calculation, target-excluded normalization and numerical bound. |

**Atomic delivery manifest.** Use only verified rows of the [pinned references](../../../../nuclear/data/refs.toml). `E` is the normalized decimal Hz string from `codata22.Eh_Hz`; `M` is the dimensionless `codata22.mh_me` for `he3ion`, `codata22.malpha_me` otherwise. No `M` for `bohr`. Supervisor verifies IDs, values and packet hashes against the manifest. Stage the following as `forward/atom.py`; its six allowed pairs are exactly the required scientific outputs:

```python
import hashlib, json, math, pathlib, sys
raw = pathlib.Path(sys.argv[1]).read_bytes()
p = json.loads(raw)
c, m = p["case"], p["method"]
ion = c in ("he3ion", "he4ion") and m in ("bohr", "reduced")
neutral = c == "he4neutral" and m in ("screened", "sheet")
if not (ion or neutral): raise ValueError("unexpected key")
if set(p) != ({"case","method","E"} | (set() if m=="bohr" else {"M"})):
    raise ValueError("unexpected fields")
E = float(p["E"])
if m != "bohr":
    M = float(p["M"])
    r = M/(1.0+M)
if ion:
    y, unit = 1.5*E*(1.0 if m=="bohr" else r), "Hz"
else:
    k = 217/256 if m=="screened" else 1157/1280
    y, unit = k*r*E/1e6, "MHz"
if not math.isfinite(y): raise ValueError("nonfinite")
print(json.dumps([c,m,hashlib.sha256(raw).hexdigest(),unit,y.hex()]))
```

Here \(217/256=(2-5/16)^2-2\); the sheet adds \(9/160\). Register worker, coefficient setup, grader, runtime, exposure, packet and schedule hashes before dispatch. Honor the [forward-task blockers](../../../../.tasks/task-nuclear-forward-coverage.md): worker pool done, nuclear pilot still in progress. After release use fresh attempt paths on tosh and cake:
`tools/ilk-remote --lane "$attempt" --no-merge --fetch "$out" "$host" -- forward/run "$attempt" "$out"`.
Stage that supervisor before registration. Isolate each `python3 -I -B /worker/atom.py /input/packet.json` from network, grader and synced worktree. Qualify with denied grader access, malformed packets, synthetic input perturbations and watchdog kill. Check every fetched key once per registered trial, digest, unit and finite hex; require agreement within eight ulps of independent exact-rational evaluation and identical atomic hex across hosts. Preserve missing/failed receipts; no gold fallback.

**Conditional nuclear dispatch.** Only an enclosed, binding M03 deuteron calibration pass with required two-host parity under the [pilot contract](../../../../nuclear/cases/D-Bd-cal-v1/README.md) schedules the two radius pairs. Missing enclosure or parity, ambiguous sign, nonbinding, miss or mass-closure fallback schedules neither pair. Extract only ground-state source, embedded bank and literals from M03 blob `8b1e2447`; exclude comparisons. Freeze seed and generator. Verify basis choices (including ⁴He’s 22 rounds of 44 candidates) or enclose all ambiguous branches; independently bound assembly, overlap cutoff, kinetic floor, isolated normalized ground state, both expectations and final charge-radius square root. Require overlapping host enclosures, each **full width ≤0.001 fm**; report endpoints even if too wide. This verifies the discrete calculation, not the physical model. Leave each failed isotope open. Defer binding until energy verification and bare-nuclear versus AME atomic conventions are frozen.

**Schema holdout.** Reserve three public rows from reader development: `ame20.li7.atomic_mass` = 7016003.43426(450) micro-u (neutral atomic mass); `levels.7li.e2` = 4630(9) keV (ENSDF adopted \(7/2^-\) excitation, cutoff 23-Aug-2001; reject width substitution); `nubase20.li7.halflife` = `stbl`, not measured infinity. Require exact units, uncertainties, quotes and kinds. Synthetic bound and unknown fixtures retain inequality and null respectively, neither scalar-scoreable. Lithium overlaps upstream by nuclide; this checks interpretation, not prediction.

**Cost and scoring.** One CPU thread, 90 s/stage, 300 s/batch/host, 512 MiB peak including verifier; timeout leaves verification open. Record setup, cold and three cache-warm launches, verification, end-to-end time and peak memory separately. For \(n\) serial launches estimate fixed supervisor cost plus \(n(t_{\rm launch}+t_{\rm packet}+t_{\rm eval}+t_{\rm receipt})\), plus verification; stream receipts for constant worker workspace. Atomic kernel plus coefficient setup cap: 100 gas/output under the [meter schedule](../../../../nuclear/working-decisions.md). Radius work adds candidate assembly and repeated cubic solves with quadratic matrix storage; measure verifier overhead separately. The [10 s M4 receipt](../../../../nuclear/upstream/replay/cb149d3/cake/trefoil_03_part2_fewbody_quantum_a1_to_a5.receipt.txt) covers the whole unverified script, not certification or peak memory. No radius gas gate; opaque work remains unknown.

Apply the [same scorer](../../../../nuclear/policy/score.py) to both routes. After applicability and invalidity gates, \(d=y-y_{\rm ref}\), \(U=2u(d)+\) justified absolute bounds, including numerical error once. Propagate shared inputs jointly or conservatively. Pass if \(|d|+U\le\epsilon\), miss if \(|d|-U>\epsilon\), otherwise unresolved; unknown \(U\) cannot pass. Expand contract use only on enumerated reader and delivery successes. Expand physical-method use only on a delivered, verified, target-excluded empirical pass versus a qualified null miss under a prospective requirement; none of today’s six can cast that vote. If both pass, prefer one on cost only for demonstrated same-host, same-workload dominance. Otherwise narrow to demonstrated uses. Neither host repeats nor shared observations add independent evidence. No host was qualified or scored this turn.

VERDICT: REVISED
