# Does arbitrarily large reference creep reopen weak survival?

## Freeze AT81

Challenge [AT80](AMT-DIRECTION-SCATTER.md) without compactness
or derivative bounds on the advected reference shape. Avoid any
limit passage requiring uniform label regularity. Determine
which observable derivative bounds remain essential to the
estimate, and give a precise criterion for energy-norm scattering.
Test whether persistent invisible reference data and gauge energy
loss at high frequency are distinguishable. Analytic only.

## Result · no reference bound is needed for the visible decay

In the directional law let A range over **all** positive
unimodular shapes with no uniform bound on A or its derivatives.
Assume an actual global smooth compatible solution, regular
on each compact spacetime set. Fix the coefficients, an initial
relative energy ceiling and a uniform bound on the first
spacetime derivatives of `w,K` only. Assume uniformly small
`h,w,C,K` as in [AT80](AMT-DIRECTION-SCATTER.md). Then the
spacetime and negative-norm scattering estimates of AT80 hold
at sufficiently small amplitude, independently of A. If in
addition h and C are uniformly continuous in spacetime in the
rotation-free triad, all four visible entries decay uniformly.
There is no requirement that the invisible reference recover.

### 1. Where derivatives do and do not enter

Use the actual total stress and entropy divergence, not an
equation differentiated in the reference entries. At every
regular point the [directional moment and its virtual-strain
derivative](AMT-REFERENCE-DIRECTION.md#2-uniform-derivatives-and-reciprocal-work)
are bounded uniformly by angular averaging. Hence:

* Relative energy and flux estimates of [AT79](AMT-DIRECTION-DECAY.md)
  hold uniformly. The constitutive range in these algebraic
  estimates uses M(A) and its fourth angular moment, not the
  raw components of A. The shape-force derivative at fixed M
  stays uniformly invertible since M ranges in a bounded set
  with compact closure and the cold derivative is independent
  of M. Thus `|C|≤c[√Q+|h|(|h|+|K|)²]` without compactness
  of A or differentiating this inequality.
* The full stress in the momentum equation remains inside a
  divergence. For the vacuum part, converting `K ∂P` into
  `∂(K P)−(∂K)P` with P the nonvacuum effort correction
  needs only the derivative of K. Derivatives of coefficients
  containing M may be large; they stay inside the distributional
  derivative. The estimate on a derivative of an L² function
  in H⁻¹ does not see their magnitude.
* The shape row uses `∂w`, because triad rotation and transport
  divergence multiply C and the nonlinear projection remainder
  contains `|w|²|∂w|`. The continuity row uses no derivative
  bound. These are sufficient bounds for this argument, not
  a necessity theorem for other approaches.

All cutoff estimates in [AT80 §§1–3](AMT-DIRECTION-SCATTER.md#1-a-norm-paid-for-by-first-derivatives-at-low-frequency-only)
therefore apply. In particular the proof no longer requires
any converging sequence of translated material charts. This
does not supply a uniform local lifespan for badly conditioned
label data or allow a singular material map at a finite event.

### 2. Return from spacetime bounds to observables

Write `U=(h,w)`. On any fixed spatial ball, translated arbitrarily
at each time, the local L² norm of U is bounded by its global
high-frequency L² norm plus the ball's square-root volume times
the low-frequency L∞ norm. The sum is square integrable in
time by AT80. The same is true for C using its global spacetime
bound. Uniform continuity then precludes late peaks: a fixed
nonzero amplitude would fill identical small spacetime boxes
along a subsequence with disjoint time intervals, contradicting
the bounds. This proves uniform decay of h,w,C without AT79's
compactness passage. Without the added continuity hypothesis
one still has the local spacetime bounds, not necessarily their
pointwise consequence for h,C.

For the lab flux X the scattering proof used no ∂A. Uniform
pointwise decay does require care: X itself may not have a
uniform spatial derivative bound. Instead `X−(E_lab,b_lab)`
is bounded in magnitude by

    c[(|h|+|C|)² |K|+h² |C|].

This tends uniformly to zero once h,C decay. Thus translated
pairings of the **actual inertial entries** with each fixed
compact smooth test tend to zero by AT80's free-wave argument.
The derivative bound on K gives uniform pointwise decay of K
and then X. This avoids differentiating the reconstructed
polarization. The bath, slices and observation windows are
transported together under boosts, as in AT80.

### 3. What is missing for strong scattering?

Let `X_+` be the L² free datum of AT80 and `𝒞` the free curl
generator. Then

    ‖X(t)−exp(t𝒞)X_+‖₂ → 0
       iff   lim_{N→∞} limsup_{t→∞} ‖1_{|k|>N} X̂(t)‖₂ = 0.

Use a unitary spatial Fourier transform in the far bath.
Indeed at any fixed N the low band error is bounded by
`√(1+N²)` times the H⁻¹ error. The high band of the free wave
has constant norm there by unitarity at each frequency and
tends to zero as N grows. Triangle inequalities give both
directions. A uniform positive-order spatial Sobolev bound
on X suffices. This is a diagnostic criterion, not an evolved
cutoff or a claim that energy dissipates when it leaves a band.

For a norm control alone consider the sequence of compact
solenoidal fields

    f_j=curl[j⁻² χ(x/j^(2/3)) sin(j x₁) e₂]

for a nonzero smooth compact bump χ. The leading entry is
`j⁻¹χ cos(j x₁)e₃`, so sup size tends to zero, first spatial
derivatives stay bounded, and squared L² norm tends to
`‖χ‖₂²/2` by rescaling and oscillation. The H⁻¹ norm is
`O(1/j)` from the undifferentiated potential. Thus those
single-slice bounds alone do not imply frequency tightness.
These are test functions, not a claimed solution developing
a cascade.

In contrast, there are actual stationary zero-visible-energy
states with reference distortion: take a compact volume-preserving
label diffeomorphism, u at rest, unit specific entropy, choose the
natural metric to give `B=I`, and K zero. The original A can
vary while pressure stays constant, all rates vanish, and the
field spectral tail is identically zero. This compatibility
example makes no claim of exact finite-time preparation from
cold data. It separates a static reference record from unresolved
high-frequency wave energy. Analytic deduction after `10a7a02`.
