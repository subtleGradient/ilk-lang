# Can inverse-stress motion create the missing vorticity at a cold boundary?

## Freeze AT284

Use [AT282](AMT-INVERSE-STRESS.md) as a conserved
symmetric tensor alone. Allow a completely free
material axis on load with no extension at vacuum,
compact nonzero initial compression at rest and
locally C¹,¹ stress through launch. Test canonical
vorticity transport and the missing flux at zeros,
then the applicability of [AT283](AMT-INVERSE-EDGE.md).
Do not assume a global potential or uniform
material boost. Analytic only.

## Result · even the free-axis symmetric repair has no such regular release

Let `T=η⁻¹−g⁻¹` be the [inverse stress](AMT-INVERSE-STRESS.md),
with `0<q≤1`, timelike u on load and T zero
at q one. Suppose T is locally C¹,¹ up to
launch, conserved for positive time, and initially
a nonzero compact compression at rest (`u_sp=0`
where loaded). Then no positive-duration history
of this kind exists. No irrotational ansatz is
needed. The proof does not assume trajectories
continue through zero density.

### 1. Extract a regular one-form, not a regular axis

Use `P_c=c=1`, `h=√(1−q²)` and the future
orientation of u. On load define `b=−h u♭` and
`j=h u/q`, extending both by zero. These are
reconstructed quantities:

    det(η⁻¹−T)=−q²,
    B^μν=q[T^μν−(1−q)η^μν]=h² u^μ u^ν,
    b₀=√B⁰⁰,    b_i=−B⁰ⁱ/b₀,    j=−b^♯/q.

There is a local positive q margin on each compact
box by continuity and the stated pointwise domain.
Thus q and B are C¹,¹. Moreover `B⁰⁰≥|B⁰ⁱ|`,
and `b₀≥|b_sp|`. To apply the square-root estimate
through the initial slice, note that `∂t T⁰⁰=0`
there by conservation and identically zero initial
mixed entries. At every initially loaded point
`T⁰⁰=1/q−1` to first order about rest (velocity
enters quadratically), so `q_t=0`. At interior
initial vacuum points the spatial stress gradient
vanishes too, hence `∂t T⁰ⁱ=0`; directly, to get
q_t there, use `0≤1−q≤T⁰⁰` and `∂t T⁰⁰=0`.
The latter inequality covers all initial zeros.
Consequently `∂t B⁰⁰=0` at launch.

Even reflection of `B⁰⁰` yields a nonnegative
C¹,¹ extension. Its square root is locally
Lipschitz by [AT279 §2](AMT-CONE-PARCEL.md#2-what-crosses-the-vacuum-boundary).
For spatial derivatives apply the same estimate
on spatial slices to `B⁰⁰±B⁰ⁱ`. For temporal
derivatives of `B⁰ⁱ`, which need not vanish at
initial load, use **odd** reflection: these entries
are identically zero initially, so their tangential
derivatives are zero there and the odd extension
is C¹,¹. The domination by the evenly extended
`B⁰⁰` persists. Thus `|∂B⁰ⁱ|≤C b₀` also in time.
As in AT279 the quotient defines locally Lipschitz
b and j even through vacuum, without selecting
an axis there. On open load all are C¹,¹ locally.

### 2. Kelvin transport with a disappearing vacuum cutoff

On load write `E=1/q−1`, `P=1−q`, `d=E+P=h²/q`.
The timelike projection of conservation is
`u(E)+d div u=0`. Since `d log(h/q)=dE/(E+P)`
as differentials, `div j=0`. The orthogonal
projection is `d a+∇_rest P=0`, a the acceleration.
Here `dP=(h/q) dh`, so equivalently

    i_u db=0.

Indeed the contraction of `d(h u♭)` gives
`h a♭+D_rest h`. Therefore the two-form db is
transported by `Z=u/u⁰=∂t+w·∇`:
`𝓛_Z db=d(i_Z db)+i_Z d(db)=0`. This computation
is distributional on load; equivalently the
locally Lipschitz form is pulled back unchanged
by the local C¹ flow, by the characteristic
equation with the two derivative-of-Z terms.
In particular `I=1_{db≠0}` is constant along
each local trajectory. At initially loaded
positions db is zero: spatial components vanish
by initial rest, and the contraction fixes the
remaining components.

Now `div(I j)=0` on load by local transport and
the continuity equation, even for this bounded
indicator (use flow coordinates). Its initial
trace there is zero. Multiply by a smooth cutoff
ζ of `j⁰/ε` vanishing through one and equal to
one from two onward. On each compact test domain
the resulting current is away from vacuum. The
error in its divergence is bounded by

    C 1_{ε<j⁰<2ε} |∂j⁰|

since `|j_sp|≤j⁰`. It tends to zero in L¹ by
dominated convergence. Thus the zero extension
of `I j` is conserved through all zeros and
has zero initial trace. No derivative bound
on w at vacuum was used. A nonnegative current
with flux bounded by its time component and zero
launch is zero: test on shrinking balls with
smooth increasing functions of `R−t−|x−x₀|`
(or smooth the radius with slope at most one).
The integrated content cannot increase. Arbitrary
balls give `I j⁰=0`, so db vanishes on load.
It also vanishes almost everywhere on vacuum
because b is Lipschitz and zero there. There is
no distribution supported on the intervening set.

### 3. Return to the cold edge

Define `Ψ(t,x)=∫₀ᵗ b₀(s,x) ds`. Closure and
initial rest give `∇Ψ=b_sp` by integration;
`Ψ_t=b₀≥|∇Ψ|`. Likewise `div j=0` everywhere
by Lipschitz extension, giving
`∂t(Ψ_t/q)−div(∇Ψ/q)=0`. The argument of
[AT283 §2](AMT-INVERSE-EDGE.md#2-incoming-rays-cannot-supply-the-required-positive-response)
uses only these Lipschitz first derivatives and
the small logarithmic derivative of `1/q` at
the outer sphere. The latter holds because q
is C¹ with zero initial time derivative and
zero spatial gradient at its cold maximum.
The initial `b₀` is nonnegative, compact and
nonzero. AT283's contradiction follows.

Thus freeing the axis cannot generate vorticity
from the edge in this symmetric model. A skew
reaction changing the projected momentum equation,
nonzero initial motion, a state with nonzero
null stress at q one or failure of the regularity
hypothesis is a different problem. The argument
concerns the full jointly transformed launch,
not an arbitrary later slice put at rest by hand.
Analytic deduction after `83e5095`.
