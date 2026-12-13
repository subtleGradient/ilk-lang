# Independent audit of AT133

## Analytic freeze

Review [AT133](AMT-ROTATION-RESTORING.md), worktree blob
`ae2c03dd44105e666c5f4ef73fbff9557988115c`, against the
[AT132 control](AMT-ROTATION-GAPLESS.md). Check the sign, domain and
constant in the convex lifetime estimate; challenge endpoint-only
convexity. Independently select the energy root, bound stiffness and
recover the full period including its weak limit. Check signed exchange,
the full-gradient symbol and a regular solenoidal leakage witness.
Reject inferences from a bath orbit to localized survival, source
closure or [physical admission](../../.tasks/task-shatter-relativity.md).
Exact algebra only.

## Verdict: passes within the stated canonical model

**Lifetime.** Uniqueness keeps both vectors fixed by every rotation
about the launch axis, hence collinear. Continuity forbids crossing
`u=0` at positive energy. For `F(s)=h(Re,se)` the secant slope
`E/u` is at most `F′(u)=R′`. Thus the derivative of
`A(R)=∫₀ᴿ √(1/a−s²) ds` is, in time, at least `uR′≥E`.
The available area is strictly less than the quarter disk `π/(4a)`
at every regular time since `u>0`. This bounds the supremum of
times, without identifying a failure mechanism. The compact version
requires admissible plateau data and unique unit-cone dependence.

Endpoint stiffness alone really is insufficient for this proof.
Take `x=|d|²/δ²` and `h=1+(2x−1)(1−x)²+x/4`. It vanishes at
zero; at launch `x=1` its first two x derivatives are `1/4,2`,
so even the full momentum Hessian is positive there. Yet
`uR′=2x h_x=1/2<5/4=E`. This challenges the inequality, not
the possibility of a different lifetime bound.

**Orbit.** Completing the square gives
`(m−a u²)²=m²−4aK`. The positive square root is forced by
the cold branch; it cannot change sign since `m≥3/4` and
`4aK≤1/8`. Rationalizing gives `u²=4K/(m+g)`. In particular
`g/m≥√7/3`, so the least derivative stiffness
`m−3a u²=3g−2m≥(√7−2)m>0`. At `±R_*` the momentum derivative
is `∓κR_*³`; the flow crosses zero momentum rather than stopping.
Inside, `R′=g u` has fixed sign on each half orbit. Reflection
symmetry gives four equal quarters for return to the **same** state.

With `s=R/R_*`, direct substitution in `dR/|R′|` yields

    T/4 = (κE)^(-1/4) ∫₀¹ [√((m+g)/2)/g] ds/√(1−s⁴).

The bracket lies between `1/√g≥1` and `1/g`, with the latter
bounded by `[(1−η)²−ξ]^(-1/2)`. The endpoint weight is integrable
and the bracket tends uniformly to one at fixed positive κ as
`E↓0`. Hence `ω ~ π(κE)^(1/4)/(2I)` in bath time. Zero energy
itself is the rest state, not a finite-period oscillator.

**Exchange and leakage.** The new force contributes `−∂t V` to
the old energy balance and `+∂i V` to the old momentum balance
(`p_i=−d·∂i r`). Adding V to energy and subtracting `V I` from
stress cancels both; the radial force and symmetric stress add no
torque. Neither the derivative Hessian `g I−2a X⊗X` nor the cold
linearization receives a potential term. For full gradients the
normal exchange swaps momentum and normal gradient and annihilates
tangential gradients. Its norm is one; sandwiching it between
positive Hessian square roots bounds speeds by `g≤q≤1`. The
undifferentiated r equation adds zero principal speed when gradients
are independent compatible entries. This is a local front test.

Write the constant x component of r as c. With d zero and
`f(x)=b x+ℓ x²/2`, the gradient flux divergence is y-directed
and x-dependent, so its own divergence vanishes. The remaining
`∂t div d=2c f′(a f″−κ f)` equals `2acbℓ` at zero. Choose small
nonzero coefficients with `1−ac²>3ab²` for a regular open patch.
Thus even arbitrarily weak data can leak despite recurrence on
uniform data. The added storage is a constitutive choice; it does
not repair PP induction or provide a material launch mechanism.
A nonzero uniform energy density on all space has infinite energy.
Neither finite-energy recurrence nor spatial stability follows.
