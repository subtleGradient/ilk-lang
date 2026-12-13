# Can incomplete single-clock mixing avoid the field redefinition?

## Freeze AT216

After [AT215](AMT-NULL-DERIVATIVE.md) classify Lorentz
scalars linear in both F and one clock Hessian with
coefficients built from the clock gradient and metric,
including orientation. Keep an independent quadratic
counterterm in `dY∧dφ`. Check both signs of the residual
on homogeneous timelike backgrounds, exact Gauss and
finite signal support of constrained data. Separate
linear degeneracy from full nonlinear equivalence.
Analytic only.

## Result · the cold quadratic coefficient is forced

On every homogeneous timelike clock in the tested
interval, a nonzero residual of the indicated type
either loses finite signal support or has a singular
kinetic shell with unbounded growth. The remaining
coefficient is precisely completion of the Maxwell
square. This is a necessary condition, not a nonlinear
classification of every higher derivative law.

### 1. The linear source space

Let `p=dφ`, `Y=−p²`, `K=dY∧p`. At a timelike p,
rotations in its rest frame split the symmetric Hessian
into two scalars, one spatial vector (the mixed time
and space entries), and a trace-free spatial tensor.
F has only the electric and magnetic vectors. Thus
the only rotational scalar pairings linear in each
are the two dot products with the mixed vector. As
`∂μY=−2 p^ν ∂μ∂νφ` and p is timelike, these are
spanned covariantly by `F_μν K^μν` and `F∧K` with
smooth coefficients of Y. The latter with coefficient
b(Y) is exact: `d(B(Y) F∧p)` for `B′=b`, since
both F and p are closed. No parity assumption is needed.

Write `I(F)=−F_μν F^μν/4` and `I(F,K)=−F_μν K^μν/4`.
In the indicated sector take

    I(F)+2h(Y) I(F,K)+b₂(Y) I(K)
      = I(F̃)+r(Y) I(K),
    F̃=F+h(Y) K,       r=b₂−h².

This is the [AT215 change of potential](AMT-NULL-DERIVATIVE.md)
with `H′=h`. The clock pressure is the [matched law](AMT-NULL-EXCEPTIONAL.md).
Allow additional terms whose second variations vanish
at constant p, F zero and zero Hessian, such as the
overlap term with either F or F̃. Other quadratic
Hessian invariants, new fields or constraints are not
included in this test.

### 2. Constrained linear evolution

Take `φ=s t+u` in the homogeneous rest chart,
`0.9<s²<1.1`, s positive. To first order the electric
entry of K is `2s² ∇u_t` and its magnetic entry
vanishes. Put

    m=2P′(s²)>0,      M=m/(1−2s²/3)>0,
    α=4s⁴ r(s²).

The exact quadratic action up to constants and linear
divergences is free Maxwell in F̃ plus

    (M u_t²−m |∇u|²+α |∇u_t|²)/2.

At this order the gauge displacement in the original
variables is `E+2s² h ∇u_t`. Its divergence vanishes,
as does that of b. Equivalently solve free constrained
Maxwell with F̃ zero; the required original electric
entry then has compact support whenever the initial
rate gradient does. The residual clock equation is

    (M−α Δ) u_tt=m Δu.

These are constrained physical variations, not roots
of a higher derivative polynomial before removing
gauge redundancy. In particular one may set `u_t=0`
and choose u smooth compact nonnegative nonzero;
both initial two-forms are then zero. Spatial gradients
and all their derivatives vanish off the initial
support. No independent exterior clock acceleration
has been prescribed.

### 3. Both signs fail for different reasons

If α positive the temporal coefficient is coercive
and the real dispersion `ω²=m k²/(M+α k²)` even has
sublight group speed. Nevertheless, for the indicated
displacement data the unique decaying acceleration
outside the support is

    u_tt(0,x)=(m M/α) ∫ exp(−√(M/α)|x−y|)
                        u(0,y)/(4π α |x−y|) dy > 0.

Indeed `(M−αΔ)⁻¹ Δ=[M(M−αΔ)⁻¹−1]/α`.
At any fixed exterior point at distance d positive
from the support the rate change is `t u_tt(0,x)`
with error at most `t² sup |u_ttt|/2` over the
interval, finite by the Fourier solution. Thus the
proper clock rate changes strictly before time d.
This is not an elliptic gauge convention. Even if
one measures only the axis, outside the support of
a radial positive bump the Yukawa tail has nonzero
radial derivative, giving a spatial clock gradient
at second time order. The kinetic operator is invertible
on smooth decaying data; changing its Green function
cannot supply a compact homogeneous correction.

If α negative, the sphere `k²=M/|α|` annihilates
the temporal coefficient. For generic compact data
with transform nonzero there, the required acceleration
has a non-square-integrable pole. One can ensure
nonvanishing at a chosen frequency by taking a positive
bump supported where its cosine exceeds one half.
On the larger-k side the growth rate is exactly

    √[m k²/(|α|k²−M)],

unbounded on approach to the sphere. Smooth Fourier
packets supported strictly on that side arbitrarily
close to the shell have amplification at least
`cosh(Γ t)` for zero initial velocity if the minimum
growth on their support is Γ. This rules out a bounded
fixed-time Sobolev propagator without relying on an
isolated plane wave or an imposed norm cutoff.

Therefore `b₂=h²` throughout the interval is necessary
for a regular causal linearization there. The test
uses the exact rest cone (`F=0`, q one); the background,
support and readout transform together. Any smooth
causal nonlinear solution map admitting these tangent
data must inherit finite support in its derivative.
If a proposed law instead forbids them, that is a
new data restriction requiring its own launch test.

At r zero, the clock has the ordinary acoustic cone
at this order. Shifting the **entire** overlap term
also gives the exact equivalence of AT215. Keeping
it unshifted passes this cold calculation only; the
field Hessian on loaded states is different. Analytic
deduction after `77acb30`.
