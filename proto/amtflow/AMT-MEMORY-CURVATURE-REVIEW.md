# Independent audit: R1 memory compatibility

## Analytic freeze · 2026-12-13

Review [the closed excursion](AMT-MEMORY-CURVATURE.md) at `36b3b88`
against [R1](SC1-RELAX.md). Published answers already visible. Use exact
coefficient identities only: evolve the metric entries directly, without
assuming normalized averaging or a graph product. Check the horizontal
section and the signed Cotton difference `∇x Pzz − ∇z Pzx` in original
labels (sphere positive). Retain proper-clock, density, trace and mixed
terms through their last relevant orders. Require agreement for arbitrary
allowed pulse and finite positive constant clock, null and linear controls,
and a check of forcing, heat and source attribution. Any uncontrolled jet
or sign discrepancy leaves the affected witness open. Constitutive audit
only under [relativistic admission](../../.tasks/task-shatter-relativity.md).

## Verdict · freeze `03c690a`

**Pass for prescribed R1 histories.** At release I get `20V/3` and
`−6V`, respectively. Neither Euclidean encoding works on a neighborhood.
The compact example requires the smooth R1 domain; it cannot also obey
a global `s≤1` restriction.

### Direct rate check

In units `c=1`, the material spacetime line element is
`−dt²+|F dX+v dt|²`. Projecting the label separation orthogonal to
`u=(1,v)/λ` adds `(v·F dX)²/λ²` to its squared length, where
`λ²=1−|v|²`. The rest volume ratio is therefore `det F/λ=1/s`;
proper clock increment is `λ dt`. The stated strict derivative bounds
give a timelike congruence and a globally invertible vertical map.
Locally `det F=1`, `v=a'f e_z`, so the projected metric multiplied by
`s^(2/3)` gives

    C = I + a M + a² N + O₄,
    M = dz⊗df + df⊗dz,   N = df⊗df,   p = tr N.

Here `Oⱼ` starts at spatial degree j. Both `λ−1` and the projection
correction are `O₄`, uniformly on the finite pulse. Smooth dependence
of the local ODE preserves these jet orders: unit determinant follows
by tracing the rate against `γ⁻¹`, and `∂t γ ≤ λ C/τ` bounds the top
eigenvalue and hence prevents collapse at finite time.

Let `L=1+τ∂t` at fixed label, with zero initial data for each response
below. Write `Lm=a`, `Ln=a²`. The linear spatial part of `γ−I` is
`m M` to first degree since `q−1` has no first variation. For
`E=γ⁻¹C−I`, `det(I+E)=1` yields
`3(q−1)=tr E=tr(E²)/2+O₃=(a−m)²p+O₃`.
Directly evolving diagonal and mixed entries then gives

    γ = A I + m M + n N + d p M + O₄,    A = γzz,
    Ld = −m(a−m)²/3,                    A = 1 + O₂.

Indeed subtracting `γzz I` cancels the isotropic rate; the trace
correction multiplies `m M` at degree three and `n N` only at four.
The determinant now fixes `A=1−Vp/3+O₄`, `V=n−m²`. Independently,
`LV=(a−m)²`, so `V(T)>0` unless `a=m` throughout, which forces
`m'=0` and a null pulse. This also proves exact quadratic amplitude
scaling of the witnesses, including for a sign-changing drive.

### Curvature without changing labels

Set `G=γ/A`, `u_c=log(A)/2`. Through degree three,
`G=I+m M+n N+(d+mV/3)p M`. In particular `Gzz=1`, all coefficients
are z-independent locally, and the curl of `Gzi` starts at degree
three because `p df=2d[(x²+y²)²]+O₄` (here `d` is the differential).
Thus Christoffels with a lower z are `O₃`; curvature slots involving
z are `O₂`. For horizontal indices the first-kind symbols are
`Γij,z=m f_ij+O₂`, `Γij,k=O₁` for horizontal k. With sphere-positive
sign the sectional numerator is

    Rxyxy(G) = ∂xy Gxy − (∂xx Gyy + ∂yy Gxx)/2
               + G⁻¹(Γxy,Γxy) − G⁻¹(Γxx,Γyy)
             = (n−m²) det Hess f + O₂ = V(4+12x)+O₂.

The inverse horizontal block differs from identity only at degree two.
Hence `R(G)=2V(4+12x)+O₂`. For `γ=e^(2u_c)G`,
`u_c=−Vp/6+O₄`, `p=4(x²+y²)+12x³+O₄`. At zero the horizontal
section is `4V−(u_c)xx−(u_c)yy=20V/3`. As a separate Cotton check,
the three-dimensional conformal Ricci formula gives

    Riczz(γ) = −ΔG u_c + O₂,
    R(γ) = R(G) − 4ΔG u_c + O₂,
    Pzz(γ) = −V(2+6x) + O₂.

Gradient squares start at degree two. At zero all connection terms
with lower z vanish also for γ, and `∂z Pzx=0`. Thus the frozen
difference is `−6V`. A smooth nonsingular Euclidean pullback is flat;
scalar normalization makes it conformally flat, still Cotton-zero.
These are local obstructions, not a count of independent memory fields.

For `a=0`, `γ=I` and both tests vanish. Removing only `x³` leaves
the section but kills the central Cotton derivative. For general
infinitesimal motion, `δC=2 dev sym ∇ξ` since the velocity correction
is quadratic and `δs=−div ξ`. Thus `δγ=2 dev sym ∇(L⁻¹ξ)` in the
uniform reference state, exactly the linear normalized encoding.

### Domain and attribution

At a nonzero extremum of `a`, `v=0` everywhere. Along a vertical
line with nonzero core displacement the compact displacement must
have negative z derivative somewhere, hence `0<det F<1` there and
`s>1`. Small amplitude cannot remove that crossing. This does not
affect the local jet or the stated constitutive test.

From [R1 energy balance](SC1-RELAX.md#3-a-conserved-current-not-just-a-heat-counter),
`e_γ[Dγ]=−μ tr[(dev Y)²]/(2τ)=−Q`; similarity to a positive symmetric
matrix ensures `Q≥0`. Thus `∂tχ=λQ/s` and `u·div T=Q−sDχ=0`.
Taking `div T` as external four-force permits lab work. Support may
still be required after the displacement ends. Neither free evolution
nor cone admission follows.

At upstream `02617fb`, [CM 949–957](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L949)
supplies the Maxwell stress relation and time scale;
[Lean theorem 64](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L3644)
expands a geometric ratio. Neither cited passage supplies the nonlinear
unimodular rate, constant loaded proper clock or heat store. The
counterexample tests those proposed R1 choices, not a theorem of AMT
or spacetime curvature.
