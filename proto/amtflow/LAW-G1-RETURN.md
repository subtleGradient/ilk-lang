# G1 · can a localized coupled field return?

**Only static heat survives at rest.** In the smooth isolated class below,
an exact return up to translation forces zero two-form, resting material,
unit density and relaxed memory. Nonzero translation relative to the far
medium also excludes a returning heat spot. Neither a compact density
defect nor a prescribed rate of approach to unit density is needed.

The key extra restriction is **material momentum balance**. A static
dielectric is not free to hold its own shape in [G1](LAW-GRADIENT.md).
In fact even without field return, once the material is arrested for all
future time, finite field energy forces the coefficients to be constant.
The field may then radiate. Section 5 gives an independent spectral proof
for a prescribed compact coefficient defect.

## 1. Independent hypotheses

Use the proposed flat, intact G1 law on all of `ℝ³`, `t≥0`, `−+++`,
`c=1`, `α>0`, `g=α/2`, `0≤r≤1` (including the invariant comparison),
finite `τ>0`, either mass. No forcing, currents, interfaces or boundaries.
Assume a classical solution throughout, with compatible spacelike label
gradients, positive unimodular memory, `s>0`, `χ≥0`, `u` of class `C²`
and at least `C¹` density, fields and internal variables. Require

    Q=(|E|²−r|B|²)/α,         a=1−Q>0

pointwise in material axes. No uniform margin is used. This is conditional
on the solution, not an existence, hyperbolicity or cone certificate.

* In the far-medium lab `u=(Γ,q)→U=(1,0)` and `s→1` at spatial infinity
  on each slice. With `z=u−U`, `h=sχΓ`, suppose `u,h` return:
  `f(t+T,x+vT)=f(t,x)` for all `t≥0`, fixed `T>0` and finite vector v.
  On `A_R={0<t<T, R<|x−vt|<2R}` require
  `∫_{A_R} h=o(R)` and `∫_{A_R}|z|²=o(R²)`. Finite period integrals
  suffice. No return of labels, density or memory is required.
* Assume separately **one finite lab field slice**:
  `∫(|E_lab|²+|B_lab|²) dx<∞`. After arrest this is equivalent to finite
  positive field energy. We do not use a coercivity claim for the coupled
  stress in moving matter, a finite bare material energy deviation, label
  neutrality or vanishing heat.
* For **field exclusion**, assume the two-form returns under the same
  shift, or just that its lab energy profile after arrest returns. In fact
  any sequence of late times retaining a fixed positive field energy in
  balls of fixed radius, with arbitrary centers, is impossible. Without
  this additional persistence condition the field need not vanish.

This covers stationary, periodic, traveling and periodically breathing
patterns. It is not a theorem about approximate material returns or
recurrence only of an image of the state.

## 2. Arrest without dropping the coupling

Apply [SC1-RECURRENCE §§2–3](SC1-RECURRENCE.md#2-irreversible-heat-implies-shear-free-motion)
only through its velocity conclusion. The modified G1 balance is

    ∂μ(sχu^μ) = a αs² tr[(dev Y)²]/(2τ),      Y=γ⁻¹C.

Translation cancels the endpoints of a cutoff in `x−vt`; its flux error
is `O((1+|v|)∫_{A_R}h/R)`. Strict positivity and the determinant-one
positive spectrum imply `γ=C`, zero shape energy `Φ`, and vanishing
material derivatives of `γ,C,χ`. This holds on every translated period.
Compatibility then gives zero symmetric trace-free spatial velocity
gradient Σ in material axes. For `θ=∂μu^μ` and spatial spin Ω,

    div[θz−(z·∂)u] = 2θ²/3 + |Ω|² − |Σ|².

The squared moving cutoff of the linked proof bounds the interior integral
of `θ²/3+|Ω|²` by `const(v)∫_{A_R}|z|²/R²→0`. Thus
`∂νu^μ=−(u·∂u^μ)u_ν`. Along a straight spatial line perpendicular to
the local q, its component along the line stays zero by a homogeneous
scalar ODE, hence u stays constant. Far rest forces `u=U` everywhere.
The three-velocity is zero, not the four-velocity. Label transport now
fixes the labels, s and memory in time, and heat is static.

The uncoupled pressure conclusion cannot yet be used. In these lab axes
the cold increment is `D=(s−1)²/2`. The actual sourceless equations are

    ε=g+(s−1)²/α,             ν=g+r(s−1)²/α,
    div(εE)=div B=0,          B_t=curl E,     ε E_t=−curl(νB).

These scalar coefficients are time independent, bounded above and below
by positive constants since s is continuous with limit one. With
`P=E×B`, `W=(ε|E|²+ν|B|²)/2`, one has `W_t+div(−νP)=0` and
`|νP|≤√(ν/ε) W≤W`. Integrate on expanding and shrinking balls of speed
one and exhaust space, also backwards on finite slabs: `∫W` is constant
and finite from the single slice. No incoming flux condition at finite
radius was imposed.

## 3. The extra equation for a self-supported dielectric

Write `M=W I−ε EEᵀ−ν BBᵀ`. The two curls and both Gauss laws give

    ∂t(−εP)+div M = (|E|²∇ε−|B|²∇ν)/2 = Q(s−1)∇s.

For example `−∂t(εP)=curl(νB)×B−ε E×curl E`; the derivatives of ν
inside the curl matter. But the [total G1 current](LAW-GRADIENT.md#currents-torque-and-initial-constraints)
has momentum **`−νP`**, not `−εP`, and spatial stress
`M+[s²/2−s(s−1)Q]I`. Substitution into conservation yields exactly

    0 = (ε−ν) ∂t P + s ∇[(s−1)a].                              (1)

The mismatch is a time derivative, not zero in general. At `r=1` it
vanishes identically. Omitting the frame variation would incorrectly
remove it for loaded `r<1`.

**Short proof for a lab period.** If P returns in lab time, average (1):
`(s−1)〈a〉` is spatially constant. This constant is zero because
`s−1→0` and `(s−1)〈Q〉∈L¹` by the field energy bound (take large ball
averages). Strict positivity gives `s=1`. For `v≠0`, if s itself returns,
static s is spatially periodic along `vT` and its far limit directly
forces one. A translating field alone does not justify a lab time average
over one period.

**Stronger proof, including translation without density return.** No
field periodicity is needed here. Write `b=s−1`. At a fixed time (1)
gives

    ∇b = b [−∇a/a − (1−r)b ∂t P/(α s a)].

The bracket is continuous on each compact set. Along every finite line
segment the scalar homogeneous equation preserves zeros. Thus b either
vanishes everywhere or is nowhere zero. In particular a compact density
defect is already excluded.

Suppose b never vanishes. For `L→∞` set `q_L=L⁻¹∫₀ᴸ Q dt`. Uniformly
`‖q_L‖₁≤2∫W/(αg)`; extract a subsequence converging weak-star as finite
measures to a finite signed measure m (mass may escape). By (1),

    ∇[b(1−q_L)] = −(ε−ν)[P(L)−P(0)]/(sL) → 0

in local L¹, since `∫|P|≤∫W/g`. Hence `b dx−b m=c dx` as distributions
on connected space. Average over balls: `b→0`, b is bounded and m finite,
so `c=0`. Local division by nonzero b gives `m=dx` everywhere, impossible
for a finite measure on full space. Therefore `s=1`. This argument needs
neither spatial decay of field derivatives nor a uniform lower bound on a
at arbitrarily late times. A mere finite time of arrest would not suffice
for the long average.

## 4. Free fields cannot return, even at light speed

Now `ε=ν=g`. On transverse Fourier data each free mode at `k≠0` splits
into phases `exp(±i|k|t)`. Translation return imposes

    k·v ± |k| = 2πn/T,        n integer.

Each set has Lebesgue measure zero: after squaring, in axes parallel to
v the polynomial has coefficient one on either transverse square.
For `|v|=1,n=0` the possible axial ray is still null in measure. The
origin cannot carry an L² mode either. Plancherel therefore kills both
fields. This does not boost the nonvacuum medium, require `|v|<1` or
confuse a plane front with a finite-energy packet.

There is a stronger energy-only version. Each Cartesian component solves
the free wave equation with initial time derivative a signed curl. Approximate
the L² initial pair by smooth compact pairs **using this wave formula**;
approximants need not obey Gauss. The propagator on pairs is uniformly
L² bounded since its multipliers are cosines and sines times `k×/|k|`.
For compact smooth data Kirchhoff's sphere formula gives uniform
`O(t⁻¹)` amplitude: a sphere of radius t intersects the fixed support
in area bounded independently of its center for large t, also for the
first derivatives in the formula. Thus for every fixed radius R,

    sup_y ∫_{|x−y|<R} W(t,x) dx → 0.

First take large time for each approximant, then send its L² error to
zero. A nonzero returning energy profile contradicts this at integer
periods. Even the sum of two positive energy concentrations moving in
opposite directions cannot evade the estimate. Without return, the
[radiating helicity example](LAW-HELICITY.md#3-exact-common-counterexample-helicity-in-outgoing-radiation)
at sufficiently small amplitude is an exact counterexample to field
extinction from material recurrence alone.

At zero field the remaining states have static compatible unit-Jacobian
labels (positive orientation), `γ=C`, arbitrary static nonnegative heat
subject to the tails, and pressure `1/2`. For a nonzero shift, a nonzero
static h would repeat on disjoint translates along `vT`, contributing at
least order R on large shells, forbidden. Motion with the entire far
medium in another frame is a different statement.

## 5. Independent check: a prescribed compact scalar defect

Even if one sets aside (1), a **lab-periodic** finite-energy Maxwell
field in smooth positive static scalar coefficients equal to constants
outside a ball is zero. Take `ε,ν∈C²`, bounded above and away from zero,
with classical fields (or the corresponding distributional modes).
Fourier series in time gives L² spatial coefficients by the period energy
bound, with the same two Gauss constraints. No outgoing condition is
needed.

**Zero frequency.** Both E and `νB` are curl free, in L², and satisfy
`div(c X)=0` for `c=ε,1/ν` respectively. Each X is an L² limit of
gradients of compact smooth functions: its Fourier transform is parallel
to k, so first cut off low and high frequencies, invert the gradient to
an H¹ potential and approximate in H¹. Testing against this sequence
gives `∫c|X|²=0`. This part needs only uniform positive bounded
coefficients, not compact support or a vanishing surface potential.

**Nonzero frequency.** For `exp(iωt)` one has
`curl(ν curl E)=ω²εE`, `div E=−p·E`, `p=∇log ε`. Hence

    ΔE = −∇(p·E) + ∇log ν × curl E − ω²(ε/ν)E.                 (2)

Locally `curl E` and `div E` are L², hence E is locally H¹ by cutting
off and using the Fourier curl-div identity. Equation (2) then gives
local H² by the scalar Laplacian on each component. Outside the ball,
each component solves Helmholtz with positive real wavenumber. Exterior
Rellich here follows directly by projection onto spherical harmonics:
each radial coefficient is a combination of spherical Bessel and Neumann
functions, with leading sine and cosine divided by radius. Every nonzero
combination has divergent radial L² norm with weight `r² dr`. Thus E
vanishes outside and is compactly supported.

**Continuation, including the coupled lower-order terms.** Rather than
assume a Maxwell continuation theorem, here is the needed compact-support
case. Translate coordinates so `x₁>0` on the support, take
`φ=x₁+x₁²/2`, `w=exp(λφ)E`. The conjugated Laplacian is `S+A` with

    S=Δ+λ²(φ′)²,              A=−2λφ′∂₁−λ.

S is symmetric, A skew; integrating the commutator gives

    ‖(S+A)w‖² = ‖Sw‖²+‖Aw‖²+4λ‖∂₁w‖²+4λ³‖φ′w‖².

This holds componentwise by compact H² approximation. On the support
`1≤φ′≤C`. From `‖∇w‖²=λ²‖φ′w‖²−Re〈w,Sw〉` and Young's inequality,
the right side controls `λ‖∇w‖²+λ³‖w‖²` up to a fixed factor for `λ≥1`.
But (2) bounds the left side by `C(‖∇w‖²+λ²‖w‖²)` independently of λ.
Absorb at large λ: E vanishes, then B by the first curl. Completeness of
the time series finishes the proof. This rules out exact bound modes,
not long-lived resonances or trapped geometric rays.

**Limits.** For a prescribed noncompact medium the exterior Helmholtz
step requires new tail information; convergence of coefficients alone
was not used as a Rellich theorem. In coupled G1, §3 removes that issue.
Sign loss or zeros of a, singular or discontinuous states, driven or
bounded domains, nonintegrable radiation, and returns omitting dissipated
heat can invalidate steps above. None is a constructed trapped solution.
There is no lifetime or stability estimate here.

## Exact controls

Freeze `da19c53`, [checker](shatter/g1_return_check.py) `e040cef`,
[receipt](shatter/g1_return.jsonl). Tosh, exit 0: 27 constrained momentum
jets, three differentiated Gauss/elliptic jets, 48 dispersion controls.
The checks distinguish the two momenta when `s≠1,r≠1`. The analytic
estimates and continuation argument are on paper.

```sh
tools/ilk-remote --lane amt-helicity --no-merge tosh -- nice -n 15 \
  ilk-python -B proto/amtflow/shatter/g1_return_check.py
```

## Freeze · 2026-12-12

Before executable checks: combine [G1](LAW-GRADIENT.md) at strict positive
incremental factor with the heat and kinematic steps of
[SC1-RECURRENCE](SC1-RECURRENCE.md). Test exact returns up to translation,
not approximate returns. Keep finite field energy separate from material
tails and distinguish which variables must return.

* Test an additional cancellation: after material arrest, subtract the
  inhomogeneous Maxwell momentum equation from total momentum. Keep the
  frame momentum mismatch. Does period averaging force
  `s ∇[(s−1)〈a〉]=0` without a coefficient support hypothesis?
* Independently close static Gauss and nonzero periodic harmonics for
  compact scalar coefficient deviations by exterior Rellich and justified
  continuation. Treat translation on the free restriction including the
  luminal degeneracy. State what trapping loopholes remain.
* Exact rational local controls: independent spatial field and density
  jets satisfying both Gauss equations; reconstruct time derivatives by
  the two curls, verify the momentum subtraction, signs and pressure
  factor, including the invariant comparison and wrong-frame control.
  Check the elliptic reduction and free translation dispersion. Preserve
  failures; no trajectory or campaign.
