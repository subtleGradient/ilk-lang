# Can potential motion generate circulation in SC-1 + R1?

**Yes, locally, without a rotational kick.** A curved potential flow
with zero initial elastic strain generates enthalpy-weighted circulation
at first order in time. The actual lab momentum per label can generate
circulation at second order on the same launch. Starting instead from
exact uniform rest, a gradient force per label with zero direct loop
input generates both at cubic order. The mechanism in these examples
is shear stress, before appreciable relaxation heat.

There is **no universal Kelvin invariant of the form `∮H U♭`** for
a smooth isotropic proper-state scalar H nonzero at rest, even on
locally virgin unstrained launches. This is not a classification of
derivative, history or extra-field invariants. The calculation predicts
material circulation, not PP slip, a vortex core or lasting rotation.

## Freeze K · 2026-12-12

Use [R1](SC1-RELAX.md) for both masses, smooth compatible labels,
finite positive relaxation time. Derive material-loop balances for
ordinary velocity, specific enthalpy times four-velocity and actual
lab momentum per label, separating equal-lab-time and proper-time
transport. Test the barotropic limit and the role of carried heat.

Seek signed unforced production from initially potential motion:
normal flow on a varying-curvature tube, distinguishing reference
lab labels from zero proper strain, relaxed memory from a virgin
metric. Test both first and second time jets if momentum and
enthalpy disagree. Separately try a gradient drive from exact cold
rest with zero direct loop input. Check the stress, inertia and curl
coefficients independently at rational data. No slip identification,
no planted swirl, no simulation or survival inference.

## 1. Three moving-loop balances

Use [SC-1 + R1 state and rates](SC1-RELAX.md#2-state-and-algebraic-rates)
and its [conserved stress](SC1-RELAX.md#3-a-conserved-current-not-just-a-heat-counter),
in flat space with `c=1`, `−+++`. Write `U=Γ(1,v)`, `s` for proper
label density, `n=sΓ` for lab density, `Δ=I+U⊗U♭` for rest projection.
Here h denotes specific enthalpy, **not** the label Gram matrix:

    μ=αs²,   Φ=(tr B−3)/2,   b=s²/2+μΦ,    e=(m+χ)s+b,
    h=(e+b)/s=m+χ+s+2αsΦ,    w=h_rest=m+1,    m=1/2 or 1,
    T=sh U⊗U + b g⁻¹ + π,    π U♭=0,   π_rest=−μ dev B.

In rest axes with spatial label gradient P and natural metric γ,
`B=s^(2/3) P⁻¹ γ⁻¹ P⁻ᵀ`. Shear pressure is compression-positive.
Take `∂_μ T^μν=F^ν`, `U·F=0` for a purely mechanical drive. R1
keeps the dissipated power `s Uχ=μ tr[(dev B)²]/(2τ)` as heat.

**Fluid canonical one-form.** Put `p=h U♭`, `Ω=dp`. Project momentum
orthogonal to U and use `dh−db/s=dχ+αs dΦ`. With the output index
lowered,

    i_U Ω = h a♭ + Δ dh
          = Δ[dχ+αs dΦ+(F♭−div π)/s] =: J.

Here `a=∇_U U`; `div π` includes the time derivative of the boosted
shear momentum. By Cartan's formula the exact differential integrates
to zero on a closed loop. For the same initial material loop,

    d/dλ ∮_{flow of U} p = ∮ J,                     (proper-time flow)
    d/dt ∮_{C(t)} h Γ v·dx = ∮_{C(t)} J_i dxⁱ/Γ.   (lab slices)

The first family generally leaves equal-lab-time slices. The second
uses the generator `U/Γ`, including the factor inside the integral.
Equivalently the spatial two-form evolves by `∂t+Lie_v` with source
`d_space(J_space/Γ)`. A loop integral measures its flux, not simply
the ordinary curl multiplied by a scalar.

**Actual momentum per label.** Define

    M_i=T⁰ⁱ/n=hΓv_i+π⁰ⁱ/n,     R^j_i=πʲⁱ−vʲπ⁰ⁱ.

Using `∂t n+div(nv)=0`, the lab momentum equation and loop transport
give, with `D_t=∂t+v·∇`,

    n D_t M_i = Fⁱ−∂i b−∂j R^j_i,
    d/dt ∮ M_i dxⁱ = ∮ [(Fⁱ−∂i b−∂j R^j_i)/n + M_j ∂i vʲ] dxⁱ.

**Ordinary velocity** obeys `d/dt ∮v·dx=∮D_t v·dx` since the
stretching term is an exact gradient. Neither it nor M can simply
replace p in the fluid theorem.

**Controls.** With `α=0`, constant χ and no force, `J=0` and the
usual relativistic barotropic Kelvin theorem holds. With advected
nonuniform χ in that fluid, `J=dχ`: proper-time circulation still
has zero source but `d(1/Γ)∧dχ` can source lab circulation. Even at
instantaneous rest with relaxed shape, nonparallel χ and s gradients
give `curl ∂t v=∇χ×∇s/h²` whereas `∂t(hΓv)=−∇s` has zero curl.
For example take positive s varying in x, `ψ¹=∫s dx`, the other
labels unchanged, matched γ, and nonnegative χ varying in y. This
is prepared heat. In R1 generally `Uχ≠0`, and even `Δdχ` need not
be exact. None of the launches below uses an initial heat gradient.

## 2. Unforced launch with zero proper elastic strain

Let d be signed distance to a smooth surface in a regular tube,
`N=∇d`, `K=∇N`, `κ=tr K`, `G=k₁k₂` for the two tangential
eigenvalues. Then `KN=0`, `div K=∇κ`, `∂_N κ=−tr K²`. Launch

    v=V N,   0<|V|<1 constant on the test patch,
    s=1,   B=I,   χ=0,   F=0.

Initially `v`, `hΓv` and M are gradients. Even a speed envelope
`V(d)` gives exact spatial one-forms here. No azimuthal flow is
prescribed. The spatial pullback of Ω is zero; on the plateau its
time-space part below is normal too, so the initial rest-projected
vorticity vanishes.

There are two compatible preparations:

* **Relaxed, general surface.** Take a smooth speed envelope inside
  a tubular neighborhood, zero outside. Solve `det ∇ψ=Γ` by taking
  `ψ¹=x+∫_{−∞}^x(Γ(ξ,y,z)−1)dξ`, `ψ²=y,ψ³=z`; set
  `ψ_t=−(∇ψ)v`. Thus the label Gram matrix
  `H=∇ψ(I−vvᵀ)∇ψᵀ` has determinant one. Set `γ=H⁻¹` initially.
  This is a smooth unimodular matched memory, allowed by R1, not
  necessarily a flat virgin body metric. The labels may retain a
  shift downstream. Elastic energy and motion outside the tube
  are at baseline. No earlier history producing this memory is claimed.
* **Virgin, local.** Extrude a plane curve whose signed curvature
  k varies with arc length l. Choose signs so the spatial line element
  is `dd²+(1+kd)² dl²+dz²`. On the constant-speed patch construct
  labels by offsetting a second unit-speed curve of curvature `k/Γ`
  by distance `Γd`, keeping z. Its Euclidean pullback is
  `Γ² dd²+(1+kd)² dl²+dz²`, exactly `I+Γ²vvᵀ` in Cartesian axes.
  Thus `H=I` and `γ=I` works with no stored memory. This construction
  is local before focal points; it suffices for a small loop. It has
  `G=0` and is not the second-order torus example below.

The results are local time jets of smooth intact evolution. One can
take analytic surface and launch data on the patch: at this rest
shape the [frozen acoustic modes](SC1-TANGENT.md) are strictly
subluminal for both masses, so the lab slice is noncharacteristic.
The label accelerations and advected memory rates can be solved for
locally (analytic Cauchy problem). No continuation through a caustic,
shock or failure of the constitutive domain is needed.

### First derivative: ordinary and enthalpy circulation

Initially `D_t M=0` because b is uniform and π vanishes throughout
the patch. Also `v·∇N=0`. Write `D_t v=A N`; the tangential equation
is homogeneous with invertible time inertia. In comoving orthonormal
axes the projected symmetric velocity gradient divided by Γ is

    Z=V K + Γ² V A N⊗N.

The second term comes from the time derivative in the boosted normal
direction. Equivalently differentiate `H` using
`D_t ∇ψ=−∇ψ ∇v`. At isotropy, `D_t γ=0`, `D_t χ=0`,
`D_t B=2 dev Z`, `D_t s=D_t h=D_t b=−tr Z`, and the rate of
proper shear stress is `π′=−2α dev Z`. The normal boost gives
`D_t(π⁰ⁱ/n)=Γ V π′_NN N_i` there. Consequently

    0 = (D_t M)_N / Γ = w Γ² A − V tr Z + V π′_NN,
    Γ² A = L κ,    L=(1−2α/3)V²/[w−(1+4α/3)V²],
    π′_NN = (2αV/3)(1−2L)κ.

For a loop inside the plateau let `I(f)=∮ f N·dx=∫ df∧dd`
(here `dd` denotes the differential of the distance). Choose a
small oriented tangential-normal rectangle where `∂_tangent κ≠0`.
At launch the stretching terms vanish since speed is constant. Thus

    (∮v·dx)′     = (L/Γ²) I(κ),
    (∮hΓv·dx)′   = −(2αΓ V²/3)(1−2L) I(κ),
    (∮M·dx)′     = 0.

For `V=3/5` the first two signs are opposite for both masses.
The enthalpy source vanishes in the fluid limit and at the exceptional
`3V²=w`. There is no linear-in-amplitude swirl here. The shear
**rate** has already changed the boost momentum before the shear
stress itself is nonzero. Heat production starts at order `t²`,
so it cannot explain the first derivative.

**No scalar reweighting fixes this class.** For a smooth isotropic
proper-state scalar W nonzero at the unstrained state, its first
variation there is `W_s D_t s`: trace-free shape has no linear
scalar invariant, memory and heat rates vanish. The same loop test
for `WΓv` requires

    W_s/W = L/[V²(1+L)] = (1−2α/3)/(w−2α V²).

This varies with V for nonzero α at identical proper state. The
proper-time loop derivative initially differs only by constant Γ
on this patch, so the contradiction holds there as well. This
argument includes the virgin cylinder. It does not exclude weights
depending on a preferred observer, gradients or past trajectory.

### Second derivative: momentum per label

On the same plateau `∂t M=0` identically at launch, so differentiating
the lab loop law gives, modulo gradients,

    (∮M·dx)″ = −Γ⁻¹ ∮ div R′ ·dx.

Indeed the initial loop integrand is zero, `∇b=0`, n is constant,
and `M_j ∂i(∂t vʲ)` is a constant multiple of `∂i A`. For the
block-diagonal π′ the boosted normal stress is `Γ² π′_NN`; the
subtraction `vʲπ⁰ⁱ` removes precisely its excess. Thus in lab
spatial axes `R′=−2α V dev(K+L κ N⊗N)`. The divergence of K and
the trace subtraction are gradients, whereas

    div(κ N⊗N)=(κ²−tr K²)N=2G N,
    (∮M·dx)″ = (4α V L/Γ) I(G).

Take a torus of major radius 4 and minor radius 1. On the surface
`k₁=1`, `k₂=cos θ/(4+cos θ)` for outward normal. At `θ=π/2`
the unit meridional derivatives of κ and G are both `−1/4`.
Hence the second derivative is nonzero on a sufficiently small
rectangle. Reversing V flips this coefficient but leaves the
first enthalpy coefficient unchanged. A plane, sphere or cylinder
with constant curvatures along its parallel surfaces misses both
tests. The torus specifies a **wavefront geometry**, not circulation
around its axis or a hole in the material.

**Reference-label trap.** If instead `ψ=X`, `γ=I`, `ψ_t=−v` on
the initial lab slice, then `n=1`, `s=1/Γ`, and B has normal and
tangential values `s^(2/3)Γ²` and `s^(2/3)`. This globally simple
choice with a tubular speed envelope is potential for all three
loop tests but already strained. On the plateau the reduced normal
minus tangential pressure is `−μs^(2/3)(Γ²−1)`. It gives
`(∮M·dx)′=μs^(2/3)(Γ²−1) I(κ)` even without prepared memory.
It would be incorrect to call this a zero-strain start.

## 3. Gradient drive from exact virgin rest

For a launch with no prior velocity, strain, heat or memory offset,
start `ψ=X`, `ψ_t=0`, `γ=I`, `χ=0` and impose lab force
`F_space=n w V(X)` with `V=∇φ`, `F⁰=v·F_space`. Here V is an
acceleration field. This is a force **per label** with exactly zero
direct M circulation input on every loop. With no drive at all
uniform rest stays at rest. A general imposed force can of course
inject circulation directly; even a gradient force per volume need
not remain a gradient after division by n.

Let `H=∇V`, `d=div V` in this section. For constant-in-time driving
near onset, `v=tV+O(t³)`, `ψ=X−t²V/2+O(t⁴)`. Thus

    n=1−t²d/2+O(t⁴),     s=1−t²(d+|V|²)/2+O(t⁴),
    B=I+t² dev(H+V⊗V)+O(t³),    π₂=−α dev(H+V⊗V).

Here `π₂` is the spatial stress coefficient of `t²`; γ first
changes at order three and χ at order five. The `V⊗V` term is
required by the Lorentzian Gram matrix. In the M loop law the
pressure and stretching terms through order two integrate to zero,
and `div H=∇d`. The only non-gradient from `−div π₂` is `α d V`.
Since `M−hΓv=t³π₂ V+O(t⁴)`, the resulting curls at fixed X are

    curl M     = (αt³/3) ∇d × V + O(t⁴),
    curl(hΓv)  = (2αt³/3) ∇|V|² × V + O(t⁴),
    w curl v   = t³[½∇d + (2α/3−m/2)∇|V|²] × V + O(t⁴).

For the second line use `HV=∇|V|²/2`; for the third use
`hΓ=w+t²(m|V|²−d)/2+O(t³)`. The loop displacement is order two,
so integrating these leading curls on the initial oriented patch
gives the same leading circulation on its moving image.

**Signed local test.** Take `φ=x+xy+y³/6` near the origin, smoothly
cut off outside a larger ball. There `V=e_x`, `∇d=e_y` and
`∇|V|²=2e_y`. The respective z-curl coefficients of `t³` are
`−α/3`, `−4α/3`, `(m−1/2−4α/3)/w`. In particular ordinary curl
has opposite signs in 1a and 1b while both weighted curls agree
in sign. A sufficiently short drive therefore leaves nonzero loop
circulation at release. In fact at an abrupt removal without impulse,
the M-loop derivative is continuous: its only explicit force term
integrates to zero and all remaining terms depend on the continuous
state and its spatial derivatives. Its leading nonzero sign therefore
persists briefly in free evolution. A smooth brief switch-off can
also retain nonzero circulation. This is driven creation with no direct M-loop torque,
not the unforced theorem of §2. The coefficients do not establish
persistence after release or a net angular momentum of the medium.

## Replay · freeze `d786e7f`

```sh
tools/ilk-remote --lane amt-work --no-merge cake -- nice -n 15 python3 -B -O proto/amtflow/shatter/ast_kelvin_check.py -v
```

2026-12-12 · cake · [rational checks](shatter/ast_kelvin_check.py).
**3/3** initially, **4/4** with the scalar-weight and identity-label
controls. Direct boosted label-stress derivatives solve for the
initial acceleration; torus divergence uses parallel curvatures;
the driven check uses the full lab momentum flux at order two
instead of the reduced loop law. These are local analytic tests,
not evidence of a localized survivor or an AST transfer channel.
