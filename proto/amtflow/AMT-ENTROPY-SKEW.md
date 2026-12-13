# Can reversible skew energy support a recurrent entropy core?

## Freeze AT41

Let a reversible vector pair exchange pressure and momentum with
[AT36](AMT-ENTROPY-CURRENT.md), without changing its elastic shape
rate or introducing new dissipation. Test isolated smooth periodic
states in the bath with finite relative energy. Use an isotropic
quadratic rest energy `W(n,d,b)`, where n is proper entropy density,
and check the rest stress from flux transport and volume variation.
Do not assume equality of canonical and total momentum. Test whether
averaged momentum fixes the density depression strongly enough to
exclude a weak recurrent object without assuming label compensation.
Keep the full moving-law and physical optical gates separate.

## Result · pressure balance fixes the virial deficit

A regular weak periodic object is impossible under the rest
identities below. With the common multiplier `n^p` for `0<p≤2`,
positive joint curvature of the rest energy excludes even a strong
one. The latter curvature assumption is an extra stability test,
not a theorem about every causal medium.

### 1. Necessary identities and scope

Use the [entropy comparison](AMT-ENTROPY-CURRENT.md) on flat η
with its proper shape rate. Require a conserved total momentum
and an entropy current n u with nonnegative production vanishing
only at elastic shape I. For example a reversible energy depending
on n but not elastic shape could change the temperature multiplying
production; strict positivity of the resulting temperature is
required. No entropy flux relative to the material is included.

Consider smooth time-periodic fields in the bath itself, no
translation per period, bounded first derivatives, bounded material
rapidity and positive density with cold far state. Assume uniform
spatial square integrability of `n−1`, `u−U` and the skew vectors
d,b, with `U=(1,0,0,0)`. Require that the integrated lateral
entropy flux per period tends to zero, e.g. zero outside a compact
region or vanishing shell integral of the spatial entropy current
divided by shell radius. This last condition does **not** follow
from square integrability alone. Alternatively use a conserved
energy with finite relative flux as in AT40, such that the combined
relative balance directly gives zero period production.

Period integration then gives zero production, hence shape I and
zero projected shear rate. The [spacetime cutoff argument](AMT-ENTROPY-DECAY.md#3-eliminate-rotation-and-expansion-without-a-period)
applies directly on the periodic extension, forcing u to U.
Entropy balance gives `n_t=0`. This step would fail for a field
that changes the relaxation target or the shape equation, as in
[the earlier heat coupling](AST-HEAT-RETURN.md). No boost of a
traveling pattern into a fictitious resting exterior is used.

Test the following **OURS** rest relations with positive smooth
coefficients on the density range:

    W=(a(n)|d|²+c(n)|b|²)/2,     E=W_d,     H=W_b,
    d_t=−curl H,    b_t=curl E,   div d=div b=0,
    R=W I−d⊗E−b⊗H,
    S_total=(n²/2+n W_n) I+R.

Here W_n holds d,b fixed. For a virtual deformation `I+tL`
of a rest volume, let entropy per volume vary by `−n tr L`
and each flux vector f by `L f−f tr L` (conserved oriented
flux across transported area elements). Varying volume times
W gives `−(R+n W_n I):L` by quadratic homogeneity. Thus the
pressure term is fixed by this choice of virtual work. It is
not obtained by simply adding the vacuum Maxwell stress.
Both stresses are symmetric. The curl energy flux is `−E×H`
when n is stationary, and the frozen rest skew speed is `√(ac)`;
any physical implementation would still have to test the coupled
cone. These are necessary rest tests of a class, not a constructed
covariant moving law or identification of n with the PP q.

### 2. Two independent momentum balances

Write angle brackets for a period mean. Direct curl differentiation
using both divergences gives

    ∂t(−d×b)+div R=−W_n grad n.

Indeed the time derivative is `(b·∇)H+(d·∇)E` minus the vector
with components `b·∂i H+d·∂i E`. The latter equals
`grad W+W_n grad n`. For the sign check, holding both coefficients
constant removes the force. Independently, periodic **total**
momentum gives `div ⟨S_total⟩=0`, even if its density differs
from `−d×b`. Subtracting yields

    n grad(n+⟨W_n⟩)=0,      ⟨W_n⟩=1−n

by the cold far state. This is an averaged force constraint, not
an instantaneous pressure projection. It implies exactly

    ⟨S_total⟩−I/2=⟨R⟩−(n−1)² I/2.

Both terms are integrable without an assumption on `∫(n−1)`.
Test their divergence with x times a radial cutoff of radius L;
the error is bounded by the stress tail outside L. Since `tr R=W`,

    ∫ ⟨W⟩ dx = (3/2) ∫ (n−1)² dx.

Omitting the volume derivative, equating just the two momentum
densities or virializing a nonintegrable linear pressure term
would not justify this cancellation.

### 3. Two restrictions on possible binding

Let `K=max(|a′/a|,|c′/c|)` bounded above by K₀ on the sampled
range. Then `|1−n|≤K₀⟨W⟩`. If `3 K₀ sup|1−n|<2`, the integral
identity forces W zero, hence n one. This includes constant
coefficients, both signs of the slopes and any sufficiently weak
density change for a fixed smooth law.

For `a=c=n^p`, `0<p≤2`, write `J=⟨W⟩`. The force equation gives
`J=n(1−n)/p`, hence `n≤1`. The virial integrand `J−3(1−n)²/2`
is positive for `3p/(2+3p)<n<1`. To see when this holds, require
the Hessian of `mn+n²/2+W` in `(n,d,b)` to be positive definite
at every event. Its vector block is `n^p I`; taking its Schur
complement requires

    1+p(p−1)W/n²−2p² W/n² = 1−p(p+1)W/n² > 0.

Averaging then gives `n>(p+1)/(p+2)`, at least `3p/(2+3p)`
exactly for `p≤2` among positive exponents. Thus the integral
cannot vanish unless n one and W zero. For p one, for example,
the pressure virial needs access to `n≤3/5` while this curvature
test keeps `n>2/3`. For larger exponents this last comparison
alone is inconclusive. Local positive curvature is a separate
assumption; a failed Hessian is not proof of superluminal signals.

The conclusion concerns exact bath-periodic localization, including
stationarity. It does not exclude nonperiodic concentration, changed
exchange or entropy transport, a different skew bracket, or a
moving periodic state. No choice of power law is attributed to
Binyamin. Analytic deduction after `0094c93`.
