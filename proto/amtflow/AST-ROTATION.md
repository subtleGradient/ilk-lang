# AST-ROTATION · does spin raise tensor components the way length contraction would?

**Recovery verdict: the local proper spacing grows at fixed lab radius;
elastic stress depends on memory and radial adjustment.** The frozen
100× amplification and inferred speed scale fail. See [the corrected
answer and receipts](#recovery-results). The original proposal and
scores below are preserved as frozen, including superseded claims.

2026-12-12 · Tom's question · analytic and numerical, **OURS**, on the SC-1/R1 continuum ([SC1-RELAX](SC1-RELAX.md)) and the pinned AMT
source · **Status: statements and check plan frozen; results added below after the run.** Spin is imposed here as a **test input** to
read the law's response, never as a discovery; nothing is evidence about nature.

**Question.** Instead of a swirl speed `ωr` passing `c` (say `1.2c`), does adding angular momentum increase tensor components as
Lorentz length contraction would? Derive the local proper metric and elastic strain of initially unstressed material that is spun up;
compare uniform with differential rotation and spin-up histories including R1 memory; separate physical from coordinate effects.

## 1. What the pinned source says (and does not)

Pinned Preprint `03763ae` (PP), Lean v6.1 `34f36f4` (L6), Cavitation Mechanics `47f8eb0` (CM); blob IDs verified by the check.

* **Lorentz contraction as an "active thermodynamic response"** (PP [§10.2](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1424)):
  with Bernoulli `P_static=P_c−P_dyn`, `P_dyn=½ρv_rel²`, the temporal diagonal is `−(1−v²/c²)` and the spatial diagonals `1/α_s²`
  diverge as `v→c`. L6 theorem 67 ([3878](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L3878))
  **assumes** the Bernoulli relation and `P_dyn` as hypotheses, so it is algebra on those definitions, not a derivation from a
  relativistic fluid. For swirl, CM [193–198](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L193)
  put the shear velocity in with weight `1/α`: `α_s²=1−Ma²−u_mat²/v_s²`, `v_s=√α c≈0.085c`. In the source the swirl limit is
  `v_s`, far below `c`; `α_s→0` there is cavitation, not superluminal motion.
* **Rotation as a frame change** (PP [§10.3](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1439);
  L6 theorem 68, [3893](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L3893)): the azimuthal map
  `dφ=dφ′+ωdt′`, `Λ^φ_0=ω`, leaks vorticity `U_{φβ}` into `U′_{0i}` as "Coriolis and centrifugal strain". The Lean statement is a
  bilinear identity; the map is first order in `ω` and carries no `ω²r²` or Lorentz factor. The text calls these apparent fields that
  vanish in the resting frame, i.e. **coordinate effects**.
* **Absent:** the source has no Ehrenfest, Born-rigidity, proper-circumference or rotating-body elasticity argument, no spin-up
  history, and no memory of the unstressed state in a rotating body (grep for Ehrenfest/Born rigid/centrifug finds only the pressure
  language of CM 229). So the question is answered here from the R1 law, not from the source.

## 2. Kinematics (exact)

Cylindrical `(t,r,φ,z)`, metric `diag(−1,1,r²,1)`, `u=Γ(1,0,ω,0)`, `Γ=(1−ω²r²)^{−1/2}`, `v=ωr`, orthonormal comoving triad
`e_r̂=∂_r`, `e_φ̂=Γ(v∂_t+r⁻¹∂_φ)`, `e_ẑ=∂_z`.

**Rigid rotation (`ω` constant).** Labels `ψ=(r,φ−ωt,z)`; `h^{φ′φ′}=r⁻²−ω²=1/(Γ²r²)`, so the **proper body metric per unit label
angle is `Γ²r²`** (proper circumference `2πΓr`, radius and height unchanged), and the proper `(r,φ)` surface has Gaussian curvature
`K=−(rΓ)″/(rΓ)=−3ω²Γ⁴<0`. `ξ=∂_t+ω∂_φ` is Killing, labels are comoving, so `L_ξh=0`: `Dh=DC=0`, shear and expansion vanish
(Born rigid), vorticity magnitude is `Γ²ω`.

**Differential rotation `ω(r)`.** Labels `φ−ω(r)t` give `dψ^φ=(−ω,−ω′t,1,0)`, `h` and `C` grow with `t`. Exactly
`σ_{r̂φ̂}=½Γ²rω′`, `θ=0`, other `σ_{ab}=0`. (Derivation: `σ_{r̂φ̂}=½[e_φ^ν∇_ru_ν+e_φ^ν∇_νu_r]`, with `∇_ru_φ=(Γω)′r²+rΓω`,
`∇_φu_r=−rΓω`, `∇_ru_t=−Γ′`; the terms combine to `Γ²rω′`.)

**Spin-up at fixed radius, uniform `ω(t)`** (labels do not move radially, `u=Γ(1,0,ω(t),0)`). Then `C` changes only through the
tangential stretch `Γ`: the proper tangential spacing per label is `Γ` times the reference, `λ=(1,Γ,1)`, `s=1/Γ`, and
`θ=∂_tΓ=Γ³ωω̇r²>0` for spin-up, `σ_{ab}=diag(−θ/3,2θ/3,−θ/3)` in `(r̂,φ̂,ẑ)`. By Herglotz–Noether, rigid motions of an extended body are
only uniform rotation (and irrotational ones), so **no spin-up of an extended body is Born rigid**: shear and expansion are
unavoidable.

## 3. Consequences for R1

Notation: `Y=γ⁻¹C`, `C=s^{2/3}F^TF` (unimodular), `B=s^{2/3}Fγ⁻¹Fᵀ`, `n²=tr[(dev B)²]`, `S=bI−μdev B`, `b=s²/2+αs²Φ`,
`μ=αs²`, `e=ms+b`.

**P1 relaxed rigid rotation.** Because `DC=0` the memory ODE `τDγ=C−(trY/3)γ` has the exact stationary solution `γ=C`, `Y=I`,
`Q=0`: **a rigidly rotating relaxed R1 medium carries no elastic strain at all**, whatever `Γ` is; the increase of `g_φφ` is a property of
the label geometry, not of stress. It is in radial equilibrium iff `dp/dr=(e+p)Γ²ω²r`. With `p=s²/2`, `e=ms+s²/2` this gives
`ds/dr=(m+s)Γ²ω²r`, i.e. exactly

    m + s(r) = (m + s₀) Γ(r),     p increases outward,  Δp ≈ s₀(m+s₀) v²/2  (>0).

The same equation follows from `T^{μν}=eu^μu^ν+Sₐ_b e_a e_b` with `S=pI`: `S_rr′+(S_rr−Γ²S_φφ)/r=Γ²ω²r e`.

**P2 spin-up with frozen memory, fixed radius (a prescribed-kinematics model, not an equilibrium).** Memory `γ=I` (unstressed), `λ=(1,Γ,1)`:

    Y = B = diag(Γ^{−2/3}, Γ^{4/3}, Γ^{−2/3}),   s=1/Γ,   Δp=(Γ^{−2}−1)/2<0.

Signed: **tensile hoop strain** `Y_φφ>1`, `Y_rr,Y_zz<1`, `σ′_φφ−σ′_rr>0`, and a **pressure drop**; for small `v`, `Y≈I+v²diag(−1/3,2/3,−1/3)` and `n≈√(2/3)·v²`
(the check reports exact values). This is the "tensor components grow like length contraction" reading, and it is a **kinematic stretch of
the proper metric relative to the reference, seen as strain only because memory is frozen**.

**P2 vs P1 have opposite pressure signs** because they differ in radial positions: the force-balanced relaxed state crowds material outward
(`s` rises with `r`), the fixed-radius state has stretched it (`s=1/Γ<1`). Only one of them satisfies radial balance.

**P3 histories.** With memory and a ramp, hold and ramp-down of `v(t)` at fixed radius, `C(t)` follows `Γ(t)` and `γ(t)` lags: the hoop
tension rises during spin-up (never above the frozen value), decays during the hold on `τ`, heat `s(χ−χ₀)>0` accumulates, and after spin-down
the memory is still stretched, so **`Y_φφ<1`: a signed hoop compression**, which relaxes. Slow ramps (`T_ramp≫τ`) keep `Y≈I` throughout and leave
no residual.

**P4 differential rotation (steady).** `σ_{r̂φ̂}=½Γ²rω′` is a nonzero steady shear rate, so memory cannot be relaxed: R1 reaches a steady
state with signed shear stress `σ′_{r̂φ̂}` of the sign of `ω′` (`≈μτΓ²rω′` at small `τΓ²rω′`), a **positive first normal stress difference**
`σ′_φφ−σ′_rr>0` (tension along streamlines), and `Q>0` (viscous heating `≈μτ(Γ²rω′)²`): differential rotation of an R1 medium always dissipates,
rigid rotation never does. (This is the AMT-LOSS statement again: shear-free motion is the only lossless one.)

**P5 scale.** The force-balanced response of an elastic body is set by `ρv²/μ=(m+1)v²/α` (inertia `ρ=e+p=m+1` at rest, shear modulus `μ=α`,
bulk modulus `s²=1`), against the Ehrenfest stretch `Γ−1≈v²/2`. So the centrifugal elastic strain exceeds the length-contraction one by
about `2(m+1)/α·O(1)≈10²–10³`, and reaches order one at `v~v_s=√α c`, long before `c`. The check evaluates the linear plane-strain Lamé
solution with these moduli as an **order-of-magnitude** comparison (linear, not relativistic, free-surface cylinder, not SC-1's frozen
branch).

## 4. Physical versus coordinate

| Quantity | Nature |
|---|---|
| `g_φφ=Γ²r²` per label angle, proper circumference, `K=−3ω²Γ⁴`, `Λ^φ_0=ω` leakage into `U′_{0i}` | **Frame/geometry.** Exists in a relaxed medium with `Y=I`; no stress. |
| Elastic strain `Y`, shear stress `σ′`, `n` | **Physical, history-dependent:** needs memory that disagrees with `C` (spin-up faster than `τ`, differential rotation). |
| `s`, `p`, `e` | **Physical:** equilibrium fixes their radial profile (P1); the fixed-radius value (P2) is not equilibrium. |
| Heat `χ` | **Physical, irreversible:** only when memory lags (P3, P4). |
| AMT `U_ii=1/α_s²` growth | Source definition via Bernoulli (not derived here); in SC-1 the corresponding physical quantities are `s,p,Y`. |

## 5. Answer to the question (conditional on the above)

1. At fixed radius the *proper* tangential metric does grow like `Γ²`, and with frozen memory that is a tensile hoop strain and a pressure drop
   (P2). That is the length-contraction picture and it is the Ehrenfest strain.
2. It is **not** forced. A relaxed rigid rotation has the same `Γ²r²` geometry and **zero elastic strain** (P1); the pressure then *rises*
   outward. The strain appears only if the medium cannot relax (spin-up faster than `τ`, P3) or cannot be rigid (differential rotation, P4).
3. Whether it saturates the swirl speed below `c` is a property of the elastic response (P5, scale `v_s`), not of kinematics.

## Limits

Fixed-radius kinematics (P2, P3) is prescribed, not force-balanced; the elastic equilibrium of a finite spinning body needs boundary data
that SC-1 does not supply (vacuum is `s→0`); P5 is a linear estimate; the Lean/TeX lines are source statements, not a test of
nature; no dynamics of how torque is applied; no stability analysis; plane `z`-invariant only.

## Preregistration · frozen before any executable check

Checker `shatter/ast_rotation_check.py` (nice, one thread, tosh, lane `amt-rotation`, deterministic). Pass marks:

1. **T1 source.** Blob IDs of PP and L6 equal `03763aeb…` and `34f36f42…`; PP contains "Lorentz contraction as an active thermodynamic
   response" and the azimuthal map `d\phi = d\phi' + \omega dt'`; L6 contains `active_kinematic_contraction` and `rotational_covariance_leakage`; none of PP, CM, L6
   contains "Ehrenfest" or "Born rigid" (case-insensitive).
2. **T2 kinematics** (general covariant derivative by 4th-order finite differences, Christoffels of the polar metric). Rigid `ω`
   const at `(ω,r)∈{(.3,1),(.6,1),(.8,1)}`: `|σ|,|θ|<1e-9`, vorticity magnitude `=Γ²ω` to 1e-8, `h^{φ′φ′}` inverse `=Γ²r²` to 1e-12,
   `K=−3ω²Γ⁴` to 1e-6. Differential `ω=.3(1+.3r)` at `r∈{.5,1,1.5}`: `σ_{r̂φ̂}=½Γ²rω′` to 1e-8 and `θ,` other `σ_{ab}` `<1e-9`.
   Spin-up `ω(t)=.3+.2t` at `t=.5`, `r=1`: `θ=Γ³ωω̇r²` and `σ=diag(−θ/3,2θ/3,−θ/3)` to 1e-8, `s=1/Γ` consistent with `Ds/s=−θ` to 1e-8.
3. **T3 relaxed rigid rotation.** For `m∈{½,1}`, `s₀∈{.8,1,1.3}`, `v∈{.1,.5,.9}`: `m+s=(m+s₀)Γ` satisfies both radial forms of equilibrium to
   1e-9; `p` strictly increases in `r`; Newtonian limit `(dp/dr)/(ρω²r)→1` with error `<v²` at `v=.1`; with constant `C` the memory ODE has `γ=C` stationary
   and `Q=0` to 1e-14. Control: dropping `Γ²` from the hoop term leaves a residual `>1e-3` at `v=.9`.
4. **T4 frozen fixed-radius.** `Y` equals `diag(Γ^{−2/3},Γ^{4/3},Γ^{−2/3})` to 1e-12 for `v∈{.3,.6,.9}`; signs as in P2; `s=1/Γ`; `Δp<0`.
   Control: `Δp` of the force-balanced state (T3, `s₀=1`) is `>0` at the same `v`.
5. **T5 histories** (R1 ODE, `τ=1`, `α=1/137.035999084`, `v_f∈{.3,.6,.9}`, ramp `T_r∈{.01,1,50}`, hold 5, ramp-down same, smoothstep). Hoop
   `dev B_φφ`: peak during spin-up `≤` frozen value `+1e-9`; decays over the hold; **negative just after spin-down**; `|`residual`|` for `T_r=.01` exceeds
   `10×` that for `T_r=50`; heat `>0`; `Y→I` to 1e-9 after 60 more `τ`.
6. **T6 steady differential rotation.** Simple shear `κτ∈{.05,.2,1,3}` (x flow, y gradient): `B` converges (change per `τ` `<1e-8`); `B_xy` has the sign of `κ`
   (both signs tested); `B_xx−B_yy>0`; `Q>0`; at `κτ=.05`, `B_xy/(κτ)` within 5% of 1 and `Q/(μτκ²)` within 5% of 1.
7. **T7 scale.** Linear plane-strain rotating cylinder, `K=1`, `G=α`, `ρ=m+1`: rim `n_el/(Γ−1)>100` for `v∈{.01,.03,.08}` and both `m`;
   report values and `1/α`.
8. **T8 controls.** An instantly relaxing memory gives `Y=I` and zero strain at every `v`; swapping the sign of `σ_{r̂φ̂}` flips `B_xy` and not `N1`.

Any change after seeing results is a new version. No claim about nature, wave speeds, or that AMT's tensor reading is right or wrong.

## Recovery R2 · supplementary freeze

Keep `e3eb496` above and the inherited checker blob
`4a2923eade9746a026afc506cd7ada5a9caeea33` intact, including failures.
The following is a separate audit after inspecting that implementation,
not replacement scores. Use isolated `amt-rotation-recovery` on tosh,
one thread, nice 15. Re-evaluate T2 curvature and T3 derivatives at
two finer steps (`0.0002,0.0001` for curvature, `0.00005,0.000025`
for pressure), original absolute tolerances. Retain the literal T3
Newtonian comparison. Check T4 at all speeds. Repeat T5 with a scalar
log memory, proper heat per label, both proper and lab ramp clocks,
split at drive joins, require successful integration and original
signs, bounds and ratios. Check T6 by independent steady algebra and
both signs. Score T7 at the rim and separately derive the relativistic
small-speed coefficient with finite bulk modulus; check its traction
and radial residual to 1e-12. Test the source's volume premises
against the local volume Jacobian. Only prescribed local identities
and ODEs. No physical evolution.

## Recovery results

**Five original failures retained.** [Inherited checker](shatter/ast_rotation_check.py)
→ [original receipt](shatter/ast_rotation.jsonl), exit 1. [R2 checker](shatter/ast_rotation_recovery.py)
→ [supplementary receipt](shatter/ast_rotation_recovery.jsonl), 41 true,
seven false rows (one Newtonian comparison and six rim cases).
R2 prints individual verdicts; process completion is not a pass.
Freeze `e3eb496`, supplementary freeze `9ab61c5`. Tosh, private
`/tmp/amt-rotation-recovery.TFhzD4hu` with repo-relative source paths,
NumPy 2.5.5, SciPy 1.18.1. For each checker use `nice -n 15` with
`OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS`, `VECLIB_MAXIMUM_THREADS`,
`MKL_NUM_THREADS` all 1, `~/ilk-lanes/.venv-ref/bin/python3 -B` and
the checker path. The first writes beside itself; capture stdout as
JSONL for the second. No continuum run.

| Frozen test | Verdict and scope |
|---|---|
| T1 | Pass for the specified strings and hashes. A word search is not proof that the source lacks related claims. See PP 2292 below. |
| T2 | Two failures at ω=.6,.8: nested differences with step .01 miss curvature by 1.89e−6 and 5.38e−4. Other observables pass. Both finer R2 stencils pass, worst curvature error 1.65e−8. |
| T3 | Two failures. Worst radial residual 2.83e−6 at step .001, ≤1.22e−10 at both R2 steps. But with local `ρ=e+p`, relative Newtonian error is **exactly** `Γ²−1=v²/(1−v²)>v²`, .010101 at .1. The limit holds, the cutoff fails. Monotonicity, relaxed memory and omitted-boost control pass. |
| T4 | Pass. Original pressure control only at .9; R2 checks all three. Frozen `n=.07825,.39579,2.00111`. These are prescribed local states, not certified admissible evolutions. |
| T5 | Sign and relaxation tests pass. Original positive accumulator was not physical heat. R2 confirms corrected signs and bounds for 18 histories. |
| T6, T8 | Pass, including sign reversal in T6. R2 steady tensor errors below 1e−13. T8's instant reset is an algebraic comparison, not R1 at τ=0. |
| T7 | Fails even for the original maximum (1.21–1.63). R2 actual rim 1.045–1.051 and 1.393–1.401. Reject P5 and §5 item 3 as inferences about speed saturation. |

### Relativity and what volume contracts

Use `c=1` or replace every speed in Γ by `v/c`. The helical tangent
has norm `−1+ω²r²`; at `ωr=1.2c` it is spacelike. No massive parcel
can take that trajectory. A pattern speed is a separate question.
The map in §1 is exact for constant ω: inserting it in flat spacetime
gives `g′tt=−1+ω²r²`, `g′tφ=ωr²`, `g′φφ=r²`. Only the quoted mixed
entry identity is linear in ω. The **projected rest spacing**
`g′φφ−(g′tφ)²/g′tt=Γ²r²` is measurable locally and is not a coordinate
artifact. Its circumference sums local rods, not simultaneous events
on one global comoving slice. Born rigidity excludes spinning up a
rigid disk, but does not by itself require *both* shear and expansion
for every possible adjustment; §2 computes both for this fixed-radius
protocol.

[PP 2292](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2292)
explicitly invokes a **compressible** boundary, unchanged transverse
area, `V=V₀/Γ`, rising internal circulation and a Planck-length cutoff.
[Lean 6158–69](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L6158)
assumes the contracted length and the same area in both products;
the conclusion is multiplication. It proves neither the area condition
nor a trace-to-circulation law. Finite compressibility `ν<½` does not
set transverse strain to zero even in a uniaxial elastic test.

Locally `dN=s dV_proper=sΓ dV_lab`. An unchanged translating parcel
with `s=1` has `dV_lab=dV_ref/Γ`; a rotating parcel with **fixed lab
spacing** has `dV_lab=dV_ref`, `dV_proper=Γ dV_ref`, `s=1/Γ`.
At .6 these factors are 1 and 1.25. In the general circular map
`r=r(R)`, `φ=Φ+ωt`, `z=Z`, the exact principal stretches are
`(r′, Γr/R, 1)` and `s=R/(Γr r′)` for unit reference density.
Enforcing `s=1` would impose a radial motion constraint absent here.
No common boost alone raises proper density or internal circulation.

For principal rest pressures S, lab energy, momentum and hoop flux are

```text
u_lab = e + (e+Sφφ) Γ²v²,    gφ = (e+Sφφ) Γ²v,
H = Sφφ + v gφ,              ∂r Srr + (Srr−H)/r = 0 .
```

The last equation is the free stationary radial test. Angular momentum
density `r gφ` can increase without an internal spin reservoir; see
[AST-SWIRL](AST-SWIRL.md). Here `e=(m+χ)s+b`, including heat inertia.
P1's formula assumes χ=0; for constant χ replace m by `m+χ`, for
varying χ solve `ds/dr=(m+χ(r)+s)Γ²ω²r`. With a resting bath matching
`s=1` at the rim, the cold center is `s₀=(m+1)/Γ_rim−m`, **depleted**
and required positive. T4 instead fixes the **center** at 1; its
positive rise is relative to that center. A stretched parcel with
`γ=C` has zero deviatoric elastic strain, not necessarily zero bulk
strain, pressure or radial imbalance. P2's `Δp` is only `Δ(s²/2)`;
`b` includes stored shear and `Sφφ−Srr=−μ(Bφφ−Brr)` in the
compression-positive convention. CM's `v_s` applies to the specified
shear channel, not automatically the orbital speed of these parcels.

### Corrected history and differential shear

In [R1](SC1-RELAX.md#2-state-and-algebraic-rates), put
`ℓ=log γφφ`, `x=(4/3)log Γ−ℓ`, `d=exp x−exp(−x/2)`. The transverse
memory entries are `exp(−ℓ/2)`. Exactly, in units of τ,

```text
dev Bφφ = 2d/3,   Dℓ = 2d/3,   Dχ = α s d²/3 .
```

The inherited T5 accumulator omitted s in `Dχ=Q/s`; its time variable
can be interpreted as proper time for a single parcel. In lab time
multiply both rates by `1/Γ`. A uniform lab ω ramp is not a uniform
proper-time ramp across radii. R2 splits each prescribed smoothstep at
the joins. During increasing speed ℓ stays between zero and the current
target `(4/3)log Γ` by the signs at those boundaries. This bounds the
deviator by its frozen value even between samples; it need not rise
monotonically. Stress also carries `μ=αs²`. After the .6 fast lab
ramp cycle `dev Bφφ=−.27253`, slow `−7.24e−6`, not exactly zero.
At .9 the fast cycle leaves hold-end deviator .09675 on the lab clock
versus .00550 on the proper clock. A rigid hold dissipates while memory
lags. Only the relaxed rigid state has no ongoing loss.

For steady differential rotation neighboring labels accumulate proper
azimuthal offset `Γrω′t δr`; differentiating with respect to parcel
proper time in the rotating triad gives `κ=Γ²rω′`. Thus the local
deformation relative to the initial circular state is simple shear,
not a lab shear rate. For `k=κτ`, `a=tr B/3`, multiply the stationary
T6 equation by `B⁻¹` on both sides. In flow, gradient, axial order,
`B⁻¹ = [[1,−x,0],[−x,1+2x²,0],[0,0,1]]/a`, `x=k/a`.
Unit determinant gives `a⁵=a²+k²`, unique `a≥1`. This verifies
the signs and convergence target independently. With `Q>0`, only B
is steady: χ grows. This is maintained local shear, not a stationary
isolated hot cylinder.

### Why the 100× estimate fails

The classical T7 rim hoop tension is
`ρv²(2−4ν)/[8(1−ν)]`, axial tension ν times that, radial zero.
Here `1/α=137.036` but `ν=.49636`: the factor `1−2ν` cancels the
large compliance. Radial **bulk** stress gradients carry much of
the load. In addition that classical comparison drops the proper
hoop stretch at the same order as the centrifugal forcing.

For a relativistic small-speed comparison take the exact circular
map above, cold frozen memory, unit reference rim, plane strain, bath
pressure ½ at the displaced rim (zero **incremental** traction).
Set `G=α`, finite `K=1`, `λ=K−2G/3`, `A=λ+2G`, `ρ=m+1`.
Through order `ω²` write `r=R+y(R)`. Then

```text
ε = diag(y′, y/R + ω²R²/2, 0),   δs = −tr ε,
δS = −λ tr(ε) I − 2G ε,         n = 2 ||dev ε|| + O(ω⁴).
δSrr′ + (δSrr−δSφφ)/R = ρ ω² R .
```

The regular solution satisfying `δSrr(1)=0` is
`y=ω²(C₀R−dR³)`, `d=(ρ+λ−G)/(8A)`,
`C₀=((3A+λ)d−λ/2)/(A+λ)`. R2 traction and radial residuals are
below 5e−16. For `m=½,1`, rim `δs/ω²=−.00812,−.00903` and
`lim n_rim/(Γ_rim−1)=3.15646,3.50661`. This is a finite-bulk,
small-speed **coefficient**, not a nonlinear solution near c.
Neither it nor the imposed histories predict a terminal speed,
formation, or persistence.
