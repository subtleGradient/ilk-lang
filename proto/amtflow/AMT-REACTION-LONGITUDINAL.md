# Does threshold tension admit a compact relativistic longitudinal branch?

## Freeze AT158

After [AT157](AMT-RECOIL-REACTION.md) choose OURS
`R=−λDη` with no hyperelastic term, A zero, η-raised
stress and Levi-Civita connection of the PP metric.
Derive exact moving-frame equations and test λ below,
at and above one. At threshold require reciprocal
flat work if available, the loaded cone, regular vacuum
variables, and a compact radial shell with a longitudinal
gradient lift. Check whether the axis equals that velocity
and what independent state is required. No discovery run.

## Result · a regular compact longitudinal comparison at threshold

Exactly canceling the initial pressure slope permits smooth
compact load data, a symmetric conserved work current and
sublight propagation on a weak loaded interval. The new
sound speed **vanishes** at zero load. This is an explicit
change in physics, not a recovery of PP's light-speed
longitudinal dynamics. It shows why [AT157's tension cost](AMT-RECOIL-REACTION.md)
matters. The construction gives neither a cold mechanical
source nor a transverse sector.

### 1. Exact geometric reduction

Work in Minkowski coordinates with baseline light speed one,
divide stresses by `P_c`, and use [the PP axis convention](AMT-CHANNELS.md#from-fields-to-a-sample-and-back).
Write `D=1−q`, `P=η+u⊗u` as a contravariant projector
and lower with η unless specified. In the skew-free sector
take the Levi-Civita connection of

    S=−q u♭⊗u♭+q⁻¹ P_lower.

This is the torsion-free choice when A vanishes identically.
**OURS:** add a symmetric tensor `−λ D η` to the raised
deviation in the conservation equation, not to S. It has
zero null contraction, density λD and tension λD at rest.
Here λ is a constant, not a Clebsch coordinate. Require

    ∇^S_μ J^μν=0,    J=(1+λ)D u⊗u + (D/q−λD) P.

Assume `λ≥0`. With S-unit velocity `U=u/√q` and
S-spatial inverse `qP`, the corresponding density, pressure
and enthalpy are

    E=q(1+λ)D,       p=D/q²−λD/q,      H=E+p.

Let a dot denote `u·∂`, `θ=∂·u`, `a_u=∇^η_u u`
and a prime differentiation in D. The volume ratio of
S to η is `1/q`, so

    div_S U=q^(−1/2)(θ−(3/2) dot(log q)).

The S-lowered acceleration is the contraction of U into
`d(√q u♭)` since `U♭_S=√q u♭`. It is
`a_u♭+(1/2)P_mixed d log q`. Thus the energy and spatial
projections of the **actual metric divergence** give

    A dot D + H θ=0,       H a_u + C P dD=0,
    A=E′+3H/(2q),          C=p′−H/(2q).

Here A denotes a scalar coefficient, not the absent skew.
Omitting the connection terms would change the first
nonzero restoring force at threshold.

### 2. Flat work and the slope test

One has `A+C=H′+H/q`. Hence there is an exact flat
work current

    T=ε u⊗u+π P,     ε(0)=π(0)=0,
    ε′=A/q,    π′=C/q,    ε+π=H/q.

Indeed `∂μ T^μν=0` is the same pair of projected equations
divided by q. The energy flux equals momentum density,
the spatial stress is symmetric and the flat orbital
angular current is conserved. The work per proper
compression is `dot ε=−(ε+π)θ`. This is a derived
conservation identity, not a second independently stored
stress. The added tension alone is not conserved: even
its flat divergence contains `−λ∂^ν D`.

At positive D the rest-frame compressive speed squared
is `C/A` by linearizing the two projections in a rest
tetrad; transverse velocity perturbations are advected.
At cold approach `A→1+λ`, `C→1−λ`, `H/D→2`.
Above one the small loaded sound speed is imaginary.
Below one it has a positive limit, but pressure is linear
in D and the rest acceleration involves `∇D/D`. The
regular vacuum construction below does not apply there.
In particular for locally bounded acceleration and expansion
the equations below threshold give `|∂D|≤const D`
near vacuum in a bounded frame, precluding a nontrivial
smooth transition across a finite spatial interval.

### 3. Threshold cone and a regular chart

At λ one,

    E=2qD,     p=D²/q²,      H=2qD+D²/q²,
    A=2−D+3D²/(2q³),        C=D[(2−D/2)/q³−1].

On `0<D≤1/8`, `A≥15/8`, `0<C≤(2(8/7)³−1)D`,
so `0<C/A<q²`. In particular `C/A=D/2+O(D²)`.
These are exact cone inequalities, not an extrapolation
of the expansion to a strong core. The S-light speed is
q in the material frame. The acoustic and advection cones
therefore fit inside it and the baseline cone under joint
boosts, without multiplying coordinate speeds by another
time-dilation factor.

Use the scalar variable

    z(D)=∫₀ᴰ √(A C)/H dD,       c_s=√(C/A).

Here the integral denotes its convergent improper limit.
Since `A,C/D,H/D` are positive analytic near zero,
`z=√(2D)+O(D^(3/2))` and `c_s=z/2+O(z³)`.
They are odd smooth functions of the signed coordinate
√D around zero. Invert locally and extend `c_s(z)` oddly
for the local existence argument. On the nonnegative
branch the equations become

    dot z+c_s θ=0,      a_u+c_s P dz=0.

The time matrix in a rest tetrad is identity in the
scalar and three velocity-tangent components; the spatial
off-diagonal blocks are the mutually transposed `c_s n`
and `c_s nᵀ`. Equivalently contract the tangent equation
with a basis of variations of the unit velocity: its
diagonal block is the positive tangent Gram matrix times
u, and the cross blocks are the same basis vectors times
`c_s`. Any future time orientation with positive contraction
on u and timelike baseline conormal gives a positive
time matrix. Thus the regular extension is symmetric
hyperbolic also at z zero. The zero scalar is preserved
along its material trajectory by uniqueness for
`dot z=−(c_s/z) θ z` with the smooth quotient extended
at zero. The extension does not clip any physical value.

### 4. Compact control and identification costs

Choose initially a nonnegative smooth small radial bump z
inside an annulus separated from the spatial origin, u at
bath rest everywhere. The smooth symmetric system admits
a short-time unique smooth solution, for instance by
local Sobolev existence with index greater than `5/2`
and higher regularity propagated. Choose the initial
maximum strictly inside the cone range. By continuity
the stated bounds persist on a nonzero interval. Symmetry
keeps the flow radial; along each cold trajectory z stays
zero and `a_u=0`, so the initially resting exterior and
inner ball stay cold. This is a prepared diagnostic shell
of **load**, not a cavity, a particle or a test of
spontaneous creation. Zero everywhere stays zero.

For a rest-gradient interpretation let `u=γ(1,v e_r)`
and `N=γ(v,e_r)` in radial coordinates. Put V and the
rotational velocity zero and choose the longitudinal
covector `√D N♭`. It has the correct spatial norm and
is the rest projection of `dh` if

    (∂r+v ∂t) h = √D/γ.

This is locally solvable along its nonvanishing radial
characteristics. For a global radial lift on a short slab,
extend the smooth solution to both signs of time about
release. On the finite radial interval covering the
annulus, `v(0,r)=0` and `|v(t,r)|≤K|t|`, so shrinking
the target time interval by the corresponding exponential
factor keeps all radial characteristics inside the extension.
Integrate from the cold inner ball with constant boundary
value; extend radially constant on both cold sides where
v vanishes. This is a diagnostic lift, not an instantaneous
evolution by spatial integration. On a flat laboratory
slice a radial covector is also an ordinary spatial
gradient, but its laboratory norm is not the rest norm.

Initially the metric axis is stationary while this internal
longitudinal speed is nonzero. The two are **not** identified.
Choosing the inward instead of outward gradient gives the
same D; no tensor inference selects that sign. The metric
fixes u at loaded points and D fixes z on this branch.
At D zero continuation of the axis as freely moving with
zero acceleration is extra information not supplied by the
metric. The inertial rest exterior is a specified choice.
The work density starts at `2D`, not PP's D, and the
acoustic cone collapses at zero instead of carrying a
cold light wave. These costs and the missing skew coupling
block admission. Analytic deduction after `3c2a50e`.
