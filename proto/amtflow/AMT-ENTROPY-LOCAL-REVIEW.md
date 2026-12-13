# AT39 independent review · auxiliary coframe

## Freeze · 2026-12-13

Target [AT39](AMT-ENTROPY-LOCAL.md), draft blob
`df064aa63bb533856cc3b1bb6a000c97279e309e`. Recompute from
[AT36](AMT-ENTROPY-CURRENT.md) and [AT37](AMT-ENTROPY-SYMBOL.md).
Require a full off-constraint pencil including non-gradient amplitudes,
positive congruence on tilted slices, correct mode count and a curl
control that would catch the wrong sign or normalization. Test the
initial lift, propagation and label independence at the claimed Sobolev
order, especially derivative loss in the converse lift. Check the
whole-space local theorem's hypotheses. Analytic only; no campaign or
[physical admission](../../.tasks/task-shatter-relativity.md).

## Verdict · pass on the stated whole-space class

The extension symmetrizes all 18 amplitudes. Initial closedness removes
the extra force without restricting the physical shape. For uniqueness
at finite Sobolev order use the physical difference estimate below:
the smooth converse lift alone would leave a derivative unaccounted for.

### Recovering the pencil

Freeze a rest observer, not the components in a frame varying with
the perturbation. Put `h=δ log n`, `A=δB`, `X=(h,A)`,
`tr(B⁻¹A)=0`, `T=tr B`, `p₀=(1−3α)/2+5αT/6`. From AT36 the
rest stress is `S=n²(p₀I−αB)`. Orthogonality gives `δB⁰ⁱ=(Bv)_i`
for the spacetime shape. Thus

    δT⁰ⁱ=(Mv)_i,     M=eI+S,
    R(X)=δTˢᵖ=2hS+αn²[(5/6)tr(A)I−A].

For a covector with rest components `(a,b)` put `G_b v=v⊗b`.
Expansion varies principally by `b·v`; the projected shape rate
sees only `aA`. Entropy and shape give `aX=K(G_b v)` where, for
any matrix L and `d=tr L`,

    K(L)=(−d, LB+BLᵀ−2dB/3).

This lies in the required tangent space. Neither heating nor relaxation
contributes a derivative. With `c₀=1−3α+20αT/9`, substitution and
polarization of AT37's quadratic form respectively give

    C(L)/n²=−R(K(L))/n²
           =(c₀d−5α B:L/3)I−8αdB/3+α(LB+BLᵀ),
    E(L)/n²=(c₀d−5α B:L/3)I−5αdB/3+αLB,
    N_ijkl=αn²(B_ij δ_kl−B_il δ_kj).

In particular N changes sign on exchanging j,l, **not** by assuming
major symmetry of C. For `P=Ψ|rest`, `F=P⁻¹`, set `δΨ|rest=−PL`.
The temporal variation is `−Pv`, so the temporal-spatial exterior
symbol is `−P(aL−G_b v)` and the spatial one is
`−P^A_k(b_j L_kl−b_l L_kj)`. Contracting the latter with `−NF/2`
gives `N(L)b`. This tests independent L, including curl: take
diagonal B, `b=e₁`, `L=e₂⊗e₂`. The force must be
`+αn² B₁₁ e₁`, whereas every `L=w⊗b` hides even a sign mistake.

The remaining rows are `aL=G_b v`, `aMv=[−R(X)+N(L)]b`.
Subtract K of the form row from the X row to get `aY=0` for
`Y=X−K(L)`. The momentum right side is now `[E(L)−R(Y)]b`.
Set `Z=L−E⁻¹R(Y)`; the inverse recovers L first and then X.
Subtract `E⁻¹R` of the Y row from the L row and weight by E.
In order `(Y,Z,v)` the resulting pencil is

    [ aI₆      0          0    ]
    [  0       aE       −E G_b ]
    [  0    −G_bᵀ E       aM   ].

Here `G_bᵀ P'=P'b`. For nonzero b the determinant is
`a¹² det(E) det(a²M−G_bᵀ E G_b)` by elimination for nonzero a
and polynomial continuation. At zero a the kernel has six free Y,
six Z with `E(Z)b=0`, and zero v. Requiring closedness leaves
`L=w⊗b` and `R(X)b=0`, hence three label and three physical
stationary modes. Nonzero a already forces closedness. No division
by a was used to discard a mode.

### Positivity and coordinates

Write `r²=tr(LBLᵀ)`. The E form divided by n² is bounded below by
`α(r−5√T |d|/3)²+(1−3α−5αT/9)d²`. For unit b and `q=b·v`,
the acoustic work divided by n² is
`c₀q²−(10α/3)q(v·Bb)+α|v|²(b·Bb)`. Bounding both B terms by
the trace gives an upper bound `(1−3α+59αT/9)|v|²`, while
`M/n² ≥ (m/n+1−3α+αT/3)I`. The two strict AT37 inequalities
therefore suffice. On compact ranges the speed ratio has square
root bounded by `c_*<1`. Cauchy–Schwarz in E bounds the absolute
cross term `2v·E(Z)b` by `c_* |b| (v·Mv+Z:E Z)`. Thus the
pencil is positive for every `a>|b|`, including boosted lab time.

Given v, specifying lab spatial form variations fixes the remaining
component by `δΨ(u)=−Pv` since `u⁰>0`; conversely the rest data
determine the lab variations. The boost and log-shape chart are
smooth even at repeated eigenvalues. If J denotes the full tangent
map and U the row operations, the fixed-coordinate matrices are
`Jᵀ(U A^μ J⁻¹)J`. This is a smooth left multiplication, with no
need to integrate J or differentiate N in the force.

### Cauchy data, constraints and finite regularity

Use AT39 §3's `H^s` perturbations, integer `s≥3`, compact interior
range, relaxed constant reference and common smooth algebraic forcing
of compact support or zero. In lab coordinates write `w=uˢᵖ/u⁰`,
`p_i=Ψ_i` per label. Identity initial p gives `Ψ₀=−p·w`; the common
kernel is exactly the material line, transverse to the initial plane.
There is no equation setting B or n from p. The extended reference
with identity p solves the unforced equations. Invertibility and time
positivity persist on a compact neighborhood of the data. All source
terms are smooth there and the reference source is spatially integrable
in every required Sobolev norm. These are the hypotheses of the local
quasilinear symmetric hyperbolic theorem in three dimensions
(`s>5/2`), giving `C_t H^s ∩ C¹_t H^(s−1)` relative to reference.

The lab form rows reduce exactly to

    ∂t p_i + w^j ∂j p_i + p_j ∂i w^j = 0.

Taking spatial exterior derivative gives homogeneous Lie transport
of the spatial curl (the second derivatives of w cancel). Its `L²`
energy grows at most by a constant times `‖∇w‖∞` times that energy.
This calculation is valid already for curl in `H^(s−1)`; zero initial
curl stays zero. Contraction with u then kills all time-space curl
components. Rank also follows from transport by the invertible flow.

For a competing physical `H^s` solution, the displayed transport
equation alone naturally estimates p only in `H^(s−1)` because of
`∂w`. Instead apply [AT38](AMT-ENTROPY-DEPENDENCE.md) to the two
physical states. Its primitive `Dξ=v` with zero initial trace is
`C_t H^s` by scalar transport: after division by `u⁰` the source is
`H^s` and the order-s commutator costs at most a constant times
`‖∇w‖∞‖ξ‖Hˢ + ‖w‖Hˢ‖∇ξ‖∞` for rest reference. Thus the tetrad
gradients are `C_t H^(s−1)` with time derivatives in `H^(s−2)`.
Second derivatives commute distributionally, coefficient derivatives
are bounded, and the AT38 quadratic current admits spatial integration
and time differentiation in `L¹`. Integrating over all space with
expanding cutoffs gives `I′≤C I` for the integral of its lab time
component (boundary error bounded by total energy times inverse
cutoff radius). Initially ξ and all its first derivatives vanish
for equal physical data, so `I=0`. This proves physical uniqueness
and independence of admissible closed label choices on the common
interval without demanding a same-order converse lift.

The conclusion concerns short-time evolution of the proposed
mechanics. It supplies neither physical initial data from PP nor
control after leaving the strict domain.
