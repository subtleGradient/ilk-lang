# Can an actual flat PP tensor have a smooth lightlike cold edge?

## Freeze AT278

After [AT274](AMT-CONE-TANGENCY.md) and
[AT277](AMT-CONE-DRIFT.md) try a local planar
spacetime construction in null coordinates with
independent axis. Require exact first-index
conservation including skew, the PP equation of
state, no added surface stress and smooth tensor
entries through a cold edge. Test the pointwise
load, physical cone and projected solenoidal slip
separately. Constructed reverse test only; no
claim of compact launch or spontaneous formation.

## Result · a smooth nonzero front exists for the current, but fails the slip test

There is an exact local C∞ tensor U equal to the
unloaded tensor on one side of a null plane and
loaded on the other, with zero divergence of the
whole raised deviation. All tensor derivatives
match at the plane. The material rapidity diverges
even as the observable tensor goes smoothly cold.
The pointwise PP slip budget holds. However the
forced slip is **not** solenoidal in the moving
rest spaces. This is an existence control for the
flat current only, not a closed PP solution.

### 1. Null slots and exact construction

Use `c=P_c=1` in fixed dimensionless bath units,
`s=t−x`, `r=t+x`, transverse coordinates y,z.
The metric is `−ds dr+dy²+dz²`. On `s>0` write
`u=(exp(−θ),exp θ,0,0)` in these coordinates.
Then the [flat PP symmetric stress](AMT-CONE-TRACE.md)
has entries

    S^ss=A=(e+p) exp(−2θ),      S^rr=C=(e+p) exp(2θ),
    S^sr=B=e−p,                S^yy=S^zz=p.

Here `e=1−q`, `p=1/q−1`. Write `J^sr=B+K`,
`J^rs=B−K` with no other skew. The only nontrivial
conservation equations are

    A_s+(B−K)_r=0,       (B+K)_s+C_r=0.

Choose a smooth positive local solution
`f″=−1/f`, `f(0)=1`, `f′(0)=0` on a small closed
r interval, possible by regular ODE existence.
For `0<s<1/4` put

    a(s)=exp(−1/s),        a′=a/s²,       a″=a(1−2s)/s⁴,
    A=a/f,                 C=a″ f,        d=√(AC)=a√(1−2s)/s²,
    q=(√(4+d²)−d)/2,       B=2−√(4+d²),   K=−a′ f′−B,
    exp(2θ)=√(C/A)=f √(1−2s)/s².

Then `d=1/q−q`, so the equation of state is exact
and `0<q<1`. Directly `K_r=a′/f=A_s`,
`B_r=0`, `(B+K)_s=−a″ f′=−C_r`. The transverse
pressure has no transverse gradient. These are
both first-index equations, not merely the Hessian
necessary condition. The separation was selected
by solving `A_ss+C_rr=0` with AC independent of r;
K then restores the individual balances.

For `s≤0` set `J=0`, `q=1`. All displayed stress
slots and the scale difference are flat at zero:
each derivative of the exponential times any fixed
inverse power of s tends to zero, and all other
compositions here are smooth at d zero. Thus the
[original lower tensor](AMT-CHANNELS.md#force-energy-and-moving-faces)
`U=η+η J η` is smooth without any surface term.
The axis is undefined by U at vacuum and has no
finite timelike extension from the loaded side.
In particular `γ=cosh θ` diverges, `w=tanh θ→1`
and `ρ=(A+2B+C)/4` tends to zero. This realizes
the distinction in [AT277](AMT-CONE-DRIFT.md)
and violates every fixed `|w|²≤constant·(1−q)`
bridge sufficiently near the front.

### 2. Geometry and the observers

For the reciprocal symmetric metric g,
`g⁻¹=qη⁻¹−d u⊗u` on load. Thus `g^{ss}=−A`
and g tends smoothly to η at the front. The
forward axial null direction of g has

    ds/dr=exp(−2θ)(1−q)/(1+q)=A q/(1+q)².

This follows by boosting rest speed q. The
factor q follows from `d=(1−q²)/q`. The speed
in the bath is `(1−ds/dr)/(1+ds/dr)` and tends
to one. All g-causal vectors are baseline causal
since `q≤1`. The edge is a g-null plane at s zero,
where the scalar ODE for that ray has the solution
s identically zero. This is a cone comparison,
not proof of hyperbolicity of an evolution law.

### 3. Pointwise budget versus the missing differential condition

In the longitudinal rest tetrad set
`n=(−exp(−θ),exp θ,0,0)`, the unit spatial
direction toward positive x. The bivector `u∧n`
has sr entry two. The [PP normalization](AMT-CHANNELS.md#from-fields-to-a-sample-and-back)
therefore fixes signed slip `V=K/(2α)` along n,
and the spatial rotational wedge vanishes. On a
compact r subinterval with f and its derivative
bounded, `|K|≤C₀ d` since `a′=d/√(1−2s)`
and `|B|=d²/(2+√(4+d²))`. For small d,
`e=d q/(1+q)≥d/3` when `q≥1/2`. Consequently

    |V|²/(α e) ≤ 3 C₀² d/(4 α³).

On a sufficiently small strip this is less than
one, leaving positive pointwise load for L if
background and rotational speed are taken zero
in this reverse test. This algebra does not
establish the potential equations.

For the spatial divergence projected into the
material rest planes the transverse terms vanish
and `n·∇_n n=0` by normalization. Thus zero
divergence requires

    n(K)=0,       equivalently K_r=exp(−2θ) K_s.

At `r=0`, `K_r=a′` and `K_s=−B′=d d′/√(4+d²)`.
The ratio of the proposed right side to the left
is exactly

    exp(−2θ) K_s/K_r = s² d′/√(4+d²).

It tends to zero: for `s<1/4`,
`|s² d′|=d |1−2s−s²/(1−2s)|≤2d`.
Hence the required equality fails on the loaded
side arbitrarily near the plane. For fixed symmetric
slots the two conservation equations determine both
derivatives of K, so an additive constant cannot
fix this and is anyway fixed by cold matching.
This tests the spatial rest projection, not a
substitution of spacetime divergence for it.

The construction is local in r, translationally
uniform transversely and deliberately specified.
It says nothing about finite total work, compact
data, creation of load from a completely cold
initial slice, or selection of a particle. The
front and tetrad transform jointly. Analytic
deduction after `cea9452`.
