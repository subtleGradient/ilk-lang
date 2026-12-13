# Can R1 memory be a second displacement?

## Freeze · 2026-12-13

Test the [proposed R1 rate](SC1-RELAX.md#2-state-and-algebraic-rates)
with constant finite `τ>0` in Minkowski space, from `γ=I, χ=0`.
Prescribe a smooth compact displacement in space and time, timelike
and invertible, returning to identity at rest. Use the full material
rest metric and proper clock. This is a constitutive test under drive,
not a free solution or [physical admission](RELATIVITY.md).

At release test whether there must locally be a nonsingular map `W`
into Euclidean three-space with

    γ = G,    or more weakly    γ = G/(det G)^(1/3),    G = DWᵀ DW.

Nonzero Riemann curvature refutes the first only. Require nonzero
three-dimensional Cotton tensor to refute the second. Try a transverse
shear with two-variable profile starting at quadratic order, keeping
the spatial jet through third order at the stationary central label.
Check the null pulse and the linear compatibility limit. Exact analysis
only; leave either obstruction unresolved if its witness fails.

## Result · freeze `500cffd`

**Both representations fail.** R1 remembers a mean shear and also
its variance. A coordinate change removes the mean. The variance leaves
intrinsic curvature whose spatial variation obstructs even conformal
flatness. This is curvature of the natural metric on labels, not of
spacetime.

### A closed excursion

Use `c=1`, labels `X=(x,y,z)` in fixed length units and motion

    r(t,X) = X + e_z a(t) b(X) f(x,y),     f = x² + y² + x³.

Take `b` smooth, compactly supported and one near zero. For example
take `a=ε exp(−1/[t(T−t)])` on `0<t<T`, zero elsewhere, in fixed
time units. Choose nonzero ε small enough that `|a ∂z(bf)|<1`
and `|a' bf|<1` everywhere. The vertical map is strictly increasing
and onto, the velocity sublight, and both endpoints are undeformed
and motionless. Only the imposed motion has compact time support.

For `F=∂X r`, `v=∂t r`, `λ=√(1−|v|²)`, the inverse labels have
spacetime derivative `F⁻¹(−v | I)`. Thus in signature `−+++`,

    h = F⁻¹(I−vvᵀ)F⁻ᵀ,    s = λ/det F,    D = λ⁻¹ ∂t|X.

Near zero `det F=1`, and the exact R1 input as a quadratic form is

    C = s^(2/3) h⁻¹ = λ^(2/3) [dx² + dy² + λ⁻²(dz+a df)²].

In particular the lab shear does not imply constant proper density.
Write `≡` for equal spatial Taylor jets through degree three at zero
(count coefficient functions, not differentials). Since `v=a'f e_z`,
`λ≡1` and `C≡dx²+dy²+(dz+a df)²`. This jet identity uses no
slow-motion approximation.

### What the clock retains

Let `q=tr(γ⁻¹C)/3`. Then `τ ∂t γ=λ(C−qγ)`. At zero `γ=C=I`;
`q−1` has no linear term since both determinants are one. Solving
this scalar-coefficient matrix equation by an integrating factor,
`γ(T)` is a positive weighted sum of `I` and the past `C(t)` with
weights

    w₀ = exp(−∫₀ᵀ λq dt/τ),
    w(t) = (λ(t)/τ) exp(−∫ₜᵀ λq du/τ).

Divide by `B=w₀+∫w dt` to form `g=γ(T)/B`. At zero the resulting
probability measure is an atom `exp(−T/τ)` at shear zero plus
`exp(−(T−t)/τ) dt/τ` on the pulse. Denote its first two moments of
`a` by `m,n`; `V=n−m²>0` by strict variance. Away from zero the
normalized weights change at order two. In fact we need the order-two
change of the **first** moment: multiplied by `df` it can enter the
Cotton jet.

Write `p=|df|²`. At any intermediate time the same averaging argument
gives `g=I+2m dz df+n df²+O(|X|³)` with moments taken up to that
time (products of forms are symmetric). Hence `det g=1+Vp+O(|X|³)`
and `γ=g/(det g)^(1/3)`. Expanding the trace, or using
`det(γ⁻¹C)=1` and the linear off-diagonal entries `(a−m)∇f`,
gives `q=1+(a−m)²p/3+O(|X|³)`. Thus the first moment at release
is `m+k p+O(|X|³)` for some spatially constant `k`. Here
`p df ≡ 4(x²+y²)d(x²+y²) = 2 d[(x²+y²)²]`.
Consequently in coordinates `Z=z+m f+2k(x²+y²)²`,

    g ≡ dZ² + dx² + dy² + V df².

The cubic cross term is pure coordinate change. Alternatively it
cannot contribute to a Cotton component with two axial indices by
axial reflection parity.

### Two curvature tests

The displayed product has a graph surface of height `√V f` as base.
With positive curvature on a sphere its Gaussian curvature is

    K = V det Hess f / (1+V p)²,    K(0)=4V,    ∂x K(0)=12V.

For the product, `Ric_ZZ=0`, `Ric_base=K g_base`, `R=2K`.
The Schouten tensor `P=Ric−Rg/4` therefore has `P_ZZ=−K/2`,
`P_Zx=0`. Since curvature and its first derivative use only this jet,

    (∇x P_ZZ − ∇Z P_Zx)(0) = −6V ≠ 0.

The all-lower Cotton tensor is conformally invariant in three
dimensions (the Weyl correction vanishes). Thus the same component
holds for `γ(T)`, whereas every normalized Euclidean pullback has
zero Cotton. For a separate flatness check, the coordinate change has
unit Jacobian, so `γ=e^(2u)g` with `u=−log(det g)/6`.
At zero `du=0`, `u_xx=u_yy=−8V/6`. The horizontal sectional curvature
of `γ` is `K−u_xx−u_yy=20V/3` there. Using just the quadratic profile
would retain this latter witness but lose the Cotton test at zero.

For a null pulse both metrics stay Euclidean. More generally, to first
order in a displacement `ξ`, R1 filters `2 dev sym ∇ξ` by the spatially
constant exponential kernel above. This equals the normalized pullback
increment for the filtered displacement. The obstruction here is
quadratic in amplitude; it does not contradict that linear encoding.

Under prescribed motion the [R1 heat and momentum balances](SC1-RELAX.md)
allow integration of `s Dχ=Q` from zero and a supporting force equal
to the stress-energy divergence (orthogonal to `u` by the heat balance).
Rest at release need not mean mechanical equilibrium. No claim about
reachability by a restricted drive, free persistence, minimal state
dimension or other derivative encodings follows.
