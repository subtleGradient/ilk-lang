# Gap loop, lap 1: theory-change proposals (drafts, **not applied**)

Each proposal is a **labelled theory change of this project ("ours")**, not Binyamin's, unless a
line says a piece is published. They come from the dev ledger ([lap1-ledger.md](lap1-ledger.md))
and the hypotheses in [lap1.md](lap1.md). None was run. Each lists its price (free numbers added,
and what it touches), its limits, its second observable, and a **forecast**: a quantity nobody has
measured yet, to be committed with a timestamp when the change is applied. Upstream pins are
`01ada1f` (vendored; NG line numbers below are from that copy) and `d2bda8d` (M03, block-bond,
odd-block).

Review order follows [README rule 4](README.md): published-theory substitutions with zero added
numbers first, then gap-fills of ours with zero added numbers, then anything with a free scale.

---

## T1-A · Pair immersion from the author's own pair solver, replacing our convex fit (cluster A)

**Change.** In block-bond v2, the non-α block immersion is our gap-fill A-BB2-5
([`block_bond_v2.py`](../theory/machines/block_bond_v2.py) L14–16, L165–201):
S_X(Λ̃) = χ₁Λ̃ − ½χ₂Λ̃², with χ fitted to NG's seam energies, which gives χ₂ < 0 (convex). Replace
it by the binding that the theory's own Sturm–Liouville pair solver gives at the same ambient
compliance:

  S_2n(Σ) = −[E_2n(Σ) − E_2n(0)],  S_2p(Σ) = −[E_2p(Σ) − E_2p(0)],  S_d(Σ) = −[E_d(Σ) − E_d(0)]

with E from M05 `singlet_pair_eos` / `quasideuteron_eos` (M05 L354–437; NG
eq. `b2n_borromean_eos`, L981), **evaluated at converged box size** (lap-1 numerical fix N2). The
2n, t and h blocks no longer borrow n's fitted shape. t/h would use the A = 3 response the author
quotes on #106, but no pushed code produces it, so t/h keep A-BB2-5 until code exists.

- **Motivation (continuum picture).** Immersion is the response of a sealed block to the ambient
  compliance wake. The author computes that response directly from the block's own boundary
  problem. Our convex polynomial was a three-point fit extrapolated about 2× beyond its data,
  and it was never part of the published theory.
- **Limits.** Σ → 0: S → 0 (free pair; 2n unbound, d at −2.23 MeV). High density: E_2n is −2.35 MeV
  at Σ = 0.75 against our fit's ~45 MeV at bulk Λ̃. The solver has not been checked past Σ ≈ 1.1, the
  bulk value; evaluating it there is part of the change. A → 1: not applicable (no block).
- **Price.** 0 free numbers. It swaps a gap-fill of ours for published equations. σ_c = 0.12 (A-BB2-4)
  stays ours.
- **Expected direction.** It removes the +40.6 MeV per unit I²A slope; whether it overshoots into
  underbinding is unknown. It does not touch the α–α collapse (T1-B).
- **Second observable.** S_2n and the neutron drip line, then radii, because the optimiser's
  dineutron interleaving changes.
- **Forecast to register.** The last bound even-N isotope (two-neutron drip line) for Z = 10 and 12,
  beyond the measured edge (lockbox cards are not consulted).

## T1-B · Exclusion and many-α terms for the α sector (cluster B)

Three changes with separate labels. Test each alone, then in combination
([gates note](../decision-records/calculator-planning-gates.md) §"Scope of revisions").

**T1-B1 · Saito seam projector in V_BO (published, unimplemented).** NG L961
(`eq:saito_alpha_alpha_seam`) removes relative 0s and 0p from α–α motion, "enforcing 2n_r + L ≥ 4".
V_BO(R) as used by alpha-gas and block-bond v2 has no projector (alpha-gas A-AG-8: soft core at
+10.1 MeV). The two readings named in the gates note (projector removes 0s, 0p only, or every
2n_r + L < 4 state) are both kept. Use whichever the
[α-projector task](../../.tasks/task-nuclear-calc-three-cluster-projector.md) establishes, never a
tuned mix. Price: 0 numbers, published. Limits: R → ∞ projector → 1; R → 0 forbids α-α overlap,
which removes the block-bond collapse in 373 nuclides.

**T1-B2 · #106 Pauli floor (published in a reply, not in pinned code).** ΔK = +4·max(0, N_α − 4)
on the α-gas hyperspherical channels (author, #106). Price: 0 numbers. It touches the published
theory only as relayed in the reply, so record it as "author statement, unverified in code".
Limits: N_α ≤ 4 unchanged (¹²C calibration and ¹⁶O untouched). It grows linearly with N_α.

**T1-B3 · Spectator-dressed α–α interaction (ours).** NG L955–960 writes
V_αα(R; Σ_spec,IJ) with Σ_spec = ½[Σ_ext(R_I) + Σ_ext(R_J)] − Σ_αα(R_IJ), but gives no numbers
for the nuclear part. Ours: V^nuc_αα(R; Σ_spec) = V^nuc_αα(R)·(1 + Σ_spec)^(−κ), as a smooth bounded
response to local strain, with one free exponent κ. Low density: Σ_spec → 0 recovers V_BO. High
density: it weakens attraction as Σ_spec grows. κ is **fitted**, so this goes last and must win on
holdout gain per number.

- **Motivation.** Three calculators agree in sign. α-gas sinks below the nα threshold for n ≥ 5 (dev
  mean −3.36 MeV vs Yamada–Schuck −1.85). The M05 cores overbind more with N_α (+18.8 MeV mean). The
  BB2-0 α-conjugates overbind by about 3 MeV per α past ⁴⁰Ca. Pairwise attraction grows as n(n−1)/2
  with nothing to stop it.
- **Second observable.** B1/B2 aimed at the nα 0⁺ energies are checked on the α-conjugate binding and
  the rotor E(2⁺) (the moment of inertia follows the α spacing). B3 aimed at binding is checked on
  the 0⁺ gas energies.
- **Forecast to register.** The ²⁸Si 7α 0⁺ condensate-analogue energy above the 7α threshold. No
  candidate has been found (alpha-gas.md §5, searched 2026-12-07). The ³²S 8α analogue likewise.

## T1-C · A = 3 wavefunctions: LOCV-healed blocks (cluster C)

**Change.** Replace the M03 V3.3 pre-LOCV correlated-Gaussian ground states (`d2bda8d`, M03
L888–954; E = −8.117 / −7.346 MeV) with the LOCV-healed V3.4 A = 3 blocks the author calls
authoritative (#103: −8.287 / −7.419 MeV).

- **Status.** Published, but the wavefunctions are not exported at either pin. Applying it needs an
  upstream export and a **new preregistration**: the trinucleon-ff prereg forbids rescoring a changed
  operator (FINAL.md).
- **Motivation.** The dev card ³H is too extended: slope radius +0.118 fm, point-proton rms 1.757
  against AV18+UX 1.613 fm, and F(q) under the data at every q (median 23.9% against Argonne
  2.9%). M03 underbinds by 0.37 MeV against −8.482 MeV measured. A shallower bound state is a
  more extended one. LOCV healing is the author's correction in exactly that direction (deeper).
- **Lap-1 numerical result.** The basis check (N3, [lap1.md](lap1.md)) shows whether a variational
  basis limit could be the cause instead.
- **Limits.** A → 1 is not applicable. A = 2: LOCV must keep the deuteron at −2.231 MeV (M05
  checks line). Large A: the α block is already LOCV (−28.243), so only t/h change.
- **Price.** 0 free numbers. Published theory.
- **Second observable.** The A = 3 binding is the target; the ³H F(q) shape is the second
  observable. Then ⁷Li/⁷Be radii (α ⊕ t/h, NG L1199), which reuse the t/h blocks.
- **Forecast to register.** The ³H point-neutron rms radius. Electron scattering does not measure it
  directly, and we know of no model-independent measurement.

## T1-D · Odd-A moments: odd nucleon outside the nearest anchor, two-body orbital g (cluster D)

**Change.** The odd-block machine uses A8's partition (odd proton carried by a t block when N > Z)
and a whole-nucleus hub g_l = Z/A ([`odd_block_moment.py`](../theory/machines/odd_block_moment.py)
L147; NG L1199 "antiparallel hub g_l = 3/7, 4/7"). Replace both:

1. The odd block is a **bare nucleon** outside the nearest 0⁺ anchor core, as in the author's
   #105 rule "nearest 0⁺ anchor ⊕ particles / ⊖ holes".
2. The orbital g-factor is that of two-body relative motion between the block b and the core c:
   g_l = (Z_b A_c² + Z_c A_b²) / (A_b A_c A).

- **Limits.** Odd proton, A → ∞: g_l → 1. Odd neutron: g_l → Z_c/(A_c A) → 0. ⁷Li (t + α): 34/84
  = 0.405 against NG's 3/7 = 0.429. The ⁷Li moment moves by about −0.02 μ_N, which the change must
  report, since NG reproduces ⁷Li with 3/7.
- **Motivation.** The whole dev loss is the J = l−½ branch: 2.55 μ_N against free Schmidt 1.10.
  With an l−½ orbit, a g_l near ½ is pushed the wrong way for both species. The orbital current is
  carried by the relative motion of the odd charge, not by the whole nucleus.
- **Price.** 0 free numbers. Part (1) is the published #105 rule applied to moments (ours to apply);
  part (2) is the standard two-body formula (ours to adopt). Neither is in NG. **Caveat:** for a
  bare nucleon this reduces to near-free Schmidt (dev 1.43 μ_N overall). It is a repair toward the
  conventional answer, not new theory. Quenching the spin term (as NG writes for d at L995) would
  add at least one number and is a separate proposal.
- **Second observable.** Odd-A quadrupole moments with the same core/orbit assignment (593 measured
  quadrupole-moment rows in the layer), then ⁷Li/⁷Be M1 widths (NG L1199).
- **Forecast to register.** μ for odd-A ground states that have a firm J^π but no measured μ (about
  660 cards in the derived file). Pick the ones beyond the measured edge, timestamped at
  application.

---

## Unranked (logged, not proposed this lap)

- **Rigid-rotor E(2⁺) too low by ×2.8 (dev mean ln −1.02).** A rigid moment of inertia for point α's
  is the textbook upper bound. Any fix (irrotational flow fraction) adds a number. Wait for T1-B,
  which changes the α spacing.
- **M05 single-hole energies in ¹⁶O about 5 MeV too shallow** (15N, 15O holes −5.2, −5.0 MeV). This is
  a compressed spin-orbit gap. #108 already flags the inverted 1s½/0d5/2 in ¹⁷O, which we see in dev
  (17O* 1s½ −0.87 MeV off, levels in the wrong order). It needs the anchor-Slater route, not a
  patch.
- **H-like IE.** The comparator is QED theory, and the author excludes QED (#109). This is a scope gap
  (README rule 3). The optional finite-size term from the theory's own r_E is a 0-number published
  option. It is worth only the Z ≥ 50 tail, where finite size is below the QED term.
