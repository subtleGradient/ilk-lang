# AT178 independent check: first clock crossing

## Analytic freeze

Audit [AT178](AMT-NULL-BREAK.md) working blob
`c8feb7400bff8784e707ab2fc4634c3d78a4ddc0` against the
[clock action](AMT-NULL-CLOCK.md) and [outgoing data](AMT-NULL-SOUND.md).
This is a mathematical test of the comparison law only, with no run or
[physical admission](../../.tasks/task-shatter-relativity.md).

* Require exact decoupling on moving clock backgrounds and separation
  of the full acoustic data on a fixed slice. Check both characteristic
  signs and inversion, including a single incident strip.
* Reconstruct the first singularity and its coefficient from a uniform
  fixed-time derivative bound. Reject secular extrapolation, an earlier
  map failure, or an inference of uniform compact-data energy.
* Test every timelike pair by signed fluxes in the front frame. Check
  a nontrivial current-matched pair and the equal and opposite limits.
  Distinguish failure of a jump from failure of every weak continuation.

## Verdict · pass for the planar comparison

**Separation.** In the chosen polarization `R=4F²G²`. On either
axis both R and its differential vanish, so every first derivative
of `R/(1−W)` vanishes even for a varying timelike clock. The Hessian
need not vanish. It is the *effort correction along the solution*
that is identically zero and hence has zero spacetime derivative.
After [AT177 §1](AMT-NULL-SOUND.md#1-separation-in-the-nonlinear-system)
orders the actual supports left G, right F, free translation preserves
that condition. Together with the isolated clock this gives the unique
smooth evolution. Deleting one incident wave makes this construction
valid from launch with `φ=t`.

**Both families.** Write `l=log s`. Expanding the divergences of
`s³U` and `sN` (the latter is potential compatibility) gives
`3Ul=−Nθ`, `Uθ=−Nl`. Thus

    (U+σcN)(θ+σl/c) = (σ/c)(Ul+c²Nθ) = 0,    c²=1/3.

The time component is positive; dividing gives
`λσ=(tanh θ+σc)/(1+σc tanh θ)`. Inverting gives `2θ=J₊+J₋`,
`2l=c(J₊−J₋)`. Transport bounds both by their small slice data,
keeping Y near one and W small on the freely moving light strips.
If the initial acoustic support at light separation has width D,
the right family's left edge and left family's right edge separate
after any fixed delay greater than `D/c`, since their speeds have
opposite signs and magnitudes above `c/2`. Fixed-window existence
allows this choice before shrinking ε. This argument includes tails
of higher order than the detector signal.

**First crossing.** On that later slice T, `Jσ=σ(a−σcg)/c+O_C¹(ε¹²)`.
Apply AT177's fixed-window estimate over the entire bounded support.
For `h=λf`, `λ>1`, the moment is
`−(4/3)λ²(λ²−1)∫f²∫f⁴<0` in each direction. Thus each compact
`Lσ` has slopes of both signs. With `jσ=Jσ(T,·)`, the isolated
speed satisfies `v′=(1−v²)/2`, giving uniformly

    −∂x vσ(jσ) = −σ ε⁶ Lσ′(x−σcT)/√3 + O(ε⁸).

The maximum changes by at most the sup error. Hence for AT178's
positive m, `|Mε/ε⁶−m|≤Kε²`. The simple-wave maps extended through
zero data are translations at infinity with Jacobian
`1+(t−T)∂x vσ(jσ)`. They invert globally before `T+1/Mε`; the two
nonzero regions move apart. At equality the maximizing ray has
`jσ′≠0`, so its spatial derivative of J diverges. The change back
to the clock gradient is nonsingular (`det ∂(φ_t,φ_x)/∂(l,θ)=−s²`).
Taking reciprocals with `Mε/ε⁶≥m/2` gives exactly the claimed
`2Kε²/m²` scaled time error. No long-time remainder enters.

**Shock.** In the planar front frame compatibility fixes H. For
`X=φ_x`, `Y=H²−X²`, the normal shift and energy fluxes are `−YX`
and `−HYX`. Equal shift flux for distinct x,y requires
`H²=x²+xy+y²`. The normal stress difference factors as

    (x²−y²)[2H²−3(x²+y²)]/4 = −(x−y)³(x+y)/4.

For example `(H,x,y)=(1.3,0.7,0.8)` gives `Y=1.20,1.05`,
common shift flux `−0.84` but stress difference `+0.000375`.
Equal traces are trivial; opposite distinct traces require `Y=0`.
Thus a bare two-state front fails even though energy flux matches.
This does not select a continuation.

**Local scope.** The breaking ray is strictly sublight and approaches
the event from inside its past cone. A compact cutoff covering that
cone with margin therefore inherits the derivative obstruction if
smooth evolution persists there. Its required radius grows with the
flight time. Neither a uniform energy bound nor a first failure time
for the exterior follows.
