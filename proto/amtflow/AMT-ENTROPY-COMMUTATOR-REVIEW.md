# Independent check of the two-shape curl

## Freeze ATR47 · 2026-12-13

Audit [AT47](AMT-ENTROPY-COMMUTATOR.md) (freeze `d9c9d24`, draft
blob `8cc30c1`). Derive the proper-time lag and the first possible
commutator independently. Retain spatial derivatives through both
lab curls, including boosted polarization; test signed reversals,
commuting controls, reference symmetry and restart cost. Check the
Legendre transform, torque, relaxation and energy sign against
[AT45](AMT-ENTROPY-EXCHANGE.md). Apply the [source distinctions](RELATIVITY.md)
and [admission gate](../../.tasks/task-shatter-relativity.md).
Analytic audit only; no campaign.

## Verdict · conditional pass

I recover `b_z(t,0)=κ ε³ δ t¹²/(198τ)+O(t¹³)` for smooth right
jets. The sign is sensitive to the order of the two strains and
the curl convention. This is an externally driven onset in a new
constitutive law. It neither identifies the field with material
slip nor admits the coupled cone.

### Time jets along labels

Let M be the lab flow Jacobian, Γ the Lorentz factor. Integrating
the velocity along labels gives `M=I+t²∇a/2+t³∇c₂/3+O(t⁴)`.
Projecting lab separations orthogonally to u gives the length
Gram matrix `Mᵀ(I+Γ²vvᵀ)M`. The positive boost stretch has
determinant Γ, so `s=1/(Γ det M)` and the spatial left tensor
before unimodular normalization is

    I+t²(∇a+aaᵀ)+t³(2∇c₂/3+ac₂ᵀ+c₂aᵀ)+O(t⁴).

Here both gradients are symmetric. Normalization gives exactly
S,T of AT47. The relaxation force starts at order two, so Q
starts at four and ζ differs from one only at five. Thus
`h₂=−tr(∇a+aaᵀ)/2`. The initial rates vanish: kinematics vanish
at rest, the isotropic force projects out and the field is zero.
Consequently even the crude bound `J=O(t⁸)` suffices: the lab
polarization in d costs another power of v, and integrating the
H curl costs one time power. No early field feeds the force.

Write `Δ=B−A`. Through degree four its solution is

    Δ=−∫₀ᵗ exp(−(t−r)/τ)(r² S+r³ T) dr/τ + O(t⁵).

Indeed `Δ=O(t³)` by the forcing, so common stretching of Δ,
quadratic relaxation corrections and the proper-clock correction
all enter its rate at degree four or later. The exponential's
first correction gives `+t⁴ S/(12τ²)`, parallel to S. In
`[A,Δ]` the remaining cross terms give `(1/3−1/4)[S,T]/τ`
at degree six. Multiplication by `κ h₂²` gives the stated 1/48.
Changing evaluation point by `O(t²)` cannot affect these leading
coefficients. Smoothness here includes the spatial derivatives
needed below; a pointwise time remainder alone would not suffice.

### Two spatial derivatives, not just a nonzero commutator

In the polynomial patch `a=(2εx,0,0)` and
`c₂=δ(3x²y,x³,0)`. Exactly `H₀=S₁₁−S₂₂=2ε(1+2εx²)` and
`T₁₂=2δx²(1+εx²)`. Therefore with `q=κ ε³ δ/(3τ)`,

    J₁₀=q x²(1+2εx²)³(1+εx²) ẑ.

The boost of `K_ij=−ε_ijk b_k` gives the action correction
`−J·(v×E_lab)`, hence `d_lab−E_lab=−J×v` to leading order;
the vacuum contribution is invariant and `L−I=O(t⁴)`.
At degree eleven the only electric component is then

    E₁₁,y=∂x J₁₀,z/11 + 2εx J₁₀,z.

It is transverse, as is the corresponding d coefficient. Its x
derivative at zero is `2q/11`; the boost product starts at x³.
The positive Faraday curl divides by 12, giving `q/66` on the
stationary central line. Both J₁₀ and its first curl vanish there.
Each amplitude reversal flips the leading sign; neither implies
an exact odd solution at all orders. A commuting history throughout
the causal patch or κ zero restores homogeneous zero data evolution;
commuting at the observation point alone is insufficient.

### Symmetry and work

For orthogonal R both axial vectors transform by `det(R) R`.
Thus parity preserves the coupling, while interchanging A and B
reverses it; their transport laws distinguish them. A label change
with Jacobian P sends `F→F P⁻¹`, `γ₀→P⁻ᵀγ₀P⁻¹` and similarly
for γ, canceling P in each pushforward (unit-volume labels).
Resetting γ₀ breaks this cancellation for a nonorthogonal shear.
Retain A for a reduced local restart or reconstruct it from the
reference and deformation gradient; B alone loses that information.

Put `U_ij=ε_ijk b_k`. Since `J·b=κ h² U:[A,B]/2`, the linear
term adds `κ h²[U,B]/2` to G_A
and `κ h²[A,U]/2` to G_B. Both are symmetric. Under an
infinitesimal common rotation the two shape variations cancel
the variation of b in this scalar. Under a symmetric spatial
strain D they instead give the stress contribution
`−2 dev sym(G_A A+G_B B):D` using the full gradients.
The volume and magnetic trace terms sum to
`−e+d·E+b·H`, where the explicit linear term cancels; its
density derivative still enters `nΘ`. Shift variation gives
`−H·(k×E)` and lapse variation recovers e. Thus the symmetric
current includes the polarization flux. Only B relaxes, giving
`−G_B:Z=2‖dev(B^(1/2)G_B B^(1/2))‖²/(μτ)` for positive μ,τ.
This cancels the entropy work, not the external momentum supply.

For positive L the exact field minimum at fixed matter is
`W_min=−J·L⁻¹J/2` at `d=0, b=−L⁻¹J`. Thus L and Θ positive
do **not** prove W nonnegative. Locally with bounded A and L
uniformly positive, `[A,B]=[A,B−I]` bounds this loss by
`O(h⁴‖B−I‖²)` in magnitude, absorbed near rest by the positive
isochoric shear energy (`tr B−3=‖log B‖²/2+O(‖log B‖³)`).
This check supplies neither coercivity in A nor a global bound.
