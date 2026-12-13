# Independent check of the cold Clebsch count

## Analytic freeze · AT71

Review [AT71](AMT-WEDGE-RANK.md) (working blob `acd25ea1`) on the
same inertial rest slice. Try to recover a missing polarization by
canceling two nonzero wedges, adding exact gradients or using variable
coefficients. Demand one smooth cold background and a uniform local
L² cost of order `1/K` in scalar variations for unit closed packets
at frequency K. Check the three-pair inverse including signs and
zero modes. Separately impose per-pair gradient orthogonality: test
both vanishing coefficients and the proposed canceling control,
including exceptional rays and the full velocity cost. Distinguish
coordinates from charged channels, linear from nonlinear lifts and
spatial inversion from [physical admission](RELATIVITY.md). Exact
analysis only.

## Verdict · pass for the stated spatial test

Three is sharp for unrestricted coordinates of one velocity. The
extra [orthogonality condition](AMT-ORTHOGONAL-SOURCE.md) kills the
zero-coefficient construction, but even **full transverse velocity**
can pass the linearized test on a larger canceling background. This
does not settle the minimum with orthogonality or nonlinear lifting.

### Lower bound without symplectic terminology

Write `a=dλ, b=dβ` for each pair. If both cold wedges vanish
separately, each pair supplies at most a line. Otherwise the two
wedges are negatives, so their nonzero duals have the same normal
line and all four gradients lie in its perpendicular plane. This
bound is attained even at zero velocity by `(x,y), (−x,y)`.
For a unit ray n in the resulting span, crossing with n kills at
least one dimension. In the example `n=e₁` gives only `e₃`, missing
`e₂`. A zero span gives nothing on any ray.

Indeed `δr=P+dF`, where `P=Σ(ub−va)` and `F=Σλv` for variations
`(δλ,δβ)=(u,v)`. Any extra exact form also drops out of `curl P`.
To see why mixing frequencies cannot repair the deficit, take a
missing unit dual polarization e perpendicular to n and put
`q=χ exp(iK n·x)` with a real compact cutoff of unit L² norm.
Then `curl(i q n×e/K)=q e+Oχ(1/K)` in L². Testing against `q e`
therefore gives `1+o(1)`. On the lift side integration by parts
tests P against `∇q×e`. Its phase term pairs to zero with the
central gradients since `(n×e)·P_center=0` for *any* amplitudes.
With gradient oscillation ε across the ball the absolute pairing
is at most

    C (K ε + ‖∇χ‖₂) ‖(u,v)‖₂.

Shrink the ball before sending K to infinity. A common `C′/K`
estimate fails. Uniformity over cutoffs matters; the threshold K
may depend on the cutoff. This proves necessity, not a general
equivalence between symbol rank and global solvability.

For three Cartesian labels, `i k×(i k×B)/|k|²=B` for `k·B=0`
and `k≠0`, at exact cost `|B|/|k|`. The packet above even has a
compact primitive of that order by construction. This supplies
neither harmonic velocity nor a prescription for boundary data.
The Cartesian representation of a given r is exact on the patch;
its axes are interchangeable when only the total is charged.
On orthonormal component charts the sum of component squares also
equals the total square. It is arbitrary repartition into physical
channels that breaks this identification.

### Orthogonality and the exact part

At identically zero cold coefficients the linear constraint is
`b·∇u=0`. Choose n outside the finitely many great circles for
nonzero central b. Near the center one can replace `q` in the
pairing with u by `(b·∇q−exp(iK n·x)b·∇χ)/(iK b·n)`.
Integration by parts then costs only `Oχ(‖u‖₂/K)` for smooth
coefficients, also with smooth weights. Thus even the K factor
in the curl test cannot rescue these terms. Gradients zero at the
center contribute at most the small oscillation error above.
For Cartesian labels, compact support and `∂i u_i=0` separately
already imply zero by following each coordinate line.

For the canceling affine pairs in AT71 let `k=K n`. Suppress the
plane wave factor and vary one of each duplicate as in the paper,
`(u,v)=s(a·n,−b·n)`. The two terms in the linearized dot product
cancel, even when either projection vanishes. Write

    M = Σ s a⊗b,   P = (M+Mᵀ)n,   F = −x·M n.

The five symmetrizations give three off-diagonals and the diagonal
differences `11−22, 22−33`. Hence `h⊗n+n⊗h` for transverse h
has bounded coefficients `O(|h|)` in this fixed basis on every
ray. Taking `h=i n×B/K` passes the wedge test. But for `n=e₂`
and `h=e₁/K`, using the ordered `12` pair gives `F=−x₁/K`;
restoring the wave factor yields an order-one gradient on a
fixed patch. The particular lift need not be small in velocity.

**Stronger control (ours).** Add the three reversed off-diagonal
orientations, each with its own negated-λ duplicate (16 pairs in
all). The eight unsymmetrized matrices now span all trace-free
matrices: six directed off-diagonals plus the same two independent
diagonal differences after subtracting off-diagonals. Choose
`M=n⊗h`. Then `M n=0`, `Mᵀ n=h`, so F vanishes identically
and `δr=h` including the exact part. Coefficients remain uniformly
bounded by a constant times `|h|`. This works mode by mode with
constant background gradients; real parts give real controls.
It gives no compact-support guarantee for the inverted scalars.

All these canceled affine backgrounds have nonzero individual
forms on open sets. Independent positive channel costs would
invalidate coldness. Linear cancellation also leaves quadratic
gradient products unchecked. No propagation, causal feedback or
resolution of the [single-pair collision](AMT-WEDGE-ERROR.md)
within its original hypotheses follows.
