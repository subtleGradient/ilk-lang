# Can a weak core keep just a fraction of the work?

## Freeze AT237

Use [AT236](AMT-NULL-TWO-VIRIAL.md) for both two-clock
actions without a small total norm. Test a sublinear
radial multiplier centered on a moving trajectory.
Seek a time-integrated local work upper bound excluding
even partial persistent cores below sound speed.
Control time-dependent weights, clock potentials,
origin and far tails, with explicit speed and amplitude
conditions. Distinguish time averages from pointwise
decay and mark the sonic endpoint. Analytic only.

## Result · even a persistent fraction is excluded below sound

Fix `v<1/√3` in the exterior bath. For either
[AT236 action](AMT-NULL-TWO-VIRIAL.md), every smooth
finite-work solution in a sufficiently small pointwise
chart satisfies, for every center with `|y′|≤v`,
every time interval of duration T in the chart, and
`0<R≤T`,

    ∫₀ᵀ ∫_{|x−y(t)|≤R} e dx dt ≤ C 𝓔 T (R/T)^σ.

Time zero denotes the interval start. The exponent
σ is positive and independent of the total work,
the initial support and the gradients of the state.
There is no zero-momentum requirement. Thus even a
core attended by arbitrary outgoing radiation cannot
retain a fixed positive amount of work indefinitely
in a fixed or sublinearly growing ball along such a
path. This does not give pointwise decay at every time.

### 1. A weighted local identity

Use the [subtracted currents](AMT-NULL-TWO-VIRIAL.md#1-subtract-before-taking-the-moment)
and B,J,Z of AT236. Write `z=x−y(t)`, `r=|z|`,
`w=r^(−σ)`, `0<σ≤1/2`. For `V=z·m−B` the exact law is

    ∂t V+∂k Q_k=Z−y′·m,      Q_k=T_kl z_l−J_k.

Take a fixed weak chart of radius d with `e≥|X|²/4`.
Use the AT236 bounds `Z≥α e`, `|m|≤β e` and choose
d small enough that `γ=α−vβ>0`, possible since
`α→1`, `β→√3`. For a finite chart constant L take

    ‖T‖≤L e,      |B|+|J|≤L √e |ψ|.

One can use twice the supremum of the operator norm
of the second state derivative of T and four times
the supremum of the first derivative norm of the
combined currents `(π,j)` added together, by Taylor
and Cauchy–Schwarz. These bounds require only smooth
constitutive functions; no derivative of a solution
is in L. Hence

    |Q|+v|V|≤(L+vβ)r e+(1+v)L √e |ψ|.

The material velocities and all signal cones remain
those of the actual actions; the path speed is an
independent restriction on the detector.

### 2. The potential term and both ends of space

At each time write `I=∫ w e`. It is finite by the
pointwise chart and finite work. For the L⁶ clock
representatives of AT236,

    ∫ w |ψ|²/r² ≤ 4/(1−σ)² ∫ w |∇ψ|² ≤ 16 I/(1−σ)².

Indeed `div(w z/r²)=(1−σ)w/r²`; integrate against
`|ψ|²` and use Cauchy–Schwarz. The origin boundary
vanishes as `O(r^(1−σ))` by local smoothness.
At infinity a cutoff on an annulus of radius A
has derivative error at most `C A^(−σ) ‖ψ‖₆²`
by Hölder; use truncated Cauchy–Schwarz first and
then pass to the limit. This also proves the ordinary
σ zero inequality by using the annular L⁶ tail.

Let χ be the AT236 spatial cutoff now at radius A.
Differentiate `∫χ w V` using the local identity.
Besides `∫χ w (Z−y′·m)` the terms are exactly

    ∫ (χ ∇w+w ∇χ)·(Q−y′ V).

In particular motion of the weight multiplies the
clock potential as well as the momentum. The origin
can again be excised: the flux through its shrinking
sphere is `O(r^(2−σ))` on finite smooth time intervals.
The formula holds almost everywhere for absolutely
continuous paths, or in integrated form by a moving
smooth inner cutoff. The ∇w term costs at most

    σ [L+vβ+8(1+v)L] I

by the weighted inequality. The ∇χ term costs
`C A^(−σ) 𝓔` by the ordinary inequality on all
space and `r≤2A` on the annulus. Replacing
`∫χ w e` by I loses at most `A^(−σ) 𝓔`. Finally

    |∫χ w V| ≤ C A^(1−σ) 𝓔

by bounding `rw` on the ball and using the ordinary
inequality on `ψ/r`. None of these estimates needs
a finite spatial moment of the original solution.

### 3. A uniform time-average test

Choose any `0<σ≤1/2` satisfying

    σ [L+vβ+8(1+v)L] ≤ γ/2.

The preceding bounds give

    (γ/2) ∫₀ᵀ I dt ≤ C (A^(1−σ)+T A^(−σ)) 𝓔.

Set A=T in baseline light units. Inside radius R,
`w≥R^(−σ)`, giving the claimed inequality. For
example the fraction of time containing at least
`b 𝓔` there for any fixed `b>0` is at most
`(C/b)(R/T)^σ` for nonzero work. The original
relative density obeys the same scaling by local
comparability. These statements concern actual
work, not a count of intensity maxima.

At sonic speed the leading acoustic momentum bound
can saturate on a traveling plane wave; the present
argument has no positive γ there. This is not a
finite-work example of sonic confinement. The result
is uniform for paths below any fixed strict speed
margin with the corresponding chart; it makes no
claim after a singularity. Joint boosts carry the
bath, paths and apertures together. Analytic deduction
after `6dd5d3c`.
