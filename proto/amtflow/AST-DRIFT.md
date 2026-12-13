# Does Gauss reduction remove transverse drift?

**No.** For fields along the wave normal the transverse Gauss correction
is exactly zero. The proposed shear terms can cancel **both** crossed
mixings, but only by moving both light poles together. That fails for
the shear-blind PP cone. A different physical metric can realize the
required motion; §4 gives a local example and its cost.

## Freeze · 2026-12-12

Before code or checks. Independently attack [AST-INTERVAL §4](AST-INTERVAL.md)
in the [necessary cone test](AST-ONSET.md), not a physical campaign.
Use label-derived η-unit u, `g=η+(1−r²)u⊗u`, `r=r(t)>0`,
`t=det(Ψη⁻¹Ψᵀ)`, and literal PP `S=g/r`. Test smooth
`√−g L(t,F_g,G_g)` including variable axion, with positive Maxwell
coefficient. Rest isotropy, either sign of parallel E or B, both at once,
both transverse modes. Hold the geometric cone fixed by the law.

* Eliminate the scalar potential in spatial Coulomb gauge on the **full**
  Hessian. Predict zero Gauss correction to the transverse block by axial
  symmetry. Seek a nonzero correction in a tilted-field control. Check
  that the remaining kinetic block is positive for small signed loads
  in witnesses, and test the actual exterior root count.
* Try the three isotropic linear shear couplings to `EE, BB, EB` in the
  material frame. Predict cancellation needs same-sign electric and
  magnetic coefficients in L. Test both signs of off-diagonal and
  diagonal traceless strain at zero field. Distinguish a polarization
  split from common motion of both poles. Try allowing a shear-dependent
  **physical** cone as a counterexample to overgeneralization.
* Use independent exact rational jets and algebra, `α=1/137`, narrowing,
  widening and flat controls. Include failures. Local necessary conditions
  only, subject to [relativistic admission](RELATIVITY.md).

## 1. Eliminate the constraint before testing the cone

Use η coordinates, material rest, `F₀i=E_i`, `F_yz=B_x`, cyclic.
Let `g=f diag(−r²,1,1,1)` here, with `f=1` or `1/r` for
[PP S](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L166).
In motion use `g=f[η+(1−r²)u⊗u]`. In the η-comoving frame

    V=√−g=r f²,   F=(B²−E²/r²)/(2f²),   G=E·B/V.

The scalar field action density is `V L(t,F,G)`; absorb the field-free
part in the material. Assume smoothness, `κ=−L_F(t,0,0)>0`, no extra
propagating fields or derivatives, and regular positive reduced kinetic
energy. A field-independent density dependence of f or r is allowed.

For normal `n e_x`, `n=±1`, use spatial Coulomb gauge `a_x=0`. Form
the Hessian in `(ζ_x,ζ_y,ζ_z,a_y,a_z,a₀)` of the action on the wave.
`δΨ=λ ζ⊗(−v,n,0,0)` at isotropy `Ψ_spatial=λI`. Thus `δu=vζ`.
With index 0 denoting the last slot, the physical pencil is

    R_ij=P_ij−P_i0 P_0j/P_00,       P_00=κ/r+o(1)>0.

This is all of Gauss: `δE_x=−n a₀`, and the longitudinal potential
equation is redundant by gauge invariance. At parallel `E=E_x, B=B_x`,
rotations around x leave the background unchanged. Neither a transverse
label nor a transverse potential can couple to a scalar. Thus **both**
off-block vectors to `(ζ_x,a₀)` vanish identically for the transverse
sector, even at finite load and with parity violation. Eliminating a
longitudinal material mode cannot help either. This argument does not
apply to tilted loads. More generally the positive Gauss pivot subtracts
a positive semidefinite form; it cannot lift an already negative direction.

At `v=r`, `δE_⊥=−r a`, `δB_⊥=n e_x×a`. First variations of t, F and G
are zero on the transverse sector. Both quadratic field forms on a
potential wave vanish (null and simple). `V G` is metric independent,
so no axion drift survives. Even a variable axion contributes no mixed
term here. No second derivative of L enters these transverse field or
mixed blocks. With `J a=e_x×a`, `D=1−r²`, `κ*=−L_F(t,F,G)`:

    R_aa=0,       R_ζa=κ* D (−n E I + r B J).

Indeed the boost gives `E_rest=γ(E−d×B)−γ² d(d·E)/(γ+1)` with
`δd=rζ`; only the coefficient `(1/r−r)κ*/2` of `E_rest²` in the
linearized invariant action senses the drift. The two squared singular
values are `κ*² D²(E²+r²B²)`. A zero diagonal block in a positive
semidefinite matrix must have zero cross block. Thus **every sufficiently
small nonzero parallel pair** fails when `r≠1`, independently of the
material gap, load signs, density slopes, and conformal choice. This
requires admissible such backgrounds. A zero Maxwell coefficient is not
a regular escape under the kinetic hypothesis.

## 2. Which shear derivatives could cancel it?

Normalize `H=dev(Ψ_restᵀΨ_rest)/λ²` at the isotropic state (η rest
triad). For a transverse label wave `δH_xA=n ζ_A`. Add to the **η-volume
action**, in the same frame,

    ½ a E·H E + ½ b B·H B + d E·H B.

Here a is a coefficient, not a wave amplitude. These span the isotropic
linear response of a quadratic two-form action to one symmetric traceless
strain: each symmetric tensor product has one traceless symmetric part,
and the antisymmetric part of EB cannot contract with H. This includes
the parity-odd option. We assume the unsheared action above, a single
label velocity, and no independent direction, spin or strain-rate channel.
Terms higher in field cannot change the leading mixed derivative.

For unit y potential the added entries in rows y,z are
`−nr(aE+dB), bB+dE`. Hence the unique leading cancellation is

    a=−κD/r,        b=−κrD=r²a,        d=0.                    (1)

The other polarization gives the same condition. Opposite backgrounds
do not cancel one another. **The electric and magnetic requirements
are compatible**, contrary to a possible sign-based exclusion.

## 3. Two-sided zero-field shear test

Test a small static traceless H at zero field, allowing either sign.
Gauss off-blocks vanish at isotropy so their product starts at second
order. For a unit transverse polarization p and `j=N×p` with unit
normal N, the null form's first variation is

    (κ/r) δ(c₊²) + r²a H_pp + b H_jj − 2rd H_pj.            (2)

The [two-sided kernel condition](AST-ONSET.md) requires zero for **every**
p. A single isotropic geometric response has `δ(c₊²)=σ H_NN`.
Transverse diagonal difference and yz shear give `b=r²a, d=0`.
That removes birefringence but leaves `−b H_NN` on both poles.
The axial traceless strain (or rotating the normal in a simple shear)
then requires `σ=rb/κ`. Thus:

* **Fixed PP cone:** `σ=0` forces all three coefficients to vanish.
  Together with (1) this requires `r=1`. A scalar load smooth and
  isotropic in H has no linear traceless response.
* **Shear-dependent physical cone:** cancellation requires
  `σ=−r²(1−r²)`. Testing only a transverse traceless 2×2 perturbation
  misses precisely this change of common speed. This is a necessary
  test, not permission to choose a comparison cone after measuring roots.

If the longitudinal mode is also saturated, (1) modifies the
[interval rows](AST-INTERVAL.md#1-two-rows-fix-a-function-not-just-its-slope).
For `n=1`, `δH=2ζ_x(NNᵀ−I/3)` adds `−2b/3` to the magnetic row
and `2ra/3` to the electric row. Cancellation now needs `κ′=0`,
`tD′=r²D/3`, and a density-dependent axion must have zero slope
(the orthogonal polarization). Thus `r²=1/(1+C t^(1/3))` on such an
interval. This further condition need not hold for a gapped longitudinal
mode. It does not establish material coincidence.

## 4. Post-freeze counterexample to a broader exclusion

Consider **OURS**, a physical metric conformal to

    m_μν=η_μν+C Σ_A Ψ_Aμ Ψ_Aν

with constant C and Maxwell normalization. Require Lorentzian signature
and a common time slice. At isotropy `r²=1/(1+Cλ²)`; the representative
`r m` equals PP S there, **not under shear**. The spatial perturbation
of the unit-spatial representative is `D H`. Varying the Maxwell action
gives exactly (1), and the inverse spatial metric gives the required σ.
This construction changes the physical rods and field law, not just the
comparison. `C>0` narrows but preloads rest; `C<0` widens outside
`q≤1`. If the saturated interval contains unloaded `q(1)=1`, C is zero.

There is a stronger check than matching the slopes. At principal order
for any covector k and label amplitude z, `δm=k⊗ξ+ξ⊗k` with
`ξ_μ=C Σ_A z_A Ψ_Aμ`. Raise ξ with m. Shift the potential by
`a_ν=ξ^ρ F_ρν`. Then `δF=k∧a` and δm together are the principal parts
of a common infinitesimal coordinate change. For the Maxwell density
`T^{μν}=√−m F^{μν}` this gives

    δT^{μν}=(k·ξ)T^{μν}−ξ^μ k_ρ T^{ρν}−ξ^ν k_ρ T^{μρ},
    k_μ δT^{μν}=0.

The last equality includes Gauss. This algebraic shift makes the
Maxwell–label principal cross block zero by congruence, leaving an
`O(field²)` material correction. With a strictly gapped positive elastic
block at rest, strict kinetic, stiffness and cone margins persist locally
for sufficiently small loads by continuity on the compact normal sphere.
For example the test energy below has `W=2, K=1, G=α` at identity;
`r=4/5` leaves both material speeds strictly inside. This is a local
principal-symbol escape for a changed law, not PP admission, a finite
domain guarantee, or a result for general nonlinear electrodynamics.

## Exact replay

[Independent jet](shatter/ast_drift.py) · [Checks](shatter/ast_drift_check.py)
· freeze `de61ede`. Five checks passed on tosh in 7.187 s. Use
`s=√t`, `λ=1`, η-volume energy `s+t/2+α H:H/4` (unnormalized deviator
away from identity), constant r, `α=1/137`. The nonlinear witness uses
`L=α[−tF+(2t−1)G+F²/2+FG+G²]`. The independent jet boosts both
fields and the labels before differentiation.

* `r=9/10,1,11/10`, both metrics, signed axial loads of magnitude
  `1/100`: the Gauss coupling to the longitudinal label is nonzero;
  the transverse correction vanishes. Tilting E into y makes the yy
  correction strictly negative. For `(E,B)=(+,0),(0,−),(−,+)` the
  reduced kinetic leading minors are positive. Exact Sturm counts of
  the degree-ten determinant in `v/r` give **one distinct exterior root
  on each side** for nonunit r, none for unit r. Repeated polarizations
  count once. Real roots alone do not certify strong hyperbolicity.
* The tuned Maxwell control cancels the crossed entries. Signed
  determinant-one axial stretches move both polarizations outside for
  one sign, while transverse difference and yz tests detect a split for
  untuned coefficients. The post-freeze metric check varies inverse
  and volume directly for isotropic and unequal labels, null and
  non-null normals, both signs of C and all three label amplitudes.

```sh
tools/ilk-remote --lane amt-split-resume --no-merge tosh -- nice -n 15 ilk-python proto/amtflow/shatter/ast_drift_check.py
```
