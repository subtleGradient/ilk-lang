# AT177 independent check: sound after light has left

## Analytic freeze

Review [AT177](AMT-NULL-SOUND.md) working blob
`2e4a97dc5981c3a0242b2e937bd3b624b9f53be0` against the
[AT175 action](AMT-NULL-CLOCK.md). Exact identities and uniform
small-amplitude bounds on a fixed finite window only. No run or
[physical admission](../../.tasks/task-shatter-relativity.md).

* Require exact absence of both skew components at the detector.
  Test the nonlinear transport argument with arbitrary clock gradients
  in the small chart, including at zeros of either pulse.
* Reconstruct the signed current and both outgoing projections.
  Check the mean, first moment, exchange of incident strengths,
  equal strengths and deletion of one wave.
* Bound the measured error including field distortion, clock feedback
  and the opposite branch. Reject an amplitude-dependent late limit.
* Exhibit compact constrained launch data and a causal margin for
  the entire line measurement. Distinguish local from global null data.

## Decision

**Pass for the prepared finite-window experiment.** Both sound
directions have the stated signed moment. The skew vanishes exactly
at the detectors; the isolation of a single linear sound branch is
asymptotic. The compact construction needs null launch data only in
the relevant past, not in the exterior taper.

### Actual support

Put `p=1+a`, `v=−g/p`. A longitudinal boost gives

    W = [(1−v)/(1+v)] F² + [(1+v)/(1−v)] G²,
    I = 2FG,    J = 0.

In particular the interaction `4F²G²/(1−W)` and **all first
derivatives** vanish on either coordinate axis. The boost preserves
the transverse slots; derivatives of W in transverse velocity
directions vanish there by the absence of transverse momentum and
mixed longitudinal/transverse stress. Thus no omitted equation forces
another component. The Gauss constraints involve only longitudinal
entries, and `g_t=a_x` constrains time evolution, not spatial jets.

In the smooth evolution `U_t+A(U)U_x=0`, `U=(F,G,a,g)`, prescribe
any small jets of G,a,g on a slice with F identically zero. The
left-moving Maxwell wave and independent nonlinear clock solve the
full equations, so `A_Fj(0,G,a,g)=0` for every `j≠F`. This does
**not** set `A_FF` to one on that background. Smooth division of
the off-diagonal entries by F gives a bounded multiplier of F along
paths of speed `A_FF`, even at a zero with nonzero slope. Interchange
F,G for the other row. The paths are invertible on the smooth window;
their displacement from free transport is bounded by the duration
times `sup |A_ii(U)−A_ii(0)|=O(|ε|)` for either row.

For profiles supported in `[-r,r]`, the free interaction has
`|x|+|t|≤r`. Its projections `y=x−σct` lie in `[-r,r]`.
Take detector half-width `d>r` and fix T with `cT>d` and
`(1−c)T>d+r`. The two detector intervals are disjoint and the
positive gap to either light strip absorbs the path error. This
proves actual separation without assuming undistorted outgoing light.

### Signed source and outgoing moments

At `p=1,g=0`, `W_p=0`, `W_g=2(F²−G²)`. The free current is
`(Yp,−Yg)`; the interaction adds `4F²G²(W_p,W_g)/(1−W)²`.
The latter spatial term is the same recoil term needed for
[symmetric energy flux and momentum](AMT-NULL-CLOCK.md#1-a-scalar-medium-with-explicit-energy-and-reaction).
Current conservation therefore gives `3a_t−g_x=8ε⁶ K_x` to leading
order, with K as in AT177. Since `g_t=a_x`, applying
`∂t+σc∂x` to `a−σcg` gives the source divided by three, with
the **same** sign for both σ.

Independently test the outgoing sixth coefficient against any smooth
weight w. Put `u=x−t`, `z=x+t`, `α=(1+σc)/2`, `β=1−α`.
Integrating along rays and moving the spatial derivative onto w gives

    ∫ w L_σ dy = −(4/3) ∫∫ w′(αu+βz)
                         [f²(u)h⁴(z)−f⁴(u)h²(z)] du dz.

The factor includes the half Jacobian. Weights 1 and y give zero and
`−(4/3)(λ⁴−λ²)∫f² ∫f⁴` for `h=λf`. Swapping profiles reverses
the first moment; deleting either gives exact uniform clock by the
axis solution. A zero moment alone is inconclusive: take `h=f` an
even positive bump strictly decreasing outward inside its support.
Write `M_j=∫fʲ`, `V_j=∫u²fʲ/M_j`. For `w=y³` the result is
`−4σc M₂ M₄ (V₂−V₄)`. This is nonzero since reweighting by f²
strictly lowers the mean of u² (oppositely ordered functions).

### Error at the detector

One can avoid differentiating the solution map eight times. On the
fixed window the positive symmetrizer near rest gives `O(|ε|)` for
the perturbation in, say, spatial `H⁸` by the differentiated energy
estimate and small-data continuation. The equations give the same
bound for one time derivative in `H⁷`. In the planar Maxwell equations
the differences of efforts from vacuum are smooth and at least cubic
in the fields, uniformly for small clock data. Moving their first
derivatives to the right of the free system and integrating gives
`O(|ε|³)` field error in `H⁷`, with time derivative in `H⁶`.

Keep the pure clock principal part nonlinear and treat the divergence
of the interaction current evaluated on the solution as a source.
It is `O(|ε|⁶)` in `H⁷` by the explicit W above. The pure clock
system is symmetrizable near rest with bounded coefficient derivatives;
zero incoming data and its forced energy estimate give `O(|ε|⁶)`
in `H⁷` for `(a,g)` and in `H⁶` for their time derivatives.
Consequently pure clock nonlinearities cost order twelve. In the
degree-six current, replacing one field by its error costs order
eight, expanding the denominator costs order eight, and changing
the axis costs at least order twelve. These orders survive one
divergence in `H⁶`. Free transport of the residual thus gives the
claimed uniform C¹ error by Sobolev embedding and the equations.

At `x=y+σcT`, the other sixth coefficient vanishes. Both `2a` and
`Y−1=2a+a²−g²` therefore have the same leading signal as `a−σcg`.
For any of the three observables the first moment error on `[-d,d]`
is at most `C(T,d,f,h,t_launch) d² |ε|⁸`, preserving a nonzero
leading sign for small enough amplitude. No long-time estimate follows.

### Finite realization

Launch at `t₀<−r`. Enclose both detector segments and their entire
unit-speed past down to launch in a ball of radius greater than
`cT+d+T−t₀`. On the launch slice take vector potentials
`(0,0,−∫₀ˣ E_y ds)` and `(0,∫₀ˣ b_z ds,0)` using the incident
profiles. Multiply each by a fixed smooth compact cutoff equal to one
on that ball, then take curls to obtain D and b respectively.
Inside, `D=E` because the waves are disjoint; outside, invert the
regular constitutive map at uniform clock and initialize its current
consistently. The curls satisfy both constraints and are small in every
fixed Sobolev norm as ε tends to zero. The three-dimensional solution
thus exists on the chosen window, and the [AT175 outer cone](AMT-NULL-CLOCK.md#3-the-surviving-speed-bound)
and local uniqueness give the planar trace on both segments. This
proves a finite line measurement, not a global radiation integral.
