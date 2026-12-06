<!-- openai/gpt-6.2-astra#high · revise · ses_db2a4552affe0SS7PoXnyaE93C · 77 s -->

**Objection ledger**

- **Exposure gate — conceded.** The neutral-He comparison predates the 1000 MHz choice; M03 printed both helium radii beside comparators before the 0.01 fm choice. Apply `posthoc-tolerance` to *all methods sharing each of those budgets*. A later enclosure can verify the output, not make the threshold prospective.
- **Remote delivery — conceded.** `tools/ilk-remote` runs the command with stdin from `/dev/null` and syncs the worktree. Use a hashed worker file, an isolated file packet and a validated, fetched result per expected key. Exit zero is insufficient.
- **Cost preference — conceded.** Compare the same batch on the same host. Prefer a route only on demonstrated cost dominance; report tradeoffs and unknowns.

**Freeze six forward cells, not six prediction tests.** H-A6’s 4- and 12-gas formulas both missed 1 GHz. D needs an adjustment demonstrably excluding the isotope-shift observation; adding the shift to H is not independent evidence. M03’s printed ³H, ³He and ⁴He energies/radii are development outputs. I computed no new residual and ran neither host.

| Cells | Contract, comparison and exposure frozen before dispatch |
|---|---|
| ³He⁺ and ⁴He⁺, separately | Positive rest-frame \(1S–2S\) interval divided by \(h\), Hz; spin centroid for ³He⁺, not a hyperfine component or one photon’s frequency. Compare isotope-invariant Bohr and conventional reduced-mass formulas to `he3plus.1s2s`, `he4plus.1s2s` (Yerokhin et al., 2019, Table VIII). Both methods `method/tolerance`: public theory checks at the H line’s 1 GHz budget, **empirical accuracy not applicable**. The theory values share an H-based Rydberg scale excluded from their quoted errors. Reopen each with a pinned independent frequency, matching reduction and uncertainty. No third shift score. |
| Neutral ⁴He | Positive \(I_1/h\), ground \(1\,{}^1S_0\) to ⁴He⁺(1S) plus a resting free electron, MHz. `he4.ie` = 5945204212(6) MHz: [Kandula et al., 2011 v1, §V.A](https://arxiv.org/abs/1109.3228v1) reduce two measured lines using calculated upper-state bindings; one determination, also repeated by ASD. Screened-orbital null, correlation ansatz and fitted control: **formal accuracy invalid**, 1000 MHz descriptive only ([prior comparison](../../../../nuclear/upstream/changes-cb149d3-to-d2bda8d.md#52-routes-to-roster-items-13)). The fit alone may set its coefficient from `he4.ie`; mark target-adjusted and charge setup. |
| ³He and ⁴He, separately | Positive ground-state rms **charge** radius, fm. `muhe3.rh` (Schuhmann et al., 2025) and `muhe4.ralpha` (Krauth et al., 2021) are original muonic-shift extractions with nuclear theory, not direct length measurements. Compare M03 correlated Gaussians to the invariant null returning `mud.rd` (2016 extraction); audit both ancestries. M03’s printed comparators differ from these grader rows, but the agreement scale was exposed. Both methods: **formal accuracy invalid** if compared, 0.01 fm descriptive only. No substitution of LOCV or updated extractions. |
| ⁶He | Ground-state natural **half-life**, not width or mean life. `nubase20.he6.halflife` = 806.92(24) ms, a finite evaluated value. Neither route supplies a calculation: unsupported, accuracy not applicable, public reference, no solver inputs. Reopen at 10 ms with a pinned target-excluded lifetime model, audited normalization and numerical bound. |

**Executable atomic baseline.** Stage this as `forward/atom.py`. The coordinator validates one JSON packet per case/method against an exact allowlist: `E` is the decimal Hz value of `codata22.Eh_Hz`; `M`, present only when used, is `codata22.mh_me` for ³He or `codata22.malpha_me` for ⁴He. Record those IDs, edition and packet digest in the manifest. No other physical inputs. The two neutral coefficients are the screened null and `d2bda8d` Cheat Sheet lines 4044–4064, respectively.

```python
import hashlib, json, math, pathlib, sys
raw = pathlib.Path(sys.argv[1]).read_bytes()
p = json.loads(raw)
c, m, E = p["case"], p["method"], float(p["E"])
if m != "bohr":
    M = float(p["M"])
    r = M/(1.0+M)
if c in ("he3ion", "he4ion") and m in ("bohr", "reduced"):
    y, unit = 1.5*E*(1.0 if m=="bohr" else r), "Hz"
elif c=="he4neutral" and m in ("screened", "sheet"):
    k = (2-5/16)**2-2 if m=="screened" else 1157/1280
    y, unit = k*r*E/1e6, "MHz"
else:
    raise ValueError("unregistered key")
if not math.isfinite(y): raise ValueError("nonfinite")
print(json.dumps([c,m,hashlib.sha256(raw).hexdigest(),unit,y.hex()]))
```

**Nuclear branch.** The [pilot worker](../../../../nuclear/cases/D-Bd-cal-v1/README.md) documents implementation, not a physical enclosure. Honor the task blockers. Only an enclosed, binding M03 deuteron calibration pass with required two-host parity unlocks the radius verification attempt. Missing enclosure, ambiguous sign, nonbinding, miss or missing parity leaves M03 radii development-only; a mass-closure fallback cannot unlock them.

Extract only the ground-state path, embedded bank and literals of M03 blob `8b1e2447`, excluding comparisons. Freeze generator, seed and basis hashes; verify selection masks and indices (⁴He: 22 rounds of 44 candidates) or bound all ambiguous branches. Independently enclose assembly, overlap cutoff \(10^{-8}\), kinetic floor \(10^{-12}\), isolated normalized transformed ground state, both expectations and the final \(\sqrt{(1-\lambda)r_p^2+R^2_{EP}+(N/Z)R^2_{E,n}}\). Matrix-only verification does not certify basis generation. Failure leaves that isotope open. Defer helium binding until the energy verifier and bare-nuclear versus AME atomic convention are frozen.

**Reader holdout.** Reserve three verified public ⁷Li rows from reader development. Assert `ame20.li7.atomic_mass` = 7016003.43426 ± 0.00450 micro-u (neutral atom); `levels.7li.e2` = 4630 ± 9 keV excitation, \(7/2^-\) (ENSDF cutoff 23-Aug-2001; deliberately substitute width and require rejection); `nubase20.li7.halflife` = `stbl`, no numeric lifetime. Preserve source quotes, units and uncertainty. Synthetic censored and unknown fixtures must retain the inequality and null respectively; neither is stable or scalar-scoreable. Lithium overlaps upstream by nuclide. This tests interpretation, not physics.

**Delivery.** Register hashes of source, verified [reference edition](../../../../nuclear/data/README.md), packets, grader, exposure and schedule. For each prepared host (tosh, cake), use a fresh attempt path and `tools/ilk-remote --lane "$attempt" --no-merge --fetch "$out" "$host" -- forward/run "$attempt" "$out"` with a staged supervisor. Inside a deny-by-default filesystem/network sandbox expose only runtime, worker and its packet; invoke `python3 -I -B /worker/atom.py /input/packet.json`. Qualify each host with denied grader access, empty packet rejection, changed synthetic inputs for every used variable and induced watchdog termination. Where isolation or limits cannot be enforced, do not qualify. Validate fetched manifest, hashes, unique complete keys, units and finite hex values; independently check each against exact decimal rational arithmetic within eight binary64 ulps and include numerical error in the margin. Require identical scalar hex across hosts. Missing receipts are incomplete delivery.

One CPU thread, 90 s/stage, 300 s/host batch, 512 MiB peak including verification. Record setup, cold and three warm forward times, verifier and peak memory separately. Atomic gas cap 100/output including coefficient setup under the [meter schedule](../../../../nuclear/working-decisions.md); both radius routes report gas without a gas gate. Scalar streaming takes startup plus \(n\) evaluations and constant workspace. For radii budget assembly, candidate trials, repeated dense solves scaling cubically with retained basis dimension, quadratic matrix storage, and verifier overhead separately. Use measured stages for extrapolation; opaque library gas is unknown.

**Decision.** Apply [the scorer](../../../../nuclear/policy/score.py) to both routes: applicability and invalidity precede accuracy. For intact verified comparisons use \(d=y-y_{\rm ref}\), \(U=2u(d)+\) justified absolute bounds, propagating shared inputs jointly or conservatively without double counting. Unknown margin is unresolved. Pass if \(|d|+U\le\epsilon\); miss if \(|d|-U>\epsilon\); otherwise unresolved. Keep descriptive bands, provenance, verification and delivery separate.

Expand **contract use** after reader and delivery checks pass. Expand a **physical method** only on a verified, delivered, target-excluded empirical pass versus a similarly qualified null miss under a prospectively fixed use requirement. None of today’s six can supply that vote. Neutral ionization and radii need a fresh independent test under the frozen requirement, not rescoring of today’s observations. Two qualifying passes support cost preference only if no applicable cost worsens and one demonstrably improves. Otherwise keep the comparison open; enumerate supported uses without counting repeated observations or hosts twice.

VERDICT: REVISED
