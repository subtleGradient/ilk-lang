# Independent audit of directional local evolution

## Analytic freeze · AT54

Test [AT54](AMT-DIRECTION-LOCAL.md) as frozen at `4f6cdba`; draft
`ac163d2` visible before review. Hold fixed the [directional law](AMT-REFERENCE-DIRECTION.md),
[moving action](AMT-ENTROPY-EXCHANGE.md) and [first-curl drive](AMT-ENTROPY-COMMUTATOR.md).
Analytic identities only, no tolerance or campaign.

1. Recover the compatible force and power from stress divergence.
   Check the curl addition off constraint and the sign of each mixed
   parameter row, including independent entropy and shape gradients.
2. Rebuild both matrices in fixed inertial variations with nonzero
   field. Require invertible row operations, both null signs including
   optical equality, and a positive inertial time matrix.
3. Test closure and both Gauss laws on a tilted slice, local regularity
   and finite dependence. Reject any need for instantaneous projection.
4. Check smooth access to the signed curl from rest, including derivative
   count, force support and power. Separate forced access from PP admission.

## Verdict · pass for the local forced comparison

After freeze `280f394`, reviewed `ac163d2`. The extension works on an
open regular weak neighbourhood, with compact data range inside it.
The control starts on a Cauchy plane with right derivatives. A smooth
force vanishing throughout the past would not give these initial jets.

### Force and stationary gradients

Write Ψ=dX on the compatible patch. Under a compact coordinate
variation ξ the integrated metric term is `−ξ·div T`, the label
term is `−(ξ·Ψ^A) div ℒ_Ψ^A` by parts, and each scalar parameter
contributes `ℒ_z ξ·∂z`. The gauge term vanishes since the variation
of closed K is `d(i_ξ K)` and the excitation divergence is zero.
Thus the proposed spatial force has both signs as printed. Along u
only `−s Θ Dζ−G_B:Z` remains; the full directional rates cancel it.
There is no rate of the original metric. This argument needs both
gauge laws; it does not equate the extended rows to stress divergence
on arbitrary incompatible states.

Put `R=P^var`. In the frozen tetrad `δΨ=−P(v,R)` converts the
negative Euler divergence into **plus** the derivatives of the
action momenta in v and R. In a covector `(a,l)` (a along u), the
parameter contribution on the left is therefore

    a ℒ_vz p + (ℒ_Rz p) l + l (ℒ_z·p).

The electric row is `D ℒ_e−curl ℒ_g=0`, since `ℒ_g=−H_magnetic`.
Its contribution is `a ℒ_ez p−l×(ℒ_gz p)`. In particular a change
of polarization adds **plus** `l×δJ` there; the action also gives
`−J×v` in the varied electric momentum from `−J·(v×e)`.
Neither a comoving-only Hessian nor differentiation at fixed flux
instead of fixed two-form gives these rows in general.

Two independent checks at `s=ζ=1`, identity metrics and zero field:

* `s(R)=det(I−R)` in normalized labels. From `−mn−n²/2`,
  `ℒ_Rζ=(m+2)I`, `ℒ_ζ=−(m+1)`, hence `Q_R δζ=I δζ`.
  This is the derivative of the pressure `n²/2`; deleting the
  explicit parameter force leaves a spurious mass dependence.
* For trace-free symmetric `G=δ log γ`, the quadratic shear energy
  is `α|2 dev sym R−G|²/4` by unimodularity. Hence `Q_R G=+αG`,
  agreeing with the flux `−α dev B` at fixed density. Away from
  identity the log chart must be differentiated through the matrix
  exponential; the scalar force includes this derivative too.

### Curl correction and pencil

The same expansion gives bare cold spatial energy Hessian

    (tr R)² + (m+1)[(tr R)²−tr(R²)] + 2α|dev sym R|².

Thus `N[R,R]=(m+1−α)[tr(R²)−(tr R)²]`. Its tensor is proportional
to `δil δjk−δij δkl`, antisymmetric in j,l. Contracting the proposed
half curl gives `−N_ijkl l_j R_kl` in the symbol, without derivatives
of the multiplier. It vanishes for compatible rank-one R. Reversing
the sign would double the unwanted minor instead of removing it.

Write `T=T_l`. The projected Bianchi and label rows give `ay=Tx`
with **positive** `l×e` and `v⊗l`. Before elimination the momentum
rows are

    a(Ux+Vy+ℒ_xz p) + Tᵀ(Vᵀx−Hy+Qp)=0.

Subtract `ℒ_xz` times `ap=0` and V times `ay−Tx=0`. With
`Y=y−H⁻¹Qp`, subtract `H⁻¹Q` times the parameter row from the
compatibility row and multiply by H. The result in `(x,Y,p)` is

    [ aU+VT+TᵀVᵀ   −TᵀH    0  ]
    [ −HT           aH      0  ]
    [  0             0      aI ].

These are reversible operations on 6+12+6 rows. In the nonlinear
system the same row operations act on sources too. The amplitude
map W is smooth and invertible locally (use rotation-free boosts);
pulling the pencil back by `Wᵀ(·)W` does not differentiate W.

For `a=1`, unit l, minimize over Y,p: the minimizer is `Tx,0`,
leaving `x·Ux+2x·VTx−Tx·HTx`. Reversing l changes just the cross
sign. The minor drops out, so the [AT53 estimate](AMT-REFERENCE-DIRECTION.md#4-full-weak-frozen-symbol-not-just-the-selected-pole)
applies even with field loading: the mixed cost is at most
`2r O(f+|κ|r)|v||e|`, absorbable by the mechanical gap and
`r²|e|²/2`. At `r=0` transverse electric equality survives with
`v=0`; no division by optical slack is needed. For `a>|l|` add
`(a−|l|) diag(U,H,I)>0` to the scaled null pencil. This also
explains why the lab time matrix need not be the rest diagonal.

### Constraints and domain of dependence

For each antisymmetric gauge tensor the current has zero divergence
by commuting distributional derivatives. Its normal component on
any inertial plane uses only tangential derivatives. Since the
projected rows imply `j=c u` and the normal pairs nontrivially
with u, zero initial normal component gives zero c, propagated by
`Dc=−c div u`. For `Ω=dΨ`, `i_u Ω=0` supplies all missing components
from the spatial pullback, and `Lie_u Ω=0` follows from `dΩ=0`.
Closed forms are exact on the whole-space time slab. These transports
also work at `H³` regularity: the coefficients are spatially Lipschitz
and constraint fields have one fewer derivative.

The smooth positive time matrix on compact regular ranges and
`k>1+3/2` give local symmetric hyperbolic evolution. In the difference
equation with matching drive the coefficient differences multiply
bounded first derivatives; on shrinking unit-speed balls the boundary
loss is the nonnegative null form. Gronwall gives η dependence on
the original data. No uniform lifespan at extreme label conditioning
or persistence at the edge of a closed test radius follows.

### Smooth access

For the prescribed velocity use inverse flow labels, with proper
`s=1/(Γ det D_flow)` where `D_flow` is the spatial flow Jacobian
matrix. The motion need not preserve volume. In the [AT51 effort rows](AMT-REFERENCE-PREPARE.md#2-remove-the-apparent-loss-of-a-derivative)
write `Y=S X+j` for lab flux pair X. Expanding `curl(v×f)` gives
`∂t f=(lab curl row)−v div f` for each flux, hence continuity of
each divergence. In `S⁻¹ D₀Y` the only derivatives of coefficients
are material rates: those of the labels' gradients follow from the
prescribed velocity gradient, those of ζ and γ from their algebraic
rates. Thus no spatial derivative of an unknown shape is lost.
The paired curl matrices are symmetric, `S=I` initially, and the
remaining equations are transport. Smooth short-time existence and
finite speed give a cold exterior outside an expanding ball.

As a sign check, near the center the directional `t¹⁰` polarization
coefficient is `J₁₀=C x² ẑ+O(|position|⁴)`, `C=κ ε³ δ/(15τ)`.
The boost term `J₁₀×a` with a the initial acceleration is cubic
in position. Thus `−curl curl J₁₀/(11·12)` gives `+C ẑ/66`
at zero, i.e. `+κ ε³ δ ẑ/(990τ)` at order twelve.

The smooth spatial residual `(div T)^i` is compactly supported on
the short slab; cut it off in time beyond a shorter interval if
needed. Prescribe those lab components, with `f⁰=v·f_space` using
the actual velocity. The power identity and uniqueness recover the
controlled solution. Initially the required force is `(m+1)∇φ`,
generally nonzero. This is forced access, not free production from
equilibrium or a pass of [relativistic admission](../../.tasks/task-shatter-relativity.md).
