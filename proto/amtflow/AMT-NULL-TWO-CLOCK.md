# Can two first-gradient clocks emit while keeping a saturated cold light cone?

## Freeze AT228

Use two independent shift clocks p,r and F with arbitrary
smooth first-gradient Lorentz scalar action. At F zero
on every nearby pair assume Maxwell quadratic field
response, positive regular constrained kinetics and no
signals faster than baseline light. Classify the F-linear
pairings with `p∧r` and its dual. Include Gauss elimination,
null and oblique tests, aligned limits and constant-shift
redefinitions. Separate linear emission, local readout
and possible nonlinear radiation. Analytic only.

## Result · a saturated Maxwell block forces constant wedge coefficients

On the indicated two-clock domain the only nonboundary
term linear in F is a **constant** Maxwell pairing with
the closed clock wedge. It can produce a local field
on flat rate data, unlike the [one-clock shift](AMT-NULL-HESSIAN-RELEASE.md).
It does not by itself supply an independent radiative
mode from that launch. Terms above second order in F
are a distinct remaining possibility.

### 1. Use the constrained null boundary

Write `p=dφ`, `r=dχ`, `K=p∧r` in flat spacetime.
At F zero and a nonparallel future timelike pair
the stabilizer consists of rotations in the transverse
two-plane. Its invariant two-forms are the area forms
of that plane and its orthogonal complement. Thus the
linear density is

    2h(p,r) I(F,K) d⁴x + j(p,r) F∧K,

where h,j depend on the three independent Gram entries.
Assume no other spacetime tensor and smooth dependence
on a neighborhood of the aligned clock gradients. At
each constant pair and F zero the homogeneous state
is an exact solution by the shift symmetries. Normalize
the quadratic field term there to I(F).

For unit spatial direction n use a real plane symbol
`k=(−λ,n)`, scalar variations `δp=α k, δr=β k`
and `δF=k∧a`. Fix the potential gauge `n·a_sp=0`.
The temporal potential is algebraic: its unit spatial
gradient is longitudinal electric, its Hessian is one
by Maxwell, and eliminating it imposes linearized
Gauss. There is no temporal-potential cross entry
with either transverse potential because their
electric fields are perpendicular, and the eliminated
entry has no magnetic field. Thus the Schur complement
does not change either the transverse block or its
mixed scalar entries. It can change the scalar block.

After elimination the symmetric pencil has leading
coefficient in λ² equal to the positive constrained
kinetic matrix. For sufficiently large positive λ
it is positive definite. Absence of a characteristic
outside the unit cone requires positive semidefiniteness
at λ one: a negative eigenvalue there must cross zero
above one, giving a physical characteristic with
superlight front speed in that spatial direction.
This argument is for a local nondispersive second-order
principal system; the mode represents a plane profile
of arbitrary frequency on the frozen constant state.
It does not infer signal support from phase speed in
a dispersive theory.

The transverse block is `(λ²−1) Id` and vanishes at
one. Every mixed entry with that kernel must vanish.
This is stronger than asking whether there is a
light-speed polarization left after mixing.

### 2. Two independent transverse tests

At λ one, `δK=k∧(α r−β p)`. Pairing it with
`k∧a_T` gives zero in both terms because `k²=0`,
`k·a_T=0`, and `k∧k=0`. The remaining mixed row is

    2 δh I(k∧a_T,K) d⁴x + δj (k∧a_T)∧K.

In the p rest frame K is purely electric with vector
parallel to the spatial part of r. For n not parallel
to this vector the two functionals on the transverse
plane are nonzero and perpendicular: one pairs a_T
with its transverse projection and the other pairs
`n×a_T` with that projection. Both δh and δj must
therefore vanish for all such n and independent α,β.
For example the coefficient of α in δh is the
contraction of `∂p h` with k. A fixed linear functional
vanishing on an open set of null directions vanishes
identically. The same reasoning applies to all four
partial gradients. Thus h and j are constant on the
connected nonparallel region near rest. The density
extends by continuity through the aligned limit; the
wedge there is zero. This is a joint rest-frame test,
not removal of the actual relative drift of χ.

### 3. A flat launch can have a local skew response

The j term is a boundary by closure. With h constant
the exact density can be written

    L_mech(p,r)−h² I(K)+I(F̃)+N(p,r,F̃−h K),
    F̃=F+h K=d(A+h φ dχ),      N=O(|F|³).

The transformed mechanical density includes the
counterterm shown; dropping it changes the dynamics.
If N is absent, F̃ evolves by free Maxwell and the
mechanical equations are those of the transformed
scalar density. On coincident flat initial slices
`K=0`, so zero F and zero F̃ are compatible even for
independent varying temporal rates. Gauss holds and
F̃ stays zero. The original field is `−h K`, hence
zero anywhere the clock gradients become parallel.
For initial rates s(x),t(x), with T elapsed bath time,
its electric entry is

    E(T)=h T [s ∇t−t ∇s]+O(T²).

The sign follows from `F₀ᵢ=−E_i`; the remainder on a
compact patch is bounded by half the supremum of the
second time derivative times T² on a smooth window.
Thus a local signal need not represent detached light.
In this purely completed Maxwell case its nonzero
electric invariant could not consistently narrow a
cone still carrying unrestricted free light.

For general N, `N_F(p,r,−h K)` need not vanish,
so the transformed zero section need not be invariant.
The saturated cold test has **not** excluded nonlinear
emission. Conversely a variable coefficient multiplying
the bare wedge cannot be justified by treating it as
a source while omitting the scalar reaction. These
claims concern the comparison, not PP's dictionary
or physical admission. Analytic deduction after `e144632`.
