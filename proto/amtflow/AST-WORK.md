# Does work near light speed have to become AST strain?

**No automatic diversion.** A force can keep increasing momentum
while adding almost nothing to speed. It can also compress material,
store shear energy or launch a wave. What distinguishes these is
relative motion of neighboring elements and the stresses doing work.
There is no instant at which a relativistic parcel first tries to
cross c and produces surplus energy.

**Tom's intuition does have an exact realization:** two incoming
compression pulses can stop the material and put all their local
excess energy into deformation. But the same incoming energy density
can instead give `0.96c` and **zero proper strain**. And two separate
waves with identical parcel velocity `+0.75c` give opposite signs of
pressure change. These examples are in our causal reversible solids,
not an identification of Binyamin's slip with parcel speed.

## Freeze W1 · 2026-12-12

Separate observer changes, material acceleration, wavefront propagation
and PP slip. Check TeX and Lean hypotheses before inferring any transfer
rule. Derive local covariant work and rapidity balances; challenge an
obligatory transfer with a finite Born-rigid drive and contrast with
compression from rest. In both [reversible solids](LAW-REVERSIBLE.md)
test exact opposed longitudinal pulses, one transverse pulse, matched
speed and zero-speed strain controls. Check proper density, shape,
stress, incoming energy, collision and release against the action,
not a velocity limiter. Require a signed falsifier and specify what
would close a distinct AST energy channel. Rational local identities,
no simulation, no crossing a singular state.

## 1. Which part is already relativistic?

Set `c=1`, signature `−+++`, and use the undisturbed medium as lab.

* **Material:** a future unit four-velocity U is timelike. In one
  direction `U=(cosh η,sinh η)`, `v=tanh η`, `Γ=cosh η`. A signed
  proper acceleration `dη/dτ` gives `dv/dt=(dη/dτ)/Γ³`. For a fixed
  invariant mass m, `E=m cosh η`, `p=m sinh η`, `dE=v dp`.
  At fixed applied force `dp/dt`, power approaches the force times
  c in ordinary units even as `dv/dt→0`. Proper velocity `Γv` is
  distance per proper time and has no unit bound.
* **Signal:** a front of comoving speed a parallel to the motion
  travels at `(v±a)/(1±va)` for the two directions. A timelike
  material velocity does not prove `a≤1`. The historical
  [MEET solver](MEET-CAUSAL.md) used Newtonian propagation; its
  parcel gate missed `a_L=1.0048531` already at rest.
  [SC-1](SC1-CONE.md) uses relativistic mechanics with a sufficient
  causal domain, not an invariant guarantee for every strain.
  [I-A and I-B](LAW-INERTIA.md#5-explicit-finite-strain-existence-check-for-i-a-and-i-b)
  below have causal frozen mechanical fronts at every regular strain.
  A new coupled sector needs its own characteristic and support test.
  A superluminal principal mode is a failure of the law, not kinetic
  energy to be reassigned by the integrator.
* **Tensor load:** a relative velocity needs two timelike directions;
  a phase gradient or a Clebsch field need not even be such a velocity.
  A change of observer does not change local proper deformation or
  the tensor read in its own specified frame. Accelerating a body
  relative to a medium is a physical experiment; whether that motion
  excites slip is a constitutive question.

## 2. Exact mechanical work

For a material with no comoving energy flux write
`T=e U⊗U+P`, with symmetric spatial momentum stress P (`P U=0`,
compression positive), total proper energy density e, conserved
proper label density s, and `∂_μ T^{μν}=F^ν`. With `Δ=I+U⊗U♭`,
let `D=Δ sym(∇U) Δ` in rest axes, `θ=tr D`, `P=p I+π` there.
Projecting along U, orthogonal to U, and onto the lab gives

    ṡ=−sθ,       s d(e/s)/dτ = −pθ − π:dev D + Q,    Q=−U·F,
    e a^ν + Δ^ν_λ ∂_μ P^{μλ} = Δ^ν_λ F^λ,          a=Ů,
    ∂t T⁰⁰ + ∂i Tⁱ⁰ = F⁰ = v·F_space + Q/Γ.

The first line measures compression, distortion and direct comoving
energy supply. A reversible stress stores and returns work; identifying
the irreversible share requires internal variables or a heat law.
For `P=pΔ`, the second line gives `(e+p)a=Δ(F−∇p)`. Thus pressure
can change inertia without being an energy sink. For a boost along
a principal direction, `T⁰⁰=e+(e+p_parallel)sinh²η`, `T⁰¹=
(e+p_parallel)sinh η cosh η`. The boosted energy per lab volume
includes stress and a different number of labels. Its increment at
fixed proper state is not an increase of `e/s`.

### Finite acceleration from rest without deformation

Take a finite slab with comoving coordinate X. Along a reference
worldline `Z′(τ)=U`, define `N=(sinh η,cosh η)`, `a₀=η′` and

    x(τ,X)=Z(τ)+X N(τ),      L=1+a₀ X>0,
    dx²_spacetime=−L² dτ²+dX²+dy²+dz².

Choose a bounded smooth drive starting at rest and a slab within a
regular chart. Each point has proper acceleration `a₀ N/L`. The
simultaneous proper separations are constant: `D=0`, `s=1`, and the
label Gram matrix stays I. With uniform `e₀,p₀`, matched boundary
tractions and distributed force `F=(e₀+p₀)a₀ N/L`, the exact balance
per proper transverse area is

    ∂τ(e₀ U)+∂X(L p₀ N)=L F,      Q=0.

In the lab energy component the two terms on the left are respectively
`e₀ a₀ sinh η` and `p₀ a₀ sinh η`: boundary pressure work matters.
Any finite target rapidity can be reached by lengthening a bounded
drive. This is Born-rigid **motion**, not infinite stiffness: drives
are programmed locally in advance. A push from one end cannot tell
the other end to accelerate simultaneously. No instantaneous response
or net unforced acceleration of an isolated slab is assumed.

## 3. When collisions really do convert motion to strain

Use the [reversible change](LAW-REVERSIBLE.md), `f_relax=0`, no heat.
With three material labels ψ define `H=∂ψ η_flat⁻¹ ∂ψᵀ>0`,
`s=√det H`, normalized shape `H/s^(2/3)` and lab label density
`n=sΓ`. H measures inverse squared principal stretches in the material
rest frame. It is **not** the PP tensor. The proper energy in either
fork is

    e=A det H+B tr H+C I₂(H),   I₂=[(tr H)²−tr(H²)]/2,
    A=w/2−5μ/6,    B=μ/6,    C=μ/3,    w=1+4μ/3,
    μ=α or α/(1−4α/3),   p₀=1/2,    e₀=w−p₀.

For an eigenvalue `h_i` the corresponding principal pressure is
`2h_i e_{h_i}−e`. Density alone cannot specify work: a static
homogeneous gradient `diag(k,1/k,1)` has `s=1`, but energy above
rest `μ(k−1/k)²/2`, positive unless `k=1` for positive stretches.
Such a finite specimen needs its matching tractions.

### Exact longitudinal pair

Let `ψ=(x+F(x−t)+G(x+t), y, z_space)` with slopes `f=F′`, `g=G′`
each greater than `−1/2`. Then

    n=1+f+g,     j=nv=f−g,       s²=n²−j²=(1+2f)(1+2g),
    η=½ log[(1+2f)/(1+2g)],      log s=½ log[(1+2f)(1+2g)],
    H=diag(s²,1,1),              e=e₀+w(s²−1)/2,
    p_L=p₀+w(s²−1)/2,            p_L−p_T=μ(s²−1).

Thus the two incoming log amplitudes **subtract** for rapidity and
**add** for compression. The longitudinal action is affine in
`ψ₁,x²−ψ₁,t²`, so the equation is the linear wave equation even
at finite amplitude. The other two equations vanish by planar
symmetry (their t,x fluxes vanish). There is no shock approximation.
The fronts move at ±1, the material strictly inside them.

For preparation from uniform rest, take smooth bounded packets with
the desired slope plateaus; broad compensating lobes can make the
primitives compact while preserving the strict slope bounds. Launch
them separated. For example multiply both primitives by a smooth
time ramp `b:0→1` before encounter. The two null derivatives of
`ψ₁` are `1+2bf` and `1+2bg` up to opposite `b′(F+G)` terms;
choose the ramp slow enough that both remain positive. The required
drive is the divergence of the resulting material stress-energy;
it has zero proper power by the compatible elastic work identity.
It vanishes once the ramp ends. Equivalently send incoming signals
into an initially resting observation region. These are plane
experiments per transverse area, not a finite 3D particle or
spontaneous excitation from exact unforced rest.

The conserved lab excess and its flux, subtracting reference
enthalpy times the conserved label current, are

    ℰ=T⁰⁰+p₀−w n = w[(n−1)²+j²]/2 = w(f²+g²),
    ℱ=T⁰¹−w j = w(f²−g²),         ∂tℰ+∂xℱ=0.

The first square is a **lab gradient**, not always proper compression.
For a stopped element the proper energy per reference volume above
the pressure tangent is `(e+p₀)/s−w=w(s−1)²/(2s)`. Multiplying by
s gives exactly ℰ there. At fixed nonzero velocity compare proper
stress and H directly instead of naming the lab squares heat or strain.

| Incoming slopes `(f,g)` | Parcel v | Proper s | `ℰ/w` | Mechanical observation |
|---|---:|---:|---:|---|
| `(3,0)` | `3/4` | `√7` | `9` | Compression, `p_L−p₀=3w` |
| `(0,−3/7)` | `3/4` | `1/√7` | `9/49` | Release, `p_L−p₀=−3w/7` |
| `(3,−3/7)` | `24/25` | `1` | `450/49` | `H=I`, rest stress, `n=25/7` |
| `(15/7,15/7)` | `0` | `37/7` | `450/49` | All local excess in deformation, `ℱ=0` |

The last two match **local excess density**, not incident momentum
or net flux. At the fast overlap the lab density is entirely explained
by the boost. More generally choose `1+2f=r`, `1+2g=1/r` for `r>1`:
`H=I` and `v=(r²−1)/(r²+1)→1`. Each finite r is regular; one incoming
state approaches dilution in this limit. No assertion of a physical
vacuum continuation. In the stopped overlap equal positive pulses
can deliver arbitrarily large compression with zero instantaneous
velocity. After crossing they re-emerge unchanged; storage here is
reversible, with no residual defect, heat or binding.

### Transverse front and proper shear

Take `ψ=(x,y+F(x−a t),z_space)`, `a²=μ/w`, `b=F′`, `|ab|<1`.
Then `v_y=ab`, `n=1`, `s²=1−a²b²`, and

    H_xy block = [[1,b],[b,1+(1−a²)b²]],    H_zz=1,    ℰ=μ b².

The time and spatial gradients vary along a single rank-one phase.
Every minor along it is affine, so the projected action Hessian is
the constant rest pencil; its transverse eigenvalue `μ−w a²` vanishes.
The wave is exact. The proper shape changes at first order in b,
the density only at second order. Even `|v_y|>a` is possible in this
law (`b=2` for both forks); the front remains a, and material motion
is transverse. This does not override a separately imposed shear
yield law or predict the PP slip of this pulse.

## 4. What Binyamin actually ties to strain

[Pinned upstream and earlier channels audit](AMT-CHANNELS.md#source-and-assumption-ledger).
TeX and Lean source inspection, not a Lean build.

* [PP 131–155](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L131)
  calls the nested pressure budget energy conservation. It specifies
  `q=α_s²=1−(v₀²+|dh|²)−(v_⊥²+v_circ²)/α` in our units.
  [PP 158–177](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L158)
  separately supplies a normalized continuum U, symmetric rest
  diagonals `−q,1/q,1/q,1/q`, and an antisymmetric slip and vorticity
  sector. Increasing a specified slip load at fixed other channels
  **does** increase `1/q`. A compressive principal stress difference
  is symmetric; it is not an antisymmetric two-form. The ledger does
  not specify `dh` from H or identify it with our `v`. Even the
  resemblance `1/q=Γ²` for a single speed requires that extra map.
* [PP 518–535](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L518)
  distinguishes intact flow from an incompatible **defect**.
  [PP 549–572](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L549)
  explicitly proposes that diverging pressure suppresses the defect's
  proper acceleration under bounded surface forcing. That is stronger
  than lab `Γ⁻³` suppression. It needs a diverging P: adding the
  bounded ambient and kinematic pressures literally as at line 553
  cannot produce it. Matching P to a divergent spatial stress as
  asserted at 572 needs a separate pressure relation. Even given
  that relation, a momentum projection is not a work balance. For
  instance with constant proper `ρ_τ`, no transverse term and no
  supply, the energy projection of line 535 requires `(ρ_τ+P)θ=0`.
  Compression then needs additional physics or variable proper energy.
* [Standalone Lean 557–569](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L557)
  uses the ledger as a hypothesis; [3541–3546](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L3541)
  proves the spatial entry exceeds any bound at suitable `α_s=1/n`.
  [3721–3728](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L3721)
  assumes the reciprocal gamma relation in the crossover calculation.
  [Modular diagonals](../../repos/asymmetric-tensor/AsymmetricTensor/MatrixAlgebra.lean#L155)
  and [defect inertia](../../repos/asymmetric-tensor/AsymmetricTensor/FieldCalculus.lean#L728)
  verify identities, the latter dividing an assumed balance.
  [PP 895–902](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L895)
  and the [Lean boost residual](../../repos/asymmetric-tensor/AsymmetricTensor/FieldCalculus.lean#L974)
  concern invariance of a specified loaded tensor under a boost
  generator. Not being a symmetry of that state does not calculate
  energy deposited by an acceleration history.

## 5. What would establish transfer?

If the AST is a **readout** of the same material energy, give the
map from the evolved state to its channels and derive the conjugate
stress from that energy. Do not book the same work again. If it is
an **independent store**, at minimum specify its state, energy and
flux, and a reciprocal exchange four-vector I:

    ∂·T_material = F_external − I,      ∂·T_AST = I,
    power into AST in the material frame = −U·I.

This convention assigns interaction energy to a declared side; the
spatial projection of I supplies the reaction. The exchange must
follow from actual stresses or a rate law, with any dissipation and
outgoing energy accounted for. A scalar threshold alone cannot give
it. For example the same diagonal `1/q` permits illustrative energies
per label `κ(1−q)²` or `κ(1−q)²/q` with identical weak quadratic
cost but finite versus infinite endpoint work. Their conjugate
forces differ. Neither is inferred from PP or offered as a complete
causal coupling.

**Discriminant:** compare a distributed rigid drive, the matched
`+0.75c` runs and the two equal-ℰ overlaps. Reconstruct proper
shape, s and principal stresses from independent fields, and evaluate
the actual slip ledger separately if supplied. With mechanical forces
only, `s d(e/s)/dτ + P:D` vanishes in these elastic controls. Under
the independent-store convention and zero direct proper supply, a
positive AST gain must give a **negative** material residual of equal
magnitude after including all fluxes. Test return of the incoming
energy on release. Separately, at fixed proper force density measure
`dη/dτ`, not `dv/dt`: unchanged proper acceleration for the rigid
control versus decreasing proper acceleration if defect inertia really
diverges. A speed cap or a post-step increase of a tensor entry tests
neither prediction.

## Replay · freeze `c064294`

```sh
tools/ilk-remote --lane amt-work --no-merge cake -- nice -n 15 python3 -B -O proto/amtflow/shatter/ast_work_check.py -v
```

2026-12-12 · cake · [exact checks](shatter/ast_work_check.py).
**4/4** initially, **5/5** after adding the matched-velocity,
isochoric and endpoint-work controls. Nine pinned blobs, Fermi
balance, full three-label phase pencils, proper stresses and lab
energy currents from Lorentzian Gram derivatives for both forks.
Analytic plane preparations and source comparisons, no simulation.
