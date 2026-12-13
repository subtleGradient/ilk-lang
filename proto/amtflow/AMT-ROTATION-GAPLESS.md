# Can accumulated shear slow a gapless primitive reciprocally?

## Freeze AT132

After [AT131](AMT-OPTICAL-RESIDUAL-JET.md) use a canonical
rotation coordinate r with momentum d and the algebraic
two-load q. Compare `|∇r|²` with `|curl r|²+(div r)²`
inside a common concave density weighted by the rotational
deficit. Test work, torque, compatible front speeds, the
affine cancellation, transverse leakage, and exact interior
homogeneous exhaustion from compact releases. Distinguish
the [massive law](AMT-ROTATION-MASS.md) and the PP ledger.
Analytic comparison only.

## Result · the affine cancellation works, but a homogeneous mode loses hyperbolicity

Both gapless controls pay for the chosen rotation directly
and bound their regular fronts by q. Neither retains
transverse slip in general. More decisively, within a
large uniform slip patch either control reaches a zero
characteristic stiffness in finite time at **positive** q.
The loss is in a compatible wave polarization, not just
in a redundant gradient variable.

### 1. OURS: give the primitive its own coordinate

In [bath units](AMT-OPTICAL-RESIDUAL.md) take a vector
coordinate r and its canonical momentum d. Write `r_j=∂j r`
for derivative columns in this note. Use a constant linear
operator `D r=Σ L_j r_j`, choosing either the full spatial
gradient or the pair `(curl r,div r)`. Both satisfy
`L(n)ᵀL(n)=I` for `L(n)=Σ n_j L_j` and unit n. Set

    m=1−a|r|²,    q=m−a|d|²,    a=α⁻³,
    X=(d,D r),    Z=|X|²/2,      H=mZ−aZ²,    g=m−2aZ.

Use measured `e=d`, `b=curl r`. Hamilton's equations are

    r_t=g d,    d_t=2a r Z+∂j P_j,    P_j=g L_jᵀ D r.

In particular `b_t=curl(g d)`, not the printed free
induction. The two gradient energies agree after integration
at quadratic order for compact profiles by integration by
parts. They are not interchangeable inside this nonlinear H.
For example take `r=Sx` locally with symmetric trace-free S,
d zero. The curl-divergence version has zero force, whereas
the full gradient gives `a tr(S²) r−2a S²r`. This tests
the actual feedback, not a choice of how to report energy.

The two-load q is exact by construction for this choice
of r,d. Unlike [AT64](AMT-ROTATION-MASS.md), the cold
linearization is `r_tt=Δr` with no mass term. From pure
solenoidal slip the linear r stays solenoidal. The quadratic
residual `a|r_linear|²` therefore has precisely the
[AT131 cancellation](AMT-OPTICAL-RESIDUAL-JET.md#4-a-precise-escape-and-its-cost).
At the symmetric center the exact nonlinear q also stays
one by equivariance. For restart r carries direction not
specified by its magnitude alone; its initial choice must
be resolved. Given r,d one reconstructs q,b and all
derivative entries rather than recording duplicate channels.

### 2. Exchange and propagation

The energy flux, translation density and stress are

    J_j=−r_t·P_j,     p_i=−d·r_i,
    T_ij=P_j·r_i+δ_ij(d·r_t−H).

Differentiation gives `H_t+∂j J_j=0`,
`∂t p_i+∂j T_ij=0`. The angular density is `x×p+r×d`
with flux `x×T_:j−r×P_j`. Indeed the orbital remainder
`Σ e_j×T_:j` equals `Σ r_j×P_j` by invariance under a
simultaneous rotation of spatial and vector indices
(the d and r partial derivatives are radial). This cancels
the spin remainder. A fixed bath does not supply a
relativistically closed material stress or a torque law
for an independently moving material axis.

Advance the derivative entries by `∂t(D r)=D(g d)`.
Compatibility propagates. For curl-divergence, derivatives
of m require the **full** gradient; one cannot silently
recover it pointwise from the curl and divergence. One
formal first-order enlargement also advances all spatial
derivatives `r_j` by `∂j(g d)`. On compatible fields the
principal symbol can instead be tested directly on variations
`δ(D r)=L(n)w`, where w is the normal derivative amplitude.
In `(δd,w)` it is, up to the overall propagation sign,

    [0 I; I 0] K_n,   K_n=diag(I,L(n))ᵀ K diag(I,L(n)),
    K=g I−2a X⊗X.

Here spatial derivatives of m are lower order in the
second-order r equation; the above symbol follows by
freezing the Hessian in derivatives after eliminating d
where `H_dd>0`. For `m>6aZ`, `0<K_n≤g I`, yielding
real complete compatible speeds bounded by `g≤q≤1`.
The full-gradient formulation has the direct symmetric
first-order energy on X. For curl-divergence one may use
the compatible symbol symmetrizer on spatial Fourier
directions; no positive energy on arbitrary incompatible
extra gradient rows is inferred. The comparison is in the
rest bath, with normal, background and data boosted together.

Transversality is a separate failure. On a patch take
`r=(u,f(x),0)`, d zero, u constant. Then `div r=0`
and both energies have `2Z=f′²`. For the full gradient
`∂j P_j` points along y and varies only in x; for the
curl-divergence law it is a curl. Thus in both cases
`∂t div d=a u ∂x(f′²)`, nonzero for suitable smooth f.
The solenoidal patch can be extended by cutting off a
local vector potential before taking curl. This directly
blocks the identification with a universally transverse
slip, even apart from single-pair restrictions.

### 3. Exhaustion with no spatial gradients

On a constant patch take r initially zero and d initially
`δ e` for a unit vector e and `0<aδ²<1/3`, δ positive.
Write `r=R e`, `d=u e`. For either control

    R′=(m−a u²)u,      u′=a R u²,
    E=m u²/2−a u⁴/4=δ²/2−aδ⁴/4.

On the regular branch `m>3a u²` the speed bound is q
itself. The polarization `(δd,w)` along e has squared
speed `(m−a u²)(m−3a u²)` for every wave normal.
One may even choose n perpendicular to e to make the
polarization transverse. At equality the two-by-two block
has one nonzero off-diagonal entry and is defective.
Continuation of the homogeneous ODE through it produces
negative squared speed, not a physical continuation law.

The first endpoint is

    u_*⁴=4E/(5a),    R_*²=(1−3a u_*²)/a,    q_*=2a u_*²>0.

Indeed `m=2E/u²+a u²/2` and u increases after release.
Before the endpoint `R′≥2aδ³`, hence it is reached no
later than `R_*/(2aδ³)`. All entries remain bounded.
The crossing is strict since m decreases and u increases.
Neither clipping q nor a prohibition on superluminal
material motion resolves the vanishing stiffness.

For a compact control extend the constant slip by the
curl of a cutoff of `δ e×x/2`, r zero, taking the plateau
radius larger than this time bound in unit-light coordinates.
A fixed scaled cutoff keeps all amplitudes `O(δ)` and
permits a regular initial margin for sufficiently small δ.
Any smooth causal unique continuation agreeing with the
homogeneous law on domains of dependence must reproduce
the endpoint at the center unless it fails earlier. This
is a conditional exclusion of global regular causal
continuation, not a claim that the cutoff region remains
smooth up to that time. The constructed states are not
mechanical onset from rest or evidence of a localized
survivor. Analytic deduction after `d04994f`.
