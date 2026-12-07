# Questions for Binyamin

Posted 2026-12-06, grouped into 7 issues on lilalittle/asymmetric-tensor: Q1–3,10 → [#103](https://github.com/lilalittle/asymmetric-tensor/issues/103); Q4,5,15,16 → [#104](https://github.com/lilalittle/asymmetric-tensor/issues/104); Q6–9,12 → [#105](https://github.com/lilalittle/asymmetric-tensor/issues/105); Q21,11 → [#106](https://github.com/lilalittle/asymmetric-tensor/issues/106); Q14,17 → [#107](https://github.com/lilalittle/asymmetric-tensor/issues/107); Q13 → [#108](https://github.com/lilalittle/asymmetric-tensor/issues/108); Q18–20 → [#109](https://github.com/lilalittle/asymmetric-tensor/issues/109). Record answers in [assumptions](assumptions.md).

One issue per real ambiguity, for the coordinator to post on `lilalittle/asymmetric-tensor`.
Each maps to a [gap-fill assumption](assumptions.md). Line numbers are at `d2bda8d`. Paths are
relative to the upstream root: NG = `Nuclear Geometry/Nuclear Geometry.tex`,
CS = `Continuum Mechanics/Cheat Sheet - Condensed.tex`,
CM = `Cavitation Mechanics/Cavitation Mechanics.tex`, M0x = `Nuclear Geometry/trefoil_0x_*.py`.
All issues use the same closing paragraph.

---

## Q1 — Which document is authoritative when the monograph and the scripts differ? (A1)

This was ambiguous. The V3.4 monograph (NG, Dec 2026) reports A = 6–14 numbers that the
committed scripts (still V3.3 headers, e.g. M04 L5) do not produce, and CS/CM give different
values for some of the same quantities. It seems like you meant **the V3.4 monograph is
authoritative for nuclear physics, and the scripts show the method**, so that's what we're
going with. You might have meant the scripts are canonical, or that CM (the newest file)
overrides older text, or something else. Please clarify. For now we're going with NG; if
that's wrong we'll redo the affected work.

## Q2 — Should the static 3D trefoil geometries use the Part II couplings? (A2)

This was ambiguous. NG L155 freezes (G_S, C_FB) = (144.80, +41.61) with G_B ≡ 0 for all
A = 3–208. But M02 L46 (static cuts and scission paths), the only code that places trefoil
tubes in 3D for whole nuclei, still uses the Part I bank (265.97, 506.16, 21.82, +37.92). It
seems like you meant **Part II everywhere; M02 just hasn't been updated**, so that's what
we're going with: we'll recompute any M02 geometry with Part II before using it. You might
have meant the static geometries deliberately use Part I, or something else. Please clarify.
For now we're going with Part II; if that's wrong we'll redo the affected work.

## Q3 — Cavitation Mechanics vs the monograph: nucleon length, pitch, charge rule (A3)

This was ambiguous. CM gives L_p = 7.3809 fm, r_t,p = 0.125305 fm, r_E(p) = 0.84674 fm
(L1119), pitch b_n = 2/3, b_p = 1/3, charge from linking number Lk_n = −4.0 / Lk_p = −3.5
(L814, L996), Poisson ratio (3−2α)/(6+2α) (L800), and a deuteron r_d = 2.1750 fm,
P_D = 6.19% (L1126). NG gives L_p = 8.1195 fm, r_t,p = 0.12142 fm (L308–312), b = √2/3 and
√2/6 (L191, L229), Lk = −6 for both (L373), ν = (1−2α)/(2(1−α)) (L407), and
r_d = 2.208 fm, P_D = 5.04% (L861). It seems like you meant **CM is a lecture-level
derivation and NG's numbers are the current ones**, so that's what we're going with. You
might have meant CM supersedes NG (it is newer), or that b is normalised differently in CM,
or something else. Please clarify. For now we're going with NG; if that's wrong we'll redo the
affected work.

## Q4 — What pitch does a proton have inside a nucleus? (A4)

This was ambiguous. NG L740 says nucleons inside an A ≥ 2 pocket are squeezed onto the
universal cubic core b = √2/3, and M00 L48 / M03 L59 use that for both nucleons. M01 L57,
L668 and the M02 assemblies keep the free-proton pitch √2/6 for bound protons. It seems like
you meant **all bound nucleons are cubic (√2/3)**, so that's what we're going with. You might
have meant bound protons keep √2/6, or that the pitch varies continuously with local stress
Σ, or something else. Please clarify. For now we're going with √2/3 for A ≥ 2; if that's wrong
we'll redo the affected work.

## Q5 — If a bound proton is cubic, why does it keep its charge? (A5)

This was ambiguous. NG L513 ties charge to boundary shape: the centrosymmetric cubic trefoil
carries Q = 0, the tetrahedral one Q = +1. If bound protons become cubic (NG L740), shape alone
would make them neutral. Yet every nuclear calculation counts Z charges. It seems like you
meant **charge is a conserved flux label (NG Theorem L499–511) that survives the squeeze**,
so that's what we're going with. You might have meant the squeeze is partial and keeps the
inversion asymmetry, or something else. Please clarify. For now we're going with "Q is
conserved through the squeeze"; if that's wrong we'll redo the affected work.

## Q6 — Are the A trefoils in a nucleus linked, or just packed? (A6)

This was ambiguous. NG L634 says the nucleus is A *disjoint* toroidal cavities in the trefoil
class. The rotor picture describes meshing, notches and interleaving (L709, L724) but never a
linking number between nucleons. It seems like you meant **a nucleus is an unlinked
(split) union of A same-handed trefoils whose geometry is set by contact and wakes**, so
that's what we're going with. You might have meant neighbouring trefoils are linked inside a
block (giving each block a definite link type), or that handedness can differ between
nucleons, or something else. Please clarify. For now we're going with "unlinked, same-handed";
if that's wrong we'll redo the affected work.

## Q7 — The general rule for splitting (Z,N) into super-nucleons (A8)

This was ambiguous. NG names partitions for specific nuclei (L1351, L1385, Table
L1402–1412) but gives no rule. "Maximise α, then pair the rest, then one light block"
reproduces all of them except ¹¹Li, which you write as 3t ⊕ 2n (L1374–1380) where the rule
gives α ⊕ t ⊕ 2(2n). It seems like you meant **the maximise-α rule, with ¹¹Li special
because Z = 3**, so that's what we're going with (¹¹Li hard-coded to your partition). You
might have meant the 8-neutron frustration argument (L1377) applies to all neutron-rich nuclei,
or that the partition is whatever minimises the energy, or something else. Please clarify.
For now we're going with "maximise α"; if that's wrong we'll redo the affected work.

## Q8 — Which nuclei are anchor macro-cores? (A9)

This was ambiguous. NG L1351 lists eight anchors (⁴He … ²⁰⁸Pb), but Table L1412 says
"stepping-stone anchors (ΔA₀ ≤ 8) spanning A = 5–208". Between ⁵⁶Ni and ²⁰⁸Pb the list has
a 152-nucleon gap, and N_osc^min per anchor is not given. It seems like you meant **any 0⁺
even–even nucleus can serve as an anchor**, so that's what we're going with. You might have
meant only the eight listed, or all doubly-magic and N = Z nuclei, or something else. Please
clarify, and give N_osc^min if it is not plain oscillator filling. For now we're going with
"any 0⁺ even–even nucleus"; if that's wrong we'll redo the affected work.

## Q9 — Where is Module 05? (A10, A26)

This was ambiguous. NG cites `Module 05` for the super-nucleon Jacobi solver, the Hoyle
hand-off and the A = 16–208 ladder (L156, L1032, L1062). No such file exists at `d2bda8d`,
and no script loops over arbitrary (Z,N). It seems like you meant **Module 05 is planned but
not written yet**, so that's what we're going with: we'll implement the ladder Hamiltonian of
L1359–1360 ourselves and label it ours. You might have a private Module 05, or meant M04 to
cover it, or something else. Please clarify (and share it if it exists). For now we're going
with our own implementation; if that's wrong we'll redo the affected work.

## Q10 — Which block energies to use: α −28.243 or −25.951; t/h −8.117/−7.346 or −8.287/−7.419? (A11)

This was ambiguous. NG L863 gives ⁴He as −25.951 MeV (correlated Gaussians) and −28.243 MeV
(LOCV), and L934 uses −28.243 as the block's vacuum energy. L862 gives t/h −8.117/−7.346 MeV,
while the A = 7 calculation uses −8.287/−7.419 (L1199). It seems like you meant **−28.243 for
α and −8.117/−7.346 for standalone t/h**, so that's what we're going with. You might have meant
the in-basis values are the right block energies, or something else. Please clarify. For now
we're going with the standalone values; if that's wrong we'll redo the affected work.

## Q11 — Numerical values of the immersion response χ₁, χ₂ (A12)

This was ambiguous. NG eq. alpha_internal_eos (L952–955), and the 2N and 3N versions (L978,
L1008), say χ₁, χ₂ have "zero adjustable constants" and come from the four-fermion solver, but
no numbers or code path are given. It seems like you meant **we should extract them by
re-running the A ≤ 4 solver with Σ → Σ + Σ_ext**, so that's what we're going with, using
χ₁ = χ₂ = 0 until we have them. You might have values already, or meant another
extraction, or something else. Please clarify. For now we're going with zero; if that's wrong
we'll redo the affected work.

## Q12 — How to get the mean core stress Σ̄ for a nucleus other than ¹²C (A13)

This was ambiguous. Σ̄ sets Plebanski E2 screening and the effective charges (L1143–1145,
L1365), but only ¹²C's value (0.240, L1226) is given. It seems like you meant **Σ̄ is the
wake-model stress (L742) averaged over the nucleus**, so that's what we're going with (0.240 as
a placeholder until computed). You might have meant a universal value, or a density scaling,
or something else. Please clarify. For now we're going with the wake average; if that's wrong
we'll redo the affected work.

## Q13 — Level ordering within a shell for odd-A ground-state spins (A14)

This was ambiguous. The ladder fixes the shell (Saito rule) and the spin-orbit sign (particles
vs holes, L1362), but not which ℓ comes lowest inside a major shell (e.g. d5/2 vs s1/2 in the
sd shell). It seems like you meant **solve h_rel(μ±) (L1355) and read off the order**, so
that's what we're going with. We will not quote odd-A spins until that solver exists. You might
have meant a fixed ordering rule, or something else. Please clarify. For now we're going with
"from h_rel"; if that's wrong we'll redo the affected work.

## Q14 — Does the cleavage law range over all two-fragment splits? (A15)

This was ambiguous. S_weak (L1271) minimises over C₁ + C₂ = A, and the text speaks of seams
between pre-formed super-nucleons (L1269). It seems like you meant **all two-fragment
splits, including single nucleons, so S_weak > 0 is the particle-stability (drip-line)
condition**, so that's what we're going with. You might have meant seam splits only, or
something else. Please clarify. For now we're going with all splits; if that's wrong we'll
redo the affected work.

## Q15 — Forward or closure proton radius inside nuclear charge radii? (A16)

This was ambiguous. NG gives r_E(p) = 0.8195 fm forward (zero parameters, L605) and 0.8408 fm
from the free-boundary closure (L659, L674). In M01 the closure is an inverse solve to the
measured target: `run_sec11_inverse_pde_target` sets `re2_target_p = 0.84075 ** 2` (M01 L2476). The
scripts use 0.8195 inside nuclear radii (eq. 128, L822). It seems like you meant **0.8195 fm
in nuclear radii**, so that's what we're going with. You might have meant 0.8408 (the closure
value), or something else. Please clarify. For now we're going with 0.8195; if that's wrong
we'll redo the affected work.

## Q16 — Which nucleon moments feed nuclear moments, and the t/h block moments (A17)

This was ambiguous. NG gives three sets of nucleon moments (Table L550–568, L672–673). The t/h
block moments (L1003–1006) add your Δμ_IV to the *empirical* μ_p, μ_n. It seems like you meant
**the parameter-free ovalised values (+2.8192, −1.9260) for nucleons, with block moments built
the same way**, so that's what we're going with. Values that use the empirical moments are
labelled "fitted". You might have meant the empirical moments are intended inputs, or
something else. Please clarify. For now we're going with the ovalised values; if that's wrong
we'll redo the affected work.

## Q17 — α-decay recipe for heavy nuclei: inner radius, prefactor, barrier dressing (A18)

This was ambiguous. NG computes the ⁸Be width by WKB from R_in = 6.66 fm (L1204) and says heavy
α chains reduce to 1D L = 0 core ⊕ α tunnelling (L1388), but gives no rule for R_in, the
assault prefactor, or Σ_spec on the barrier for heavy cores. It seems like you meant
**Gamow's recipe: R_in at the outer turning point of the α–core potential, prefactor
v/(2R_in), bare Coulomb outside**, so that's what we're going with. You might have meant
another inner-radius rule (e.g. Saito seam contact), an anti-screened barrier, or something
else. Please clarify. For now we're going with Gamow's recipe; if that's wrong we'll redo the
affected work.

## Q18 — Reduced mass in hydrogen-like levels (A20)

This was ambiguous. CS writes E_n and E_bind(Z) with m_e (L4028–4032) but applies a
reduced-mass factor (1 + m_e/M_α)⁻¹ to helium (L4064). It seems like you meant **the same
reduced-mass factor applies to every one-electron ion**, so that's what we're going with. You
might have meant m_e exactly (the nucleus as an infinitely heavy drift source), or something
else. Please clarify. For now we're going with the reduced mass; if that's wrong we'll redo the
affected work.

## Q19 — Finite nuclear size and Lamb shift in atomic levels (A22)

This was ambiguous. The atomic formulas (CS L4028–4039; CM L1130–1140) have no finite-size,
QED or hyperfine terms. NG L592 treats hydrogen's 21-cm structure as field-null geometry only.
It seems like you meant **these effects are outside the current theory**, so that's what we're
going with: we report the residual against experiment as the theory's error. You might have
an intended continuum mechanism for them (e.g. through r_E or the wake), or something else.
Please clarify. For now we're omitting them; if that's wrong we'll redo the affected work.

## Q20 — Does the two-vortex shell formula hold for every Z? (A24)

This was ambiguous. CS derives V_He = [(Z − I₀)² + I₁²/(2I₀)] α² V_τ with Z-independent
I₀ = 5/16, I₁ = 3/16 (L4044–4054) but evaluates only Z = 2. It seems like you meant **it
applies to every helium-like ion**, so that's what we're going with. You might have meant it
for neutral helium only, or something else. Please clarify. For now we're going with all Z;
if that's wrong we'll redo the affected work.

## Q21 — The α–α potential curve and many-α geometry (A27, A28, A29)

This was ambiguous. For n α blocks we need V_αα(R) as a curve, a rule for combining pairs, and
a placement rule. NG gives four points of V_BO(R) (L1204), spectator dressing and 3B/4B terms
(L958–962, L1110), and "12-sphere kissing … around one central B_α" (L1383). It seems like
you meant **pairwise V_BO, undressed at first order, with α centres close-packed (FCC)
around a central α**, so that's what we're going with: piecewise-linear V_BO through your four
points, FCC central-shell packing at 4.20 fm, no zero-point energy. Could you publish the
V_BO(R) table from M04 `run_section20_covariant_closure`? You might have meant HCP or
non-lattice packings, spectator-dressed pairs, or something else. Please clarify. For now
we're going with the above; if that's wrong we'll redo the affected work.

---

Not raised as questions (no ambiguity, or bookkeeping only): A7, A19, A21, A23, A25, A30.
