# Odd-block moment (machine #5): results

Magnetic dipole moments μ of odd-A ground states from NG's block moments, orbital hub g_l
and hole sign rule. Rules, metrics and verdict test were fixed in the
[preregistration](odd-block-moment-prereg.md) (commit `b4ae6d0`) before any comparison.
Pin `d2bda8d`. Spec row: [machines.md row 5](../machines.md). Code:
[`odd_block_moment.py`](../machines/odd_block_moment.py) (stdlib, 0.1 s). Outputs:
[residuals CSV](odd-block-moment-residuals.csv), metrics by subset in the derived JSON `audit.metrics_scored_by_subset`,
[derived JSON](../../cards/data/derived/odd-block-moment.json). No PNG: matplotlib is not
installed on this host.

**Input that is a different property.** The measured ground-state J^π (ENSDF L0
`spin_parity`) sets the orbital l of the odd block. Every μ here is conditional on it (A-OM-4).

## Rule, in one paragraph

The A8 partition leaves one half-integer-spin block: n (Z even, N > Z), h (Z even, Z > N),
t (Z odd, N > Z) or p (Z odd, Z > N). Everything else is 0⁺ and carries no moment. l comes
from J^π (spin ½⁺ block, so (−1)^l = π). Single-particle coupling with hub g_l = Z/A, and
spin term μ_p for p/t, μ_n for n/h (ovalised NG values +2.8192 / −1.9260 μ_N). This
reading reproduces NG's ⁷Li and ⁷Be moments (L1199) to the printed digits when NG's
empirical nucleon moments are used (V-lit: +3.2214, −1.3416). The hole rule (L1363:
μ[B⁻¹] = +μ[B]) combined with α-complement duality gives the same μ for the ⊕ and ⊖
readings, so no sign flip is applied. **Zero parameters fitted to any μ.**

In effect, the machine is a Schmidt line with the spin g-factor of the free nucleon and the
orbital g_l of the free nucleon (1 or 0) replaced by Z/A (about 0.4–0.5) for both species.

## Coverage

- 1 316 odd-A cards with a single-candidate J^π get a prediction (JSON `values`).
- 656 of them have a measured L0 μ. **646 are scored**: the 6 NG-reported nuclei are
  excluded (n, ¹H, ³H, ³He, ⁷Li, ⁷Be), and so are cards whose J^π is `conventional` or
  bracketed. 539 have firm (untentative) J^π.
- Odd block among scored: n 312, t 307, h 16, p 11.

## Metrics (μ_model − μ_exp, μ_N)

| subset | n | model rms | mean | V-lit rms | V-clu rms | Schmidt-free rms | Schmidt-quenched rms | closer than free | closer than quenched |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **all** | 646 | **1.933** | −0.341 | 1.922 | 1.972 | **1.416** | **0.922** | **0.39** | **0.21** |
| firm J^π | 539 | 1.920 | −0.416 | 1.909 | 1.974 | 1.406 | 0.923 | 0.38 | 0.21 |
| A 1–40 | 66 | 1.458 | −0.394 | 1.450 | 1.442 | 1.303 | 0.959 | 0.33 | 0.29 |
| A 41–100 | 159 | 1.710 | −0.056 | 1.702 | 1.707 | 1.466 | 0.981 | 0.48 | 0.14 |
| A 101–150 | 170 | 1.762 | −0.473 | 1.753 | 1.810 | 1.317 | 0.791 | 0.40 | 0.27 |
| A 151–190 | 129 | 1.973 | −0.023 | 1.959 | 2.000 | 1.649 | 1.105 | 0.45 | 0.26 |
| A 191+ | 122 | 2.526 | −0.834 | 2.511 | 2.621 | 1.266 | 0.766 | 0.23 | 0.11 |
| odd proton (p/t) | 318 | 2.283 | −0.950 | 2.269 | 2.450 | 1.479 | 0.899 | 0.36 | 0.17 |
| odd neutron (n/h) | 328 | 1.518 | +0.250 | 1.511 | 1.354 | 1.352 | 0.945 | 0.42 | 0.24 |
| J = l + ½ | 375 | 1.237 | −0.085 | 1.229 | 1.453 | 1.591 | 1.013 | 0.67 | 0.35 |
| J = l − ½ | 271 | 2.605 | −0.695 | 2.592 | 2.519 | 1.130 | 0.780 | 0.00 | 0.01 |
| near-magic odd species | 144 | 1.715 | −0.507 | 1.707 | 1.877 | 1.167 | 0.693 | 0.40 | 0.18 |
| not near-magic | 502 | 1.991 | −0.293 | 1.980 | 1.998 | 1.480 | 0.978 | 0.39 | 0.22 |

Median |r|, all: model 1.18, Schmidt-free 1.16, Schmidt-quenched 0.47 μ_N. Sign of μ right:
model 68%, Schmidt-free 88%, Schmidt-quenched 88%.

Schmidt-quenched (g_s = 0.7 g_free) is **conventional-fitted**: the 0.7 comes from moment
systematics. No shell-model μ table exists in the repo; that comparator is absent.

**Error model** (prereg §6; no parameter fitted): q68 of |r| on the calibration half of the
element split is 2.91 μ_N (odd proton, n = 140) and 1.42 μ_N (odd neutron, n = 192).
Held-out coverage is 80% (178 proton-odd) and 68% (136 neutron-odd). Every value has
`in_fit: false`. The 332 calibration-half scored cards have `unc_calibrated: true`.

## Verdict (prereg rule)

- **Beats free Schmidt: no.** rms 1.93 vs 1.42 μ_N, and closer for 39% of nuclei (≤ 50%).
- **Beats quenched Schmidt: no.** rms 1.93 vs 0.92 μ_N, and closer for 21%.

The failure has a clear structure. On the **J = l + ½** branch, the hub g_l ≈ Z/A sits
between the free values 1 and 0. It helps odd protons, whose measured moments fall below
the Schmidt line, and the machine beats free Schmidt there (rms 1.24 vs 1.59, closer for 67%).
On the **J = l − ½** branch the same g_l pushes μ the wrong way for both species and the
machine is never closer than free Schmidt (0 of 271). The worst cases are high-j proton
orbits: ²⁰⁹Bi 9/2⁻ gives −0.36 against +4.09, while Schmidt gives +2.62. Here the
l − ½ formula needs g_l near 1 to beat the negative spin term. A whole-nucleus Z/A hub
cannot supply it. The two-body cluster g_l (V-clu) does not rescue it (rms 1.97). Neither
does switching to empirical nucleon moments (V-lit, rms 1.92; the A17 choice moves values by
≤ 0.03 μ_N).

What it says about the theory: NG's moment rule was calibrated on two J = l + ½ cases
(⁷Li, ⁷Be), where any g_l of about 0.4–0.6 works. Read as a general law for odd-A moments, the
"hub" g_l = Z/A is falsified by the l − ½ half of the chart. To work, the theory needs an
orbital g that follows the odd block's own charge, i.e. ≈ 1 for an odd proton and ≈ 0 for an
odd neutron, which is the conventional free-nucleon value. It also needs a quenching
mechanism for the spin term (core polarisation / exchange currents, absent by A-OM-3). The
Σ-dressed moments NG writes for d (L995) suggest such a route, but NG gives none for p/n/t/h.

## Assumptions (ours; also in the prereg)

- **A-OM-1** Hub g_l = Z/A of the whole nucleus for every nucleus. This is the only reading of
  "hub" consistent with both printed values (3/7, 4/7; NG L1199). **This is the assumption
  the data reject.**
- **A-OM-2** For t/h, the antiparallel hub subtracts Δμ_IV: net spin term μ_p (t), μ_n (h).
  It reproduces NG's μ(⁷Li), μ(⁷Be) exactly. (Without it, t-block nuclei shift by
  +0.19 μ_N on l + ½ and by −0.19·J/(J+1) μ_N on l − ½, h-block nuclei by the opposite
  amounts. Shifts of this size cannot close a 1.9 μ_N rms gap on the l − ½ branch.
  Not run as a variant: not preregistered.)
- **A-OM-3** Pure single-block coupling. 0⁺ blocks and the core have no magnetisation:
  no core polarisation, no exchange currents, no deformation or Coriolis mixing.
- **A-OM-4** The measured J^π defines l. The theory's own J^π rule (A14) does not exist yet.
- **A-OM-5** ¹¹Li (3t ⊕ 2n): one triton carries the spin.

Also used: A1, A8 (partition), A14 (no derived J^π, hence the input), and A17 (ovalised nucleon
moments, derived).

## Monograph-reported moments (computed, not scored)

| card | NG value | this machine (V-lit / primary) | measured |
|---|---:|---:|---:|
| ⁷Li `nuc-3-4` | +3.2214 | +3.2214 / +3.2478 | +3.2564 |
| ⁷Be `nuc-4-3` | −1.3416 | −1.3416 / −1.3546 | −1.39928 |
| ³H `nuc-1-2` | μ_t^eff +2.9814 | +2.7928 / +2.8192 (bare spin term; hub l = 0) | +2.97896 |
| ³He `nuc-2-1` | μ_h^eff −2.1016 | −1.9130 / −1.9260 | −2.12763 |

For A = 3 the primary rule gives the bare nucleon moment, because A-OM-2's hub subtraction is
applied whether or not there is an orbit. NG's μ_t^eff/μ_h^eff are the right A = 3 values
in NG's own scheme. This is one more sign that A-OM-2 is a fit to ⁷Li/⁷Be, not a rule.
