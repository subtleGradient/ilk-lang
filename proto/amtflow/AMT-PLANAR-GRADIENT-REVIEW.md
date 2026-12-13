# Independent audit of planar gradient compatibility

## Analytic freeze · AT13

Review [AT13](AMT-PLANAR-GRADIENT.md) at `eb68a17` (question `2d8db26`).
The proposed proof was visible. Require a regular spatial lift criterion
through time jets, both signs of the quotient PDE, exclusion of hidden
modes without frequency truncation, signed failure and maintained-wave
controls, and uniqueness in the physical domain of dependence. Reject on
a failed identity or compatible counterexample. Also test whether the
unused scalar equation forces a traveling wave. Exact mathematics in
the [free bath](AMT-NONAXIAL-RATE.md) only; no physical admission under
the [relativity gate](../../.tasks/task-shatter-relativity.md).

## Verdict · pass, with a stronger local classification

For two distinct regular planar lifts the second compatibility test
forces the traveling-wave control up to scale, rigid coordinates, gauge
and propagation sign. It fixes the common future load, **not** the lift.
This concerns smooth open-slice data, not rates at one point.

### Chart and time jets

With `r=J grad ψ`, curl gives `b_z=Δψ`; the free pair gives
`grad(ψ_tt−Δψ)=0`. Removing the time-only defect leaves affine gauge.
Thus half the stream difference is initially harmonic with zero rate
after gauge fixing, and stays static by wave uniqueness. Its gradient
is nonzero by hypothesis. In its conjugate coordinates `(u,v)` the
two load equalities give `M_u=M_tu=0` initially: the common slip and
its rate cancel. In particular neither stream is critical, even at a
zero of the mean gradient. Shrink the patch in space and time as needed.

There is a direct jet test avoiding time-dependent choices of harmonic
conjugate. Write `L=log|l|`; the nonzero lift makes this regular and
`β_z=0`. From `curl r=grad L × r` and gradient orthogonality,

    grad L · grad ψ = Δψ,     grad L · J grad ψ = 0.

The z component of `grad L` vanishes by the planar curl equations.
Hence `dL=R dψ`, with spatial differential and `R=Δψ/|grad ψ|²`.
The same identities hold modulo `O(t³)` for orthogonality through
second order. Thus `dR ∧ dψ=0` through that order. Conversely local
integration gives L, then `r/l` is curl-free, also order by order.
This test requires no time law for β.

Initially `R=F″/(1+F′²)` is independent of u, so the wedge test
forces a common constant κ, nonzero since `b_z≠0`. Integrating
`(arctan F′)′=κ` confirms the normalization in AT13. Below all streams
are normalized; the original load contrast times `α³` is `4s M_u/κ²`
if κ has not been absorbed into the fields.

### Quotient and mode check

Use `σ=±1`, `p=tan w`, `d=1+p²`, `G=M_t(0)` and `P=∂uu+∂ww`.
For `N=PM` and `Q=(M_u+σ)²+M_w²`, differentiate `N=RQ` at zero:

    N=Q=d,   Q_t=2pG′,   R_t=(G″−2pG′)/d=k,
    d R_tt=P(sd)−2(σ∂u+p∂w)(sd)−2G′²−4kpG′.

Here k is constant by the first differentiated wedge test. Since
both lower spatial differentials of R vanish, the second test is
`(∂w−σp∂u)R_tt=0`. Expanding gives `R_tt=B−2σs_u` with

    B=Ps+2p s_w+2d s−(2G′²+4kpG′)/d.

The even and odd equations are `B_w=−2p s_uu`, `p B_u=−2s_uw`.
For `T=s_u`, `X=∂uu`, mixed differentiation gives
`(T_w/p)_w=p XT` off `p=0`. Substitution of B into the odd equation
then gives `3T_w=−p(X+2)T`. Applying the mixed equation again yields
`[(X+2)²−9X]T=0`. This is an ODE in u with distinct exponents
`±1,±2`, not an assumed series. The w equation fixes their amplitudes
to multiples of `cos w, cos² w` respectively. Integration adds only
a function of w to s.

Conformality requires `s Ps−|∇s|²=0` in chart coordinates. For an
extreme term `exp(λu) h`, `h=C cos^m w`, the doubled exponent has
coefficient `h h″−h′²=−m d h²`. No cross term can cancel it at
`λ=±2`, then at `λ=±1` after removal. Thus `s_u=0`, including
`p=0` by continuity. No boundary conditions or spectral cutoff enter.

### The remaining equation fixes the wave

Now `log s` harmonic gives `s=C exp(a w)`, `C>0`. Integrating
`(G′/d)′=k` gives `G′=d q`, `q=kw+c`. Since `B_w=0`, multiply
`B=B₀` by `cos² w`:

    C exp(a w)(a² cos² w + 2a sin w cos w + 2)
      − 2q² − 4kq sin w cos w = B₀ cos² w.

Both sides are real analytic on the entire real line as expressions
in w. Evaluate their identity at `w_n=π/2+nπ`: `C exp(a w_n)=q(w_n)²`.
An exponential growing in either direction cannot equal a quadratic
on that sequence. Hence `a=0`, then `k=0` and `c²=C`. This continues
only the cleared identity, never the physical stream across a pole.

The conformal derivative has constant modulus, hence is constant:
the chart is a planar similarity. Up to affine time gauge the unique
mean wave is `M=F(w+ct)` since its rate is `c tan w` and `c²=C`.
Its speed in the original plane is `|c|/√C=1`. Both ratios remain
one. Thus for this **paired** class the second test even supplies
local preservation. Independently, `s_u=0` alone lets `∂u` commute
with the wave operator, so zero data for `M_u` suffice for equal
loads inside the common physical cone. Neither argument recovers
the hidden sign or proves propagation for a single arbitrary lift.

### Signed controls

* Polar chart, `s=exp(−2u)`, `G=0`: `b_z=sd>0`, initial slip zero.
  The normalized contrast acceleration is `−8s²d`, reversing on
  exchange. In fact `R₊,tt=s(8+2d)` fails its tangential test by
  `4psd+2ps(8+2d)=8ps(2+d)`. The minus
  test on `2sd` vanishes. Failure on any open patch suffices.
* Cartesian `C=1`, `c=±1`: `b_z=sec²(w+ct)`, `e=c b_z J grad w`,
  so slip is nonzero, perpendicular to b, and the contrast vanishes
  throughout. `l=exp ψ`, `grad β=exp(−ψ)J grad ψ` realizes each
  orthogonal chart since `Δ exp(−ψ)=0`.
