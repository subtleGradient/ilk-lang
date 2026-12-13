# Can the weak and smooth laws meet on a launch that actually steepens?

## Freeze CJ3

Use [CJ2](AST-CUBIC-BV.md) at fixed law on the axial line. Seek
a strictly convex companion energy on the enlarged balance system
giving weak–strong agreement. Test a compact axial velocity pulse
from a short mechanical launch, small total variation and narrow
width. Predict smooth breakdown within the existence horizon of
the BV solution by characteristic crossing, controlling the other
family by displacement and the memory gradient by transverse
transport. Require vanishing work, actual positive τ, exact heat
budget and no hidden high derivative smallness. No inference of
weak–weak uniqueness, 3D continuation or shock structure past onset.

## Result · the two intervals overlap, and the weak one extends further

For each fixed law and fixed positive finite horizon H there are
smooth compact axial launches whose smooth solution fails before H
while a small-BV continuation of the proposed law exists through H.
It agrees with the classical solution on every smooth prefix. All
energies and work here are per unit transverse area in the rest
frame of the far material. The construction uses [CJ2](AST-CUBIC-BV.md)
and shares its scope and dependence on the new shock assumption.

### 1. A convex companion, not a new physical energy

Write Y for the **conserved** CJ2 variables, `F(Y)` their flux
and `S(Y)` their source. In the notation there, `w=m+1`. Put

    b=−χ+(χ²+l²+|U|²)/2,
    η=E−wn+1/2 + n b + (|Π|²+|D|²)/2,
    q=J−wnv + nv b − Π·D.

Here η denotes a mathematical entropy, not the metric. In the
homogeneous system χ,l,U are advected and the last two rows are
linear waves. Hence `η_Y F_Y=q_Y` for all nearby states, even
before imposing the field constraint. In primitive perturbations
about cold rest its quadratic part is

    (s−1)²/2 + w v²/2 + α Φ₂
       + (χ²+l²+|U|²+|Π|²+|D|²)/2,

where `Φ₂≥0` is the quadratic part of the unimodular shape energy.
The interaction is higher order. The linear part vanishes, so the
positive quadratic form transfers through the invertible primitive
map to the conserved variables. Shrink to a convex neighbourhood
with uniformly positive Hessian. The coefficients in b are a proof
choice in normalized units, not extra stress or stored heat.

On the CJ2 solution `∂tη+∂x q≤η_Y S`. Indeed the diffuse chain
rule gives equality, and on material shocks only the b current
can supply a defect. With downstream orientation `j>0`, l and U
agree across the front and the defect is
`j[χ](−1+(χ₁+χ₂)/2)≤0`. Contacts have zero through-flux and
the light components conserve their quadratic wave energy. This
also follows directly by including η in the random-choice test.

For a smooth comparison Z subtract its equation and the pairing
of the difference with `η_Y(Z)`. The relative density
`η(Y)−η(Z)−η_Y(Z)(Y−Z)` bounds `|Y−Z|²` below. Its integrated
time derivative is at most `C(1+‖Z_x‖∞)∫|Y−Z|²`: the flux
remainder paired with `∂x η_Y(Z)` is quadratic, and so is

    (η_Y(Y)−η_Y(Z)) S(Y) − (Y−Z)ᵀ η_YY(Z) S(Z).

The constant uses smooth state functions on the fixed neighbourhood.
Compact support removes boundary flux. Gronwall therefore gives
agreement for matching data on each smooth prefix. No derivative
of the BV solution enters this bound. Since the BV solution stays
in a smaller neighbourhood, the matching smooth flow cannot
leave by amplitude first.

### 2. A small-variation launch

Fix H and denote `ν=1/τ`. Choose a fixed smooth compact f with
`f(1)−f(−1)>0` and zero integral (for example a sine on this
interval with an even smooth cutoff). Use width `d=ε/K`, K
large but fixed below. In scaled coordinates `(t/d,x/d)` apply
the longitudinal spatial force `−ε w f(x/d)` times a normalized
smooth bump in scaled time supported in `(−h,0)` with fixed short
h. Physical spatial force is this divided by d, and `f⁰=v f_sp`.
It is a potential force since the spatial integral vanishes. Start
at cold rest. As in [the scaled launch](AST-CUBIC-FIXED-SHOCK.md#2-a-uniform-launch-from-zero-fields),
the material equations have rate dν and the wave source gains d².
At release the support length is `O(d)` and in the [CR3 label
variables](AST-CUBIC-STEEPEN.md#1-system-and-launch)

    r=ε f(x/d)+O(hε+ε²),       p=O(hε+ε²),
    ‖z‖∞+TV(z)=O_h(dν ε),      z=(l,χ).

These estimates follow by integrating the momentum impulse on the
fixed scaled slab, using `J=−wr+O(|p,r,z|²)` and `p_t=r_x`.
They hold also for fixed first derivatives in scaled space.
The field data in scaled C² cost `O_h(d² ε³)`, so even physical
Π and D have variation `O_h(d ε³)`. The smooth launch therefore
has `TV(Y)≤C_h ε` in the actual balance variables, uniformly for
`K≥1` and small ε. Integrated absolute mechanical power is
`O_h(d ε²)` by the support and velocity bounds. No external
forcing remains after release.

CJ2 now applies through H for ε sufficiently small. In particular
on every smooth prefix, agreement gives

    TV(Y)+‖Y−Y_rest‖∞ ≤ C_H ε.

Here and below constants can depend on h, law and H, not K.
Total relative energy is `O_H(d ε²)` and controls `∫p²` by
[local coercivity](AST-CUBIC-APERTURE.md#1-a-pointwise-flux-certificate)
since `p=n−1` in these label variables. In particular the
displacement ξ with `ξ_x=p` and zero value at the far left has
`‖ξ‖∞≤C_H ε√d` by finite propagation, Cauchy–Schwarz and
the support length `O(d+H)`. Here p is a label derivative,
not the normal stress used in §1.

### 3. Crossing without an assumed slope bound

Let `0≤t≤T≤H` on a smooth prefix. The log memory and heat obey
the same transport equation as in CR3. Its absolute differentiated
source has integrated mass at most `C_H ν ε T`. Therefore

    sup ‖z‖∞ + ∫₀ᵀ |z_x(t,X(t))| dt ≤ C_H ν ε (d+T)

along any right acoustic ray X. This is the [transverse crossing
estimate](AST-CUBIC-STEEPEN.md#2-bounds-that-do-not-require-a-uniform-pointwise-slope)
on the line: every material trajectory crosses the ray at most
once with a fixed speed gap. There is no periodic copy count.

Use the same frozen Riemann coordinates `R_±=r∓cp+O_H(ε²)`.
Their derivative along their own acoustic rays contains bounded
coefficients times `z_x`, `O_H(νε)` rate terms and `O_H(ε²)`
field errors. Indeed Π,D are `O_H(ε)` by BV; the frozen
coordinates vanish at `p=r=0` for every U and z, while the
explicit field force in the rate equation is at least quadratic
in material deviations. Thus the change in `R₊` is at most
`C_H[ν ε(d+T)+ε² T]`. The right speed is

    c+g₊ R₊+g₋ R₋+O_H(ε²+ν ε(d+T)),      g₊<0

by [CR3 §4](AST-CUBIC-STEEPEN.md#4-characteristic-crossing).
The opposite coordinate integrates to `O_H(ε√d+ε² T)` along
the ray since `dξ/dt=r+X′p=R₋+O_H(ε²)`. Consequently

    X(T;x)=x+cT+g₊ T R₊(0,x)
             +O_H(ε√d + ε²(T+T²) + ν ε T(d+T)).

Take h sufficiently short that the initial `R₊` difference
between d and −d exceeds `b₀ ε` for fixed `b₀>0`. Choose a
constant `C₀>2/(|g₊|b₀)`, and take `T=C₀/K<H`.
The initial spacing `2d` plus the leading speed difference times
T is negative by a fixed multiple of `ε/K`. Choose K large
enough for the `ν ε T²` error to use less than half that margin.
Then send ε sufficiently small at **fixed K** for the remaining
errors, including `ε√d`, to fit. The rays cannot reverse order
in a classical solution. Hence smooth continuation fails by T,
strictly before the BV horizon. A bounded first derivative
would permit classical restart in the same hyperbolic domain,
so this is not a mere failure of the initial amplitude test.

### 4. What has been continued?

The BV solution is defined from the same smooth release data
through H, with exact conserved label, stress and memory balances
and nonnegative extra heat in the proposed sense. It matches the
smooth solution up to its classical endpoint and has a continuous
L¹ trace there. The result does not prove how many shocks form,
where the first singular heat is deposited, or uniqueness after
the classical endpoint. The disturbance is compact along one
axis, not a compact 3D particle. No surface law for opening or
recontact, numerical bypass or physical release follows. Analytic
deduction after `9db11bf`.
