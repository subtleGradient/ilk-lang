# Does one freely moving sound front amplify in its own frame?

## Freeze AT199

After [AT198](AMT-NULL-PHASE-SONIC.md) use the exact
exceptional χ equation to test a monotone phase step
with compactly supported derivative moving at sound.
Seek an exponentially growing mode localized along
propagation without a periodic longitudinal train.
Control the sonic transport inverse, tails, sign,
transverse band, physical constraints and energy source.
Separate longitudinal localization from finite total
energy and cold preparation. Analytic only.

## Result · a single sound front carries a growing longitudinally bound mode

No periodic phase train is needed. At any fixed
`0<a≤1/4` a smooth monotone transition within one
increasing segment of the [periodic coupling](AMT-NULL-PHASE.md)
can amplify a skew perturbation traveling with it.
For small transverse wave number k the leading growth
depends only on the jump in the coupling, not the
front shape. This is a linear mode on a planar energy
reservoir, not a finite-energy particle.

### 1. An unforced background

Put `c=1/√3`, `s=x−ct`, `φ=σ=t`, `χ=t+X(s)` and
F zero. Choose smooth X constant on each side of a
bounded interval I, `|X′|≤1/32`, with
`m(s)=(f(X(s)))′≥0` not identically zero. One can
start at X zero and choose a sufficiently slow step
with `0<κ X(+∞)/a<π/2`. The proper rate squared of
χ is `Y_χ=1−2c X′−(1−c²)X′²`. Hence

    √(3−2Y_χ)=1+2c X′,
    j_χ^x−c j_χ⁰=[−X′−c(1−c X′)]/(1+2c X′)=−c.

This is the exact [exceptional clock](AMT-NULL-EXCEPTIONAL.md)
equation. Repeated aligned gradients kill the gauge
source, and the relative speed is at most `1/31`.
The step is a solution, not an imposed traveling force.
Its gradients have finite work per transverse area.

### 2. Both inverses in the front frame

Use the [AT198 polarization](AMT-NULL-PHASE-SONIC.md)
with physical transverse factor `exp(i k z)` and
time dependence `exp(λ t)` in coordinates t,s. For
positive real λ,k choose the constant phase of the
acoustic amplitude U so both right sides are positive:
`δ(σ−φ)=−i√2 U` with the common factor understood.
Writing `D=1−c²`, the equations are

    P A = √2 k m U,       P=−D ∂s²−2cλ ∂s+k²+λ²,
    Q U = √2 k m A,       Q=−6cλ ∂s+k²+3λ².

Only the spatial derivative of the phase coefficient
enters because the aligned gradient supplies dt.
The other scalar and polarization variations vanish.
As before `b_x=i k A`, `b_z=−A′`, `E_y=−λ A+c A′`,
so induction and both linearized Gauss laws hold.

Let `H=√(λ²+D k²)`. The decaying inverses on the line
are convolution by

    G(s)=exp[−(H |s|+cλ s)/D]/(2H),
    J(s)=1_{s<0} exp[(k²+3λ²)s/(6cλ)]/(6cλ).

The signs follow by the derivative jump for G and
the value jump for J. Both decay since `H>cλ`.
In particular the acoustic inverse is one-sided;
using a two-sided elliptic acoustic kernel at sound
would change the test. Restricted to I, the necessary
and sufficient equation for A is

    A(s)=2 k² ∫_I G(s−u)m(u) ∫_{I∩(u,∞)} J(u−r)m(r)A(r) dr du.

From a solution recover U and A globally by the two
inverses, without boundary data at the ends of I.

### 3. A simple long-wave eigenvalue

Set `λ=k b` here with b a positive scalar rate ratio,
not the magnetic vector. On `C(I)` the integral operator
has a regular limit as k tends to zero with b fixed.
Indeed the prefactor after removing both exponentials is

    C(b)=1/[6c b √(b²+D)].

On the integration triangle the exponentials together
are between `exp(−k L(b))` and one, where

    L(b)=diam(I)[(√(b²+D)+c b)/D + (1+3b²)/(6c b)].

The limiting operator has constant output and its
sole nonzero eigenvalue is

    ρ₀(b)=C(b) M²/2,     M=∫ m=f(X(+∞))−f(X(−∞)).

The half is the ordered triangle integral. The operator
norm error is at most `k L(b) ρ₀(b)` by positivity.
The kernel integrated over u is continuous in s,r,
and the operators are compact. Equivalently extend
the exponential formulas on the bounded triangle
analytically in k near zero. The simple eigenvalue
near one continues analytically, real on real inputs
by conjugation (or use the resolvent circle around
one and the norm bound).

There is a unique positive `b₀` satisfying

    12c b₀ √(b₀²+D)=M².

Since `ρ₀′(b₀)<0`, the implicit function theorem gives
an actual eigenvalue one at `b(k)=b₀+O(k)` for every
sufficiently small positive k. In particular
`λ=k b₀+O(k²)>0`. For a direct error bound normalize
the continued eigenfunction near the constant one;
it is strictly positive. At its minimum and maximum
the equation implies `exp(−k L(b))ρ₀(b)≤1≤ρ₀(b)`.
Thus `|λ−k b₀|≤k² max L / min |(log ρ₀)′|` on
`[b₀/2,2b₀]` for k small enough. The resulting smooth
mode decays exponentially on both sides in A and on
the trailing side in U, with U zero ahead. No incoming
gauge wave is required by the eigenvalue problem.

The growth is measured in a fixed neighborhood of
the front, not inferred from an outgoing signal far
downstream. The quadratic perturbation energy has
the explicit exchange term of [AT196](AMT-NULL-PHASE-TRAVEL.md#3-energy-source-and-scope)
with `∂t f=−c m`; the total nonlinear work retains
the positive bound. The material and causal cones are
unchanged, with rates defined in the aligned bath
carried under observer changes. The transverse plane
wave and the front both have infinite total extent.
This calculation neither excites the mode from zero
skew nor tests a phase returning to the same exterior.
Analytic deduction after `bcd080a`.
