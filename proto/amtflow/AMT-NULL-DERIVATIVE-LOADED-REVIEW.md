# Independent review of AT217: longitudinal electric loading

## Freeze

Target: [AT217](AMT-NULL-DERIVATIVE-LOADED.md), working blob
`74ae9581364c025207543de882767606de264fb8`, read before freeze.
Exact analytic falsifier of an OURS action under [relativistic
admission](../../.tasks/task-shatter-relativity.md); no physical run.

Start in the original potential. Check sector closure, axis variation,
both shifts through second order including background efforts, and
the loaded comparison cone. Vary before imposing Gauss; require both
gauge equations, compatible initial data and an independent clock
equation. Reject the argument if the residual cancels for unequal
shifts, requires exterior input or produces only a gauge tail. Bound
the exterior readout at short times and distinguish slab support from
compact three-dimensional support. Controls: equal shifts, zero load,
and reversed load or mismatch.

## Verdict · passes as a necessary planar test

Every nonzero allowed load detects any mismatch at the tested rate.
The effect is in the clock itself. The argument requires a regular
causal linearization admitting smooth planar patches; it does not
construct a compact three-dimensional launch.

### Both electric arguments in the original variables

Use `E=F_xt`, `φ=st+εU`, `F_xt=E₀+εf`, `f=∂x a_t−∂t a_x`.
Rotations about x exclude transverse vector sources. Closure fixes
the remaining magnetic scalar `F_yz` constant in t,x; take it zero.
For either shifted field the clock rest boost preserves `dx∧dt`,
so `W=I=E²/2`, `J=0` identically, including axis variations. Thus
the [overlap](AMT-NULL-CLOCK.md) is `n(E)=E⁴/[4(1−E²/2)]`,
and the background comparison speed obeys `q²=1−E₀⁴/4` since
both background shifts vanish. This is a comparison, not a derivation
of a propagation speed for the modified law.

For `c=h,j` let `C′=c`, `v=U_t`, `w=U_x`, `z=v_x`. Suppress
evaluation at `s²`. The coefficients of ε and ε² in `C(Y)` are
`L_c=2scv` and `T_c=c(v²−w²)+2s²c′v²`. Consequently

    (F+cK)_xt = E₀ + ε X_c + ε² Z_c + O(ε³),
    X_c = f + d_c z,                     d_c = 2s²c,
    Z_c = ∂x(s T_c + v L_c) − ∂t(w L_c).

In particular the acceleration term `−2scw v_t` belongs to the
divergence. The Maxwell and overlap ε² coefficients are respectively
`X_h²/2 + E₀ Z_h` and `B X_j²/2 + n′(E₀) Z_j`, where
`B=n″(E₀)`. Both background efforts are constant, so both Z terms
drop for compact test variations. The ε terms likewise integrate
away. The convergent expansion `n=E⁴/4+E⁶/8+…` gives `B≥3E₀²`.
The [matched pressure](AMT-NULL-EXCEPTIONAL.md) adds
`(M v²−m w²)/2`, with `m=2P′>0`, `M=m+4s²P″=m/(1−2s²/3)`.

### Gauge equations and clock reaction

Varying `a_t,a_x,U` independently gives

    ∂x D = ∂t D = 0,             D = X_h + B X_j,
    M v_t − m w_x = ∂t∂x H,     H = d_h X_h + B d_j X_j.

Decay in x sets D to zero. With `l=d_j−d_h` this yields

    f = −(d_h+B d_j) z/(1+B),
    X_h = −B l z/(1+B),        X_j = l z/(1+B),
    H = α z,                   α = B l²/(1+B).

There is no additional longitudinal closure equation on f; for
example take `a_t=0` and integrate `∂t a_x=−f`. Thus the clock
obeys `(M−α∂x²)v_t=m w_x` with `w_t=v_x`. Multiplication by v
conserves the integral per transverse area of
`(M v²+m w²+α z²)/2` for decaying data. The positive term survives
either sign reversal. At equal shifts or zero load it vanishes and
the clock speed squared `m/M` is below `q²` throughout the interval.

### Exterior signal with an explicit remainder

For `α>0` take `U(0)=g≥0` smooth, compact in x and nonzero,
`v(0)=0`. Then `w=g′`, the momentum `Mv−∂x H` and all electric
perturbations vanish outside the slab; momentum and electric
perturbations vanish everywhere. No acceleration datum is needed.
Write `κ=√(M/α)`. The decaying Green function `G=exp(−κ|x|)/
(2ακ)` has `−α[G′]₀=1`. Hence

    A = v_t(0) = (m/α)(M G*g − g).

At any x strictly to the right of the slab, `A>0`, `A′=−κA`.
Even without decay, an acceleration supported in the slab would
give `0=mκ²∫exp(κx)g dx` upon testing the equation, impossible.

For the decaying solution the Fourier multiplier on g is
`cos(ωt)`, `ω²=mk²/(M+αk²)≤m/α`. Set
`C_r=(m/α)²∫|k|^r |ĝ(k)| dk/(2π)` using angular wavenumber.
Taylor bounds under this absolutely convergent integral give

    |v(t,x)−tA(x)| ≤ C₀ t³/6,
    |w(t,x)−t²A′(x)/2| ≤ C₁ t⁴/24.

For positive t below the distance to the slab with
`t²<min(6A/C₀,12κA/C₁)`, both `δY=2sv` and `δuˣ=−w/s`
are nonzero outside even the unit cone. The bound need not be
uniform as the load tends to zero. This rest-frame counterexample
suffices for a joint-boost requirement. Pointwise equality `j=h`
on the tested interval returns the [AT215 change of variable](AMT-NULL-DERIVATIVE.md);
the test says nothing about other counterterms or nonlinear admission.
