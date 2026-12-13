# Independent audit of AT253 · periodic optical exit

## Freeze

Review [AT253](AMT-NULL-TWO-LOCK-EXIT.md), working-tree Git blob
`6575473c102b9416909bb7768fe710314175bf72`. Analytic only, conditional
on the [AT251 instability](AMT-NULL-TWO-SIDEBAND.md). No physical
[admission](../../.tasks/task-shatter-relativity.md) or compact-data inference.

Require all four checks:

1. Recover the linear symbol and bound the period map even at coincident
   speeds. Exclude faster constraint or mean modes and account for Jordan growth.
2. Try to hide a maximal eigenmode in the electric kernel or erase its
   growth by flat preparation, complex phase or reversal.
3. Check exact data, nonlinear constraints, derivative count and harmonic
   support at each finite expansion order.
4. Reject a circular choice of energy constant, truncation or exit size,
   any unbounded seed dependence in the remainder, or a detector bound
   that fails between consecutive stroboscopic seed sizes.

## Verdict · pass at fixed pump on the stated torus

The frozen blob matches `2ca7d4f`. For fixed sufficiently small `A>0`
and fixed [nonzero h](AMT-NULL-TWO-CONE.md) in the regular chart, the
threshold can be chosen independently of the seed size. The phase of
the prepared momentum pair may depend on that size. Neither a uniform
limit in A nor a smooth compact taper for these times follows.

### 1. An independent high-frequency energy

In mass units the [stationary action](AMT-NULL-TWO-STEEP.md) has no
quadratic wedge term at zero gradients. There `π=a M`, where
`M=(3−2a²)^(−1/2)`, so `C=dπ/da=3M³`. The spatial Hessian is `−M`
and the mixed Hessian vanishes. With the [lock](AMT-NULL-TWO-LOCK.md)
the momentum variation `p_i=C_i f_i′` therefore satisfies

    p_i′ = −K² M_i f_i − (3/2)(f_i−f_other),    K=|k|.

Put `X_i=K b_i f_i`, `Y_i=p_i/b_i`, `b_i=(C_i M_i)^(1/4)`,
`d_i=b_i′/b_i`, `c_i=√(M_i/C_i)`. Suppress i in each row:

    X′ = K c Y + d X,
    Y′ = −K c X − d Y + r,     |r| ≤ const |X_pair|/K.

For real solutions use the periodic quadratic form

    Q = Σ [X²+Y² + 2d XY/(K c)].

It is uniformly positive for large K. Since
`(XY)′=K c(Y²−X²)+Xr`, the order-one terms cancel:

    Q′ = Σ [2Yr + (2d/c)′ XY/K + 2d Xr/(K c)].

Thus `|Q′|≤D Q/K`, also for complex data by summing real and imaginary
energies. At P the form is the same as at zero, giving
`|log |μ|| ≤ DP/(2K)` for **each** multiplier μ. This needs only
positive individual speeds, even at crossings. The scaled potentials
are gradient amplitudes, so this bound does not lose a spatial derivative.

For `k≠0` the remaining coordinate `ik δz−δg_χ+δg_φ` is constant;
the map is triangular with an extra one. At zero the gradients are
constant. The three temporal coordinates are covered by varying
diagonal charge, A and time origin: at launch the first two span the
momenta and `z′=a_χ−a_φ≠0` supplies the third. Differentiating the
periodic profile gives at most one secular power of time. Thus the
positive fundamental growth from AT251 beats the tail and the mean.
On any finite set of harmonics, powers of the period maps cost at
most a fixed polynomial times `exp(γ nP)`; the extra `γ/2` absorbs
it, with bounded end pieces for arbitrary starting phase.

### 2. Visibility and exact flat projection

The inverse of `E+n′(E)=h(a_φ g_χ−a_χ g_φ)` has unit derivative
with respect to its right side at zero. For cosine potentials this
gives exactly the signed sine in AT253. Darkness for a full period
forces `f_i=a_i u`. Differentiating the homogeneous clock equations
shows that a solves the k=0 potential variation. Subtracting u times
that equation leaves, at launch,

    u″(0) = −K² (1−2a_i(0)²/3) u(0).

Here `a_i′=C_i′=0`; the distinct positive rates force `u(0)=0`.
In `(f,p)` the reflection `S(f,p)=(−f,p)` satisfies `SMS=M⁻¹`
for period map M by evenness. A nonzero expanding eigenvector v
cannot obey `Sv=v` (dark case) or `Sv=−v` (zero momentum): either
would imply `μ=μ⁻¹`. This argument uses no conjugation.

Let L be electric evaluation after evolution to the selected phase
and position, `|Lv|=b>0`. Launching `Re[e^{iα}(v+Sv)/2]` gives

    Re[e^{iα}(μ^N Lv + μ^(−N) LSv)]/2

at the detector. Choosing `α=−arg(μ^N Lv)` proves the lower bound,
including negative or nonreal multipliers. The reflected term decays.
All launch norms are bounded above uniformly; the growing signal also
prevents the selected real launch from approaching zero in normalized
units (on the span of v, Sv and their conjugates the rescaled period
powers are bounded). At zero gradient the exact rate inverse is
`√3 π/√(1+2π²)` with positive derivative. Thus ε measures momentum
modulation and the rate modulation is comparable, not necessarily equal.

### 3. Nonlinear closure

Let W be the reduced Legendre energy including `3z²/4`, and
`l=(−1,1)` in φ,χ order. The exact equations read

    g_t = ∂x W_π,    π_t = ∂x W_g − l W_z,    z_t = l·W_π.

The source cancels in `W_t=∂x(W_g·W_π)` and conserves the integrated
diagonal momentum. The principal matrix on the right is a constant
symmetric swap (zero z row and column) times `W″`. At the orbit
`W″=diag(M_i,1/C_i,3/2)` in blocks; positivity persists nearby.
The gradient means and `z_x−l·g` are preserved identically, including
in every Taylor coefficient. Zero initial gradients and z give
`E=G=0` on the weak branch, with no higher momentum corrections.

At order j each product has indices summing to j; a spatial derivative
does not enlarge Fourier support. Thus only multiples through j of
the chosen wave number occur, including zero. For `j≥2` the temporal
convolution after extracting `exp(jγt)` costs at most
`1/[(j−3/2)γ]` times the finite-set constant. All fixed spatial norms
follow on that set. This truncates the **comparison**, not the exact
solution.

### 4. Uniformity through the event

Write the evolution as `U_t=B(U)U_x+S(U)` and comparison as V.
Besides principal transport of `w=U−V`, the difference contains
`[B(U)−B(V)]V_x`, source difference and negative residual. The
first product costs `C‖w‖_Hs ‖V‖_H(s+1)`. Commuting s derivatives
through transport costs at most a constant times
`‖B_x‖∞ ‖w‖_Hs + ‖B‖_Hs ‖w_x‖∞`. In one dimension `s≥4` suffices;
`W″(U)_t` uses only bounded first derivatives via the exact law.
Consequently the energy constant C can be fixed on the two prescribed
balls before J. No high norm of the exact solution enters C.

Choose `(J+1)γ>C`. For `δ=ε exp(γt)≤η≤1` the finite comparison
differs from the orbit by `O_J(δ)` even in `H^(s+1)`. Taylor expansion
of the smooth coefficients through J, multiplying at most one spatial
derivative, leaves `O_J(δ^(J+1))` in Hˢ after cancellation. Time
derivatives on the left are already a finite polynomial. With zero
initial error, integrating the energy inequality costs at most
`C/[(J+1)γ−C]` times that residual envelope. Fix the constants on
the original balls, then shrink η to keep both states strictly inside.
Local continuation covers the whole interval, and smooth electric
reconstruction gives pointwise error `C_*δ²` from the linear signal.

Finally put `d=b exp(−γt₀)`. For all sufficiently large N the linear
signal including ε is at least `δ d/3`. Taking `C_*η≤d/12` leaves
`δ d/4`. For the last admissible N, `η/ρ<δ≤η`; hence one common
threshold for **all** sufficiently small seeds is `η d/(4ρ)` and
the invariant load is at least its fourth power divided by four.
This uses the actual event size in the quadratic error. The time is
within one period of `log(η/ε)/γ` in mass units. The argument ends
there; [AT252](AMT-NULL-TWO-LOCK-RELEASE.md) controls a different,
fixed-duration preparation.
