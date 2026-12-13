# Does varying the wedge remove the bad modes?

## Analytic freeze · 2026-12-13 · OURS

Audit [AT110](AMT-WEDGE-ACTION.md) (freeze `aa915d4`, draft blob
`c9c2d81a4fb4b9e9fa114b5bf28fb7b517863b9a`). Take its action literally
on flat `−+++`, constant future bath `u`, `w=R(u)`, `E_i=F_0i`.
Use only the [weak slip–vorticity reading](AMT-LIFT-RATE-REVIEW.md#what-the-sources-constrain).
Compare rest-frame normal speeds with one and with AT110's `0<q≤1`;
transform bath, fields, normal and comparison cone together.

Check by exact identities: recover both scalar equations and the off-shell
work balance, expand the symbol without inverting the Gram matrix, and
test the two backgrounds in the equations before counting roots. Reject
a witness if the kinetic block is singular, the variation is pure chart,
or it needs a forbidden load. Controls: temporal completion, zero mass,
threshold equality and the homogeneous zero chart. Separate loss of real
roots from failure of a speed bound. Under [relativistic admission](../../.tasks/task-shatter-relativity.md)
this is a mathematical falsifier only: no material bulk, shear, relaxation,
pressure, phase or bath evolution supplied; no run or physical admission.

## Verdict · the failures survive scalar variation

The signs, energy current, determinant and both witnesses check out.
The spatial cost gives speed `√2`, the completed cost still gives a
loaded light branch, and both completion and pure area admit nonreal
frequencies. Two qualifications matter: the pure-area two-load target
depends on the lift, and a quadratic truncation alone cannot decide a
speed deficit of second order in the load amplitudes.

### Work without a Gauss equation

Write `j` for the spatial part of J. Direct variation of `E=r_t−∇w`
and `B=curl r` gives

    J⁰ = div E + χ μ² w,       j = −E_t − curl B − μ² r,
    div₄ J = μ²(χ w_t − div r).

The coefficients of `δλ,δβ` after integration by parts are
`A=J·dβ` and `C=−div₄(λJ)`. No third derivatives survive. Differentiating
AT110's H and using `B_t=curl E` gives, without either equation,

    H_t + div(−E×B − μ² w r)
      = −E·j + w div₄ J
      = −λ_t A − β_t C.

This checks the minus sign on both fluxes, including the case with no
stored `w²`. Dropping the mass flux would leave `μ² div(w r)`. For
`χ=1`, `F^{0i}=−E_i` and `R⁰=−w` give the same `T^{0i}` by metric
variation. For `χ=0` energy positivity does not bound flux by density:
at a jet with `dλ=0` one may vary `w` at fixed nonzero `r`. The constant
bath translation current supplies no dynamical bath reaction.

### Symbol and reality check

With AT110's `p,s,z`, put `K=k²`, `M=μ²λ²`, `U=u·k`. The rank-one
gradient variation gives `δF=k∧(a p+b s)` and `δR=λ b k` at principal
order. The Hessian entries are

    X = z₁² − K p²,      Y = z₁ z₂ − K p·s,
    Z = z₂² − K(s²+M) − (1−χ) M U².
    XZ−Y² = K[K det G − zᵀ adj(G) z] − (1−χ) M U² X.

Thus factoring out K in general for the spatial cost would be wrong.
At pure temporal k the matrix divided by `U²` is the spatial Gram plus
`diag(0,χM)`. For completion with positive definite G, subtract the
projection onto `(p,0),(s,μλ)` from `(k,0)` in the one-time extension.
Writing the remainder as `N−ωT` for spatial and time projections,
`T²≤−1`. The reduced discriminant is
`(N·T)²−N²T²=−T² |N_perp to T|²≥0`. At a root `K=zᵀG⁻¹z≥0`.
Neither argument supplies a complete mode basis at multiple roots;
the polynomial, not this inverse, applies at singular G.

### Exact backgrounds and visible polarizations

For `β=P y, λ=f(t,x)`, the only possible residual is
`j_y=−P(f_tt−f_xx+μ²f)`. In particular these backgrounds solve even
`J=0`; their perturbations need satisfy only the scalar equations.
`E=P f_t ŷ`, `B=P f_x ẑ`, `r=P f ŷ`. Thus `div E=0` and the spatial
gradients are orthogonal, but `E·r=P² f f_t` need not vanish.

At the event put `(f,f_x,f_t)=(A,D,V)` with `P D≠0`. For
`k=−ω dt+n dz`, `n≠0`, the two diagonal entries are

    P²(ω²−n²),
    (D²+χ μ²A²)ω² − (D²+μ²A²−V²)n².

The mixed entry vanishes. Both kinetic coefficients are positive.
The λ polarization has `δF_zy=nP a`; the β polarization has
`δF_xz=Dn b`. Neither can be removed by any relabeling preserving F.

* `f=A exp(μx)` at the origin gives `D=μA≠0,V=0`. The β squared
  speed goes from two to one with completion. The λ speed is one
  even when the two roots coincide; the symbol then has both independent
  polarizations. Choose `0<P²A²<α³` to put q strictly between zero and one.
* Independently, `f=(A+Dx) cos(μt)+V sin(μt)/μ` realizes all three
  data at the origin; at zero mass take `A+Dx+Vt`. For completion,
  `V²>D²+μ²A²` gives a nonreal pair. Equality gives a double zero
  frequency, not the strict violation. At zero mass the sign is that
  of `B²−E²`. Scaling `(A,D,V)` together preserves the roots at every
  nonzero scale while taking the load to zero. This is a frozen principal
  failure, not a finite-energy growing mode calculation.

### What is excluded

Pure area allows `λ↦λ+c`: F stays fixed but `r↦r+c∇β`. If these
charts are identified, q is not an observable without a lift choice.
The nonreal pair needs no such choice. The massive relabeling in AT110
preserves R itself. At the specified zero chart both kinetic entries
vanish; zero measured tensor alone does not specify that chart.

Only `μ=χ=1` matches the full quadratic field term of
[AT65](AMT-ROTATION-RECOIL.md), which measures `d=E/g` and varies
different fields. Quartic field terms can change a Hessian at precisely
the order `1−q`. The loaded comparison rejects the literal direct action,
not every nonlinear completion. The witnesses are local tests on an open
cold domain, not proofs of reachability from rest, signal support, or
failure after imposing additional equations or restricting the domain.
