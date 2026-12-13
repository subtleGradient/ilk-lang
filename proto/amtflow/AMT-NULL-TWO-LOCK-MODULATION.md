# Does the size direction actually grow in slow time?

## Freeze AT256

Extend [AT255](AMT-NULL-TWO-LOCK-CORE.md) to slow time
for smooth two-scale families. Derive the envelope
dynamics with common acoustic compatibility and
quantitative coefficient control. For a positive
constant-phase profile test a true real eigenvalue
on the constrained envelope space, without assuming
a fitted radial shape. Separate this from any claim
of a Floquet mode of the complete relativistic law.
Analytic only.

## Result · positive constant-phase profiles have a real envelope instability

The negative size direction in [AT255](AMT-NULL-TWO-LOCK-CORE.md)
is dynamically accessible in the corresponding
slow equation. The linearized envelope has a pair
of real nonzero growth exponents. This does **not**
yet transfer the spectrum to a true periodic family
of the parent system.

### 1. Slow compatibility, not a frozen mean

Use AT255 mass units with fast phase θ=t, slow
time `S=ε²t`, position `X=εx`. Require the same
uniform coefficient bounds there on a compact slow
time interval, now also with three slow derivatives.
Precisely, consider periodic-in-θ profiles solving
the expanded equations with `∂t=∂θ+ε²∂S` and
`∇x=ε∇X` through degree three with residual bounded
by `C ε⁴` in `C¹_θ,S H⁴_X`. This is a consistency
test for regular two-scale expansions. It does not
postulate that an arbitrary time history admits such
a lift, or that small residuals stay small over the
full physical interval.

The first spatial gradients are independent of θ,
equal by relative compatibility, and zero by the
mean divergence equation at degree two and spatial
curl, just as in AT255. More explicitly the first
common momentum coefficient is independent of θ;
the degree-two averaged gradient equation gives
zero gradient of the first mean rate, hence the
first common momentum vanishes by the spatial L²
condition. Slow derivatives of the bath are zero.
At degree three the averaged gradient equation has
only `∂S` of the **zero first gradient** on the
left. Thus the degree-two mean rate also vanishes.
There is no freedom to prescribe an independent
spatially varying mean at this order. The first
Maxwell entries again vanish by averaged curls
and divergences at degree two.

Write `J=Re(A(S,X) exp(−iθ))` for the first j
coefficient. As before `b=ε² |A|²/2+O(ε³)`
and the second-order oscillator equation is

    j_tt+j=2 b j−7 j³/9+ε² Δ_X j/3+O(ε⁴).

After projecting the first harmonic and dividing
by ε³ the additional left term is `−2i A_S`,
with the error bounded by `C′ ε` in H³ on the
fixed slow interval by the residual bound and
Sobolev multiplication. The coefficient equation is

    i A_S=−Δ A/6−(5/24)|A|² A.

In particular `A=e^(iλS) Q(X)` with real positive
Q has physical frequency `1−ε² λ` and the exact
profile equation of AT255. A unit uniform amplitude
in this relaxed equation gives the shift `−5/24`,
not the fixed-charge hardening. For a mode of
wave number K its linearized growth squared is
`(K²/6)(5/12−K²/6)`, agreeing with the independent
[AT251 Floquet test](AMT-NULL-TWO-SIDEBAND-REVIEW.md).
Uniform amplitude is just a coefficient check,
not a finite-work solution on all space.

### 2. A real growing mode, not just an energy comparison

Let Q be a positive localized smooth solution as
above with `λ>0` and the stated spatial regularity.
In the rotating frame perturb by `u+i v`. The
linear system is

    u_S=L₋ v,        v_S=−L₊ u,
    L₋=−Δ/6+λ−(5/24) Q²,
    L₊=−Δ/6+λ−(15/24) Q².

Both are self-adjoint on H². Since Q tends uniformly
to zero, multiplication by Q² is compact from H²
to L² by local Rellich compactness and small tails.
The essential spectrum begins at λ. For compact
smooth f, integration using `L₋ Q=0` gives

    (f,L₋ f)=∫ Q² |∇(f/Q)|²/6.

This implies nonnegativity by density and simplicity
of the kernel: any zero form vector, approximated
in H¹, has zero quotient gradient on each compact
set by positivity of Q there. Hence on `Q^⊥` the
operator B given by restriction of L₋ has a strictly
positive gap. Denote orthogonal projection by Π.

The dilation tangent `f=(3/2)Q+X·∇Q` belongs to
`Q^⊥` and has `(f,L₊ f)<0` by [AT255 §4](AMT-NULL-TWO-LOCK-CORE.md#4-integral-tests-and-size-direction)
(the stationary functional there has Hessian `2L₊`).
For integrability, outside a large ball the profile
solves `−ΔQ/6+VQ=0` with `V≥λ/2`. Comparison with
`C exp(−b |X|)` for `0<b<√(3λ)` gives exponential
decay by the exterior maximum principle since Q
vanishes at infinity. Local elliptic estimates on
unit balls give the corresponding weighted H²
integrability with any smaller exponent. Thus the
tangent is in the form domain with no radial shape
assumption.

On `Q^⊥` consider the closed form

    a[y]=‖B y‖₂²−(5/12) ‖Q B^(1/2)y‖₂²,    y∈Dom B.

It represents `B^(1/2) Π L₊ Π B^(1/2)` in the
form sense. The subtracted term is infinitesimally
form bounded by spectral interpolation and compact
in the graph norm of B: `B^(1/2)y` is bounded in
H¹ for bounded graph norm, then use local compactness
and the decaying multiplier. The leading form has
a positive lower bound. Testing `y=B^(−1/2)f`
gives a strictly negative value, so there is a
negative eigenvalue `−σ²` by the variational
principle. Equivalently, a minimizing unit sequence
is bounded in graph norm, its negative term converges
along a weak subsequence, and a negative infimum
forces the limit to have norm one by rescaling.
In particular one may take

    σ² ≥ −(f,L₊ f)/(f,B⁻¹ f) > 0.

Set `u=B^(1/2)y` for that eigenvector. Testing the
form against `B^(−1/2)g` for `g∈H¹∩Q^⊥` gives
`Π L₊u=−σ² B⁻¹u`. Elliptic regularity first gives
u in H², and this identity makes `L₊u` itself H²
after adding its Q component. Therefore
`v=−L₊u/σ` satisfies `L₋v=σu`, including the
correct unprojected second row. This constructs an
actual `exp(σ S)` solution, and reversing the sign
of v gives its decaying partner. A common phase
rotation changes neither conclusion.

### 3. Scope of the instability

The growing direction is tangent to fixed leading
envelope norm. It is not a statement about the
exact conserved charges at all orders. In bath units
the putative time scale is `1/(m ε² σ)` if a
controlled dynamical reduction transfers this mode.
No such transfer, radiation condition, nonlinear
collapse or survival follows from coefficient
matching. Sign-changing and spatially rotating
complex profiles need different kernel arguments.
The calculation uses the same jointly transformed
bath as AT255. Analytic deduction after `c95ae1e`.
