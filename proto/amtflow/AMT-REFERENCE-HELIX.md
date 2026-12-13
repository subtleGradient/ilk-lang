# Can periodic creep actually load the AT47 cone?

## Independent freeze · AT50 successor

Analytic falsifier only, [AT47](AMT-ENTROPY-COMMUTATOR.md) with
[AT45 exchange](AMT-ENTROPY-EXCHANGE.md), physical η, c=1, either
mass. From cold homogeneous rest and zero fields on a spatial torus
prescribe transverse displacement `p(t)(cos kx,sin kx)`. Test exact
timelikeness, compatibility, proper density, both curl and divergence
laws, full conjugate relaxation, entropy and required external force.
Seek arbitrarily large reference distortion with small elastic load,
heat and field by slow driving; then seek a **constrained** outside-light
root on such histories, distinguishing failure of estimates from
[actual failure](AMT-ENTROPY-COMMUTATOR-MARGIN.md#4-control-relaxed-b-does-not-bound-a).
Use exact identities or controlled limits, check zero coupling and
rest. Stop admission at any earlier exit; no simulation, free birth,
or assumption of well-posed evolution past failure.

## Result after 97364bc · the uniform cone fails

For every fixed nonzero κ, a smooth prescribed motion on the **whole
spatial torus** connects rest to an outside-light frozen characteristic.
The large stretch comes from displacement; the small positive density
offset at shutdown comes from **heat**. No independent compression or
field seed is needed. The path solves the forced equations as identities;
its admissible prefix ends at the first cone failure. This is a test of
the proposed law, not a claim of causal controllability across that exit.

### Exact reduction

Take k positive and fixed, x period `2π/k`, arbitrary transverse periods.
Write `a=e_x`, `c=(0,cos kx,sin kx)`, `d₁=a×c`. In the oriented basis
`(a,c,d₁)` translate each transverse label torus by `p c`. The inverse
subtracts that translation, even after many windings. Put

    w=ṗ,   q=kp,   Γ=(1−w²)^(-1/2),   u=Γ(1,w c),
    s=1/Γ,   n=sζ,   F=diag(1,Γ,1)(I+q d₁⊗a),   A=s^(2/3) F Fᵀ.

Indeed lab volume is preserved and the rest separation stretches the
parallel component by Γ. Boost the basis along c; it has no projected
rotation on a worldline. All rest components below depend only on time
in this basis. The projected velocity gradient is `Γ Ḟ F⁻¹`, so with
`M=(Γ̇/Γ)c⊗c+q̇ d₁⊗a` the exact lab-time equations are

    Ḃ=M B+B Mᵀ−(2/3)tr(M)B+Z/Γ,       ζ̇=Q/Θ.

Use the [full AT47 energy and stress](AMT-ENTROPY-COMMUTATOR.md#2-the-required-change-in-work).
In particular for any symmetric test Y and `C=log B`,

    L_B[Y]=−2 tr(C Dlog_B[Y])I+h Dlog_B[Y],
    G_B:Y=μ tr Y/2+(d·L_B[Y]d+b·L_B[Y]b)/2
          +κ h² b·ax[A,Y],
    G_A:Y=κ h² b·ax[Y,B],
    Θ=m+n+α n(tr B−3)+(d·L_n d+b·L_n b)/2+2κ h b·ax[A,B],
    L_n=−2h I+C,    μ=α n²,    h=n−1,
    N=dev(B^(1/2) G_B B^(1/2)),   Z=−2 B^(1/2) N B^(1/2)/(μτ),
    Q=2 N:N/(μτ).

Here d is rest electric displacement. This preserves `det B=1` and
reconstructs the natural metric by `γ⁻¹=s^(−2/3) F⁻¹ B F⁻ᵀ`.
There is no requirement that this evolving metric be flat.

For lab electric and magnetic fields `(e,g)` set `P=ccᵀ+Γ(I−ccᵀ)`.
Substitute `E=P e−Γ w c×g`, `b=P g+Γ w c×e` into

    ℒ=(E·L⁻¹ E−b·L b)/2−J·b,     J=κ h² ax[A,B],
    D_lab=ℒ_e,     H_lab=−ℒ_g.

Solve algebraically for **all three** e components from D_lab; the
electric block is near identity in the regime below. Both lab fluxes
`g,D_lab` have zero axial component from zero initial data. Curl on
the transverse basis is `−k I`, hence with transverse projection Π

    ġ=−k Πe,      Ḋ_lab=k ΠH_lab.

This is a closed finite ODE with both Gauss laws satisfied. It uses
local rotation covariance of the algebra and direct spatial
differentiation, not continuous rotations as maps of a torus lattice.
In particular the parallel-to-c polarization from an `a,d₁` shape
commutator **has curl**. Setting fields to zero or assuming shape
blocks remain decoupled would need another proof.

Boost the entire rest T of AT47 to lab. The supporting four-force is
`f^ν=∂t T^{0ν}+∂x T^{xν}` in fixed components (on a transverse vector
with time-only basis coefficients `∂x` acts as `k a×`). By the
[exchange identity](AMT-ENTROPY-EXCHANGE.md#3-close-the-energy-projection-including-anisotropic-relaxation),
`u·f=0`, so `f⁰=w c·f_spatial` and its integral gives exactly the
change of lab energy. This defines a smooth spacetime source that can
be fixed independently of perturbations. It need not be potential.

### A slow family and a long-time estimate

Let R tend to infinity, `q=R φ(t/R⁴)` for `0≤t≤R⁴`, with smooth φ
constant zero near 0 and one near 1. All constants may depend on this
fixed profile, k, κ and the material constants. Start `ζ=1, B=I`.
Then `w=O(R⁻³)` is timelike, `Γ̇=O(R⁻¹⁰)`, `A=O(R²)`,
`Ȧ=O(R⁻²)`. Define

    S=d₁⊗a+a⊗d₁,   X=B−I,   X₀=τ q̇ S,   U=(g,D_lab),
    H(t)=ατ/(m+1) ∫₀ᵗ q̇² dt,     H(R⁴)=β/R²,
    β=ατ/(m+1) ∫₀¹ φ′² du.

Uniformly through shutdown,

    U=O(R⁻⁴),   X=X₀+O(R⁻⁶),    ζ=1+H(t)+O(R⁻⁵).

Here are details controlling secular field growth. Bootstrap
`|X|≤C₁ R⁻³`, `|ζ−1|≤(β+1)R⁻²`, `|U|≤R⁻³`, with C₁ larger
than the scaled leading shape bound. Then `L−I=O(R⁻⁴)`, `J=O(R⁻⁵)`,
rest fields are `O(|U|+R⁻⁵)` and Θ is `m+1+O(R⁻²)`. Positivity
and smooth inversions hold with room. Since `tr X=O(|X|²)`, the
shape equation gives

    |(∂t+1/τ)(X−X₀)| ≤ C(R⁻⁶+R⁻² |U|).

Indeed the bare relaxation is independent of μ after cancellation;
the field gradient adds `O(R⁻² |b|+R⁻²(|d|²+|b|²))`, and
`Ẋ₀=O(R⁻⁷)`. Exponential convolution gives the same bound times
a constant with `|U|` replaced by its running supremum V.
Consequently `Q=ατ q̇²+O(R⁻⁸)` under the bootstrap (`S:S=2`),
so `ζ−1=H+O(R⁻⁴)` and `ḣ=O(R⁻⁶)`.

By vacuum boost invariance the lab curl system now reads

    U̇=Ω U+(0,k ΠJ₀)+O(R⁻⁴ V+R⁻⁸),
    Ω(g,D)=(−k D,k g),     J₀=κ h² ax[A,X₀].

In fact the quadratic constitutive perturbation costs `O(R⁻⁴)`,
boost corrections on J cost `O(|w||J|)`, and replacing X by X₀
costs `O(R⁻²(R⁻⁶+R⁻² V))`. The leading source has size `O(R⁻⁵)`
and derivative `O(R⁻⁹)` by the bounds above. Integrating its
Duhamel term once by parts with the invertible skew Ω costs only
`O(R⁻⁵)` including endpoints. Gronwall on the remaining integral
gives `V≤C R⁻⁴ exp(C t/R⁴)`. This closes all three bounds strictly
for large R by continuation. Substitution improves the shape error
to `O(R⁻⁶)` and the production error to `O(R⁻⁹)`, proving the
stated entropy estimate. No uniformity in β is needed.

### Constrained cone at shutdown

At rest again, `h=β/R²+O(R⁻⁵)`, `B=I+O(R⁻⁶)`, fields `O(R⁻⁴)`.
The reference eigenvalues are `t,1/t,1` with `t+1/t=2+R²`.
Choose a right-handed eigenbasis in that order and propagation along
axis 1. Use the [frozen action pencil](AMT-ENTROPY-COMMUTATOR-MARGIN.md#1-differentiate-the-reference-too)
on displacement and potential amplitudes, time derivatives multiplied
by speed λ and spatial derivatives by the unit normal. At λ=1 take
electric amplitude along 2 of size one and material amplitude along
2 of size `z/R²` (signed). The quadratic form times R⁴ tends to

    (m+1−α) z² − 2κ β² z + 2β².

Indeed the optical term is `1/(1−h²)−(1−h²)` up to `O(R⁻⁸)`.
The mixed magnetic entry is `κ h²(t−1/t)` up to `o(R⁻²)`:
`ax[A,B]=O(R⁻⁴)`, so the density derivative, boost term and
commutator with `B−I` are negligible. Quadratic field mixing is
`O(R⁻² |U|)` at shutdown. Material coefficients tend to their bare
reference values: even the crude second derivative bound `O(R²)`
on the linear polarization times the field tends to zero.

Fix φ so `κ² β²>2(m+1−α)` (compress its transition into a shorter
fixed subinterval). Minimizing in z now gives a strictly negative
test. For large positive λ the pencil is positive definite by
positive kinetic block. Hence some λ>1 has a nonzero kernel, not
just a failed sufficient estimate. At nonzero speed the potential
equations imply electric Gauss by longitudinal contraction, magnetic
Gauss holds by construction, and displacement generates both shape
increments with zero stationary offsets. No longitudinal gauge-only
kernel exists in temporal gauge at this speed.

Throughout the path the same bounds make all principal blocks small
perturbations of the bare rest ones in the comoving moving-sector
variables (`J′=O(R⁻²)`, `J″` times field `O(R⁻²)`). Thus the
[positive spatial correction and constrained symmetric reduction](AMT-ENTROPY-COMMUTATOR-MARGIN.md#3-constraints-and-support)
still apply for each sufficiently large finite R, independently of
the null sign. The first outside-light exit can be defined by the
infimum of times with a negative minimum null form over both signs,
unit directions and unit amplitudes: nonnegativity bounds flux by
energy, negativity gives a root as above. Initial light contact alone
is not failure. This locates an exit by continuity, not an exact exit
time. At κ zero the field stays zero and A drops out of the moving
test; at zero drive the state stays cold. The example tests spatially
global periodic forcing over finite time, not localization in infinite
space, stability after release or source admission.
