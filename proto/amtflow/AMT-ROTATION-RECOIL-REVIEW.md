# Does the fast recoil mode survive the constraints?

**AT65 independent analytic review · pass within the proposed weak domain.**
Reviewed [the recoil action](AMT-ROTATION-RECOIL.md), blob `dd3d5598`.
The least [fixed-bath coefficient](AMT-ROTATION-MASS.md) fails the
two-load test even on a compatible transverse polarization. The excess
speed starts at sixth order in the background slip. Every fixed strict
increase buys a quadratic margin locally. Neither result identifies a
physical light cone or supplies onset.

## Freeze

Use fixed inertial components for increments, signature `−+++`, positive
constant conversion N and the branch through `g=1`. Reject if varying
the potential changes either curl sign or the scalar work, if the metric
flux fails to match proper work, if constraint transport requires a
projection, or if the fast root disappears on compatible amplitudes.
Challenge strict slowing with arbitrary direction and mixtures including
zero field. Controls: suppress recoil, reverse the normal, and remove
the background. Analytic only; [physical admission](../../.tasks/task-shatter-relativity.md)
remains open.

## Potential, work and constraints

Put `S=E²+w²`, `B=b²+r²`. Stationarity gives `1−g=a(S/g²+B)`;
the derivative of the action twice in g is negative near rest. Thus
`d=E/g`, `−p=w/g` and

    d·E−p w−ℒ_f = g ρ²/2+(1−g)²/(4a) = ρ²/2−aρ⁴/4,
    ρ²=S/g²+B.

In a fixed bath the variation before integration by parts is
`d·(δr_t−grad δw)−g b·curl δr−p δw−g r·δr`. Hence
`div d=p`, `d_t=−curl(g b)−g r`, `p_t=−div(g r)`,
`r_t=g d−grad(g p)` and `b_t=curl(g d)`. In particular it is
**minus** p conjugate to w. Direct differentiation gives energy flux
`−E×(g b)−g w r`; changing the scalar sign spoils the divergence.

Independently vary the metric as in [the exchange calculation](AMT-ENTROPY-EXCHANGE.md#2-all-components-of-the-hilbert-current),
holding the covariant R fixed as well. The extra projection variations
for `δg₀₀=2h`, `δg₀ᵢ=kᵢ`, `δgᵢⱼ=2Aᵢⱼ` are `δw=h w`,
`δr=k w−A r`. The field addition to the symmetric stress divided by N is

    T⁰⁰ = d·E−p w−ℒ_f,
    T⁰ⁱ = Tⁱ⁰ = (−g E×b−g w r)ᵢ,
    Tⁱʲ = [(ℒ_f+g b²) I−d⊗E−g b⊗b+g r⊗r]ᵢʲ.

This recovers the flux above, including longitudinal transport. For an
axis change at fixed metric `δE=−v×b`, `δb=v×E`, `δr=v w`,
`δw=v·r`. The resulting velocity conjugate is
`C=N(1/g−g)(E×b+w r)`. In the [label notation](AMT-DIRECTION-LOCAL.md#2-tangent-changes-not-changes-of-physical-variables)
the field contributes `−u^μ F^i_A C_i` to `ℒ_Ψ^A_μ` because
`δu^i=−F^i_A δΨ^A(u)`. Its divergence enters the spatial balance;
deleting it while keeping the moving projections loses reciprocity.
On the R equation the field stress divergence has only a label
Euler term proportional to Ψ, hence zero contraction with u. The
material parameter work remains `−s Θ Dζ−G:Z=0` by the original
rates. This permits spatial exchange and lab power; separate lab
energies need not be conserved.

Off constraint the residual `div D+j` has zero divergence **using**
`div j=0`; for `div *K` this is automatic. Each residual `λu`
therefore obeys `D_u λ=−λ div u`. Zero normal data kill both. Now
`dK=0`, so `i_u(dR+K)=0` implies Lie transport of `dR+K`; its
initial spatial pullback suffices. The same argument transports label
closure. In the principal scalar row `∂t δℒ_w+div δℒ_r=0` pairs
with `δr_t=grad δw` at top order. Dropping this row would discard
a propagating polarization. Neither `div d=p` nor `b=curl r` in
a varying tetrad can replace the inertial constraints.

## Exact reduced test

Take the cold isotropic material at rest, transverse inertia M and
shear stiffness Gₜ with `0<Gₜ<M`. Use the compact plateau of AT65:
`d=D l`, `E=E₀ l`, `E₀=gD`, `b=r=p=0`. Let `h=1/g−g` and use a
unit transverse e. At speed s use amplitudes `v=V e`, `δE=X e`,
`δb=σ X l×e/s`, `δP=σ V e⊗l/s`, `σ=±1`. The scalar and longitudinal
increments vanish. Rotations and reflections about the axis separate
this transverse block; explicitly `δg=0`, the inertial displacement
increment is `X e/g`, and `δj=0`. Thus both normal constraints hold
at principal order. A transverse potential of order inverse frequency
supplies the curl, with no longitudinal charge needed.

The pure boost adds `h E₀² V²` to the field Hessian before conversion
since the induced magnetic field is `v×E`. The mixed term follows
by varying C. Multiplying the graph Hessian by `s²` gives

    [ (M+N h E₀²)s²−Gₜ     −σ N h E₀ s    ]
    [ −σ N h E₀ s           N(s²−g²)/g    ].

At `s=g` the determinant is `−(N h E₀ g)²` for either sign. At
`s=1` it is `N h(M−Gₜ)>0`. Thus at sharp `g=q` a genuine constrained
root lies strictly between q and one. In fact the upper root satisfies

    s²−g² = N g h² E₀² s² / [(M+N h E₀²)s²−Gₜ],
    s−g = 2 N a² D⁶/(M−Gₜ) + O(D⁸).

Freezing the material leaves exactly g; at D zero the two speeds
are the shear speed and one. A quadratic speed expansion alone would
miss the failure. This is a front calculation, not a finite-frequency
phase velocity.

## Uniform strict test

For either graph sign, eliminating g adds `−(δℒ_g)²/ℒ_gg≥0` to
the fixed-g second variation. With `Z=(δE,δw)` the latter field
block is bounded below by

    N (q−g)(q+g)/(g q²) |Z|²,
    q−g=(a−a₀)(d²+r²)+a(b²+p²).

The axis-independent quadratic action leaves only quartic and higher
axis dependence. On a compact weak material range the graph maps
are uniformly bounded, so mixed entries cost at most `Cρ³|v||Z|`
and the material correction at most `Cρ⁴|v|²`. The cold acoustic
gap persists by continuity. Absorbing the mixed term therefore costs
at most `C′ρ⁶|Z|²`, dominated for fixed `a>a₀` by the displayed
quadratic margin. At zero field there is exact decoupling. Replacing
q by one gives the baseline result even at equality.

The [stationary shift and square completion](AMT-DIRECTION-LOCAL.md#3-absorb-stationary-gradients-and-bound-the-cone)
extend with the gradient map `δw↦l δw` and no new parameter force.
The positive spatial square uses the shifted gradient; the graph
test itself uses zero parameter increment. This bounds both flux
signs for smooth local dependence with the cone carried by u. There
is no uniform radius asserted as `a↓a₀`, no test of additional
loads, and no generation of R from zero by this homogeneous law.
