# CJ3 independent review · does the weak interval outlast the smooth one?

## Frozen test

Target: [CJ3](AST-CUBIC-THROUGH.md) at `301a3ec`, taking the
[reviewed CJ2 existence result](AST-CUBIC-BV-REVIEW.md) as input.
Reject the overlap argument if convexity needs the derivative constraint,
if an allowed jump has positive companion defect, if the comparison
needs a weak slope bound, or if the launch and crossing estimates require
incompatible choices of width, relaxation time and horizon. Check the
physical work and heat separately. Analytic only, on the axial line in
flat spacetime, light speed one, per unit transverse area.

**Verdict: pass for the stated proposed weak law.** For each fixed
finite H > 0 and fixed positive finite τ the same release data admit
a CJ2 solution through H and force a classical endpoint strictly before
H. Agreement holds on every smooth prefix. The proof needs neither a
joint short-wave/slow-loss limit nor a uniform bound on peak slopes.

## 1. Test convexity before restricting the state

Use [CJ2 §1](AST-CUBIC-BV.md#1-a-conservative-enlargement-with-no-new-physical-variable).
In the homogeneous system the first, fourth and fifth rows transport
the specific quantities l and U; projection of the two stress rows gives
transport of χ since `e_χ=s`. This computation never substitutes `U_x=D`.
Thus `nb` has flux `nvb` for arbitrary smooth b of the three advected
quantities. The independent wave rows give quadratic flux `−Π·D`.
Adding the affine E and n currents proves the flux-gradient identity on
the open enlarged state space.

The dangerous mixed term is `χ(s−1)`. In fact the entire thermal
contribution from `E−nχ` is `sχΓ(Γ−1)`, cubic at rest. Put `δ=s−1`,
`a=l+(4/3)log s`. The shape trace is `exp(−a)+2exp(a/2)`, so
`Φ₂=3(l+4δ/3)²/8`. From `E=e+s e_s(Γ²−1)` the velocity term
after subtracting `wn` is `wv²/2`. The interaction starts at fourth
order about zero field. Twice the quadratic part of CJ3's η is therefore

    δ² + wv² + (3α/4)(l+4δ/3)² + χ² + l² + |U|² + |Π|² + |D|².

There is no linear term. At rest the linearized conserved coordinates
are `(δ,wv,wδ+χ,l,U,Π,D)`. This invertible map acts by congruence
on the Hessian precisely because the gradient vanishes. A small convex
ball in conserved coordinates works, extending χ smoothly through zero
for the proof. No gradient mode or contact direction is missing.

For the sourced equations the smooth production is

    η_Y S = (χ−1)R_loss + s l L + n U·(Π+vD) − Π·V_U.

The `A·Π` terms cancel. This expression need not be negative. At a
material shock the affine currents have no defect, Π and D cannot
jump at sublight speed, and l,U have equal traces at nonzero mass
flux. With the normal directed downstream the remaining defect is
`−j[χ](1−(χ₁+χ₂)/2)`, nonpositive by CJ2. A contact has zero j;
at light speed the wave quadratic current has zero defect by the
linear jump relations. The diffuse chain rule includes the Cantor
part. Equivalently the additional distribution in the companion
balance is the negative of the CJ2 shock heat measure weighted by
`1−(χ₁+χ₂)/2`. The physical heat current itself gains the **full**
measure in addition to `R_loss`; the weight is only for comparison.

## 2. Test the comparison with a non-dissipative source

Let `a=Y−Z`, `B=η_YY(Z)`, and subtract the tangent current with
relative flux `q(Y)−q(Z)−η_Y(Z)(F(Y)−F(Z))`. Using symmetry of
`B F_Y(Z)` from the flux-gradient identity, the upper bound on the
relative divergence becomes

    −Z_xᵀ B (F(Y)−F(Z)−F_Y(Z)a)
    + (η_Y(Y)−η_Y(Z)) (S(Y)−S(Z))
    + (η_Y(Y)−η_Y(Z)−aᵀ B) S(Z).

All three remainders are quadratic on the ball. This uses only smooth
test coefficients against the weak equations. Finite support and the
CJ2 time trace give Gronwall from zero initial difference on each
closed classical prefix; no integrability through breakdown is needed.
Use a smaller ball for CJ2 first, then stop the smooth comparison at
its putative first exit from the larger ball. Equality and continuity
exclude that exit. The positive Hessian also symmetrizes the enlarged
smooth system, so a uniform spatial Lipschitz bound up to a finite
endpoint would allow Sobolev continuation there. High Sobolev norms
must be finite for each launch, not uniformly small across launches.

## 3. Test a genuinely compact impulse

For definiteness take `f(X)=ζ(X)sin(πX/2)` with ζ smooth, even,
compact and one on `[-1,1]`. This has zero integral and endpoint
difference two; a full sine period with equal endpoint values would
fail the test. Its primitive from the left is compact. Use a rescaled
nonnegative unit-integral time bump `β_h` and `X=x/d`, `u=t/d`.
Then the physical force is `−εw f(X)β_h(u)/d`; its spatial potential
is compact and its power density is v times that force.

The order of the h and ε choices matters. At first order in ε with
`d=ε/K`, the scaled rate vanishes and the wave has zero data and zero
forcing. The linear acoustic equations are `p_u=r_X`,
`r_u=c²p_X+ε f β_h` (here p is the label perturbation). Hence at release

    R₊(0,dX) = ε ∫_{−h}^0 β_h(u) f(X+cu) du + O_h(ε²).

The other sign reverses the translation. The first error from replacing
the integral by f is at most `ch‖f′‖∞`, **independent of h in its
coefficient**. The same estimate applies to fixed spatial derivatives
with the corresponding higher norm. This avoids relying on `h C_h→0`.
For fixed h, smooth scaled energy estimates on the launch slab bound
the material perturbation by `O_h(ε)` in fixed sufficiently high spatial
norms: the forcing has this size and the coefficients stay regular for
`0≤d≤ε`. Linearizing leaves products of perturbations or `dν O_h(ε)`,
both `O_h(ε²)` at fixed law. The wave equation has source
`−d²(V_U+A)` with `A=O_h(ε³)`; zero data and bounded potential
derivative near rest give scaled C² size `O_h(d²ε³)` by the finite
slab wave estimate. No division by scaled mass is needed.

Thus physical Π,D cost `O_h(dε³)` in amplitude and TV, since variation
is invariant under spatial rescaling. Transport gives `O_h(dνε)` for
the amplitude and TV of z, with χ nonnegative because the mechanical
four-force has zero comoving power. All perturbations occupy length
`O_h(d)` at release. Total variation is `O_h(ε)` independent of K,
whereas absolute work is `O_h(ε·ε/d·d²)=O_h(dε²)`. These are
different smallness tests. No bound on higher physical derivatives
follows from the work.

## 4. Try to defeat crossing with the opposite family or relaxation

Use the physical excess energy (material `E−wn+1/2` plus canonical
wave energy), not η. Its integral equals signed work by exchange
and conservation. Subtracting nonnegative `nχ` leaves the
[coercive density](AST-CUBIC-APERTURE.md#1-a-pointwise-flux-certificate)
controlling `δ²+v²`, hence `p²=(sΓ−1)²` locally. The support length
through H is `O_h(d+H)`. Integrating p from the left gives
`‖ξ‖∞≤C_H ε√d`; number conservation fixes `ξ_t=−nv=r` with no
time-dependent offset. Consequently the **signed** integral of R₋
along a right ray is `O_H(ε√d+ε²T)` by the endpoint difference of ξ.
An absolute integral estimate of order `εT` alone would not suffice.

For `Z=Σ|z_x|` the differentiated transport inequality is
`Z_t+(vZ)_x≤Cν|Y_x|` in conserved coordinates. Integrate to the
right of the moving ray: the outgoing term is `(X′−v)Z` at the ray,
with a uniform positive gap. Initial mass and the CJ2 variation bound
therefore give `∫ Z(t,X(t))dt≤C_H νε(d+T)`. Transport gives the
same amplitude bound for z. There is no factor counting repeated
crossings and no peak-gradient constant.

At rest the right eigenvector with `ds=1` has `dv=c`, `dR₊=−2c`
and `dR₋=0`. Differentiating `(v+c_s)/(1+vc_s)` along it gives
`G/(2wc)` in [CJ1 notation](AST-CUBIC-SHOCK.md#3-weak-shocks-and-the-sign-test),
so `g₊=−G/(4wc²)<0`. No linear U shift occurs since `H_ss` vanishes
at unit density for every field. In the frozen R₊ equation the pure
acoustic gradients cancel, the transport gradient has bounded
coefficient, and `∂_U R₊=O_H(ε)` multiplies `Π+X′D=O_H(ε)`.
The explicit field force is smaller still. Integrating the rate and
trace errors once for R₊ and again for position gives CJ3's stated
remainder, including the direct z correction to speed.

Finally set `T=C₀/K`, `d=ε/K`. Divide the two-ray spacing bound by d.
The leading upper bound is `2−|g₊|b₀ C₀`; the errors are bounded by

    C_H [ √(εK) + ε(C₀+C₀²/K) + ν(C₀ ε/K+C₀²/K) ].

Fix h for the endpoint gap, then C₀ for strict negativity. Fix K so
`T<H` and the last ε-independent error fits the margin. Only then
take ε small for CJ2 and all remaining errors. In particular taking
K arbitrarily large at fixed ε would spoil this proof. The physical
drive lasts `hd`, crossing is forced by lab time T after release,
and `T/d=C₀/ε` is the scaled duration. The proper rate remains fixed;
the transport equation includes the factor `1/Γ`. Reversal contradicts
classical ray ordering, not the existence of the CJ2 time trace.

**Scope.** This verifies an upper lifetime and a matching weak
extension under the proposed shock heat rule. It locates neither the
first shock nor a positive singular heat deposit, and selects no unique
weak future. The compactness is longitudinal only. No 3D continuation,
physical admission or campaign follows.
