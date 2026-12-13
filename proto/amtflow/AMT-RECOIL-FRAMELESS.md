# Does an indeterminate material frame at zero load rescue a pulse?

## Freeze AT153

After [AT152](AMT-RECOIL-REFLECTION.md) assume only regular
metric and skew tensor entries near cold data and a local
bound on rapidity wherever loaded. Do not differentiate
the inferred frame or assume it extends to the cold set.
Test a fixed observer reflection, uniform normal positivity,
recovery of derivative bounds from the symmetric tensor,
and possible rapidity escape. Analytic only.

## Result · no continuous choice of cold time axis is needed

For the subcritical [AT152](AMT-RECOIL-REFLECTION.md)
connection class a local bound on the loaded boost suffices
when the symmetric tensor is C¹,¹ and the skew locally
Lipschitz. Even frames oscillating arbitrarily fast as the
load disappears cannot by themselves invalidate the cold
patch exclusion. The new test uses a single fixed inertial
observer, not a derivative of the material tetrad.

### 1. What regularity is measured

Use the lower symmetric metric S, `B=η(S−η)η`, and skew A.
Assume the [PP algebraic form](AMT-CHANNELS.md#L77) and
the slip inequality wherever D is positive, with local
`u⁰≤G` in a fixed inertial chart. At D zero require
`S=η`; if A is nonzero there require a bounded frame
with vanishing electric entry almost everywhere on that
set. The latter condition is automatic at zeros approached
through loaded points by continuity and compactness of the
bounded frame velocities; on an open zero-load patch
the smooth PP rotation gives zero wedge. No measurement
or storage of a cold axis is assumed. The cold set tested
for propagation has **both** D and A zero.

Use the same four connection readings, invariant, two
current lifts, and `|dA|≤C(√D+|A|)` as in AT151–152.
Take `0≤h₀<1` and the switch constant or smooth in
regular tensor entries with constant cold value. A switch
depending on a separately differentiated frame is outside
this statement. Assume local C¹,¹ for S and local Lipschitz
regularity for A; the conservation equation is distributional.

The Lorentz trace

    η:B=−D+3D/(1−D)

has derivative with respect to D at least two, so D is
locally C¹,¹ near zero by scalar inversion. As an ordinary
component matrix B is positive semidefinite and
`‖B‖≤C(G)D` near zero. Each fixed contraction `vᵀBv`
is nonnegative and C¹,¹. Taylor's inequality along its
negative gradient bounds its gradient norm by a constant
times its square root locally, including zeros. Apply this
to the coordinate vectors and their pairwise sums and
polarize. Thus

    |∂B|+|∂S|+|∂D| ≤ C √D.

No bound on `∂u` was used. The same derivative conditions
can instead be imposed directly on Lipschitz entries. With
`w=√D+|A|`, the [two divergence bounds](AMT-RECOIL-REFLECTION.md#1-bounds-needed-at-the-boundary)
now follow verbatim: all products there involve only S,A,
their derivatives and the switch. In particular the implicit
connection uses `LC(S)` and the contortion, not a derivative
of an independently chosen cold tetrad.

### 2. A fixed multiplier repairs precisely the null directions

Let `Q₀=(B+h₀Dη)/(1+h₀)+Zη` and M be the Maxwell
stress. For a covector ξ let `Rξ` denote spatial reflection
in the **fixed bath** chart, `(τ,z)↦(τ,−z)`. Use the
ordinary gradient test for the skew-containing current
and `(I+εR)dψ` for the Maxwell identity. The symmetric
Hessian test matrix is given by

    Q_ε[ξ]=(Q₀+M)[ξ]+ε M(ξ,Rξ).

The multiplier ε is chosen from a compactness argument
on coefficient directions, not as a change of the evolution.
For any fixed ε the local weak bound is
`|∫Q_ε:∂²ψ|≤C_ε ∫w² |∂ψ|`. No derivative of R occurs.

To check the sign, write ξ temporarily as `(τ,z)` in a
material tetrad. By the [square completion](AMT-RECOIL-FRONT.md#1-a-positive-normal-contraction-through-a-whole-range-of-slopes)
with `β=(1−h₀)/(1+h₀)>0`,

    (Q₀+M)[ξ] ≥ β D τ² + (1−a)D |z|²
                  + |z×b ± τ e|²,       a=α³.

The sign just records the common curl convention. The
omitted positive spatial correction is `D²|z|²/[q(1+h₀)]`.
Normalize by `N=D+|b|²>0` in the material frame and
use bath-unit covectors. The parameters `D/N`, `b/√N`,
`e/√N`, q in `[1/2,1]`, the tetrad and ξ lie in a
compact set after adjoining their limits: the first three
obey `D/N+|b/√N|²=1`, `|e/√N|²≤aD/N`, and rotations
with bounded boosts form a compact family. The two forms
divided by N extend continuously on these parameters.

At every zero of the unperturbed normalized form the
normalized load and electric entry vanish, the normalized
magnetic vector has length one, and z is parallel to b
or zero. In that tetrad the Maxwell matrix on this
covector satisfies

    (M/N) ξ = −η ξ/2.

This is a vector identity, hence true also in the bath,
even though R need not be the material reflection. Thus
`M(ξ,Rξ)/N=−η(ξ,Rξ)/2=1/2` at every such zero. By
compactness this term exceeds `1/4` on a neighbourhood
of the zero set. Off that neighbourhood the unperturbed
form has a strictly positive minimum and the perturbation
is bounded. Any sufficiently small fixed positive ε
therefore gives a uniform positive lower bound for the
sum. When N is zero the whole form is zero. Finally
`N` and `w²` are comparable under the boost bound.

### 3. Consequence and remaining escape

The [AT152 cold-ball proof](AMT-RECOIL-REFLECTION.md#3-enlarge-an-arbitrary-open-cold-ball)
now applies with constants on each small neighbourhood,
including across cold frame ambiguity. Thus on a connected
region one open cold set implies D=A=0 throughout. A
fixed change of inertial chart changes the norm constants
and conjugates the multiplier, not the conclusion.

Unbounded boosts are a genuine gap in this method. Set A
zero and let D tend to zero with `γ→∞`, `Dγ²→0`.
The tensor still approaches the cold tensor. A unit bath
null covector parallel to the nearly null material motion
with opposite time sign has `|ξ(u)|=O(1/γ)`, so
`Q_ε[ξ]/D=O(γ⁻²)` since the η terms vanish on it.
No Maxwell test can change this example. It is an
algebraic failure of uniform positivity, not a solution
or evidence for matter reaching light speed. Analytic
deduction after `70e088c`.
