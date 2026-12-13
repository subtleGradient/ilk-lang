# AT95 independent audit: threshold polarization

## Freeze

Review [AT95](AMT-ROTATION-EDGE.md) at Git blob
`2f49a59437b73de96d4fc12ae41abe8e28f277b8` against the original
[AT89 equations](AMT-ROTATION-LONGITUDINAL.md) in the inertial bath.
Test the sign at frequency one, the open region where the scalar
vanishes, changes of polarization across nodes, antipodal parity and
the final decay argument. Assume exactly the differentiated asymptotics
of AT95. Analytic only; existence of a leading multipole is separate.

## Verdict: passes conditionally

No nonzero common-degree leading spatial multipole satisfies these
conditions. In particular the axis equation **adds** two copies of the
directional derivative in the fixed-polarization test.

### Sign and nullity

With time factor `exp(it)`, the constraint is
`iW=g² div Z+g ∇g·Z`. Thus `W=−i div H+o(R^(−m−1))`.
Since `e=iZ−∇W`, the coefficient at twice the top frequency reads

    0 = e×curl Z + W Z
      = i[H×curl H − (div H)H] + o(R^(−2m−1)).

The bracket is homogeneous of degree `−2m−1`, hence vanishes exactly.
No derivative of the error in W was taken. The stationary energy
identity alone would lose the leading term to `i²=−1`.

Suppose `A·A` is nonzero somewhere (all dots bilinear). On a smaller
connected exterior cone `|Z·Z|≥c R^(−2m)`. Dotting the exact axis
equation with e gives `W(i Z·Z−Z·∇W)=0`; the gradient term is uniformly
`o(R^(−2m))`. Thus W vanishes on the whole cone, so its derivatives
vanish there too. Here is the local check without dividing by W:

    div(gZ)=div(Z/g)=0     ⇒     Z·∇g=0,
    Z×curl Z=0             ⇒     curl Z=qZ,
    i e=−g curl(g curl Z)−g²Z
                            ⇒     ∇(gq)×Z=[1/g−g−gq²]Z.

Here `q=(Z·curl Z)/(Z·Z)` is smooth. Dotting the last row with Z
gives `(gq)²=1−g²`, hence `∇(gq)` is parallel to Z by that row.
Differentiating the square shows `∇g` parallel to Z as well, without
dividing by q. Orthogonality and `Z·Z≠0` force `∇g=0`. The limit fixes
`g=1`, which by the stationary load relation forces all fields zero
at every time there, contradicting nonzero Z. This proves nullity.

### Global polarization

Use fixed Cartesian components, not a moving tangent basis. Degree l
gives `A(−n)=(−1)^l A(n)` even for complex coefficients. Choose axes
with `f=A₁−iA₂` nontrivial for a putative nonzero A. Nullity gives
`A₁+iA₂=−f h²`, `A₃=f h` for `h=A₃/f`. For any real tangent derivative D,

    DA·DA = Df D(−f h²) + [D(f h)]² = f² (Dh)².

Taking the metric trace gives zero by the product rule for
`Δ_S(A·A)` and the common eigenvalue. In a conformal chart this says
`h_z h_w=0` with `w=z̄`. The spherical polynomials make h rational
in z,w. Clearing denominators gives a polynomial vanishing on an open
set in real x,y under `z=x+iy, w=x−iy`; this linear substitution is
invertible over the complex numbers. Thus the product vanishes in
`C(z,w)`, a field. One derivative vanishes globally, so h belongs to
`C(z)` or `C(w)`. Parity gives the rational identity
`h(z,w)=h(−1/w,−1/z)`, placing h in both fields, hence in `C`.
There is no conjugation of coefficients in this substitution. The
resulting `A=f v` for constant null v extends by continuity from the
dense set `f≠0`; nodal curves cannot switch branches.

### Independent decay check

Write `H=v F`. Directly,

    H×(∇F×v) = −F v (v·∇F),     (div H)H = +F v (v·∇F).

Thus `v·∇F=0` wherever F is nonzero, and everywhere off the origin
by continuity at boundary zeros and constancy on interior zeros.
In real orthonormal coordinates v is proportional to `(1,i,0)`.
Apply `∂₁−i∂₂` to get `(∂₁²+∂₂²)F=0`. Since F is harmonic,
`∂₃²F=0`. Along each line with `(x₁,x₂)≠(0,0)` the homogeneous
profile is affine in `x₃` and decays at infinity, so is zero.
Continuity covers the punctured axis. This uses the multipole's
extension off the origin, never an extension of the physical tail.
