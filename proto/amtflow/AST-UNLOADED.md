# Can a gapped solid lose the preload and still narrow its cone?

**No, for this entire metric class on an open neighborhood.** Even
without assuming isotropy of C, the physical Maxwell cone test forces
`dC_h=0` at every regular strain admitting the probes below. Thus C is
constant on the connected component. Unloaded `C(I)=0` leaves the η
cone throughout. A conformal factor can still change the clock law,
but cannot narrow the Maxwell cone.

## Freeze · 2026-12-12

Before checks or code. Challenge the [constant pullback escape](AST-DRIFT.md)
with `m=η+Ψᵀ C(h) Ψ`, `h=Ψη⁻¹Ψᵀ`, `t=det h`, smooth symmetric C,
including `C(t)I`. Require `C(I)=0`, narrowing on compression and
rarefaction, an open strain neighborhood, a common regular time slice,
and free constant-normalization Maxwell in m. Test both [SC-1](SC1-CONE.md)
masses with a strict material gap, but seek a material-independent
necessary condition. OURS, local [relativistic falsifier](RELATIVITY.md)
only; no physical runs.

* Predict that after separating the coordinate-change part, co-propagating
  null backgrounds see the normal component of the remaining metric
  variation and parallel fields see the normal–transverse components.
  Check transverse traceless sensitivity separately; do not infer full
  injectivity from a single normal. Include Gauss and potential gauge.
* Try to prove `dC=0` pointwise from **all** normals, including at
  anisotropic h. Challenge with exact rational ranks on unrestricted
  symmetric-matrix derivatives, omitting some probes as negative controls.
  Test a smooth unloaded density coefficient on both sides, constant
  nonzero pullback and conformal controls. Check strict kinetic margins
  and exterior roots in a gapped witness if a nonzero mixing is found.
* Freeze exact arithmetic and analytic proof, not a grid extrapolation;
  preserve failed predictions and state which background freedoms matter.

## 1. What must vanish after Gauss?

Assume full-rank spacelike labels, a smooth local material action,
constant positive Maxwell normalization, and no other field couplings
or independent metric perturbations. In η material rest write `Ψ=(0,P)`,
`h=PPᵀ`, `m=diag(−1,M)`, `M=I+PᵀCP>0`. Work at a fixed background in
an m-orthonormal rest tetrad. For each unit spatial n put `k=(−1,n)`
and take a spatial potential polarization `a⊥n`. Assume regular positive
reduced kinetic response and that arbitrarily small uniform fields of
the stated types are allowed at each strain. They satisfy the local
source-free constraints; no boundary preparation or global accessibility
is inferred.

In Coulomb gauge the free Maxwell potential block at this null k has
positive scalar pivot, no scalar–transverse entries and **zero** transverse
block, independent of the background field. Eliminating the scalar
potential therefore changes only the material block. The label–transverse
entries are exactly the projections of the fixed-field Maxwell variation
`j^ν=k_μ δ(√−m F^{μν})` onto a, up to a common sign and normalization.
If even one is nonzero the corresponding two-by-two determinant is
negative, whatever the material diagonal. By the [cone test](AST-ONSET.md)
there is an exterior root. A gap cannot buy margin against a zero diagonal.

Three operations must not be confused:

* `a→a+χk` changes no field. Gauss, in contrast, fixes the longitudinal
  electric response. A current parallel to the raised null vector
  `(1,n)` can have nonzero time component but no transverse projection.
* For `δΨ=z⊗k`, direct variation of the two outer labels in m gives
  `k⊗ξ+ξ⊗k`, `ξ=ΨᵀCz`. This is a principal coordinate variation.
  The [potential shift](AST-DRIFT.md#4-post-freeze-counterexample-to-a-broader-exclusion)
  `δA=i_(m⁻¹ξ)F` cancels its full Maxwell current, including Gauss.
  That shift need not be potential gauge. Since the free null symbol
  has zero transverse rows, the coordinate part alone is invisible to
  the transverse test.
* A multiple of m is invisible even at fixed potential, by conformal
  invariance in four dimensions. None of these facts permits dropping
  the remaining spatial variation `Ψᵀ dC_h[δh] Ψ`.

## 2. What a single direction can see

Call the spatial remainder S in the m tetrad. With `F₀i=E_i`,
`F_xy=B_z` cyclic, put `U=E−n×B`, `Π=I−nnᵀ`. Varying the two inverse
metrics and volume independently gives

    j_transverse = Π[(tr S/2) U + (S n)×B − S U].

Here F is held fixed as a covariant two-form. For a transverse unit p:

| Background (up to amplitude) | Transverse current |
|---|---|
| Co-propagating null `E=−p, B=n×p` | `−p (nᵀ S n)` |
| Parallel electric `E=n, B=0` | `−Π S n` |
| Parallel magnetic `E=0, B=n` | `(S n)×n` |
| Counter-propagating null `E=p, B=n×p` | `[(tr S−nᵀ S n)Π−2Π S Π]p` |

Thus co-propagation and **either** parallel probe force `S n=0`.
The opposite null wave sees the traceless transverse part. Even all
four tests leave `S∝Π` at a single n: in four dimensions this spatial
trace is a conformal plus coordinate variation at that k. Conversely
co-propagation alone is insufficient even if repeated at every normal:
at identity, `dC[H]=tr(H)I−H` kills `nᵀ S n` for every
`H=z nᵀ+n zᵀ` but generally not `Π S n`.

## 3. Rigidity uses the same derivative in every direction

Let `R=M^(1/2)` be the positive spatial square root. A unit normal n
in the m tetrad has spatial **covector** `R n` in η coordinates.
Define

    A=P R⁻¹,     B=P R,     p=B n,
    δh=z pᵀ+p zᵀ,     S_z(n)=Aᵀ dC_h[z pᵀ+p zᵀ] A.

The two factors differ: h uses η to raise k, whereas the test uses m.
This formula needs no common eigenbasis for strain and C.

Fix z. The matrix `S_z(n)` is symmetric and linear in n. Write
`S_z(n)_ij=T_ijl n_l`. Section 2 requires `T_ijl n_j n_l=0` on the
unit sphere, hence everywhere by homogeneity. Polarization gives
antisymmetry in the last pair. Symmetry in the first pair then gives

    T_ijl = T_jil = −T_jli = −T_lji = T_lij = T_ilj = −T_ijl.

So `S_z(n)=0` identically. Invert A and B and vary z: the inputs
`z pᵀ+p zᵀ` span all symmetric matrices. **The entire derivative
vanishes.** This argument is pointwise, including at anisotropic states.
On a connected open set the conclusion follows by integration, without
analyticity or any finite-order expansion at identity. A coefficient
flat to all orders at rest but changing arbitrarily nearby still fails.

In particular `C=c(t)I` has `dC[H]=c′(t)t tr(h⁻¹H)I`; it cannot
vary on either side. Constant nonzero C retains the original pullback
escape but changes the cone at identity. For an isotropic constant
`c>0`, `r²=1/(1+cλ²)` at `P=λI`. This is preload, not a proof that
the material is admitted. Restricting the admissible fields or label
amplitudes, introducing a separate physical cone or changing Maxwell
dynamics would require a different test.

## 4. An unloaded near miss on both SC-1 masses

Try `c(t)=[(1+(t−1)²)²−1]/t^(1/3)`. It is nonnegative, vanishes
with its first derivative at rest, and gives `r=1/(1+(t−1)²)` at
isotropy. Use `t=λ⁶`, propagation along x, `E_y=−r ε, B_z=ε`.
Reflection of y together with field reversal isolates the even block
`(ζ_x,a_y)` with `δΨ=λζ_x e_x⊗k`; the scalar potential is odd.
For the [frozen SC-1 energy](LAW-EDGE.md) and Maxwell coefficient α
the direct action Hessian gives at `v=r`

    P_aa=0,     P_ζa=2α r³ t λ² c′(t) ε.

The witness varies the entire tx metric block, including its determinant
and the second derivative of c. At `λ=99/100,101/100`, both
`m_mass=1/2,1` and `ε=±1/100`, the block has positive kinetic matrix,
positive material cone diagonal, **negative determinant** and one distinct
root above r. At unity, or freezing c at its loaded value while still
varying the outer labels, the exterior count in this block is zero.
These are exact quartic Sturm counts, not a full-domain stability claim.

## Replay

[Module](shatter/ast_unloaded.py) · [Checks](shatter/ast_unloaded_check.py)
· freeze `3480e61`. Four checks passed on tosh in 0.557 s. At identity
and a sheared P with unequal metric scales, the single-normal spatial
probe rank is five of six. Three axes and three oblique normals give
rank 36 of 36 on the unrestricted derivative using co-propagating and
either parallel family. Removing either kind loses rank. The exact
controls also distinguish a nonzero Gauss current from transverse mixing.

```sh
tools/ilk-remote --lane amt-split-resume --no-merge tosh -- nice -n 15 ilk-python proto/amtflow/shatter/ast_unloaded_check.py
```
