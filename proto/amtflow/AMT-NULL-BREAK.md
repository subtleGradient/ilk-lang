# Does an undepleted collision force clock breakdown?

## Freeze AT178

After [AT177](AMT-NULL-SOUND.md) use the exact planar
clock equations after light separation. Derive both
relativistic invariants and test for finite-time gradient
breakdown from the emitted data. Quantify the leading
time with error without a long-time Taylor expansion.
Check clock compatibility, shift current and stress jump
conditions at a candidate sublight discontinuity. Separate
finite-detector conclusions from global planar claims.
Analytic only.

## Result · the sound left by a weak collision steepens to a gradient singularity

For [AT177's unequal proportional packets](AMT-NULL-SOUND.md#3-a-signed-detector-that-cannot-be-a-contact-only-term)
the exact plane solution of the clock comparison breaks
at a time of order `|ε|⁻⁶`. The state remains weak;
the singularity is in a derivative of the clock gradient,
not a zero of q or loss of timelikeness. A two-state
clock shock cannot simply replace it while preserving
all of the original conservation equations.

### 1. Exact propagation once the light strips part

Choose a fixed post-contact time at which the two skew
supports are disjoint and moving apart, as proved in AT177.
They remain separate free null waves throughout the
subsequent smooth clock history. At null field the added
clock current vanishes exactly even on a moving axis.
The scalar therefore evolves throughout the plane by
the isolated Lagrangian `Y²/4`. Put

    φ_t=s cosh θ,    φ_x=−s sinh θ,     s=√Y>0,
    U=(cosh θ,sinh θ),        N=(sinh θ,cosh θ).

The shift current is `s³ U`; gradient compatibility gives
`∂t(s sinh θ)+∂x(s cosh θ)=0`. With vectors denoting
directional derivatives this yields

    3 U log s + N θ=0,       U θ + N log s=0.

Thus with `c=1/√3` the exact invariants and speeds are

    J_σ=θ+σ√3 log s,      (∂t+λ_σ ∂x) J_σ=0,
    λ_σ=tanh(θ+σ atanh c),      σ=±1.

These are relativistic velocity additions, not the sum
of an acoustic and a drift speed. The clock perturbation
on the separation slice is smooth and compact by finite
propagation. The invariants keep their small amplitudes.
In particular for small enough ε the two speed bands
lie respectively above `c/2` and below `−c/2`. Starting
from a common fixed bounded interval, their supports
separate in a further **fixed** time, independent of ε.
Smooth existence up to that time follows from the
fixed-interval argument of AT177. They then stay disjoint
as long as smooth. This applies to the full invariants,
not just the leading signals.

### 2. First breaking time from the fixed-time detector

Choose such a fixed time T and write `j_σ(x)=J_σ(T,x)`.
Since `θ=−ψ_x+O(|∂ψ|²)` and `log s=ψ_t+O(|∂ψ|²)`,
the detector estimate gives

    j_σ(x)=σ√3 ε⁶ L_σ(x−σ c T)+O_C¹(ε⁸).

The estimate holds on a common bounded support enlarged
by the fixed observation time. Both L profiles are nonzero
by the signed moment. On the support of either invariant
the other is now zero, so `θ=J_σ/2`. The corresponding
simple-wave speed is `v_σ(j)=tanh(j/2+σ atanh c)`,
with `v_σ′(0)=1/3`. Until breakdown the exact map is

    x=x₀+(t−T)v_σ(j_σ(x₀)).

Its derivative first vanishes at

    t_break=T+1/M_ε,    M_ε=max_{σ,x} [−v_σ′(j_σ(x)) j_σ′(x)].

The maximum is positive: a smooth nonzero compact profile
has a decreasing segment. At that first zero the numerator
in `∂x J_σ=j_σ′/(∂x/∂x₀)` is nonzero, so a derivative
diverges. Conversely both maps are diffeomorphisms
earlier; combining the disjoint waves with the exact
free skew gives the smooth solution up to that event.

More precisely put `m=max_{σ,y}(−σ L_σ′(y)/√3)>0`.
The uniform derivative error gives
`|M_ε−ε⁶m|≤K |ε|⁸` for a fixed profile-dependent K.
For `K ε²≤m/2`,

    |ε⁶(t_break−T)−1/m| ≤ 2K ε²/m².

Only data on the fixed slice T were expanded. Using
an amplitude expansion of the actual history through
the diverging breaking time would not justify this bound.
The light strips lie outside the acoustic region by
breakdown for sufficiently small ε, so q there is one.
With only a single initial null packet there is no
clock perturbation and no such crossing.

### 3. A sublight two-state shock cannot retain all balances

Work at an event of a putative timelike planar shock in
its inertial rest frame, assuming no skew or surface
carrier. The clock remains a single continuous potential
with bounded one-sided gradients. The tangential derivative
`φ_t=H>0` is common by compatibility; write x,y here
for the two traces of `φ_x`, with `|x|,|y|<H`.
The shift flux must be continuous:

    (H²−x²)x=(H²−y²)y.

If x differs from y this implies `H²=x²+xy+y²`.
The energy flux is already fixed by H times the shift
flux. But the normal stress is

    T_nn(X)=(H²−X²)²/4+(H²−X²)X²,
    T_nn(x)−T_nn(y)=−(x−y)³(x+y)/4.

The second equality uses the shift jump relation.
Its only remaining zero `x=−y` would force `H²=x²`,
outside the timelike domain. Thus even an arbitrarily
weak nontrivial jump cannot satisfy all three requirements.
This is not an entropy selection or a proof against
every weak solution, oscillatory layer or added reservoir.
The clock alone provides no such continuation here.

### 4. Extent of the test

The planar history has infinite transverse energy. For
each fixed nonzero small ε a finite detector past through
the predicted event fits in a sufficiently large initial
ball. The [AT177 cutoff](AMT-NULL-SOUND.md) realizes those
data; any smooth continuation agreeing there must match
the planar history inside the light domain up to breakdown.
This is a conditional obstruction to a globally smooth
compact-data continuation, not a claim that no earlier
failure occurs outside the detector or that the initial
total energy stays bounded as ε decreases. Joint boosts
transport the launch and event, while the shock test
uses its own rest frame. Analytic deduction after `ec69374`.
