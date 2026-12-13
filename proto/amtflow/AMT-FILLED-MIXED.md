# Can mixed loads reverse the dilation trace while retaining convex work?

## Freeze AT292

After [AT291](AMT-FILLED-MAGNETIC.md), allow arbitrary
relative gradient, electric and magnetic entries and
filled rate `p=s dt` in the bath. Seek a uniform
corrected trace bound or counterexample under positive
Hamiltonian Hessian. Test the distinction between
full convexity and constrained propagation. Do not
extend an aligned-axis estimate by resetting the
background in a boost. Analytic OURS comparison only.

## Result · no sign reversal anywhere on the convex aligned branch

The trace is at least `1/32` times the squared bath
perturbation norm. This includes arbitrary orientations
of relative motion and both fields. No small-amplitude
expansion or cone assumption enters the inequality.
The filled axis must still coincide with the bath axis
at the event.

### 1. Exact contraction

Use the [AT287 action](AMT-FILLED-OVERLAP.md) with
`a=s−1`, `r=(σ,l)`, `s>0`. Set

    S=|l|²+|b|²,    N=a²+σ²+|E|²+S,
    C=κ E· l,       Q=N+2C.

After cold tangent subtraction
`ℓ=(N−2S)/2+2Q²`. For the [corrected dilation trace](AMT-NULL-TWO-VIRIAL.md#2-restore-the-acoustic-trace)
the spatial scalar gradients and magnetic field contract
with coefficient −2 on their action derivatives; the
rates and electric field with −1. Explicitly,

    Z=3ℓ−(a∂a+σ∂σ+E·∂E)ℓ−2(l·∂l+b·∂b)ℓ
     =N/2−2Q²−8Q(S+C).

The omitted filled spatial derivative multiplies a zero
filled gradient, not a presumed zero reaction. The
time variation changes s alone at this aligned point.
At pure magnetic load this recovers `N/2−10N²`.

### 2. One stiffness test suffices

Strict Hamiltonian convexity on a regular Legendre
chart implies a negative definite spatial Lagrangian
block at fixed rates and E by the Schur complement.
For `S>0` vary `(l,b)` by their common fractional
increment, leaving all other slots fixed. The second
form must satisfy

    −S+8QS+16(S+C)² < 0.

Write `t=(S+C)/S`, `x=S/N`. Since `Q≥3N/4`,
the constraint is `8Q+16t² S<1`. Replacing S
by Q in the second term would give an unjustified
stronger test when the rate or electric load dominates.

    Z/N = 1/2 − Q(2Q+8t S)/N.

If the parenthesis is nonpositive the desired bound
is immediate. Otherwise put `u=Q/N=1+2(t−1)x`.
The bound `Z/N≥1/32` follows provided

    (15/32)(8u+16t² x) − u(2u+8t x) ≥ 0.

Put `y=C/N`, so `u=1+2y`, `tx=x+y` and
`|y|≤√(x(1−x))/4` by the actual cross coefficient.
The left side expands to

    7/4−x/2+(13/2−16x)y+(15/(2x)−24)y².

Its constant part is at least `5/4`, its quadratic
coefficient at least `−33/2`. For `x≤4/5` the linear
coefficient has magnitude at most `13/2` and
`|y|≤1/8`; the losses sum to at most `13/16+33/128`.
For `x≥4/5` use `19/2` and `1/10`, losing at most
`19/20+33/200`. Both leave a positive margin.
For `S=0` a pure magnetic variation gives `8Q<1`
and `Z=N/2−2N²≥N/4`. This includes cold rest.

### 3. Scope

The simultaneous variation need not be one plane wave:
its gradient would require a normal parallel to l
while its magnetic slot requires one perpendicular
to b. Gauss can further restrict electric displacement.
Thus this tests full convexity, not necessity for all
real constrained speeds. It does not replace the
[constrained calculation](AMT-FILLED-MAGNETIC-REVIEW.md).
Nor does pointwise trace positivity alone exclude partial
trapping. In a tilted state the boosted cold covector
changes the subtraction and the spatial dilation itself.
The aligned formula cannot simply be applied in each
parcel frame. Analytic deduction after `47e36f6`.
