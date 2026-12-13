# Independent check of the threshold longitudinal shell

## Analytic freeze · AT158

Check [AT158](AMT-REACTION-LONGITUDINAL.md), blob `3abe5e9`, with
η raising, S connection, zero skew and constant λ≥0. Exact identities
and strict inequalities only. This comparison law is OURS; the
[relativistic admission](../../.tasks/task-shatter-relativity.md)
remains open. No simulation.

* Compute both divergence components from connection coefficients in
  an inertial frame instantaneously at rest. Test the flat work factor
  by integrability and check the leading pressure with and without
  connection terms.
* Recover the complete characteristic polynomial, compare both cones
  through D=1/8 at threshold and check the two off-threshold limits.
* Require an invertible signed root chart, positive time form for
  oblique slices and a support argument that distinguishes vacuum
  continuation from the original divergence law.
* Check the radial lift across both cold boundaries on a common time
  slab. Test compactness of the potential separately from compactness
  of its projected gradient. Identify any extra axis or sign data.

## Verdict · passes for the prepared shell

The sound cone collapses at zero load. Smooth continuation there
requires a choice of vacuum axis. Neither the lift nor the work
identity supplies a cold launch mechanism.

### Direct divergence and work

Set `B=(1+λ)D`, `F=D/q−λD`, so J at the event is
`diag(B,F,F,F)`. Keep derivatives of the boost: in fixed η-inertial
coordinates `∂S₀ᵢ=(q−1/q)∂uⁱ` there. With j summed over space the
needed S-connection entries are

    Γ^μ_{μν} = ∂νD/q
    Γ^0_{00} = −dot D/(2q)
    Σj Γ^0_{jj} = (1−1/q²)θ + 3 dot D/(2q³)
    Γ^i_{00} = (q²−1)aⁱ − q ∂ᵢD/2
    Σj Γ^i_{jj} = −∂ᵢD/(2q).

The ordinary divergence contributes `B′ dot D+(B+F)θ` and
`(B+F)aⁱ+F′∂ᵢD`. Adding both connection contractions yields

    q div_S J⁰ = (qB′+B/2+3F/(2q²)) dot D + (qB+F/q)θ
    (div_S J)ⁱ/q = (qB+F/q)aⁱ + (F′/q+F/(2q²)−B/2)∂ᵢD.

These are precisely A, H and C of AT158. At λ=1, `F=D²/q`;
the ordinary gradient coefficient starts at `2D`, whereas the
connection subtracts `D` to first order. Using flat divergence
directly on J would double the leading squared speed.

For a flat isotropic tensor with the same projected equations up
to multiplier m, its enthalpy must be mH and its two derivatives
mA and mC. Thus `(mH)′=m(A+C)` forces `m′=m/q` on the loaded
interval. Normalizing `m(0)=1` gives `1/q`. Zero cold constants
then give `ε=2D+O(D²)`, `π=D²/2+O(D³)` at threshold. In particular
the flat pressure differs from both F and the S pressure. Symmetry
gives reciprocal flux and angular conservation for the total T.

### Characteristics and vacuum

For a conormal k put `s=u·k`, `b²=P(k,k)`. Two tangential velocity
directions contribute `Hs` each; the scalar and remaining velocity
block has determinant `H(As²−Cb²)`. For positive load at threshold,
`C/D=(2−D/2)/q³−1≥15/16` on the specified interval, and

    0 < C/A ≤ (2(8/7)³−1)/15 < 1/7 < (7/8)² ≤ q².

The sound rays therefore lie inside the S null cone in the η-rest
frame and hence under joint boosts. For λ>1 the limiting ratio
`(1−λ)/(1+λ)` is negative; for λ<1 both A and C stay away from
zero. In that case the projections bound both `dot D` and the
rest gradient by a constant times D for bounded expansion and
acceleration. A bounded boost transfers the bound to a finite
lab segment, so integration from zero forbids positive load there.

At λ=1 write `D=x²`, `C=Dc`, `H=Dh₁`. Then
`dz/dx=2√(Ac)/h₁` is even analytic with value √2, and the signed
speed `x√(c/A)` becomes `z/2+O(z³)`. The regular symbol in an
orthonormal tangent basis has eigenvalues `s,s,s±c_s b`. For
`s>b` all are positive, including at zero. This argument uses the
extended equations: at D=0 the original momentum equation loses
the acceleration altogether.

For smooth small compact data in z and spatial u, local symmetric
hyperbolic existence applies in both time directions. The scalar
transport factor `exp(−∫(c_s/z)θ dτ)` along η-proper time is finite
and positive. Cold labels stay cold and the extended equation
keeps their initially resting worldlines fixed. Smooth flow
uniqueness excludes crossing them; rotational uniqueness preserves
radial symmetry. This gives support control beyond a frozen cone.

### What is compact?

The unit radial tangent N gives `N(h)=γ(h_r+v h_t)`. Setting this
to `x(z)` fixes exactly the projected gradient. Along `dt/dr=v`
the integral of `x/γ` gives the potential increment. For shell
width L between cold reference radii, `|t(r)|≤|t_target| exp(KL)`
by `v(0,r)=0` and bounded `∂t v`. Thus a single smaller slab works
for every target, including the edges; smooth dependence follows
from smooth coefficients, with no root singularity.

With constant inner data the outer potential is spatially constant
but may depend on time. For **compact h itself**, prescribe zero
at the outer radius and integrate inward instead. The inner value
is then spatially constant through the origin. One cannot prescribe
zero on both sides: at release the outward increment is
`∫√D dr>0` for a nonempty shell. Nor does radial exactness on a
lab slice imply that the projected covector equals the full dh.

Reversing the gradient preserves D and the work tensor. At release
the loaded axis is at rest while the gradient has nonzero norm.
The sign and vacuum continuation need independent choices; z and
the work tensor are reconstructions on the chosen branch. No
transverse dynamics or physical admission follows.
