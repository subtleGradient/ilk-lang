# Independent check of cold-edge switching

## Freeze · AT151 review

Audit [AT151](AMT-RECOIL-SWITCH.md) at Git blob
`52497674cd8e3ac90244ee38fd8bbccbd1bdf316`. Recompute the invariant
and both stress lifts through differentiated errors, trace and cyclic
defects, and the cap signs including pure magnetic data. Test endpoint
zeros, speed limits and what the source actually supplies. Reject a
loss of uniformity at any fixed admissible slope or an inference from
slice support to spacetime support without proof. Analytic only.

## Verdict · passes under the stated edge hypotheses

The threshold and the two-end inequality survive both current lifts.
The critical case needs arbitrarily large **finite** slopes, never a
uniform estimate as the slope diverges. The supercritical conclusion
is about the closed support of the pair `(D,A)` in the bath apparatus.

### Which indices move?

The [preprint stress](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L230)
gives `2C₁/P_c=h/4` on the lower current. In the material frame,
the η-raised symmetric part contracts with S to `q²+3/q²`; cross
terms with A vanish and the skew contribution is `2(b²−e²)`.
In fact

    (I₂−4)/4 = D + Z + D²(1+6/q+3/q²)/4,   q=1−D.

The last term has derivative `O(D)|∂D|` near rest. As a negative
control, using the inverse S twice **inside** the contraction would
give exactly 4 for the symmetric part even at positive D. That loses
the linear D term. Neither the vacuum value nor the printed transition
language selects the entire constitutive prescription used here.

For the **outer** lift put `L=S⁻¹−η`. The difference on the complete
lower deviation J is `LJη+ηJL+LJL`. In orders of (value, derivative),
L is `(O(w²),o(w))` and J is `(O(w),o(1))` by the
[edge estimates](AMT-RECOIL-EDGE.md#2-exact-residual-near-a-cold-edge).
Thus every difference is `(O(w³),o(w²))`. The same product test
works for `(D+Z)(hU−h₀η)` since a smooth tetrad and smooth switch
give `∂h=o(1)`. Merely specifying a limiting h without derivative
control would leave a force term unchecked.

### Force and closure

The conservation equation first gives `j=div A^♯=o(w)` because
`∂(D+Z)=o(w)` and `ΓJ=o(w)`. The implicit torsion solve changes
`∂^r A_ij` by `O(D)|∂A|+O(|Γ||A|)=o(w)`. Its trace therefore
equals the lowered j up to `o(w)`; both trace multipliers (one
and one half) give `o(w²)` after multiplication by J. On the free
index the surviving half-torsion term is
`A^ij ∂^ν A_ij/2=∂^ν Z`. Hence the scalar Z coefficient before
normalization is `1+h₀`, not h₀. The leftover skew divergence
has multiplier `1/(1+h₀)` and pairs to zero with a Hessian.

For `M^μ_ν=A^μλ A_νλ−δ^μ_ν Z`, direct differentiation gives

    ∂μ M^μ_ν = j^λ A_νλ + A^μλ (dA)_μνλ/2.

Thus even the contracted defect `A^μλ(dA)_μνλ=o(w²)` suffices.
Ordinary closure kills it; cyclic covariant closure leaves ordinary
`dA` equal to the cyclic sum of `T^r_μν A_rλ`, hence `o(w)`.
An unrestricted `O(w)` defect gives no such absorption guarantee
when the magnetic normal square vanishes. This is a sufficient test,
not a sharp necessity. The [weak vacuum passage](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1852)
uses ordinary partial derivatives. It supplies neither the alternative
connection equation nor a defect estimate across a phase interface.

### The exposed cap and its endpoints

Normalize the material spatial covector to length one. With signed
slope s the completed square leaves

    [1+βs²+(1/q−1)/(1+h₀)]D + (s²−1)(n·e)².

Below unit slope the lower bound interpolates between `1−a` and
`1+β` in units of D; above it `1+βs²` suffices. Choose a slightly
larger admissible slope before perturbing the plane. Compact support
allows small fixed ε, then near-alignment allows the boost into the
material frame while preserving that slack and a positive spatial
length. No estimate uniform up to the limiting slope is needed.

For pure longitudinal b at D zero the normal test can give zero.
Spatial curvature contributes `2ε b²` at alignment, while `−g″Q⁰⁰`
costs only `O(D)` there. With g and ε fixed the frame error is
`o(D+b²)`. For cap depth `r=f−H+δ>0` the weighted integrand after
division by `k r^(k−2)` is therefore bounded below by

    (k−1)cD + r[ε b²−C D−o(D+b²)].

Shrink δ last. This forces positivity on an open nonzero part of
every cap, contradicting the scalar identity. The test can be cut
off within the edge neighbourhood since the occupied caps converge
to the compact maximizing set.

Take sections of the closed spacetime support **before** computing
the endpoint radii. A sequence violating a strict endpoint collar
would have a convergent spatial subsequence landing in that endpoint
section, a contradiction. A smooth time factor vanishing at just one
instant illustrates why nonzero slice values alone would fail this
argument. For empty sections use arbitrary finite upper bounds.
The two affine endpoint lines admit a smooth upper maximum by replacing
`|x|` in the maximum formula with `√(x²+ρ²)`; slopes remain convex
combinations. Send ρ to zero, remove empty-section bounds, then take
the speed limit as in [AT149](AMT-RECOIL-FRONT.md).

For `0≤h₀≤1` both branches tend to minus infinity at interior times.
For `h₀>1` a forward unit-speed bound from each intermediate section
eliminates only the future branch. Exclusion by propagation needs
the backward bound too. No free Maxwell evolution for the exact skew,
signal speed for hidden fields, or physical admission follows.
