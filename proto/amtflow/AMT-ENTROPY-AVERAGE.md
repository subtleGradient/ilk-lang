# Can a nonperiodic skew signal remain near a fixed detector?

## Freeze AT42

Test the [AT41 pressure mechanism](AMT-ENTROPY-SKEW.md) without
periodicity. Assume a smooth unforced completion with the AT41 rest
identities, unchanged shape rate, uniform regularity and a finite
total production bound. Test a nonvanishing late-time mean at a
fixed radius using time-translated limits, retaining any boundary
terms from skew versus total momentum. Distinguish fixed detectors,
moving detectors and isolated late pulses. Analytic only.

## Result · vanishing long-window mean along every strictly slower track

Under the hypotheses below the mechanical variables converge
uniformly to rest. The skew energy inside a fixed-radius ball
has vanishing average on long late intervals, uniformly over
tracks with a strict speed margin below the far-field skew wave.
No confinement radius for the entire solution is assumed. This
does not give pointwise decay of every possible late pulse.

### 1. Conditional class

Use the [AT41 rest identities](AMT-ENTROPY-SKEW.md) including the
virtual stress, isotropic positive smooth coefficients and curl
pair. Assume a smooth local moving completion whose equations pass
to limits of spacetime translates on compact sets, for example
smooth first-order quasilinear equations. As clarified in the
[independent audit](AMT-ENTROPY-AVERAGE-REVIEW.md), require uniform
bounds on first spacetime derivatives of all translated fields
in addition to limit closure. Assume a compact regular state range,
the [AT36](AMT-ENTROPY-CURRENT.md) shape rate, and entropy balance
`div(nu)=production` with continuous nonnegative production vanishing
exactly at shape identity. Require:

* finite spacetime integral of production in the future;
* a uniform spatial L² bound on `u−U,n−1,d,b` at every time,
  where `U=(1,0,0,0)` is the far bath;
* total momentum conservation with bounded local momentum density
  on the tested range, including in the rest limits;
* either the strict weak-load inequality of AT41 with uniform
  margin, or the power law and positive joint Hessian there with
  uniform strict margin at rest limit states.

The first two bounds are inputs, **not** consequences here of an
unspecified coupling. The argument uses proper relativistic shape
and entropy rates before taking a rest limit. Spatial balls and
time averages refer to one bath foliation; transform it with the
data under a joint boost.

### 2. Every late translate sees a static density

Translate around arbitrary events with times tending to infinity.
By the [AT40 compactness and cutoff proof](AMT-ENTROPY-DECAY.md#2-translate-any-supposed-survivor-to-the-origin),
subsequences converge locally uniformly to entire solutions with
zero production, shape I, vanishing projected shear and finally
`u=U`. Those steps only use the hypotheses above, not the momentum
equation. Entropy balance now gives `n_t=0`. Do **not** set the
pressure gradient to zero: the skew field can apply a force.

In an entire limit take time averages from 0 to L. The averages
of W, W_n and R in AT41 are bounded and equi-Lipschitz in space;
extract locally uniform limits J,G,S respectively as `L→∞`.
Fatou gives `∫J≤E_*` for a uniform bound E_* on the skew energy,
and `|S|+|G|≤C J`. Both momentum equations lose only their
endpoint terms after division by L: total momentum and `−d×b`
are separately bounded on compact sets. They need not agree.
Thus distributionally,

    div S=−G grad n,     div[(n²/2+nG)I+S]=0.

The second equation minus the first yields `n+G=constant`;
`n−1` is square integrable and G is integrable, fixing the
constant to one. Exactly as in AT41, integration of the corrected
stress gives `∫J=(3/2)∫(n−1)²`. Both of AT41's pointwise
inequalities pass to these averages since n is time independent.
Therefore `J=0` and `n=1` everywhere. No tightness of the time
averages or convergence of their spatial integrals was used.

In particular every such entire limit has a free constant-coefficient
skew wave. It need not vanish just because J vanishes. But the
mechanical limit is the same at every translated origin, proving
uniform convergence of `u,n,B_shape` to `U,1,I` in the original
solution by contradiction.

### 3. A uniform moving-ball bound on every limiting wave

Put `c₀=√(a(1)c(1))`, `D=√a(1) d`, `H=√c(1) b` (square
roots of the coefficient values). Then `2W=|D|²+|H|²`.
For any track X with Lipschitz constant `v_*<c₀`, radius R₀
and any time interval I, the free limiting solution satisfies

    ∫_I ∫_{|x−X(t)|≤R₀} W dx dt ≤ [4R₀/(c₀−v_*)] E_*.

To justify the uniform constant, avoid cutting off a divergence-free
field and then silently projecting it. Introduce two auxiliary
scalars solely in the free propagator:

    D_t=c₀(−curl H+grad f),    f_t=c₀ div D,
    H_t=c₀( curl D+grad g),    g_t=c₀ div H.

The generator is skew-adjoint on the full L² space by Fourier
transformation and its square is `c₀² Δ` componentwise. The
propagator U₀(t) is unitary and has kernel supported on the
sphere of radius `c₀|t|` by the three-dimensional wave formula
for cosine and sine divided by frequency, with one local derivative
on the latter. On solenoidal data with f,g zero it gives exactly
the desired evolution. No nonlocal constraint projection enters.

Let P(t) multiply by the indicator of the moving ball on all
components. The operator taking initial data to `P(t)U₀(t)`
applied to them, restricted first to a finite interval, times
its adjoint has kernel `P(t)U₀(t−s)P(s)`. The norm is at most
one and the kernel vanishes for
`(c₀−v_*)|t−s|>2R₀` by sphere support. Time convolution with
the indicator of the remaining interval has L² norm at most
its length `4R₀/(c₀−v_*)`. This bounds the squared observation
norm and proves the estimate. Arbitrary intervals follow by
monotone convergence. The extra scalars are not physical modes.

### 4. Transfer the bound to the original solution

Fix a finite window length L. For any sequence of late windows
translate their starting centers to the origin. Subsequences of
the recentered tracks converge uniformly on the window by the
common speed margin. Extract a simultaneous entire solution limit
as above. Local uniform convergence on this finite tube gives
convergence of the window integrals, using translated ball
coordinates. Thus the late limsup of the supremum over tracks
of the **integral** on length L is bounded by the same constant
in §3, independent of L. This transfer works for any continuous
local skew-energy observable that equals W in the rest limit
and has uniformly bounded spatial integral along the solutions.

For all sufficiently late windows of that fixed length, bound
the integral by this constant plus any fixed positive tolerance.
Tile a longer interval with those windows and bound the remaining
fractional window by L times the uniform spatial energy bound.
Divide by the longer duration, send it to infinity and then let
L grow. This proves a zero long-window mean even for tracks
selected after seeing the data. It requires no convergence rate
in the moving nonlinear equations.

The null control is the cold state. At the speed boundary the
kernel strip argument fails; without a uniform energy bound it
would not even apply to a plane wave. Sparse late pulses, singular
solutions, changed entropy or rotation exchange and stronger
density excursions are not excluded. A reversible skew field
alone is insufficient for regular long-lived concentration in
this class. Analytic deduction after `18acd0d`.
