# Independent audit of AT131

## Freeze

Review [AT131](AMT-OPTICAL-RESIDUAL-JET.md), Git blob
`40054cdf1f64b84433f5779234e478b4e54c4fa2`. Check the response
limit, circulation bound including disk error, compact affine node
and history control. Reject the deduction if it needs uniformity
in radius, differentiates an uncontrolled remainder, or allows a
stationary finite jet to cancel the node response. Analytic only.

## Verdict · passes as a conditional obstruction

No one response in the stated class passes both probes. The circle
alone need not fail. The node needs the full [velocity equality](AMT-CHANNELS.md#L77),
with individually equivariant spatial velocities and no background
cost at the node. The lower bound alone would allow a positive residual.

### Release and large circles

Write `r` for the scaled rotation with `curl r=b`. At each amplitude,
`φ−a|r|²` starts at zero with zero first derivative and stays
nonnegative. Its right second derivative gives `φ_tt ≥ 2a|r_t|²`
at release. No expansion of the lift in amplitude is needed.

On the filled disk of radius R let `C_R ε²` bound the error in
`b_t`. Stokes twice, first for `r_t` and then for `d₀`, gives

    |mean(r_t·e_θ) − σ ε| ≤ C_R R ε²/2.

The factor is area divided by circumference. The azimuthal cutoff
has zero divergence and no axis singularity because it vanishes
near the axis. Squaring the mean via Cauchy–Schwarz and dividing
the acceleration inequality by `ε²` gives `mean Φ_tt ≥ 2a` in
the fixed-R limit. The normalized scalar acceleration error is
`O_R(|ε|)`. The same limit for the value and rate gives zero
leading initial data on the whole slice, so `Φ_tt=Q` there.
No spatial derivative of the error enters.

At release a jet of total order m reduces to spatial derivatives
of order m of the initial pair. On the open plateau these are
`O(R⁻ᵐ)` by homogeneity, regardless of collar width. Thus the
fixed finite quadratic form gives `mean Q=k+O(1/R)`. Only now
send R to infinity: `k≥2a`. Neither the disk error nor the
existence time needs a uniform bound over profiles.

### Independent node check by local polynomial solution

In the [AT130 extension](AMT-OPTICAL-RESIDUAL-FIXED.md#2-a-node-that-annihilates-every-vector),
`curl(Sx × x)=3Sx−x tr S`. The radial cutoff preserves each
coordinate half-turn globally. Their common fixed space is zero,
so the exact residual vanishes at the origin throughout the
response interval. Dividing by `ε²` leaves at most `C|ε|` for
`|Φ(t,0)|` at any fixed time in that interval.

In the shrinking unit-speed ball the free pair is stationary.
With `P=|Sx|²`, `h=tr(SᵀS)>0`, the only nonconstant jet entry is
`E=Sx`. Hence `Q=kP+c` there: a linear term would require a
fixed vector. Put `L=∂ₜ²+γ∂ₜ+μ`. Since `ΔP=2h`, the local solution
is `Φ=A(t)P+D(t)` where both coefficients start at rest at zero:

    LA=k,                 LD=c+2v²h A.

This polynomial solves the PDE on the patch and agrees by domain
of dependence at the center for short times (`v≤1`). Exact node
agreement requires `D≡0`, hence `c=0` at release and then `A≡0`,
contradicting `k>0`. Equivalently for `c=0`,
`A=kt²/2+O(t³)` and `D=v²hk t⁴/12+O(t⁵)`. Neither sign of the
lower-order coefficients changes this result. Choose time first,
then amplitude. The regular response bounds are assumptions;
this calculation establishes no such bounds for a nonlinear law.

### History control

For zero initial B, integrating `R_t=σE` gives `curl R=B` and
`div R=0`. Thus `R_tt=−curl curl R=ΔR` for either sign. The product
rule for `a|R|²` gives the stated wave source at unit speed with
zero damping and mass. It saturates the release bound on the
circle. On the affine patch `A=at²`, so the added source
`−2aht²` cancels `2hA` exactly. The curl stays zero while the
gradient grows: even identical local spacetime jets at two times
give different required corrections.

Replay from E suffices with the specified initial condition;
the gradient is derived. This checks a kinematic escape only,
not reciprocal exchange, a single-pair lift, or a minimum number
of independent state components.
