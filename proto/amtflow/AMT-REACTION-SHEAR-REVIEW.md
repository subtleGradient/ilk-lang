# Independent check of threshold shear release

## Freeze · AT159

Review [AT159](AMT-REACTION-SHEAR.md) (draft blob `a5770a3d51a7`,
result visible before freeze). Reconstruct the pressure and torsion
signs, the Maxwell flux and reflected multiplier. Try to defeat the
forward cap at its null states, initial boundary and closing turn.
Check the release conditions and exact outer support against plane
cancellation, including the quantifiers in the Radon argument.
Test unequal initial radii and the zero-skew control. Require exact
identities or one-sided bounds in the stated coefficient problem;
no numerical tolerance, physical admission or finite-front inference.

## Verdict · passes with the stated exterior rate condition

The contradiction holds on every positive common time interval for
nonzero compact pure slip. The cap concerns `D,e,b`, not the support
of the eliminated second skew. Use the [AT4 expansion](AMT-RECOIL-PULSE.md#1-restore-the-temporal-recoil)
in the launch bath throughout, with baseline light one. A boost carries
the preparation, slice and measuring apparatus together.

### Signs and release

Set `A₁₀ᵢ=−e_i`, `A₁ᵢⱼ=ε_ijk b_k` for the lower first skew.
Then divergence and closure give `e_t=curl b`, `b_t=−curl e`
and both divergences zero. In this orientation b includes the minus
sign of the [spatial wedge entry](AMT-CHANNELS.md#L93). For slip
alone `e=αV₁`, `D=|V₁|²/α` initially. Thus `a=α³` and the
supports coincide. Zero initial b fixes `e_t=0`, **not** `b_t=0`.
Smooth squared velocity loads have zero rate wherever all their
entries vanish. Mere nonnegativity on a forward slab does not imply
that rate condition: `D=t h(x)` with smooth compact `h≥0` and zero
skew even solves the scalar equation, though not generally the full
compact balance.

At order two [threshold tension](AMT-REACTION-LONGITUDINAL.md#1-exact-geometric-reduction)
adds `−Dη` to `diag(D,D,D,D)`. Its product with the first connection
is order three. The [first torsion](AMT-SCALE.md#keeping-the-first-connection-recoil)
has zero trace by free divergence, and skew contraction selects
`T₁^ν_μλ A₁^{μλ}/2=∂^ν(A₁:A₁/4)`. Thus the two balance slots
besides `∂_μ A₂^{μν}` are `∂t(2D−Z)` and `∇Z`, with
`Z=(|b|²−|e|²)/2`. Ordinary divergence kills the skew and gives
`(2D−Z)_tt+ΔZ=0`. For zero skew a stationary D passes even the
vector balance with `A₂=0`; this does not construct a velocity lift.

### Cap, with and without reflection

Write `U=(|e|²+|b|²)/2`. The signed curls give conserved Maxwell
rows `M⁰⁰=U`, `M⁰ⁱ=(e×b)_i`, `Mⁱʲ=Uδ_ij−e_i e_j−b_i b_j`.
Adding M to the scalar test matrix gives `Q⁰⁰=2D+|e|²`,
`Qⁱʲ=|b|²δ_ij−e_i e_j−b_i b_j`. For `ξ=(−s,n)`, `|n|=1`,
the mixed term is `+2s e·(n×b)`, hence

    Q[ξ] = 2Ds² + (s²−1)|e_parallel|² + |n×b+s e_perp|²
         ≥ m D,    m=min(2,(2+a)v²−a)>0,    s≥v>√(a/(2+a)).

At the threshold a parallel electric entry saturating the bound
with b zero loses strictness. Above it the only normalized zeros
(`D+|b|²=1`) have `D=e²=0`, `b=±n`. The reflected term is
`(s²−1)U+|e_parallel|²+|b_parallel|²`, positive there. On a closed
bounded slope band it stays positive in a uniform neighborhood;
off that neighborhood the original minimum is positive. Thus one
small multiplier works. Constant reflection on the second index
preserves first-index divergence of M; symmetrizing preserves double
divergence, which suffices.

In fact reflection is optional here. For target `0<t*<T` use
`g=r+δ+vt+L(t−t*)₊⁴`, taking L large enough to clear the common
support before T. For `f=n·x−g` test double divergence of Q with
`f₊^k`, `k≥3`. This C² test suffices by approximation. Cutoffs act
only off support or where the test vanishes. At launch both Q and
its first derivatives vanish on the active side by the exterior
rate hypothesis. After two integrations by parts the integral is
zero, but on `f>0` its integrand is at least

    k f^(k−2) D [(k−1)m − (2+a) f |g″|].

Choose k after L on the compact occupied slab. The bracket is
strictly positive, so D and e vanish throughout the open cap.
For each point there the vertical segment back to launch remains
in the cap since g increases. Along it `b_t=−curl e=0` and b
started zero. This independently removes the parallel magnetic
null state. Let δ decrease to zero and v decrease to threshold
after each test. Intersect the half-spaces about the chosen center;
continuity covers a closed terminal slice.

### Can plane cancellation hide the outgoing edge?

Translate the center to zero. For each Cartesian component the
plane transform solves the one-dimensional wave equation (transverse
derivatives integrate out), with displacement F and zero rate.
Solenoidality actually forces the **normal** integral to vanish by
the divergence theorem. No fixed component or direction is needed.
For every `0<ρ<R_e` there must be some component and oriented plane
with `p>ρ` and `F(n,p)≠0`: otherwise reversing n covers `p<−ρ`
as well, and the ball support theorem for the Radon transform of
each compact smooth component puts all the data in radius ρ.

Fix any `t>0` and take `ρ↑R_e` with `ρ>R_e−2t`. At offset `p+t`
the integral is `[F(n,p)+F(n,p+2t)]/2=F(n,p)/2≠0`.
This forces radius at least `ρ+t`; unit wave propagation gives the
matching upper limit `R_e+t`. No pointwise value at the edge is
required. Hence for initial joint radius `R_D` about that same
center, `t≤(R_D−R_e)/(1−v₀)`. A halo supplies only necessary
slack. With coincident radii there is none, even for arbitrarily
short release. This tests the changed stress with free first skew
at coefficient order only.
