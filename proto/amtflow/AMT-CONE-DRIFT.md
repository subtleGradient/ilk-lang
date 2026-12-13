# Can the PP velocity ledger pay for the material drift at an edge?

## Freeze AT277

Compare independent metric axis, charged active
drift and the [AT48 sum identification](AMT-ENTROPY-VELOCITY.md)
under [AT274](AMT-CONE-TANGENCY.md). Test lab density,
the reciprocal optical cone at exposed edges and
the quantitative cost for global finite energy
with a finite trace budget. Keep drift distinct from
coordinate boosts and distinguish competing meanings
of orthogonality. Analytic only.

## Result · charging the drift makes a flat PP pulse singular in the bath

The [AT274 edge test](AMT-CONE-TANGENCY.md) requires
material velocities approaching a null tangent.
If the axis speed is paid for by the PP velocity
ledger as below, the approaching states necessarily
have **unbounded laboratory energy density** and
their reciprocal optical cones narrow toward the
same tangent. This is stronger than requiring
unbounded rapidity. On a global history with finite
trace budget the cost is not confined to a negligible
edge: a fixed share of energy cannot stay at bounded
density for an infinite total time.

### 1. Which velocity is charged?

In units `c=1` use the [source ledger and tensor](AMT-CHANNELS.md#from-fields-to-a-sample-and-back)

    D=1−q=v₀²+|L|²+(|V|²+|R|²)/α,
    g=η/q+(1/q−q) u♭⊗u♭,    α=1/137.

Here g denotes the symmetric lower tensor. Let
w be the spatial velocity of u relative to the
specified bath. Compare the following conditional
identifications; none follows from a passive change
of components. Write `|w|²≤C D` when available.

* If `|w|` itself is a unit-weight charged speed,
  for instance `|L|`, then `C=1`.
* If a common orthonormal identification makes
  `w=L+V+R` as in the [extra AT48 bridge](AMT-ENTROPY-VELOCITY.md),
  weighted Cauchy–Schwarz gives `C=1+2α`.
  If `V·R=0`, first group the last two summands
  to get `C=1+α`. Orthogonality to the curl or
  between Clebsch gradients is not this condition.
  No pointwise `L·V=0` follows from a slice
  longitudinal/transverse decomposition. These
  estimates are algebraic: equality in the free
  sum uses `V=R=α L`, whereas in the perpendicular
  case `V+R=αL` with orthogonal summands suffices,
  both with zero background. They do not supply
  the required dynamical lift.
* With an independent material axis no such C
  need exist. In particular w is not automatically
  the velocity of the slip, the wedge or a mesh.

In all charged cases let `γ=(1−|w|²)^(−1/2)`.
The [exact bath density](AMT-CONE-TRACE.md#1-hypotheses-and-the-mixed-slot-cancellation)
obeys

    ρ=(e+p)γ²−p ≥ e γ² ≥ P_c (γ²−1)/C.

For `C=1`, `q≤γ⁻²`, so `p≥P_c(γ²−1)` and
the stronger `ρ≥P_c γ²(γ²−1)` follows by adding
`p(γ²−1)` to the first bound. Thus a locally
bounded bath density and a charged drift preclude
an open cold exterior on a connected loaded domain.
In particular a smooth bounded compact tensor pulse
cannot meet these flat-current assumptions.

### 2. What a lightlike edge would look like

Put `β=|w|`. Along the limiting sequence of AT274
`β→1` and `limsup q≤1−1/C`. The least restrictive
sum bound still gives `limsup q≤2/139`. If g
sets the physical signal cone, a future causal
direction has material-rest three-speed at most q.
With its parallel and transverse components denoted
by `s_∥,s_⊥`, the bath velocities satisfy

    v_∥=(β+s_∥)/(1+β s_∥),     v_⊥=s_⊥/[γ(1+β s_∥)],
    0≤1−v_∥≤(1−β)(1+q)/(1−βq),
    |v_⊥|≤q/[γ(1−βq)].

Hence every such direction tends to the selected
unit tangent, not just the advancing ray. The
bath time vector has `g₀₀=γ²(β²−q²)/q`, positive
eventually. This concerns a vector, not the
normal covector to a time slice: `g⁰⁰=γ²(−1/q+qβ²)`
is still negative. It does not establish a global
horizon, a binding force or cone compatibility
of any evolution system.

For an independent axis, take the algebraic sequence
`q=1−γ⁻⁴`, `γ→∞`. Then `ρ/P_c∼2γ⁻²`, the lower
symmetric tensor approaches η even in the bath,
and the backwards axial ray `(β−q)/(1−βq)` tends
to −1. It does not exhibit the charged collapse.
This is a pointwise countercontrol, not a solution.

### 3. A global cost in energy-weighted density quantiles

Assume constant finite positive slice energy E
and `𝓣=∫(3p−e) dx dt<∞` over the future, for
example under the [AT2 global compact-cone hypotheses](AMT-CONE-TRACE.md).
For any threshold `B≥0` in density units the charged
bound gives `γ²≤1+CB/P_c` where `ρ≤B`. Since
`ρ≤2pγ²` and `3p−e≥2p`, one has

    ∫₀^∞ ∫_{ρ≤B} ρ dx dt ≤ (1+CB/P_c) 𝓣.

More generally let `B_θ(t)` be the lowest density
threshold carrying at least `θ E` **below or at**
it, `0<θ<1`, on ordinary slices. This is finite
almost everywhere by integrability; monotonicity
and right continuity give the threshold property.
Applying the same inequality on each slice,

    ∫₀^∞ dt/(1+C B_θ(t)/P_c) ≤ 𝓣/(θ E).

For `C=1` one can replace `1+B_θ/P_c` by
`(1+√(1+4B_θ/P_c))/2` from the stronger density
bound. Thus even an eventual linear upper envelope
for this quantile is impossible in the sum case,
and an eventual quadratic one is impossible with
unit-weight drift. This does not force monotone
growth or a pointwise asymptotic rate. No spatial
detector or resolution cutoff is involved. These
are predictions for the jointly specified bath
and active velocity bridge only. Analytic deduction
after `f6a9627`.
