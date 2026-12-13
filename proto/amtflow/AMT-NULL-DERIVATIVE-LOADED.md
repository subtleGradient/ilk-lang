# Can the overlap term keep a different derivative shift?

## Freeze AT217

Use [AT216](AMT-NULL-DERIVATIVE-RESIDUAL.md) with
the completed Maxwell square but an independent shift
inside the full nonlinear overlap. Test weak constant
electric loading with constrained longitudinal variations.
Retain coefficient variations, background linear terms,
Gauss, axis recoil, compatibility and the exact loaded
cone. Seek a finite support falsifier or a surviving
inequivalent shift, with explicit scope of planar data.
Analytic only.

## Result · even an arbitrarily weak electric load forces the same shift

On the indicated family the two shifts must agree
throughout the timelike rate interval for a regular
causal linearization. Then the entire law is the
[AT215 redefinition](AMT-NULL-DERIVATIVE.md). A field
shift left out of the overlap term is detectable even
though that term starts at fourth order at rest.

### 1. Exact longitudinal restriction

Keep `K=dY∧dφ` and take

    L=P(Y)+I(F+h(Y)K)+N(F+j(Y)K,u),
    N=R/(1−W),      u=−∂^♯φ/√Y.

Use the completed Maxwell field `F̃=F+h K` as the
closed variable. Then the remaining shift is `b=j−h`.
Both shifts are exact two-forms for arbitrary smooth
coefficients. Take a constant background `φ=s t`,
`0.9<s²<1.1`, s positive, with constant nonzero
electric entry E₀ along x, no magnetic field and
`E₀²/2<1/16`. This is an exact solution: all gradients
and efforts are constant, K zero. Both shifted fields
agree there, and the comparison cone has
`q²=1−E₀⁴/4<1`.

Take variations depending only on t,x with clock
displacement U and longitudinal electric perturbation
e of F̃. This is an invariant sector by rotations
about x and closure with zero constant magnetic flux.
The clock axis always lies in the t,x plane. A
longitudinal electric two-form is invariant under
boosts in that plane, so its rest energy W equals
its laboratory electric square over two **exactly**.
Thus there is no omitted axis derivative in this
sector and the nonlinear term is the scalar function

    n(E)=E⁴/[4(1−E²/2)].

Its second derivative `B=n″(E₀)≥3E₀²>0` by its
convergent series with positive even coefficients.

### 2. Displacement balance before eliminating the gauge row

Let `l=2s² b(s²)` and use m,M from
[AT216](AMT-NULL-DERIVATIVE-RESIDUAL.md#2-constrained-linear-evolution).
The variation of the second electric argument is
`e+l U_tx`. Terms multiplying `n′(E₀)` include the
second variation of `b(Y) K`, and cannot simply be
ignored by counting powers of the cold field. They
integrate to a boundary because **the full shift**
is `d(B₀(Y)dφ)` with `B₀′=b` and the background
effort is constant. This includes the coefficient
variation and the term with U_tt. The remaining
quadratic density is

    [ M U_t²−m U_x² + e²+B(e+l U_tx)² ]/2.

The displacement perturbation
`D₁=(1+B)e+B l U_tx` is constant in both x and t
by Gauss and longitudinal Ampère. Use the sector
with zero change of this constant, forced for decaying
variations. Then

    e=−B l U_tx/(1+B),      α=B l²/(1+B).

Substitution is legitimate because the partial
derivative of the quadratic density with respect to
e is exactly zero there. The background displacement
term is a linear divergence. The constrained evolution
therefore reads

    (M−α ∂x²) U_tt = m U_xx.

The residual α is positive for any mismatch, regardless
of sign. It is the variance left by minimizing two
positive electric squares, not a gauge mode.

### 3. Strict failure of finite support

If α positive choose U initially a nonnegative nonzero
smooth compact bump in x with U_t zero. The initial
variations of all three electric readouts vanish,
and closure and gauge divergence hold. Outside that
support the unique decaying acceleration is

    U_tt(0,x)=m M/α ∫ exp(−√(M/α)|x−y|)
                           U(0,y)/(2√(M α)) dy > 0.

This follows by direct inversion on the line. As in
[AT216 §3](AMT-NULL-DERIVATIVE-RESIDUAL.md#3-both-signs-fail-for-different-reasons)
the rate change differs from t times this value by
at most `t² sup |U_ttt|/2` on the fixed observation
window. The Fourier solution is smooth for α positive.
At any fixed exterior x the change is nonzero for
arbitrarily short positive times, outside even the
unit cone. Its x derivative there is also nonzero,
so the physical clock axis changes at second order
in time. No lower signal threshold is used when the
tail is exponentially small.

This is a plane test on an infinite homogeneous
background; it is not a finite-energy formation
experiment. The contradiction can also be phrased
locally: if the acceleration had support only in the
initial slab, testing its equation by `exp(√(M/α)x)`
would give zero on the left and a strictly positive
right side after two integrations by parts. Hence
adding a growing homogeneous solution cannot restore
quiet exteriors on both sides. A local causal theory
on arbitrary smooth patches must also admit this
translation-invariant test. Restricting allowable
backgrounds or initial clock profiles would require
a different admission claim.

Thus `j=h` at each allowed s². In particular if the
nonlinear overlap is unshifted then h must vanish.
The conclusion uses a necessary rest-frame test with
the loaded apparatus transformed jointly under boosts;
it does not address arbitrary nonlinear Hessian
counterterms, additional physical fields or a different
constitutive dependence. Analytic deduction after
`efb11a9`.
