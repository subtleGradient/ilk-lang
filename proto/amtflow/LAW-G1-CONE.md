# G1 · an executable all-direction cone certificate

**Result: explicit sufficient domain, not an invariant set.** The
[exact predicate](shatter/g1_cone.py) certifies the frozen physical
symbol for every direction from six state/constitutive scalars plus
the electric and magnetic squared norms. No eigengap or resolution
cutoff is needed at zero strain. The prescribed crossed-field example
passes both masses. A failed certificate means **stop unresolved**;
one can lose the estimate before losing the physical cone.

## Freeze C1 · 2026-12-12

Use [G1](LAW-GRADIENT.md) with fixed `0≤r<1`, positive physical
kinetic form, strictly negative spatial action form and nonnegative
light-cone pencil on compatible, Gauss-reduced modes in material rest
axes. Seek sufficient inequalities from the metric energy, including
quantitative lower margins for the time and spatial forms. Verify the
[SC-1 candidate](SC1-CONE.md) independently before relying on it.
Treat loss of certification or uncertain signs as unresolved, never
as license to change a state or as evidence of a physical instability.

Require an exact numerical example for both masses, `α=1/137,r=1/2`,
`s=1+α/2`, relaxed shape, `E_y=1/1000,B_z=−2/1000`; compare the
known `E_y=1/20,B=0` mixed failure. Include zero and arbitrarily small
strain without a strain floor. Independently differentiate the 3D
action on oblique anisotropic jets with heat, moving frame and nonzero
Gauss correction; test both signs of light speed, time and space
blocks, wrong-frame and omitted-constraint controls. No campaign,
trajectory or claim of reachability.

## C1 receipt and C2 freeze

C1 (`5213e53`), first cake run: 2/3 groups. The requested crossed
example passed. At `s=101/100, χ=1/7, m=r=1/2`, same E and B,
inverse memory `U Uᵀ` with unit upper triangular U and off-diagonals
`U₁₂=1/12, U₂₃=−1/8, U₁₃=0`, the sufficient spatial bound was
negative (about `−0.000170`). The test stopped before evaluating that
jet's whole reduced symbol. Preserve the failed C1 margin
`min(ν/2, a Klo−8r² D L² R/(α²ν))`.

**C2:** replace that half-reserve estimate by determinant over trace
of the bounding material/field pair. Require the C1 miss as a regression
control, and test a fresh oblique case at `s=99/100, χ=1/9`,
`U₁₂=−1/10, U₂₃=1/7`, `E=(1,1,0)/1000, B=(0,−1,1)/1000`,
both masses, `r=1/2`. Same exact sign requirements, no empirical
thresholds. Preserve the C1 controls and report any unresolved signs.

## How to use C2

In the [G1 conventions](LAW-GRADIENT.md) use proper density s,
heat per label χ, `T=tr B_el` for the positive unimodular elastic
shape, and comoving `E²,B²` (B without a subscript is magnetic).
First require a regular orientation-preserving body map with spacelike
gradients, unit-determinant positive memory, compatible labels and
closed F satisfying the two [initial divergence constraints](LAW-GRADIENT.md#currents-torque-and-initial-constraints).
The scalar test cannot establish those hypotheses. At each state
under consideration:

```python
from fractions import Fraction as F
from g1_cone import certificate  # from proto/amtflow/shatter

result = certificate(m=F(1, 2), alpha=F(1, 137), r=F(1, 2),
                     s=1+F(1, 274), trace=3, chi=0,
                     electric2=F(1, 10**6), magnetic2=F(4, 10**6))
```

Only `result["certified"]` true passes. Integers and exact fractions
only. On invalid inputs, exceptions, uncertain signs or nonpositive
margin, preserve the last valid state, offending inputs and margins,
location, time, step, resolution and recipe. No clipping or extension.
For approximate state data require rigorous outward enclosures of the
invariants and inequalities below; converting a rounded value to a
fraction cannot certify the underlying state. A step or cell containing
unexamined states needs its own enclosure. This predicate is not a
spacetime integrator.

For the example the following are **strict outward bounds**, not
acceptance tolerances. Every propagation direction is covered.

| m | time lower > | space lower > | light margin > | symmetrizer condition < |
|---|---:|---:|---:|---:|
| 1/2 | .00273 | .00133 | .340 | 1134 |
| 1 | .00273 | .00133 | .842 | 1509 |

The light margin is a material Schur bound, not a speed deficit.
Here `D=1/(2·274²)`, `a=1.000137`. Strict signs give a neighbourhood,
including small anisotropy. The checks also cover `s=1−1/274`, `1`
and `1+10⁻⁶⁰` with the same fields. The predicate refuses G1's
`E_y=1/20,B=0` example, where an independent negative light minor
actually proves failure. It can also refuse a luminal state: at
`s=1,T=3,r=999/1000` with the weak crossed fields the uniform
neighbourhood estimate fails although mixing vanishes at that point.

## Derivation · material estimates

All bounds use Euclidean norms in material rest axes, normalized
physical displacement and transverse potential as in G1. Take
`m∈{1/2,1}`, `χ≥0`, `s>0`, `T≥3`, `0<α<1/3`, `0≤r<1`. Write

    δ=1−r,     R=E²+B²,     q=(E²−r B²)/α,     a=1−q,
    W=(m+1+χ)s,             D=[(s−1)²+αs²(T−3)]/2,
    ε=α/2+2D/α,             ν=α/2+2rD/α.

Here q is G1's Q, not PP q. Let `P` be the current spatial label
gradient. Use amplitude v and covector `(t,n)`, `|n|=1`, varying the
time column by `t Pv` and spatial columns by `Pv nᵀ`. Set `z=v·n`,
`J=B_el`, `j=n·Jn`. The material time and negative spatial forms
without the interaction are M and K. To check [SC-1](SC1-CONE.md)
directly, factor the perturbed body metric as `P h Pᵀ` with

    h=I+x(vnᵀ+nvᵀ)+x²(1−t²)vvᵀ,
    det h=(1+xz)²−x²t²|v|² .

Density scales by `√det h`, shape trace becomes
`(det h)^(1/3) tr(J h⁻¹)`. Expanding the inverse
`I−x h₁+x²(h₁²−h₂)` in the original energy gives `−e″=t² M−K`:

    M/s² = [(m+χ)/s+1−3α+4αT/3]|v|² − α v·Jv,
    K/s² = H z² − (10α/3) z v·Jn + α |v|² j,
    H = 1−3α+20αT/9.

Since `|v·Jn|²≤T |v|² j`, minimizing the quadratic in z leaves
`α |v|² j (1−25αT/(9H))`. The product of the two other eigenvalues
of J is at most `tr(J⁻¹)≤T²/3` by the pairwise product inequality;
thus `j≥3/T²`. With `|J|op≤T` this proves the lower and upper bounds
per unit `|v|²` used below (require `Klo>0`):

    Klo=s² α (3/T²)(1−25αT/(9H)),     Khi=s²(1−3α+59αT/9),
    Mhi=s²[(m+χ)/s+1−3α+4αT/3],        Mlo=Mhi−αs² T.

Crucially, the material first derivative of D satisfies

    D′=s(s−1)z+αs²[(T−3)z−v·dev(J)n],    |D′|²≤L² D |v|²,
    L²=s²[2+4α(5T/3−1)].

Indeed `‖dev J‖²_F=2T²/3−2 tr(J⁻¹)≤2(T−3)(T+3)/3`.
Bound the square of the bracket by twice the sum of squares, then
apply Cauchy–Schwarz to the density and shape contributions weighted
by their parts of D. At `D=0` the derivative is exactly zero.

## Moving frame and Gauss reduction

The material velocity along this variation is `−xtv/(1+xz)`.
Writing `U=E·(v×B)`, the comoving electric norm squared at fixed
lab field has derivatives

    (E²)′=2t U,
    (E²)″=2t²[|v×B|²+|v×E|²]−4tz U.

This follows by contracting the two-form with the normalized frame
normal; `E²−B²` is invariant. Thus q's frame variation only carries
`δ/α`. The full material quadratic form at fixed field is

    a(t²M−K)+q t²W |v|² + (δ/α)[D(E²)″+2D′(E²)′].

For pure time set `n=0` instead, so `z=K=D′=0`. The last term then
lies between zero and `2δDR |v|²/α` at `t=1`; it vanishes for pure
space. At `t=±1, |n|=1` it is bounded below by
`−δ(3D+L²)R |v|²/α` using `2|U|≤R|v|` and `2L√D≤L²+D`.

For transverse potential f, `n·f=0`, include auxiliary longitudinal
electric amplitude b. Put `e_f=tf+bn`, `b_f=n×f`. The field form is
`ε |e_f|²−ν |b_f|²`, and the bilinear cross entry (twice it enters
the quadratic form) is

    C = (2/α){ D′(E·e_f−r B·b_f)
              + δDt [e_f·(v×B)+E·(v×b_f)] }.

Stationarity in b imposes linearized Gauss. Its coefficient ε is
positive and b has no pure-field cross with f, so reduction subtracts
`C(v,0,1)²/ε` from the material form. This is not setting `b=0`.
The eliminated entry is linear in `(t,n)` for fixed direction and
spatial frequency scale, hence the reduced pencil remains quadratic.
Pure time means its leading coefficient with the same Gauss direction
retained. Curl compatibility and magnetic divergence are built into
the potential. These arguments concern nonzero spatial frequencies.

## Three sufficient signs

Assume `a>0,Klo>0`. Write A and S for the reduced **time** and
**negative spatial** matrices on `(v,f)`. Define

    X=4δ²D²R/(α² ε),   Y=4r²DL²R/(α² ν),   Z=4DL²R/(α² ε).

1. **Time.** The mixed entry squared is at most `ε X |v|² |e_f|²`
   with `b_f=0`. Retain half the electric diagonal and complete
   the square before minimizing over b. For an upper bound evaluate
   at `b=0` and use Young's inequality. Thus

       Alo=min(ε/2, a Mlo+q W−2X),
       Ahi=max(2ε, a Mhi+q W+2δDR/α+X).

2. **Space.** Gauss adds a positive term to S bounded by `Z |v|²`.
   The transverse cross squared is at most `ν Y |v|² |f|²`.
   The lower comparison matrix on the two norms has diagonals
   `a Klo,ν` and off-diagonal `−√(νY)`. When its determinant is
   positive its smaller eigenvalue is at least determinant/trace:

       Slo=ν(a Klo−Y)/(a Klo+ν),
       Shi=max(2ν, a Khi+Z+Y).

3. **Light.** At either light sign the unreduced field form
   `2δD |f|²/α + ε b²` dominates
   `(δD/α)(|e_f|²+|b_f|²)`. The mixed entry satisfies

       |C|² ≤ (8D/α²)(L²+δ²D) R |v|² (|e_f|²+|b_f|²).

   Complete the square against that field form, including b, to get
   the lower bound `N |v|²` on the full light pencil and hence
   also its Gauss minimum:

       N=a(Mlo−Khi)+q W−δ(3D+L²)R/α−8(L²+δ²D)R/(αδ).

   At `D=0` both C and the transverse field diagonal vanish exactly.
   The same lower bound follows directly; no small number divides
   another. Equality on pure field modes is then physical.

**Pass iff all five sufficient margins `a,Klo,Alo,Slo,N` are strictly
positive** after the input checks. The actual domain may be larger.
For the reduced `At²+2Ct−S` (C now the matrix coefficient), each
scalar polarization quadratic has roots of opposite signs and is
nonnegative at ±1. Hence all physical roots lie in `[−1,1]`. The
[companion symmetrizer](LAW-GRADIENT.md#why-the-slower-family-nevertheless-has-a-local-3d-cone)
`diag(S,A)` is positive with spectral condition number at most
`max(Shi,Ahi)/min(Slo,Alo)`. This bound is in the stated coordinates
for the ten-dimensional frozen companion, not the conditioning of an
arbitrary gauge, memory basis or discretization. It remains finite
as the two wave speeds coalesce at zero strain. Real speeds are also
separated from zero: for each polarization their product has magnitude
at least `Slo/Ahi` and each has magnitude at most one. Consequently
the six triangular R1 transport variables do not produce a zero-speed
Jordan chain. Compact subsets with regular kinematics have bounded
coupling to those variables. No global well-posedness or continuation
across a failed sign follows.

## Independent check and replay

```sh
tools/ilk-remote --lane amt-gradient --no-merge cake -- nice -n 15 python3 -B -O proto/amtflow/shatter/g1_cone_check.py -v
```

[C2 checks](shatter/g1_cone_check.py), cake, 2026-12-12. Freeze
`c3514e1`. First C2 run **3/4**: a control expected nonzero Gauss
correction even at `t=0,n·E=0` on the fresh case. There `C(v,0,1)`
vanishes by the formula above. Corrected that check to require exact
zero there and nonzero on a rotated direction; no change to the
certificate. Final **4/4 OK**. Checks use the scalar derivative
arithmetic of [G1](shatter/law_gradient_check.py) but build the 3D
metric, cofactor normal, two-form contraction and action directly,
without the plane Hessian or the cone formulas. Polarization produces
the six-by-six Hessian; exact elimination and positive pivots test
the five physical modes. The independent material derivatives match
both SC-1 forms. Fixed frame and omitted Gauss work are distinguishable.
The proof, not these sampled directions, supplies the angular bound.
