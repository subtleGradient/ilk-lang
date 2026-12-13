# Can a moving charged cycle retain its energy in a perturbed bath?

## Freeze CT1 · analytic, after the compensation estimate

Use the [bounded sine interaction](AST-CUBIC.md), both masses and
the [material compensation argument](AST-CUBIC-LOSS.md). Keep its
smooth small material hypotheses, replace the unbounded constitutive
product condition by the bounded coupling, and separately test a
uniform spatial `C^{1,1/2}` bound on proper density. Predict integrable
absolute scalar work and impulse under the stronger regularity,
without a small scalar gradient hypothesis. Test orbital control of
the boosted minimizing set in **lab** energy space even for material
perturbations breaking internal charge. Distinguish a moving solution
in an unboosted bath from a joint boost. No global smoothness claim,
formation experiment or physical admission.

## Result · conditional stability at every fixed sublight velocity

On intervals satisfying the hypotheses below, the moving minimizing
set has a time-uniform orbital estimate. The bath stays in its original
frame. **We do not prove that the interval lasts forever.** The extra
regularity is used to control energy and momentum transfer, not to
change the wave equation or suppress short scales.

### 1. Material estimates with bounded coupling

Use `c=1`, η, no drive on the interval and the notation X, d, n, χ, Z
of [the compensation proof](AST-CUBIC-LOSS.md#statement). Write
`D_m(t)=‖X(t)‖₂²+∫nχ`. Suppose compatible localized smooth data, no
boundary flux, fixed finite positive R1 time and

    ‖(δ,v_material,Z)‖_{W^{1,∞}}+‖∇Z‖₃+‖χ‖∞ ≤ ε,   χ≥0.

Require initially small material L² perturbation and heat integral,
and scalar energy bounded by a fixed constant. Constants below may
depend on this bound and the law. No `δU` condition is needed for
sine: `|H|≤C|δ|³`, `|H_s|≤Cδ²`, `|H_U|≤C|δ|³`. In particular the
[lab material energy](AST-CHARGE-COST.md#2-does-the-interaction-hide-negative-energy)
M is comparable to `D_m` near rest. The pressure remainder is now
bounded by an ordinary quadratic in material variables, and the
exchange force is bounded by `C|δ|³|∇U|`. These are exactly the
bounds needed in the [two compensators](AST-CUBIC-LOSS.md#compensation-without-differentiating-a-scalar-coefficient).
Consequently on the same small L² bootstrap,

    ∫₀ᵀ d² dt ≤ C[D_m(0)+D_m(T)],
    ∫₀ᵀ |Q′| dt ≤ Cε ∫₀ᵀ d² dt.

The second follows because the torque magnitude is at most
`C|U||δ|³`. Thus the rest-set argument there also applies to sine
without a pointwise scalar bound. This step alone does not control
a moving set: its natural variational energy involves momentum too.

### 2. A sufficient spatial estimate for absolute exchange

Additionally assume `[∇δ]_{C^{0,1/2}}≤ε` uniformly in lab time.
Split δ into smooth low and high frequencies `l+h` at unit wave
number as in the compensation proof. On the bootstrap `d≤Cε`,
`‖l‖₆≤Cd`, `‖h‖₂≤Cd`. Convolution preserves the derivative Hölder
bound up to a constant. At any point, average h against a symmetric
unit-integral bump at radius R. The linear Taylor term cancels:

    ‖h‖∞ ≤ C(R^(−3/2) d + ε R^(3/2)).

Balancing gives `‖h‖∞²≤Cε d` (zero d is immediate). Thus

    ‖δ³‖₂ ≤ C(‖l‖₆³+‖h‖₂ ‖h‖∞²) ≤ Cε d².

This is stronger than the estimate for the torque alone. Using
`E` for canonical scalar energy, `P_i=−∫∂tU·∂iU` and Q for internal
charge, the three exact exchange integrals pair `H_U` with a time
derivative, spatial derivative or internal rotation of U. Each partner
is L² bounded because `2V≥ω₀²|U|²`, `ω₀>0`, and `E+M` is conserved.
Hence

    ∫₀ᵀ (|E′|+|P′|+|Q′|) dt ≤ Cε [D_m(0)+D_m(T)].

Now `M(T)=M(0)+E(0)−E(T)` closes the estimate by absorption for
sufficiently small ε. Apply on every prefix with `D_m(0)≪ε²` and
use continuity. In particular

    sup_t D_m(t)+∫₀ᵀ d² dt ≤ C D_m(0),
    ∫₀ᵀ (|E′|+|P′|+|Q′|) dt ≤ Cε D_m(0).

This material statement does not need scalar minimality. There is
no inference that R1 bounds the Hölder seminorm, or that a sharp
charge estimate alone would bound energy transfer. The heat integral
is not asserted to decay.

### 3. The right moving variational problem, on a lab slice

Fix a signed pattern speed `|v|<1` along x, `Γ=(1−v²)^(−1/2)`.
Identify U with a complex scalar u and let `h=∂t u` here, unrelated
to the high-frequency variable above. Set `y=Γx` on a fixed lab
slice, leaving transverse coordinates unchanged. Write

    f(y,x⊥)=u(x,x⊥),        b(y,x⊥)=h(x,x⊥)+v ∂x u(x,x⊥).

Completing a square and changing variables gives the exact identities
(integrals now over y and the transverse coordinates):

    J_v=Γ(E−vP_x)=∫ (|b|²+|∇f|²)/2 + V(|f|),
    Q=Im∫ f̄ (b/Γ−v ∂y f).

The transformed velocity b is **not** the time derivative on a
Lorentz-tilted slice. Dropping the phase-gradient part of Q would
give the wrong minimizer. Let `N=∫|f|²`, `ω=Q/N` for N positive.
Another exact square completion, with `g=exp(iωvy) f`, yields

    J_v = ∫ [|∇g|²/2+V(|g|)] + Q²/(2N)
          + (1/2) ‖b−iω f/Γ‖₂².

Indeed the cross terms use Q above and `v²+Γ⁻²=1`.
Thus the infimum at charge q is precisely the [rest infimum I(q)](AST-CHARGE-REVIEW.md).
Equality is attained by `f=exp(−iωvy)F`, `b=iω f/Γ` with F a
rest minimizer of charge q. These are the [Q1 moving data](AST-CHARGE.md)
including their phase and length contraction. This derivation uses
no conservation of a scalar current across tilted slices in the
presence of matter sources.

At any positive binding q, `J_v→I(q)` and `Q→q` imply convergence
in distance to the corresponding set in lab `H¹×L²`. Indeed the
rest pairs `(g,iωg)` have energy at most J_v and charge Q, so the
review's compactness argument applies. The residual velocity square
goes to zero. After translations `N` converges along the compact
subsequence and so does ω. Modulation by the converging frequencies
is strongly continuous on H¹, and translation-induced constant phases
are included in the set. The inverse fixed spatial rescaling and
velocity reconstruction are continuous. No uniqueness of F is needed.

### 4. What is protected

If initial scalar data approach this moving minimizing set and
`D_m(0)→0`, the exchange estimate keeps `Q→q` and `J_v→I(q)`
uniformly over the assumed intervals. The preceding compactness
argument gives uniform orbital closeness there. Constants need not
be uniform as `|v|→1`. Neither a chosen phase nor a prescribed center
trajectory is tracked. This is stronger than a scalar-only statement
but still conditional on spatial regularity of the material. The
result does not prepare a cycle, show convergence to one, or justify
removing the nonlinear interaction after launch. Analytic deduction
after `c294b0a`.

## Freeze CT2 · can the density Hölder assumption be removed?

Keep CT1's bounded interaction and first material hypotheses only.
Test whether spatial integration by parts on just the high-frequency
part of the density can bound absolute momentum exchange without
bounding absolute energy exchange. Predict conditional orbital control
via the moving variational inequality instead of direct work. Check
mixed frequencies, cosine derivatives and boundary terms. Do not
transfer this prediction to the unbounded response.

### CT2 result · yes for orbital control, not a bound on absolute work

Let `δ=l+h` as in §2. Use only the §1 hypotheses and L² bootstrap.
The low-frequency cutoff gives `‖l‖∞+‖l‖₆≤Cd` by Bernstein and
Sobolev. Also `‖h‖₂≤Cd`, `‖h‖∞+‖∇h‖∞≤Cε`. In particular

    ‖l³‖₂ + ‖l²h‖₂ + ‖lh²‖₂ ≤ C(d³+εd²) ≤ Cεd².

The same estimate with another factor l or h costs at most Cε more.
Thus in the spatial exchange integral

    P′ = ∫ [δ³∇sin(φ)/3 + δ⁴∇sin(ψ)/4]

all terms containing l pair directly with the L² field gradients.
For `p=3,4` and the corresponding component u, the remaining integral
has the exact form

    ∫ hᵖ ∇sin(u)/p = −∫ sin(u) h^(p−1) ∇h.

This costs at most `‖h‖₂² ‖h‖∞^(p−3) ‖∇h‖∞`. The cutoff boundary
term vanishes since `hᵖ` is integrable. Integration by parts must
keep the cosine factor as part of the derivative of sine; no scalar
derivative is lost. This gives `|P′|≤Cεd²`. It exploits bounded
response and does not replace a spatial derivative with a time
derivative. In particular it does not estimate `∫|E′|`.

For the orbital conclusion define initial error

    B₀ = D_m(0) + |J_v(0)−I(q)| + |Q(0)−q|.

Take q a fixed positive binding charge, v fixed sublight, and assume
small initial material data as in §1. When Q stays near q, §3 gives
`J_v≥I(q)−C|Q−q|`: in the reduced functional replace `Q²/(2N)` by
`q²/(2N)`. N is bounded below by `Q²/(2J_v)` and `J_v≤Γ(1+|v|)E`
by positivity of V. Total energy stays bounded on the bootstrap.
Using `E=J_v/Γ+vP_x` and conservation,

    M(T) ≤ M(0) + [J_v(0)−I(q)+C|Q(T)−q|]/Γ
                   + |v| |P_x(T)−P_x(0)|
         ≤ C B₀ + Cε [D_m(0)+D_m(T)].

For `B₀≪ε²`, absorption and continuity close both the material and
charge bootstraps. Thus uniformly on the assumed intervals,

    sup_t (D_m(t)+|J_v(t)−I(q)|) + ∫ d² dt ≤ C B₀,
    ∫ (|P′|+|Q′|) dt ≤ Cε B₀.

The upper bound for J_v also follows from `M≥0` and the impulse
bound. Compactness in §3 now gives the same moving-set conclusion
without the extra Hölder assumption. Net scalar energy change is
bounded by `C B₀` on each prefix, distinct from total variation.
The small Lipschitz material hypothesis, `∇Z` bound and heat and
smooth continuation requirements remain. Analytic result after
`833afd9`.
