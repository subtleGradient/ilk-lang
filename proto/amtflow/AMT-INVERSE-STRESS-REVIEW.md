# AT282 independent audit: reciprocal stress and finite work

## Freeze

Review [AT282](AMT-INVERSE-STRESS.md), working blob
`c9322375c2af40db2475a42b0d6a2dd960a0d262` seen before this freeze.
Exact analytic checks, signature `−+++`, baseline speed and pressure scale
one. This is an OURS comparison under [relativistic admission](../../.tasks/task-shatter-relativity.md);
no physical run or assumption of a closed skew or shear sector.

1. Reconstruct the loaded sound determinant and solve for both rest
   entries. Test a constant shift, the old stress and alternate raising.
2. Check action, signed energy flux, principal cone and continuation
   independently, including cold, null and spacelike gradients.
3. Try to break the release argument at arbitrary sign changes, including
   accumulating zeros. Recover the three-dimensional deadline with its
   coefficient without assuming compact support or spherical symmetry.

Reject any step requiring a fixed time orientation, a cold axis, an
unpaid boundary term or stronger data than the stated smooth flat launch
with uniformly bounded finite work on the tested branch.

## Verdict · pass within the stated hypotheses

The rest entries are unique for the specified one-parameter isotropic
stress. The scalar realizes them and the signed release bound holds.
The bound excludes indefinite **smooth, bounded-work, causal-gradient**
evolution from these data. It does not force a smooth crossing rather
than a breakdown, or exclude other states of the medium.

### Loaded determinant and stress

At rest `g=diag(−q,1/q,1/q,1/q)`, so a null ray has speed q.
For `T=d u⊗u+Pη⁻¹`, vary q and the velocity parallel to a unit wave
normal. For speed s the energy and longitudinal momentum rows are

    [ −s E′    d   ]
    [    P′  −s d  ] .

These are also the [AT281](AMT-CONE-LOADED-SOUND.md) rows along a
spatial wedge kernel with projected transverse slip. The determinant
is `d(s² E′−P′)`. On `0<q<1`, requiring both roots `±q` and
`E′+P′=−1−q⁻²` gives `P′=−1`, `E′=−q⁻²`. The freedom
`(E,P)=(1/q+C,−q−C)` disappears by continuity to cold zero: `C=−1`.
At `q=1` the velocity column vanishes; this is no velocity-mode proof
there. Additional independent constitutive variables are outside uniqueness.

In the rest basis `η⁻¹−g⁻¹` has exactly these entries. Flat raising
of `g−η` gives `(1−q,1/q−1)` and roots `±1/q`; raising twice with
g multiplies these entries by `q⁻²,q²` respectively. Subtracting
the flat result from the repair adds `q+1/q−2` to energy and subtracts
it from pressure, hence the **negative** multiple of `η⁻¹` in AT282.

### Action and signs

Write `v=φ_t`, `z=∇φ`, `b=dφ`, `q²=1−v²+|z|²`. For `L=1−q`,
`L_v=v/q`, `L_z=−z/q`. Thus

    ∂t(v/q) = div(z/q),
    h = v L_v−L = (1+|z|²)/q−1,
    ∂t h = v ∂t(v/q) + z·∇v/q = div(v z/q).

The outward energy current is `−v z/q`, consistent with `b⁰=−v`.
Indeed `T^{μν}=b^μ b^ν/q+Lη^{μν}` has divergence
`b^ν ∂μ(b^μ/q)` by commutation of derivatives. Both orientations
give `b^♯=±√X u` on timelike load, so `X/q=d` reproduces the stress.

The flux derivative is `H=η⁻¹/q−b^♯⊗b^♯/q³`. Multiplying by
`η+b⊗b` gives `I/q`, hence `H=g⁻¹/q²` on load and the rest symbol
is `−ω²/q³+|k|²/q`. Along `b→λb`, `0≤λ≤1`, the determinant ratio
of the covariant form to η is `1−λ²X>0`; its signature persists.
Its null vectors satisfy `η(V,V)=−b(V)²≤0`. These tensor tests
survive joint boosts. Zero b gives zero stress and the baseline cone;
nonzero null b gives a rank-one stress even at `q=1`. Spacelike b
keeps the scalar equation regular at finite b but gives `q>1`.
Neither continuation supplies a PP rest axis.

### Sign changes without tracking zero sets

On the tested branch `|z|≤|v|`. To verify the weak derivative, use
`fε(v)=√(v²+ε²)−ε` only as a test function and write

    ∇fε(v) = ∂t(fε′(v) z) − fε″(v) v_t z.

The last term is bounded in norm by
`|v_t| ε² |v|/(v²+ε²)^(3/2) ≤ |v_t|`. It tends to zero pointwise,
including wherever v vanishes because z then vanishes too. Integrate
in time and take the exact limit by local dominated convergence.
The launch term is zero by spatial flatness. Thus for
`Ψ=∫₀ᵗ |v| ds` the spatial derivative is `sign(v) z`, continuous
even at accumulating zeros, and `Ψ_t=|v|`. No modification of the
field law enters. For any baseline path of speed at most one,
`dΨ/dt≥|v|−|z|≥0`. Either launch sign therefore produces some
`A=Ψ(t₀,x₀)>0` and `Ψ≥A` on the ball of radius `R=t−t₀>0`
about x₀. This uses the gradient inequality, not transport of a signal.

### Independent coefficient check by spherical averaging

Since `0<q≤1`,

    h = |z|²/q + X/[q(1+q)] ≥ |z|² + X/2 = (v²+|z|²)/2.

In particular `h≥|z|²` and `h≥v²/2`. An upper bound W on slice
energy gives `‖Ψ‖₂≤t√(2W)` and `‖∇Ψ‖₂²≤W` in the launch bath.
At fixed t let m(r) be the angular mean of Ψ around x₀. Jensen gives

    4π ∫₀^∞ m² r² dr ≤ ‖Ψ‖₂²,
    4π ∫₀^∞ (m′)² r² dr ≤ W.

The first supplies radii `B→∞` with `m(B)→0`. The second yields
`|m(R)−m(B)|² ≤ (1/R−1/B) W/(4π)` by Cauchy–Schwarz.
Since `m(R)≥A`, every such slice satisfies

    t ≤ t₀ + W/(4π A²).

The exterior profile `AR/r` gives exactly `4πA²R` in gradient
energy, a normalization check only: it is not square integrable at
infinity. No radial ansatz or boundary flux assumption beyond the
energy bound is needed. The estimate uses bath time and bath energy
on the specified slices, not a frame-independent numerical deadline.
