# AMT-CORE-STATIC · a bounded, self-equilibrated, lossless core as a static state

2026-12-12 · follows [AMT-LOSS-CORE](AMT-LOSS-CORE.md) (Proposition 3(a) and its open item 1) · analytic and numerical, **OURS**, on
the R1 stress law with an arbitrary zero-loss closure above `y_b` · **Status: statements, candidates and check plan frozen in `c0a232c`; results below (22 checks, 21 pass, one frozen mark missed).** No physical campaign; nothing here is evidence about nature, wave speeds or AMT.

**Question.** AMT-LOSS-CORE left open a *bounded* core with `n≥y_b` throughout, bounded by a material surface where memory
jumps, with zero shear traction on that surface against a relaxed hydrostatic outside. Does one exist as a **static state with
imposed memory**, and what does it cost in labels, energy and formation?

## 1. The static problem

Flat space, `c=1`. **Outside** a bounded region `Ω` (smooth or piecewise smooth boundary `∂Ω`, outward normal `ν`): relaxed rest,
`s=1`, `Y=I`, `χ=0`, `S=½I` (`p=s²/2`). **Inside:** R1 stress `S = bI − μ dev B`, `b=p+μΦ`, `p=s²/2`, `μ=αs²`,
`Φ=(tr B−3)/2`, `B=s^{2/3}Fγ⁻¹Fᵀ` (`det B=1`, similar to `Y`), `F=∂x/∂ψ`, `s=det∇ψ`, static `u=U`, and a closure with `λ=0` at the
core's `n` so that `Q=0` and the imposed memory `γ` does not evolve ([AMT-LOSS-CORE](AMT-LOSS-CORE.md) family 𝔉). Unknowns: `s`,
`ψ`, `γ`. Conditions: **(E)** `div S=0` in `Ω`; **(T)** `Sν=½ν` on `∂Ω` (traction continuity: normal and shear); **(I)** `S` invertible to
`(s,B)` pointwise; **(L)** `s=det∇ψ` for a label map `ψ`, continuous across `∂Ω`, with the exterior relaxed (`det∇ψ=1`, `Y=I`).
Memory is a free internal field, so `γ` carries no equation: given `(s,B,F)` it is read off,

    γ = s^{2/3} Fᵀ B⁻¹ F ,     symmetric positive definite, det γ = s² det(F)² = 1 .

**Static imposed memory is not formation.** This problem asks only whether such a state is a stationary solution. How the
labels and memory arrive there from the unstrained start is a separate question (§5).

## 2. Exact consequences

**Lemma A (inversion).** Write `S=½I+εT` with `T` symmetric. Then `dev B = −dev S/(αs²)`, `n = |dev S|/(αs²)` (so `n≥y_b` iff the
deviatoric stress is nowhere small, given `s` bounded), and `tr B/3 = t` is the larger root of `t³−t n²/2+det(dev B)=1`. The mean
stress gives one scalar equation `s²(½+α·3(t−1)/2) = tr S/3` for `s`. For small `ε` it has a unique root near 1 (implicit function
theorem). To second order `s² ≈ 1 + 2ε tr T/3 − ε²|dev T|²/(2α)`.

**Lemma B (exact label budget; no assumption on the shape).** Static, bounded `Ω`, `div S=0`, `Sν=½ν` on `∂Ω`. Then
`∫_Ω S_ij dV = ½|Ω|δ_ij` (virial: `S_ij = ∂_k(S_ik x_j)`), so `∫_Ω(b−½)dV=0`, i.e. `∫(s²−1)=−2α∫s²Φ`. With the label excess
`N=∫_Ω(s−1)dV` and `(s²−1)/2=(s−1)+(s−1)²/2`:

    N = − α ∫ s²Φ dV − ½ ∫ (s−1)² dV  <  0   whenever Y ≠ I somewhere.

**A static zero-loss core with shear stress always carries a strict label deficit**, at least the stored shear energy
`E_el=α∫s²Φ` in these units. Integral compensation (`N=0`) is impossible. Consistent with SC1-RECURRENCE §4 ("a nontrivial
stationary mechanical candidate would need negative `N`"); that note excluded it by a kinematic argument that needs `Q=0⇒Σ=0`,
which fails on the zero-loss branch. (The infinite slab of AMT-LOSS-CORE K3 is not a counterexample: it has no bounded virial and
its `N` per area is positive.)

**Lemma C (label compatibility, conditional).** (i) Interior: for smooth `Ω`, `s>0` Hölder, and boundary data `g:∂Ω→∂Ω′`,
the Jacobian equation `det∇ψ=s`, `ψ|∂Ω=g` has a solution if and only if `∫_Ω s dV=|Ω′|` (Dacorogna–Moser). (ii) Exterior: with
`N<0` the exterior must be a **volume-preserving static label displacement** decaying like `ψ≈x(1+b/r³)^{1/3}`, `b=3N/(4π)` (far
field for any shape, to leading order), displacement `≈ b/(3r²)`. This is a difference between current position and reference label
position in a state with `u=U`; **it is not a velocity and nothing flows in the static state**; it exists for a given image `Ω′` of volume `|Ω|+N` by the same
theorem on the shell between `Ω` and a large sphere. Both (i) and (ii) are cited theorems, **not** re-proved or constructed
here. Tangential continuity of `ψ` on `∂Ω` makes `[∇ψ]=a⊗ν`; `s` may jump across `∂Ω`. For a boundary with edges the
Dacorogna–Moser regularity is not available (the solving field is only `W^{1,p}` near an edge in general), so compatibility is
**established only for a smooth boundary**.

## 3. Candidates

**A. Finite cylinder with axis** `R≤1`, `|z|≤L/2`, any `L`: in the physical frame, `T_RR=h(R)=1−R²`, `T_θθ=h+Rh′=1−3R²`, `T_zz=0`,
`T_Rz=0`. Equilibrium `h′+(h−T_θθ)/R=−2R+2R=0`; radial traction `T_RR(1)=0`; both end faces have `ν=±ẑ` and `Tν=(0,0,0)`. It is
smooth on the axis (`T=diag(1,1,0)` there). It is never isotropic: `dev T=0` needs `T_RR=T_θθ=T_zz`, but `T_zz=0` and
`T_RR=T_θθ` only at `R=0` where both are `1`. Edges at `R=1`, `z=±L/2` make `∂Ω` piecewise smooth, so §2 Lemma C(i) is not
available as stated. **Smooth variant:** rounding the ends breaks (T) with this field (`Tν=(hν_R,0,0)≠0` where `h≠0`), so it needs B.

**B. Torus of revolution** (no axis, smooth boundary): meridional section the disk `(R−R₀)²+z²≤a²`. Axisymmetric
self-equilibrated fields are generated by two potentials, `σ_RR=M`, `σ_Rz=Λ_z/R`, `σ_zz=−Λ_R/R`,
`σ_φφ=M+RM_R+Λ_zz`: equation 1 holds by the definition of `σ_φφ`, equation 2 `∂_R(Rσ_Rz)+R∂_zσ_zz=0` is `Λ_{Rz}=Λ_{zR}`. Traction-free on
the section boundary iff `Λ=0`, `Λ_ν=−κRν_R`, `M=κν_z²` there for a free function `κ`. Take `P=(R−R₀)²+z²−a²`,
`Λ=P·G`, `G=−κ₀R(R−R₀)/(2a²)+P·G₁`, `M=κ₀z²/a²+P·m`, with polynomial `G₁,m`: all fields are polynomial/rational, smooth on the
closed torus. At the boundary `T=κ t⊗t + σ_φφ φ⊗φ` with `κ=κ₀≠0`, so `dev T≠0` there; in the interior the zero set of `dev T` has
codimension 3 in a 2D section, so it is empty for generic parameters (checked, not proved).

**C. Why the simplest radial families fail (controls).** Spherical or `z`-invariant cylindrical-shell fields with `σ_RR=h(R)`,
`σ_θθ=h+Rh′`, `h(R₁)=h(R₂)=0`: by Rolle `h′(R*)=0`, so `T=h(R*)I` there (and `σ_zz=h` for the isotropic meridional plane) and
`dev T=0`, i.e. `n=0` inside the core, which AMT-LOSS-CORE Theorem 1 forbids. The finite cylinder A avoids this because `T_zz=0`
differs from `h`.

## 4. Entropy and energy

In the core `Q=0` by the closure; the interface is a material surface across which the transported memory jumps and there is no
memory diffusion, so no production there. The state stores `E_el=α∫s²Φ>0` of shear energy. **This does not establish metastability.** A static solution of the equations is
an equilibrium of the dynamics only if it is stable, which needs a perturbation analysis (linearized dynamics, or a second variation of
the energy at fixed labels and frozen memory) that was **not done**; the frozen state could be unstable to perturbations that grow
without leaving `n≥y_b`, and any perturbation that took part of the core below `y_b` would start relaxing. `E_el` is only the heat that
*would* be available if the closure were changed to let the core relax, an accounting statement about a hypothetical closure, with
`|N|≥E_el` showing the label deficit is at least that large. No temperature is assigned (`χ=0`); R1 has no thermal pressure.

## 5. Formation

The unstrained start has `Y=I`, `N=0` in every region. A final state with core deficit `N<0` and a displaced exterior requires a
transient with a net outward label **flux** (an actual flow with velocity, unlike the static displacement of §2) through large spheres totalling `|N|`, finite-time front motion in an infinite medium, and either a smooth path through
`0<n<y_b` (lossy: AMT-LOSS-CORE Prop. 4 gives a positive power bound in the smooth class) or a transformation front with
unconstrained production. Neither is supplied by R1. So a static core is a legitimate stationary solution of a hypothetical
closure; reaching it from the unstrained start is **not** shown and the recurrence theorem forbids a smooth lossless route.

## Preregistration · frozen before any executable check

Checker `shatter/amt_core_static_check.py` (nice, one thread, tosh, lane `amt-loss`, deterministic, no random search except the
named parameter grid for B). `α=1/137.035999084`, `τ=1`.

1. **M1 cylinder A.** For `L∈{0.1,1,10,100}` and amplitude 1: 4th-order finite-difference residual of `∂_R T_RR+(T_RR−T_θθ)/R` over `R∈[0.01,1]` below
   1e-8; `T_RR(1)=0`; face tractions exactly 0; `min_{R∈[0,1]}|dev T|>0.3`; the minimizing `R` reported; `dev T≠0` at the axis.
2. **M2 inversion, virial and budget on A**, `ε/α∈{0.25,0.5,1,2}`, `L=1`. Pointwise inversion of `S=½I+εT` on 400 Gauss nodes in `R`: forward
   residual below 1e-12; `B` positive definite, `det B=1` to 1e-12; `n_min` and `n_max` reported; `∫(b−½)dV` below 1e-12;
   `N` equals `−α∫s²Φ−½∫δ²` to 1e-10 relative and is negative; `N/(−ε²/(4α)·∫|dev T|²dV)→1` as `ε→0` with error `O(ε)` (error at `ε/α=0.25` below
   0.05); `E_el>0`, `E_el≤|N|`. Exterior static-displacement amplitude `b=3N/(4π)` and `N/|Ω|` reported.
3. **M3 torus B.** `R₀=2`, `a=1`, deterministic grid over `(κ₀,g₁,g₂,g₃,m₀)` (named in the code) for a set with `min|dev T|>0.05`
   on a 200×200 polar grid; if none is found the check **reports failure** (no tuning after the fact). For the chosen set:
   polynomial-exact equations 1 and 2 hold (finite-difference residual below 1e-6 relative); boundary traction on 720 points
   below 1e-12; same inversion, virial (3D Gauss quadrature, weight `2πR`) and budget checks as M2.
4. **M4 controls.** (i) `h=(1−r²)` radial field in a ball and `h=(R−R₁)(R₂−R)` in an annulus have an interior zero of `dev T` (Rolle).
   (ii) Cylinder field with `h(1)=0.2≠0` fails radial traction. (iii) A non-equilibrated field `T=diag(1−R²,1−R²,0)` has a nonzero virial
   residual and `N` fails the exact identity.
5. **M5 edges.** Report the edge angle (90°) and that `dev T` and `s` are continuous up to the edge in A; state that Lemma C(i) is
   unavailable there. For B the boundary is smooth.
6. **M6 limits.** Report that no `ψ` is constructed, that the exterior static label displacement has `b<0`, and the maximum `s−1` and `|s−1|` in A and B.

Any change after seeing results is a new version.

## Results · 2026-12-12 · tosh, lane `amt-loss`, nice, one thread

[Checker](shatter/amt_core_static_check.py), [receipt](shatter/amt_core_static.jsonl) (22 rows). **21 pass; one frozen mark was
missed and is reported, not moved:** M2's first-order estimate of `N` was required to be within 5% at `ε/α=0.25`; it is
within 5.8% there (errors `0.058, 0.113, 0.205, 0.332` at `ε/α=0.25, 0.5, 1, 2`, growing roughly linearly in `ε/α`, consistent
with the cubic `det D` term dropped from `s²≈…`). The estimate is not used anywhere; the exact identity is.

* **M1 finite cylinder (A).** Equilibrium residual `1.4×10⁻¹²`; `T_RR(1)=0`; both end faces traction-free for every `L` (the field is
  `z`-independent with `T_zz=T_Rz=0`); `min|dev T|=0.5345` at `R=√(2/7)`, `0.816` on the axis, so `dev T` never vanishes and
  `n≥y_b` can hold throughout: the Rolle obstruction of the radial families is avoided by `T_zz=0`.
* **M2 SC1 inversion and budget on A.** The stress inverts at all 400 nodes for `ε/α=0.25…2` (residual `<10⁻¹²`, `B` positive
  definite, `det B=1`), with strain `n∈[0.13,0.41]` to `[1.07,3.39]`. The virial integral of `b−½` is `10⁻¹⁶`.
  **`N=−α∫s²Φ−½∫(s−1)²` to 1e-10 and `N<0`:** `N/|Ω|=−3.6×10⁻⁴` at `ε/α=0.5`; `E_el=0.001125≤|N|=0.001130`.
  `s` ranges over `[0.99659, 1.00216]`. Exterior static-displacement amplitude `b=3N/4π=−2.7×10⁻⁴` (L=1).
* **M3 smooth torus (B).** `R₀=2`, `a=1`, deterministic grid; chosen `(g₁,g₂,g₃,m₀,m₁)=(0.5,0.3,0,−0.5,−0.2)`, `κ₀=1`, `min|dev T|=0.754`
  on a 61×120 polar grid. Both axisymmetric equilibrium equations hold (`4×10⁻¹³`), the boundary traction is `8×10⁻¹⁵` on 720
  points with tangential stress `≥0.5` there (so `dev T≠0` at the surface). SC1 inversion at 2 304 nodes, virial `10⁻¹⁶`, exact
  `N` identity, `N<0`: with `n_min=0.30`, `n_max=3.2`: `N/V=−3.3×10⁻³`, `E_el=0.1285≤|N|=0.1291`, `s∈[0.983,1.0024]`.
* **M4 controls.** The ball field `h=1−r²` has `dev T=0` at the center, the meridionally isotropic annulus at `R*=0.75` (Rolle);
  `h(1)=0.2` breaks radial traction; a non-equilibrated field has virial residual `3.8×10⁻³` and breaks the exact identity.
* **M5, M6.** Edges: A has 90° edges, so Lemma C(i) (smooth boundary) is unavailable there; B is smooth. No `ψ` constructed.

## What this establishes, and what it does not

* **Established (numerically, with exact algebraic identities):** bounded, localized, self-equilibrated stress fields exist that
  are traction-free against the relaxed hydrostatic outside, invert to a valid SC1 state (`s>0`, `B` positive definite,
  `det B=1`, `γ` defined by `γ=s^{2/3}FᵀB⁻¹F` for any `F` with `det F=1/s`), and keep the elastic strain `n` bounded away from zero
  **everywhere in the core, at the surface included**. Two examples: a finite cylinder of any length (sharp edges) and a torus of
  revolution (smooth). This closes AMT-LOSS-CORE's open item 1 **at the level of stress, inversion and budgets**.
* **Exact consequence:** `N=−α∫s²Φ−½∫(s−1)²<0`. Integral compensation never holds; the core carries a label deficit of at least its
  stored shear energy and the exterior must carry the matching static label displacement (no velocity involved). This was the part that could have killed the
  construction; it does not, because a label deficit is allowed by a decaying exterior displacement (conditional on Lemma C).
* **Label compatibility is conditional.** For the smooth torus the Jacobian equation and the exterior volume-preserving extension
  follow from cited theorems (Dacorogna–Moser) which I have not re-proved or constructed. For the cylinder it is unavailable at the edges.
* **Not shown:** formation from the unstrained start (§5: needs net label flux, a lossy smooth path or a transformation front);
  dynamic stability; that any physically motivated closure has `λ=0` for `n≥n_min`, or that the source supplies one (it does not;
  see [AMT-LOSS](AMT-LOSS.md)); that the rest of AMT survives with such a branch; anything about nature or wave speeds. Stability: not analysed (§4); `E_el` is accounting for a hypothetical relaxing closure, not a metastability statement.
* **Consequence for the recurrence result.** SC1-RECURRENCE's exclusion does not extend to a closure with a zero-loss branch: a
  static bounded core is a stationary solution there. The surviving question is formation and the existence of such a closure, not
  the existence of the state.

## Certification status (added after review)

* **Cylinder A: certified by hand.** All statements are elementary identities: `∂_RT_RR+(T_RR−T_θθ)/R=−2R+2R=0`, `T_RR(1)=0`,
  `T_zz=T_Rz=0` on the end faces, and `|dev T|²=2/3−(8/3)R²+(14/3)R⁴`, minimized at `R²=2/7` with exact value `2/7` (`|dev T|_min=√(2/7)=0.5345`,
  matching the run). The finite-difference and quadrature checks only confirm the algebra; the inversion existence for the
  tested amplitudes is numerical (root bracketing), not proved, and Lemma C is unavailable at the edges.
* **Torus B: numerical, not certified.** The potentials make both equilibrium equations and the traction condition polynomial
  identities (exact in exact arithmetic), but the parameter set was chosen by a deterministic grid, `min|dev T|=0.754` is a
  minimum over a 61×120 polar grid in floating point, the equilibrium and traction checks are finite-difference and floating-point
  residuals, the SC1 inversion was solved by bracketing at quadrature nodes and the budgets by Gauss quadrature. Nothing was done with
  interval or exact rational arithmetic, no Lipschitz bound closes the gaps between grid points, and the implicit-function radius for
  the inversion was not bounded. A certified version would need exact rational coefficients, an interval or Sturm-type proof that
  `|dev T|>0` on the closed section, a bound on the amplitude for which the inversion exists uniformly, and the smoothness hypotheses of
  Dacorogna–Moser (Hölder `s` on a smooth domain).
