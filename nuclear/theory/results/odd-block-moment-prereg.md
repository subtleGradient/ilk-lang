# Odd-block moment (machine #5): preregistration

Written and committed **before** any odd-block-moment number was compared with a measured
magnetic moment. Pin `d2bda8d` (theory README conventions; NG = `Nuclear Geometry.tex`).
Spec row: [machines.md row 5](../machines.md). Gap-fills A1–A30:
[assumptions](../assumptions.md). New gap-fills for this machine are numbered A-OM-n below
and repeated in the results file.

**What was already known when this was written (disclosure).** NG's own moment numbers
(listed in §5) and the textbook fact that Schmidt lines miss most measured odd-A moments
(measured values lie between the two lines, deformed nuclei far from both). No
odd-block-moment output existed. No measured μ was compared with any formula below.

**Input that is a different property.** The machine takes the measured ground-state J^π
(`spin_parity` on the same card) as input. The theory has no J^π rule for odd-A yet (A14).
The predicted μ is therefore conditional on the measured J^π.

## 1. Which block carries the odd nucleon (A8, unchanged)

Partition by A8: n_α = min(⌊Z/2⌋, ⌊N/2⌋), leftover (z′, n′) as in A8. For odd A exactly one
leftover block has half-integer spin:

| case | odd block | odd species |
|---|---|---|
| Z even, N odd, N > Z | n | neutron |
| Z even, N odd, Z > N | h (³He) | neutron |
| Z odd, N even, N > Z | t (³H) | proton |
| Z odd, N even, Z > N | p | proton |
| A = 1, 3 | the nucleon / t / h itself | — |

All other leftover blocks (α, 2n, 2p) are 0⁺ with μ = 0 (NG L925, L975). ¹¹Li uses NG's
3t ⊕ 2n (L1374); two of the three t pair to zero and one carries the spin (A-OM-5), so the
odd block is t, as A8 also gives.

**Hole sign rule (NG L1363).** A vacancy-hole block has the same magnetic moment as the
particle block: μ[B⁻¹] = +μ[B]. Under the α-complement duality (NG L1366), p-particle ≃
t-hole and n-particle ≃ h-hole. With the spin terms of §2, both readings of every nucleus
give the same μ, so no separate ⊕/⊖ choice is needed and **no sign flip** is applied to
holes.

## 2. Moment formula

The odd block has intrinsic spin ½ and positive intrinsic parity (NG Table L1402–1412: t, h,
p, n are all ½⁺). It moves in a relative orbit of angular momentum l around the 0⁺ rest.

**l from J^π:** l ∈ {J − ½, J + ½} with (−1)^l = π. Exactly one value qualifies.

**Coupling (single-particle, j = J):**

- J = l + ½: μ = g_l·l + μ_s
- J = l − ½: μ = g_l·J(J + 3/2)/(J + 1) − μ_s·J/(J + 1)

**Orbital "hub" g_l (A-OM-1):** g_l = Z/A of the whole nucleus. This reproduces NG's
g_l = 3/7 (⁷Li) and 4/7 (⁷Be) at L1199. NG gives no rule for other nuclei; Z/A is the only
reading of "hub" that matches both printed values.

**Spin term μ_s (A-OM-2):** NG L1199 gives μ(⁷Li) = +3.2214 and μ(⁷Be) = −1.3416. With
l = 1, J = 3/2 and g_l = Z/A, these equal g_l + μ_p^emp (0.428571 + 2.792847 = 3.221418) and
g_l + μ_n^emp (0.571429 − 1.913043 = −1.341614) exactly. That is, the "antiparallel hub"
removes the mirror exchange moment: μ_s(t) = μ_t^eff − Δμ_IV = μ_p,
μ_s(h) = μ_h^eff + Δμ_IV = μ_n (NG L1003–1006, Δμ_IV = +0.1886). So:

- odd block p or t → μ_s = μ_p; odd block n or h → μ_s = μ_n.

**Nucleon moments (A17):** primary run uses the parameter-free ovalised values
μ_p = +2.8192, μ_n = −1.9260 μ_N (NG Table L550–568). No measured moment enters a primary
value. Label `derived`.

### Secondary variants (reported, not used for the verdict)

- **V-lit (NG as written):** μ_p = +2.792847, μ_n = −1.913043 (empirical, as NG uses at
  L1199). Shows the size of the A17 choice.
- **V-clu (two-body cluster g_l):** g_l = [Q_X(A−B_X)/B_X + (Z−Q_X)B_X/(A−B_X)]/A, the classical
  orbital g of block X (charge Q_X, mass number B_X) orbiting the rest. Same μ_s as primary.
  This is the textbook two-cluster orbital g; it gives 0.405 for ⁷Li, not NG's 3/7.

## 3. Data and scored set

- Measured μ: `cards/data/ensdf/properties_long.csv`, property `magnetic_moment` on ground
  cards `nuc-Z-N` (per-level L0 values only, as that README requires; the API
  `ground_states` table is not used). Odd A only.
- J^π: `spin_parity` on the same card in that file. Parse: drop parentheses; split on spaces;
  require exactly one candidate J^π with a half-integer J and a parity sign. Otherwise no
  prediction (no J^π → no value).
- **Scored set:** odd-A ground states with a measured μ, a single-candidate J^π, J^π label
  `measured`, not `jp_bracketed`, and not in the §5 exclusion list. Tentative J^π
  (parentheses) **is** scored, and every metric is also given for firm J^π only.
- Predictions are written for every odd-A card with a parseable single-candidate J^π, scored
  or not (conventional/bracketed J^π get flags).

## 4. Metrics

Residual r = μ_model − μ_exp (μ_N). For the primary machine and each comparator:

- rms(r), mean(r), median |r|, n — overall (scored set), firm-J^π subset, and by region:
  - A bands: 1–40, 41–100, 101–150, 151–190, 191+;
  - odd species: proton-odd (block p/t) vs neutron-odd (block n/h);
  - branch: J = l + ½ vs J = l − ½;
  - near-magic: the odd species' count (Z for proton-odd, N for neutron-odd) is within ±1 of
    a magic number {2, 8, 20, 28, 50, 82, 126} vs not.
- **Fraction closer than Schmidt:** share of scored nuclei with |r_model| < |r_Schmidt-free|,
  and the same against Schmidt-quenched (ties count as not closer).

**Comparators (conventional):**

- **Schmidt-free:** same l, J; g_l = 1 (odd proton) / 0 (odd neutron); μ_s = μ_p^emp or
  μ_n^emp (g_s = 5.585694 / −3.826085).
- **Schmidt-quenched (conventional-fitted):** as above with g_s = 0.7·g_free (the common
  quenching factor, itself fitted to moment systematics).
- **Shell model:** no shell-model μ table exists in the repo at this time. Not fetched for
  this run; reported as absent. No numbers invented.

**Verdict rule (fixed now):** the machine "beats free Schmidt" if its overall rms on the
scored set is lower **and** it is closer than free Schmidt for > 50% of scored nuclei. It
"beats quenched Schmidt" by the same two tests against that comparator. Otherwise it is
reported as not beating that comparator. Regions are descriptive only.

## 5. Monograph-reported moments (excluded from scoring)

NG reports μ for: n and p (Table L550–568), ²H (Table L867–897, +0.8511), ³H and ³He
(μ_t^eff, μ_h^eff, L1005), ⁷Li and ⁷Be (L1199). The odd-A ones — n (`nuc-0-1`),
¹H (`nuc-1-0`), ³H (`nuc-1-2`), ³He (`nuc-2-1`), ⁷Li (`nuc-3-4`), ⁷Be (`nuc-4-3`) — are
computed and written but **not scored**; ⁷Li/⁷Be define A-OM-1/A-OM-2.

## 6. Uncertainty (error model only; no parameter is fitted)

Element split as machine #0: calibration elements have sha256("Z=<Z>") mod 2 = 0.
unc = q68 of |r| over calibration-half scored nuclei, separately for proton-odd and
neutron-odd. Held-out coverage (|r| ≤ unc on the other half) is reported. Per value:
`in_fit: false` for all (no μ was used to set any value); `unc_calibrated: true` on
calibration-half cards whose own |r| entered the q68. Excluded (§5) cards are not used for
the q68.

## 7. Outputs

- `nuclear/theory/machines/odd_block_moment.py` (stdlib).
- [`nuclear/theory/results/odd-block-moment.md`](odd-block-moment.md), `odd-block-moment-residuals.csv`,
  optional `odd-block-moment-residuals.png`.
- `nuclear/cards/data/derived/odd-block-moment.json` (schema §7), property
  `magnetic_moment`, unit `mu_N`, label `derived`, assumptions
  A1, A8, A14 (J^π input), A17, A-OM-1…A-OM-5.

## 8. Gap-fills (ours)

- **A-OM-1** hub g_l = Z/A for every nucleus (from the two printed values only).
- **A-OM-2** t/h spin term reduced by the antiparallel hub to μ_p/μ_n (from the same two values).
- **A-OM-3** pure single-block coupling: 0⁺ blocks and cores carry no spin or orbital
  magnetisation of their own (core polarisation, exchange currents, deformation absent).
- **A-OM-4** measured J^π defines l; the theory's own J^π (A14) is not used.
- **A-OM-5** ¹¹Li: one of the three tritons carries the spin.
