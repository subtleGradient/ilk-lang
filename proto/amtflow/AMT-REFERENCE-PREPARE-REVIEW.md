# Does slow preparation close for the smooth forced PDE?

## Independent freeze · AT51

Review [AT51](AMT-REFERENCE-PREPARE.md), Git blob
`64bc94e9b48dc050e2b31043efcab1a1f95bd235`, against
[AT47](AMT-ENTROPY-COMMUTATOR.md) and the
[exchange law](AMT-ENTROPY-EXCHANGE.md). Analytic identities and
uniform estimates as ε decreases at fixed motion only. No campaigns
or physical admission under the [relativity gate](../../.tasks/task-shatter-relativity.md).

1. Reconstruct the lab Legendre and curl signs, including longitudinal
   errors and a moving vacuum control. Reject loss of symmetry,
   positivity or an unaccounted derivative of a material unknown.
2. Check the proper clock, constraints, commutators and order of
   bootstrap constants on the entire interval. Reject growth exponential
   in inverse speed, a circular leading bound or a missing continuation
   hypothesis. Allow noncommuting shapes and outgoing fields.
3. Check affine access, supporting stress, orthogonality and signed
   work on all space. Reject an estimate using fixed field volume,
   suppressed energy exchange or a hidden bound uniform in distortion.
   Separate the prescribed problem from loaded characteristics and
   free evolution. Record assumptions or unresolved steps explicitly.

## Verdict after `52b7d7b` · passes with one estimate corrected

The smooth controlled construction at `60a6f42` works for each fixed
motion. In §3 the shape-force bound in terms of lab X alone misses a
boosted polarization offset. The correction below costs no leading
order. The supporting **force** can even have fixed spatial support;
the stress perturbation need not. No free-release conclusion follows.

### Efforts and the offset

Write the lab wave action at fixed material state as

    (E·U E + 2 E·R b − b·T b)/2 − p·E − q·b.

Here U,T are symmetric, `U−I,R,T−I=O(r²)` for `r²=h²+tr C²`
by subtracting the invariant vacuum before boosting. The rest magnetic
projection is `Γ(b+v×E)−Γ²v(v·b)/(Γ+1)` in the canonical boost
triad. Thus `p=Γ J×v`, `q=Γ J−Γ²v(v·J)/(Γ+1)`. Inverting gives

    E=U⁻¹(d−R b+p),    H=T b−Rᵀ E+q.

The homogeneous Hessian has quadratic form
`|U^(−1/2)(d−R b)|²+b·T b`; adding the transport block costs
at most `|v||X|²`. Hence S is uniformly positive for small ε, and
`j=(U⁻¹p,q−RᵀU⁻¹p)` is cubic or smaller. This Hessian is for
field evolution; bath work uses the full Hilbert tensor.

**Control:** with `X=0` and `J⊥v` nonzero, `E=U⁻¹p`, and
`b_rest=Γ v×E` has a nonzero J component. Varying B along a
noncommuting shear varies J and pairs with this magnetic field.
For instance take diagonal unequal A and a small single off-diagonal
log shear of size δ, `h=δ`, fixed transverse boost and nonzero κ.
Then `J=O(δ³)` with nonzero cubic coefficient, its shear derivative
is order δ², and the resulting force is order δ⁵ versus order δ⁷
from differentiating L. Thus a zero right side at X zero is not a
general algebraic bound. Use instead, with Hᵏ norms,

    F=‖X‖+‖v‖ ‖J‖,
    ‖(d,b)_rest‖ ≤ K F,
    ‖W_B‖ ≤ K[(‖h‖+‖C‖)F²+‖h‖² F].

Indeed the inverse above supplies the only additive electric offset,
and all remaining projections are smooth bounded multipliers. Take
the B derivative at fixed **rest** flux before substituting. This
gives `F=O_M(ε²)`, `W_B=O_M(ε⁴)` as required.

For each flux f, the extra curl is `−curl(v×f)` in the effort
operator. Adding `P_v f` leaves `v·∇f−v div f`. Thus the extended
lab equation has RHS physical curl **minus** `v div f`, giving
`∂t div f+div(v div f)=0`. In moving vacuum the transport terms
cancel exactly on transverse data. With `L_l f=l×f`, the curl
symbol `[0,−L_l;L_l,0]` is symmetric. Differentiating `Y=SX+j`
along D₀ gives precisely §2; material rates are pointwise functions
after inversion, so the shape and entropy rows add only scalar
transport to the principal part.

### Why the constants close

Assume smooth common compact support for V, fixed finite κ, positive
α and finite positive τ, positive reference temperature, and cold
initial data on all space. Use canonical boost axes (or transform
all components together); do not discard the triad connection.
The fixed slow flow and its inverse have uniformly bounded spatial
derivatives through every needed order, by the differentiated flow
ODE on `[0,1]`. In particular transport between any two times has
bounded Hᵏ norm K by chain rule and unit Jacobian. The rest stretch
multiplies the spatial gradient by a boost of determinant Γ, giving
`sΓ=1`, `D₀s=O(ε³)`. Thus `sΘΓ D₀ζ=Q` and proper relaxation in
lab transport has coefficient `1/(Γτ)`.

In trace-free symmetric log coordinates the determinant constraint
is exact: the kinematic trace against `B⁻¹` cancels and the mobility
is deviatoric. The mobility deviator is `μ dev B/2+O_M(ε⁴)`;
applying the differential of log to the bare relaxation gives
`−dev(exp C)/τ` in proper time. Rotation acts by commutator and
vanishes at identity. Consequently, under the stated bootstrap,

    ‖D₀C+C/τ‖ ≤ a ε + O_M(ε²),
    ‖D₀ζ‖ ≤ b M₁² ε² + O_M(ε³).

Here a,b are independent of bootstrap constants, by smoothness near
positive μ,Θ and the fixed velocity gradient bound. Convolution
gives leading bounds `Kτa ε` and `Kb M₁² ε` respectively.
Now `D₀h=O_M(ε²)`. In `D₀J` the terms differentiating h and A
cost ε⁴; differentiating B costs ε³ with leading constant fixed
by M₁,M₂. Boost and Legendre multipliers preserve these orders.
Also `D₀S=O_M(ε²)` including `D₀v`. This uses one potentially
fast shape rate of order ε, not an assumed slow equilibrium.

For `|β|≤k`, commute spatial derivatives through the **solved**
Y equation before testing with `S⁻¹∂^βY`. For a coefficient a
equal to v or `S−I`, the commutator with `a∂i` costs at most

    K(‖∇a‖∞ ‖Y‖_Hᵏ + ‖a‖_Hᵏ ‖∇Y‖∞).

This follows by Leibniz and Sobolev product estimates (`k≥4`).
The top constant curl integrates to zero, transport has zero
divergence and the weight costs `O_M(ε²)`. In
`[(D₀S)+S P_v]S⁻¹(Y−j)` the prescribed gradient uses one more
derivative of V, not of Y; the j part costs ε⁴. Thus for AT51's N,
uniform equivalence constants chosen in a fixed small neighbourhood,

    sup N ≤ exp(c_V+c_M ε) (c₁₂+c_M ε) ε²,

where c₁₂ does not use M₃. Choose M₁,M₂,M₃ successively with
strict slack including norm equivalence, then shrink ε. Local
symmetric hyperbolic continuation applies: the state stays in a
compact regular patch, first derivatives are bounded by embedding
and the equations, and higher differentiated energies obey linear
Gronwall bounds at each fixed ε. Uniform high-order bounds as ε
decreases are unnecessary. Finite propagation follows also from
bounded symmetric flux relative to the time form.

### Stress, support and access

In the affine core `curl(x×Dx)=−3Dx` for trace-free D. The path
ending at y is `exp((g−1)D)y`; a finite cutoff radius suffices.
At rest the boost disappears and symmetric D gives `A=exp(2D)`.
This fixes a compact positive range of A throughout, not just at
the endpoint. For the material choices with `m>4α/3` in the
[loaded margin](AMT-ENTROPY-COMMUTATOR-MARGIN.md), its smallness
hypotheses follow by embedding and the rest projection above for
each such range. This invokes that frozen result, not a new proof
of nonlinear free hyperbolicity.

For spatial metric variation `δg=2P`, the wave volume and magnetic
trace terms give `ℒ_w+b·H=d·E+b·H−W`; replacing this by W would
miscount `J·b`. Both shapes vary by `PX+XP−2 tr(P)X/3`,
giving the two negative deviatoric stresses in AT47. The shift
variation gives `−E×H`. On the gauge equations the label terms
annihilate u and the reference metric has zero material rate, so
`u·f=−sΘ Dζ−G_B:Z=0` for `f=div T_total`. Hence `f⁰=v·f_space`.
Outside the fixed motion ball, `A=B=I,n=1` remains an exact
material solution even with transmitted fields: first material
derivatives of L and J vanish there. By ODE uniqueness the stress
there is constant background plus vacuum Maxwell, with zero
divergence. The inside force can persist after v stops; it need
not be a potential or vanish at the terminal slice.

Subtract the constant background before integrating. At fixed ε
finite propagation removes the infinity flux. Since production is
nonnegative and its spatial integral is `O(ε²)` by the squared
L² deviator, `‖ζ_final−1‖₁=O(ε)`. At terminal rest the integrated
energy change is

    (m+1)∫(ζ−1) + ½∫(ζ−1)² + ½∫μ(tr exp C−3) + ∫W.

The trace starts quadratically, and the quadratic wave and signed
polarization integrals cost ε⁴ and ε⁵ respectively by L² bounds.
This proves the signed net work estimate without a volume factor.
Small net work does not price the equipment or prescribe the
second loading history.
