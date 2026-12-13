# Independent check of the rotating sheet

## Freeze · AT82

Audit [the slab](AMT-ROTATION-SLAB.md) (Git blob
`911b19b09efef16ada3a8c3de1317c78647b45e8`) by substitution into
[AT64](AMT-ROTATION-MASS.md) and variation of [AT65](AMT-ROTATION-RECOIL.md).
Check both curl signs, scalar constraints, work, normal stress,
peak regularity, frequency endpoints, tail and leading area energy.
Test the two-load bound separately for fixed and moving axes, including
a constrained perturbation at peak equality. Check the spatial pair
and limits of localization. Exact analysis only; no physical admission.

## Verdict

**Exact solution passes. The minimal coupled bound fails at every
nonzero peak.** Zero recoil on the orbit does not imply zero response
to a perturbation. The offending characteristic lies strictly between
the two-load target and baseline light. A fixed strict increase of a
retains AT65's weak-field result near the gap.

## Field and material equations

Use the slab's dimensionless rest coordinates and `m=ẑ×n`. For a
transverse vector depending only on z and t, curl is `ẑ×∂z` and
divergence vanishes, even after multiplication by g(z). Thus
`b=curl r=R′m`, `div b=0`, `p=div d=0` and `p_t=−div(g r)=0`.
The three vector rates give

    ωR m = gD m,
    −ωD n = [(gR′)′−gR] n,
    −ωR′ n = −(gD)′ n.

These include the induction sign. Replacing gD by D only in induction
would require `(D−ωR)′=0`, impossible for a nonzero decaying member.
The AT65 one-form has `w=−gp=0`, `E=ωR m`. Its auxiliary branch is
regular throughout: `ℒ_gg=D²/g−1/(2a)<0` since `aD²≤1−g<g/2`.
Scaling the field entries toward zero with E reconstructed from gD
connects this branch to vacuum.

The axis conjugate `N(1/g−g)(E×b+w r)` vanishes identically, as
does its contribution to the label equation after differentiation.
There is no explicit field dependence on entropy or relaxed shape;
their cold equilibrium rates remain zero. With compatible constant
rest label gradients this solves the material equations too.
The field energy flux `−g E×b−g w r` vanishes. Independently, the
[metric stress](AMT-ROTATION-RECOIL-REVIEW.md#potential-work-and-constraints)
has no normal shear and

    T_field^zz/N = ℒ_f+gR′² = g(D²+R′²)−H.

So the slab integral is **minus** normal stress in this convention.
Its derivative is `R′[gR−(gR′)′]−D(gD)′=0`, and decay sets it
to zero. The rotating tangential stresses have no transverse
gradients. No external traction or work is needed.

## Turning point, tails and energy

From zero stress `D²+R′²=(1−g²)/(4ag)`. Subtract from `(1−g)/a`
and use `gD=ωR` to obtain the useful factorization

    R²=Y=(1−g)(3g−1)/(4ag),
    R′²/Y=(f(g)−ω²)/g²,     f=g²(1+g)/(3g−1).

The radial Hessian eigenvalue `3g−2` requires `g>2/3`; there
`Y′<0` and `f′=2g(3g²−1)/(3g−1)²>0`. Hence a nonzero peak
requires exactly `20/27<ω²<1`. Equality below loses strict positivity;
equality above collapses the peak. At the unique root `g_*` the
quadrature in `√(g−g_*)` has an even analytic integrand with positive
constant term. Its odd inverse yields smooth even g and R. Off the
peak the differentiated stress gives the missing second-order
equation after division by R′; continuity restores it at zero, where
`R″(0)=(1−ω²/g_*²)R(0)<0`.

For fixed `k=√(1−ω²)>0`, `1−g=2aR²+O(R⁴)` gives
`dz/dR=−1/(kR)+O(R)` on the right. Integration and inversion give
`R=C exp(−k|z|)[1+O(exp(−2k|z|))]` with finite positive C.
Thus `H∼R²` and area energy converges. Proper tail length and angular
frequency in the bath are `ℓ/k` and `|ω|/t_p`.

The leading coefficient can also be fixed. Put `δ=1−g_*`,
`u=(1−g)/δ`. Since `f′(1)=1`, `δ=k²[1+O(k²)]` and uniformly
`f(g)−f(g_*)=δ(1−u)[1+O(δ)]` by the mean value theorem.
Using `|dz/du|=δg|Y′|/(2Y√(f−ω²))` gives on one side

    H |dz/du| = √δ [1+O(δ)] / (4a√(1−u)).

Both sides together give `∫H dz=(k/a)[1+O(k²)]`. The endpoint
estimate uses the factored difference, not a tail expansion uniform
in k. There is no positive lower area-energy quantum on this branch.

## A constrained peak probe

Write `a₀=α⁻³`. The sharp bath speed obeys
`q−g=(a−a₀)(R²+D²)+aR′²`. For fixed `a>a₀`, the whole sheet
enters AT65's weak neighbourhood as `max |X|²=δ/a→0`.
At `a=a₀`, freeze a peak event: `b=w=0`, `E=E₀ m`, `E₀=gD`,
`r=R n`, `q=g`. Propagate **along m**, polarize both the electric
increment and material velocity **along ẑ**. This choice removes
the extra r coupling in the [AT65 transverse test](AMT-ROTATION-RECOIL-REVIEW.md#exact-reduced-test).

Indeed take `δE=Xẑ`, `v=Vẑ`, `δb=σX n/s`, `δw=δr=0` in fixed
components, with compatible shear gradient `σV ẑ⊗m/s` and sign
`σ=±1`. The principal potential relation holds (the transverse
potential itself is one derivative lower). Both `E·δE` and `v·r`
vanish, hence `δg=0`, no induced temporal component and no mixed
scalar row. The electric displacement increment is `Xẑ/g` and
the magnetic increment is transverse, so both Gauss tests pass.
The only mixed term from varying the axis conjugate is proportional
to `v·(E×δb)`; it couples this shear only to X. The pure boost
term comes from `|v×E|²`, with no `w` contribution. Thus the block
closes even with nonzero R.

With `h=1/g−g`, cold transverse inertia `M>Gₜ>0`, shear modulus
Gₜ and conversion `N>0`, the graph Hessian times `s²` is

    [ (M+NhE₀²)s²−Gₜ    −σNhE₀s      ]
    [ −σNhE₀s            N(s²−g²)/g  ].

Its determinant is `−(NhE₀g)²<0` at g and `Nh(M−Gₜ)>0` at one.
This proves a physical-constraint-compatible principal root in
`(q,1)` for either sign, without assuming global well-posedness
at large amplitude. Fixing the axis deletes the mixed row and
returns g. This is a failure of the proposed loaded inequality,
not evidence of propagation beyond baseline light.

## Scope

`λ=R`, `β=n·x` give orthogonal spatial gradients, `λ grad β=r`
and `grad λ×grad β=b`. But `d·b=DR′` off the peak, `grad λ=0`
at the peak and `β_t=ωm·x` is unbounded across the plane. This
checks a spatial pair only. The phase is a rotating polarization
in a rest tetrad, not material rotation; boosts must transform
the axis, fields and slicing together. Infinite transverse area
precludes finite total energy. A transverse envelope changes the
constraints and stress. Neither stability, cold initiation, a
three-dimensional particle nor [relativistic admission](../../.tasks/task-shatter-relativity.md)
follows from the exact cycle.
