# Independent audit of AT191

## Freeze

Review [the staged preparation](AMT-NULL-TILT-PREP.md), working blob
`b78b32a0f0ea7032a946e5e3f118efe5dce4ca32` after `a2eb158`.
Analytic only, for the [comparison law](AMT-NULL-PUMP.md).
[Physical admission](../../.tasks/task-shatter-relativity.md) stays open.

At fixed small nonzero signed tilt and nonzero coupling, require:

1. Derive the rate map, characteristic feet, invariant zero-field branch
   and smooth compact lifespan before dilation. Test reversed contrast.
2. Reconstruct the forced impulse vector, constraints, growing projection
   and nonlinear error through departure. Check cancellation controls.
3. Verify causal overlap, clock matching and total time and size budgets.
4. Derive signed stress and charge balances, distinguish physical from
   relative work and check which resources shrink with the seed.

Reject a failed implication at its own scope. Separate proof gaps from
counterexamples and staged access from autonomous onset.

## Verdict · all four checks pass

The reviewed preparation (`20b0a02`) reaches a fixed small load with
zero initial spatial gradients. The shrinking parameter measures the
second disturbance only. The first disturbance supplies an increasingly
large reservoir and the second has a prescribed start time.

### From rates to an affine interior

Set φ=σ=t. Then `dφ∧dχ∧dσ=0` even in the cutoff, and F zero kills
every reciprocal scalar source. Thus the full solution follows from
the scalar χ solution by uniqueness. In particular no gauge or Gauss
data are needed beyond zero. Take fixed smooth interpolating and cutoff
functions multiplying the plateau deviations, so the compact derivative
perturbation is `O(|g|)` in every fixed Sobolev norm on the unit scale.
The symmetric hyperbolic rest solution has strict chart margins on
`[0,9]`; continuous dependence gives that interval for small g. The
planar comparison can itself be cut off beyond `|x|=20` in one dimension.
The whole backward unit cone of the time-eight ball fits within radius
nine, so neither cutoff enters the comparison.

For the [matched pressure](AMT-NULL-EXCEPTIONAL.md), put
`c²=1−2s²/3`, `a=atanh(1/√3)`. Since `(atanh c)′=−1/(sc)`,
`H=a−atanh c` and `s(H)=√(3/2) sech(a−H)` near rest. Therefore

    s_L=1−g/√3+O(g²),    s_R=1+g/√3+O(g²).

The compatibility and current equations transport `θ±H` at
`tanh(θ±atanh c)`. By continuity the signed speeds obey
`±λ±>1/(2√3)` throughout the relevant cone. From `|x|≤1` the plus
foot lies at most at `1−4/√3<−1`, the minus foot at least at
`−1+4/√3>1`. Taking half the sum and difference of `H_L,−H_R`
recovers `θ=−atanh g`, `H=H(√(1−g²))`. Thus `(χ_t,χ_x)=(1,g)`
exactly. Swapping the plateaus negates g without changing χ's time
derivative. Equal rates give no tilt.

### Forced projection and departure

The σ momentum at zero spatial gradient is `v/√(3−2v²)` with derivative
three at `v=1`. In momentum variables the source is additive, so the
unit time impulse vector per δ is exactly `3f` in that row alone.
Compatibility evolves the gradients, and `div J=0` follows from the
exterior derivative identity for any smooth forced clocks. Thus the
source cannot inject a constraint defect.

For a direct transfer check take the Laplace variable z and Fourier
frequency p, `r=|p|`, `h=|n×p|/r`, `μ=κg`. For the first variation
of `y=σ−φ` and magnetic coefficient B along the unit projection of n
onto the transverse plane, [the reciprocal equations](AMT-NULL-TILT.md)
give, with zero initial perturbation,

    (z²+r²) B = −μr²h y,
    (3z²+r²)y = −2μh B + 3 W(z) f̂(p),
    B = −μr²h W(z) f̂(p) / [(z²+r²)(z²+r²/3)−2μ²r²h²/3],
    W(z) = ∫₀¹ w(s) exp(−zs) ds.

At the fastest pole the residue is the rate residue times `W(γ)`;
induction gives the same multiplier for E. Reversing g reverses the
magnetic residue, leaving the growth rate unchanged. Nonnegative
normalized w gives `W(γ)≥exp(−γ)>0`; it cannot repair a spatial zero
on the ring. A signed combination of two time-translated bumps can
cancel this pole, illustrating why normalization alone would not suffice.

Use the [packet bounds](AMT-NULL-TILT-PACKET-REVIEW.md) for the
homogeneous first variation. For `0≤s≤min(1,t)` the ratio of its
envelope at `t−s` to that at t is at most two. For `t>2` replacing
`1/(t−s)` by `1/t` costs `O(t⁻²)` uniformly inside the convolution.
Thus the Fourier derivative bounds persist and the leading detector
vector is multiplied by `W(γ)` with relative scale error `O(1/t)`.
Higher Taylor data now vanish; the additive forcing cancels exactly
in the error equation. Its contribution to the time derivative of the
symmetrizer is bounded by `C|δ|` during the pulse. Consequently the
same fixed local energy exponent K works after a bounded enlargement:
choose `(N+1)γ>K` before choosing η. The residual convolution divided
by `[|δ| exp(γt)/(1+t)]^(N+1)` is bounded by
`C_N ∫₀^∞ (1+s)^(N+1) exp(−[(N+1)γ−K]s) ds`.
At the late root T, the nonlinear and linear errors are therefore
`O(η²+η/T)`. The strict magnetic margin gives `|b|²−|E|²≥cη²`
and `1−q≥c²η⁴/8` for small fixed η then sufficiently small seed.

### Matching and resource bounds

The scalar dilation leaves gradients unchanged and multiplies the
divergence equation by `1/L`; the vanishing wedge makes this exact
without scaling κ. At `8L` match the affine χ value at the center,
and the other clocks to bath time. Equality of gradients fixes the
same offset on the connected ball. At elapsed time τ the sphere
`|x_vec|=(L+R_f)/2` is strictly between `R_f+τ` and `L−τ` for
`L>R_f+2T+1`, `0≤τ≤T`. The unit outer signal bound leaves a common
affine neighborhood there, with no seam charge or stress. The pulse
is smooth across its start. The exterior lasts through `9L>8L+T`;
outside the dilated cutoff radius plus bath time all data remain
at rest. This proves spatially global matching through the detector
event in the specified frame, with the whole experiment carried under
joint boosts. For `D=log(1/|δ|)`, `γT=D+log D+O(1)`; choosing
`L=R_f+2T+2` costs total bath time `17T+8R_f+16`.

### Signed work

By [AT181 exchange](AMT-NULL-PUMP.md#2-equations-constraints-and-reaction)
the internal forces cancel. For `S=3δwf` the remaining energy and
momentum sources are `Sσ_t` and `−S∇σ`, with spatial torque
`−x_vec×S∇σ`. The [improved shift](AMT-NULL-PUMP-DECAY.md) has
divergence S since the identity for K uses only closed F and exact
gradients. Integrating with compact support gives

    ΔE_phys = 3δ ∫ f d³x + ΔE_rel,
    ΔE_rel = ∫ S(σ_t−1) d³x dτ = O(δ²).

Momentum and spatial angular impulse are also `O(δ²)` since the
forced region is fixed and `∇σ=O(δ)` there during the pulse. These
estimates are uniform in L by the interior solution. The physical
linear term can have either sign; the relative estimate alone does
not determine the sign of its quadratic coefficient.

Initially K vanishes. At rate v write `j=v/√(3−2v²)`; the relative
clock energy density is `(v−1)j−P(v²)+P(1)`, whose derivative is
`(v−1)j′`. Thus it is `3(v−1)²/2+O(|v−1|³)`. Both plateaus contribute
`g²/2+O(|g|³)` per unit volume on fixed rescaled subsets. The full
initial relative work is `Θ(g²L³)` and the improved integral is
conserved after forcing. No global small-norm coercivity estimate
for the later large-volume state is needed. This family does not
test a vanishing total input or a single unforced launch.
