# How long can flat PP energy occupy a moving tube without a cold exterior?

## Freeze AT136

Use the distributional [AT3](AMT-EMPTY-BALL.md) double
divergence and [AT2](AMT-CONE-TRACE.md) stress identities.
No compact support, lower q margin, bounded boosts or global
skew control. Assume finite bounded slice energy and slab
integrability of pressure. Test a bounded radial multiplier
with positive Laplacian tail, including a sublight moving
center and acceleration cost. Seek a finite time-integrated
energy bound independent of slab length for straight motion.
Analytic only.

## Result · a finite residence budget even with noncompact tails

For an eternal flat PP deviation current, energy integrated inside
a ball of radius R moving at constant sublight velocity is
at most a constant times R times the total energy bound.
This includes arbitrarily intermittent visits. There is
no assumed support cone, vacuum interface, first spatial
moment, common bound on rapidity, or uniform gap from q zero.
For a curved trajectory the estimate pays for the total
variation of its velocity. A release with only a future
history gets a weaker logarithmic bound.

### 1. Statement and scope

Keep the [AT2 conventions](AMT-CONE-TRACE.md#1-hypotheses-and-the-mixed-slot-cancellation)
in flat three-space, light speed one. Assume the symmetric
part S of the raised deviation current satisfies

    ∂μ∂ν S^μν=0,       S=(e+p)u⊗u+p η,
    e=P_c(1−q),        p=e/q,       0<q≤1,
    ρ=S⁰⁰,             m_i=S⁰ⁱ,     K_ij=Sⁱʲ−p δ_ij.

This follows from first-index conservation by the
[AT3 test](AMT-EMPTY-BALL.md#1-eliminate-the-skew-without-discarding-its-equations-of-motion)
without moving the skew flux into the energy slot. Here
`K≥0`, `tr K=ρ−e`, `|m|²=(ρ+p)(ρ−e)`, `0≤e≤p`.
Require `ess sup_t ∫ρ dx≤E` and `∫p dx dt<∞` on compact
time slabs, with no bound on the size of the latter integral.
These are hypotheses, not inferred global conservation from
local integrability. In particular the skew may have no
global spatial integral.

On a time interval I let c be a smooth path, `|c′|≤v<1`.
For its middle half J when I is finite of length at least
R, or `J=I` when I is the whole time axis, the claim is

    ∫_J ∫_{|x−c(t)|≤R} (ρ+p) dx dt
        ≤ C R E (1+∫_I |c″| dt)/(1−v)².

Only the case of finite total acceleration is informative
on an infinite interval. The estimate uses bath-coordinate
balls, times and velocities. It applies in another inertial
frame to the corresponding hypotheses and detector there;
it does not identify equal-time balls in different frames.

### 2. A bounded test with positive pressure weight

First use a compact time window of length L inside I,
`L≥R`. Put `y=x−c(t)`, `s=|y|`, `b=c′`. Define f by
`f(0)=0` and the continuous radial derivative

    f′(s)=s/R      for s≤R,
          1        for R≤s≤L,
          (L/s)^(3/2)  for s≥L.

Thus `0≤f≤3L`, `|∇f|≤1`. For `H=∇²f`, `h=tr H`,
the eigenvalues are `f″,f′/s,f′/s`. In particular

    h>0,    |∇f|²/h ≤ 2L,    ‖H‖op≤3h.

Through L the Hessian is nonnegative and through R it
is `I₃/R`. Beyond L, `h=f′/(2s)≤1/(2L)`. The continuous
first derivative avoids shell delta terms. The bounded
weak Hessian may be used by smoothing the test and passing
to the limit against locally integrable coefficients.

For a nonnegative time cutoff χ supported in the window
the double divergence tested on `χ(t) f(y)` gives

    0=∫ [χ H:N + 2χ′ ∇f·(m−ρ b)
         +χ″ f ρ − χ ∇f·c″ ρ] dx dt,
    N=p I₃+K−m⊗b−b⊗m+ρ b⊗b.

To justify the noncompact spatial test multiply first by
a stationary cutoff through radius n, vanishing beyond 2n.
For fixed window all derivatives through order two are
uniformly bounded for large n. Every entry of S is bounded
in magnitude by a constant times `ρ+p`, integrable on
this slab. Dominated convergence removes the cutoff. This
step needs no analogous bound on the antisymmetric entries.

### 3. Control the mixed slots without a dominant energy assumption

Write `w=u_sp/u⁰`. Then

    N=(ρ+p)(w−b)⊗(w−b)+p(I₃−b⊗b).

For `s≤R`, `|m|≤ρ+p/2` gives

    tr N ≥ (1−|b|)² ρ+(3−|b|)p−e
          ≥ (1−v)² ρ+p.

On `R<s≤L`, H is the tangential projector divided by s,
so `H:(I₃−b⊗b)≥(2−|b|²)/s≥h/2`. The square
decomposition gives `H:N≥p h/2`. On the tail, `|m|≤ρ+√(ρp)` and
`‖H‖op≤3h` imply

    H:N ≥ h[p−12ρ−6√(ρp)] ≥ h[p/2−30ρ].

Retaining pressure for the time-cutoff error, these bounds
give, with `b₀=(1−v)²/8`,

    H:N ≥ b₀ 1_{s≤R}(ρ+p)/R + p h/6 − 15ρ/L.

For the mixed time term use `|m−ρ b|≤2ρ+√(ρp)` and
Young's inequality. Its absolute value is bounded by

    4|χ′|ρ + χ p h/12 + 24L(χ′²/χ)ρ.

Choose χ to be the square of a fixed smooth bump rescaled
to the window, one on the middle half, at most one.
The ratio at zeros is handled by `χ′²≤4χ |(√χ)′|²`
using the smooth nonnegative bump itself. Thus `∫|χ′|`
and `L∫(|χ″|+χ′²/χ)` are bounded by numerical constants.
Since `f≤3L` and `|∇f|≤1`, integrating the
identity bounds the detector integral on the middle half
by `C R E(1+∫|c″|)/b₀`, as required.

### 4. Remove the window

On the whole time axis take nested centered windows and
use monotone convergence on their middle halves. In fact
the retained pressure term also bounds the integral of
`p/max(R,s)` on the whole axis, since h is at least
`1/max(R,s)` through L. Letting R decrease to zero gives
a finite integral of `p/s` for finite total acceleration.

On a future half-line there is no free backward extension.
For `[0,T]`, straight motion, integrate ρ alone through
time R at cost at most RE. Each subsequent dyadic block
`[s,2s]` with `s=2^j R` lies in the middle half of
`[s/2,5s/2]`. Thus the residence through T costs at most

    C R E [1+log(1+T/R)]/(1−v)².

The windows have bounded overlap, so for curved paths add
`C R E ∫₀^{3T}|c″|dt/(1−v)²` when `T≥R`.
This argument does not prove finite total future residence
from one-sided data. Both estimates exclude a positive
time-density core in their respective domains, without
requiring tight radiation tails. They concern the flat PP
whole current only; changes to the symmetric stress or
connection require new work identities. No existence or
physical admission follows. Analytic deduction after `8c0bef5`.
