# Independent check of reversible skew binding

## Freeze ATR41 · 2026-12-13

Audit [AT41](AMT-ENTROPY-SKEW.md) (freeze `0094c93`, draft blob
`a341686`) under the [relativity gate](../../.tasks/task-shatter-relativity.md).
Analytic only, flat η, three spatial dimensions, exact periods in
the bath. Treat the rest closure as a hypothesis.

Require the entropy cutoff to kill production without assuming finite
total entropy, and check the shear-free reduction with the stated
decay. Vary the finite volume and both fluxes; test dilation and
anisotropic strain. Use a nonconstant coefficient to distinguish
force signs. Reject any virial requiring equal momenta, a first
moment of energy or an uncompensated pressure integral. Recheck the
weak bound for either slope and minimize the full second variation
before averaging; test the endpoint and the first gap above it.

## Verdict · freeze `d4c6150`

**Pass under the stated hypotheses.** The negative isotropic term
in the averaged stress is essential. The strong exclusion through
`p=2` uses joint curvature, not the frozen wave speed. Neither the
moving exchange law nor its causal cone follows from this check.

### Entropy and rest

Integrate `∂·(nu)=σ≥0` over one period and a ball. The end caps
cancel at each finite radius. The integral of σ is nondecreasing
in radius and tends to zero by the lateral flux hypothesis, so σ
vanishes everywhere. For a smooth spatial cutoff the equivalent
test needs the current paired with the cutoff gradient to vanish.
A radial current of size `r⁻²` at infinity is square integrable
but carries constant flux; dropping the boundary test would fail.
The alternative relative balance works if its flux kills that
boundary term and its sink controls σ.

Maintained `B=I` in the [proper shape rate](AMT-ENTROPY-CURRENT.md#2-proposed-finite-shape-extension-in-physical-components)
sets `2 dev sym L=0`. In the [kinematic identity](AMT-ENTROPY-DECAY.md#3-eliminate-rotation-and-expansion-without-a-period)
use `z=u−U` and a spatial cutoff `φ(x/R)²` over one period.
Time derivatives integrate out. The current
`2z θ−div(z⊗z)` costs a mixed term absorbed by `φ²θ²/3`
and a second derivative of the cutoff. Thus

    ∫ φ²(θ²/3+|Ω|²) ≤ C R⁻² ∫ |z|² → 0.

So the projected gradient vanishes. Along a spatial line initially
orthogonal to the spatial velocity, the directional derivative of u
is minus the acceleration times that velocity component. The component
stays zero by uniqueness. Any deviation therefore persists along an
entire line, contradicting bounded derivatives and spatial L². Only
`u=U` and then `n_t=0` follow here; the old material-only momentum
argument cannot set n to one.

### Work and force signs

For `D=det F`, vary `D W(n/D,Fd/D,Fb/D)` at identity in direction A.
The result is

    (W−nW_n−E·d−H·b) tr A + E·Ad + H·Ab.

The two dot products sum to `2W`. Dilation `F=λI` independently
gives the derivative of `λ⁻¹ W(n/λ³,d,b)`, namely `−W−3nW_n`.
Stretching only along d with b zero leaves d fixed, giving
`W−nW_n`. Both match minus the proposed stress contraction.
The material volume energy `mn+n²/(2D)` supplies `−n² tr A/2`.

For a local sign control take `d=e_y`, `b=0`, `n=n(x)` at one instant.
Then `b_t=a_x e_z`, `∂t(−d×b)=−a_x e_x` and `div R=a_x e_x/2`.
The residual is **minus** `W_n grad n`. In general the directional
derivatives of E,H in the curl products cancel those in `div R`
by isotropy and zero divergences. What remains in component i is
`∂i W−d·∂i E−b·∂i H=−W_n ∂i n`. The energy sign also checks:
`W_t=div(E×H)` at fixed n.

### Signed virial and curvature

Set `h=⟨W_n⟩`, `J=⟨W⟩`. Periodicity kills each momentum derivative
separately. Total balance becomes `0=grad(n²/2+nh)−h grad n`,
so positivity and the cold exterior fix `n+h=1`. Subtracting bath
pressure leaves `n²/2+n(1−n)−1/2=−(1−n)²/2`. The resulting stress
is bounded in norm by `C[J+(1−n)²]` with bounded coefficients on
the sampled range. Testing against `x φ(x/R)` costs only its L¹
shell tail since `|x|/R≤2` there. Its integrated trace gives

    ∫ J = (3/2) ∫ h² ≤ (3/2) ‖h‖∞ K₀ ∫ J.

This uses `|W_n|≤K₀W` even for opposite slopes. Strict contraction
forces vacuum skew and bath density, including when `K₀=0`.

For `q=(d,b)` and variations `(s,v)` of `(n,q)`, the full second
variation of the power-law energy is

    n^p |v+p s q/n|² + s²[1−p(p+1)W/n²].

Choosing v to cancel the square tests the missing mixed direction.
Strict positivity at every event gives `p(p+1)J<n²`. With
`pJ=n(1−n)` this means `1≥n>(p+1)/(p+2)`. The trace factors as

    J−3h²/2 = (1−n)[(2+3p)n−3p]/(2p).

The lower density bound exceeds the trace root by
`(2−p)/[(p+2)(2+3p)]`. At `p=2` both thresholds are `3/4` and
the strict bound still suffices. At `p=3`, `n=0.81` lies between
`4/5` and `9/11`: even constant-in-time `W=J=n(1−n)/3` passes
curvature with negative trace. This is a local algebraic check
of the gap, not a periodic solution.
