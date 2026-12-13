# Independent audit of finite angular recovery

## Freeze · AT12

The [AT12](AMT-ANGULAR-RECOVERY.md) question is frozen at `02a597b`;
the proposed answer was visible at blob `8e99c438c408fc2a335030ab38a46b89788f7cf1`.
Before the independent derivation, require:

1. Check signed inversion and both load formulas against the
   [AT10](AMT-ORTHOGONAL-RADIATION.md) pair, including mixed degrees,
   derivative order, origin jets, propagation and support.
2. Check the compact quadrupole in Cartesian variables, its symmetry,
   integrated bound, both slip tests and local lift across radial zeros.
3. Challenge unrestricted polarization even within one degree. Separate
   recovery, integrability and preservation of perpendicularity.
4. Test gradient orthogonality independently of chart choice, including
   critical directions and a positive control.

Reject each claim on a compatible counterexample or failed identity.
Exact analysis only in the supplied inertial bath; no physical admission
under the [relativity gate](../../.tasks/task-shatter-relativity.md).

## Verdict · pass on compatible toroidal data

Reviewed `64a3799` after freeze `87a971d`. The known center and finite
degree list suffice for **signed local recovery**, even with independent
orders m. They do not make the perpendicularities propagate. The compact
quadrupole passes slip–vorticity and ordinary local Clebsch tests, but
fails slip–velocity and orthogonal-gradient tests.

### 1. Local operator and load

In bath units `c=1`, write `E=x·∇`. Expanding `curl(x×∇ψ)` gives

    b = x Δψ − ∇(E+1)ψ,
    x·b = (ρ²Δ − E(E+1))ψ = Δ_sphere ψ,    ρ=|x|.

Thus the sign is negative on degree j. For `λ_j=j(j+1)` take

    P(z) = [1 − ∏_{j∈J}(1−z/λ_j)]/z.

The numerator has zero constant term: cancel z algebraically **before**
applying the polynomial. For example `J={1,2}` gives `(8−z)/12`,
returning `1/2` and `1/6`. With `K=−Δ_sphere`, `R=−L P(K)(x·b)`
therefore equals r by linearity; any angular constant is killed by L.
This takes at most `2|J|−1` derivatives of b. No single finite P works
on infinitely many degrees since `zP(z)−1` is nonzero at zero. This
does not exclude other recovery schemes.

Each `L_i` preserves Cartesian Taylor degree. In particular `R(0)=0`;
the linear term from degree one is `−x×b(0)/2`, whose curl is `b(0)`.
If degree one is absent then `b(0)=0`. Smooth equality off the center
extends there with all jets. Rotation generators commute with Δ and
`div Lψ=0`, so scalar wave uniqueness preserves the band and gives
`R_t=e`, `e_t=−curl b`, `b_t=curl e`. Hence with zero other loads

    α³D = |e|²+|R|²,    α³D_t = 2e·(R−curl b).

Spatial differentiation preserves open zeros. The free pair itself
obeys the wave equation with local initial rates, so equal compatible
wedge data on a ball give equal recovered fields inside its unit cone
for the same center and band. A joint boost transports the bath slice,
derivatives and center worldline too. This neither certifies arbitrary
wedge data as compatible nor supplies scale feedback.

### 2. Compact check without polar singularities

Put `Q=x₁²−x₂²`, `ψ=h(t,ρ)Q`, `F=ρ²h`. Start h at zero with nonzero
smooth annular rate. Since Q is harmonic and homogeneous of degree two,
`h_tt=h_ρρ+6h_ρ/ρ`: the smooth radial wave in seven spatial dimensions
gives an even regular h, hence a smooth three-dimensional ψ. Directly,

    r = 2h(x₂x₃,x₁x₃,−2x₁x₂),
    b = −3h ∇Q + (h_ρ/ρ)(2Qx−ρ²∇Q).

The ratio extends by evenness. Splitting into normal and tangent gives
`−6FY n/ρ` and `−(F_ρ+F/ρ)∇_S Y` respectively. Both r and e annihilate
both pieces, whereas `e·r=t|e(0)|²+O(t³)` at nonzero initial slip.
No continuous axial symmetry is lost in taking L: the inverse scalar
`−x·b/6` would share that symmetry, impossible for nonzero Q amplitude
with three distinct eigenvalues.

For an independent uniform bound use the three-dimensional Fourier
solution `r̂=sin(t|k|) ê₀/|k|`. The squared bound is integrable near
zero by boundedness of `ê₀` and the `|k|²` volume weight, and at infinity
by smooth compact data. The cosine multiplier bounds e in L². Thus
`∫D` stays bounded; compact support at finite times follows from the
three-dimensional wave cone.

### 3. One degree already separates recovery from polarization

Let `u,v` be fixed orthonormal vectors, `a(ρ)=f(ρ)u+g(ρ)v`, and start
`ψ=0`, `ψ_t=a·n` with smooth annular f,g. This is pure degree one.
Writing `w=e(0)=n×a`, the tangential curl is `−(a′+a/ρ)_tan`, so

    w·curl w = −(fg′−gf′) n·(u×v).

Take `g=ρf` and look near `n=u×v` where f is nonzero. Although b and
r vanish at release, `e·b=t w·curl w+O(t³)` and
`r·b=t² w·curl w+O(t⁴)`. Thus even this compact zero-r launch loses
both slip–vorticity and the necessary Frobenius condition for a local
lift. The inversion still works. Conversely, prescribing `r=n×fu`
and `e=n×fv` initially via the two scalar data gives `r·b=0` but
`e·b≠0` at `n=u×v` on a nonzero f plateau. Integrability alone does
not test slip.

### 4. Chart checks

On `x₃≠0` an explicit choice is `β=x₁x₂/x₃²`, `l=2h x₃³`.
Then `l∇β=r` even through zeros of h. Wherever `X=n×∇_S Y≠0`,
including the remaining regular equatorial points, a transverse
coordinate constant along `∇_S Y` exists by the flow-box theorem;
extend it radially and take `l=r·∇β/|∇β|²`. At critical directions
`±e_i` the angular Hessian of Y is nonsingular (twice the two eigenvalue
differences). For `F≠0` the angular derivative of r has rank two there,
impossible for `l∇β` at a zero with regular `∇β≠0`, where `l=0`
forces rank at most one. Smooth vectors need no global regular chart.

For **any** orthogonal representation on a nonzero patch, tangency and
zero divergence force `β_ρ=0` and `Δ_sphere β=0`. Its rotated spherical
gradient is locally a gradient, parallel to `∇_S Y`, hence that of
`q(Y)` with `q′≠0`. This conjugate is harmonic too, requiring

    q″/q′ = 6Y/[4(S−Y²)],    S=n₁²+n₂².

In coordinates `(n₁,n₂)` where `n₃≠0`, the Jacobian of `(Y,S)` is
`8n₁n₂`. Thus at generic points the right side varies along a level
of Y. Every open angular patch contains such points with `Y≠0`;
relabeling cannot fix the obstruction. As a positive control, for
`Y=n₃` the ratio depends only on Y and `r=−F sin θ φ̂` admits
`β=φ`, `l=−ρF sin²θ` off the axis on an angle branch, with orthogonal
gradients. It is the angular profile, not finite-band recovery, that
distinguishes these charts.
