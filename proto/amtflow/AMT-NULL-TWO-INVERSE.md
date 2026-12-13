# Is the second clock hidden on a tensor rate slice?

## Freeze AT239

For the original [two-clock action](AMT-NULL-TWO-CONE.md)
take the visible data to be F, the normalized first
axis and their first time derivatives on a bath slice,
with uniform exterior. Test whether both clock gradients
are determined near rest. Use actual gauge and scalar
equations, including the normal accelerations. Require
precise derivative and tail assumptions, control of
inverse losses, and a local versus whole-slice test.
Do not equate this visible set to PP without a dictionary.
Analytic only.

## Result · a whole-slice inverse but no local rate closure

For this OURS comparison the visible rates determine
both clock gradients on a sufficiently regular weak
whole slice. Yet even an open patch of the same data
does **not** determine its next field acceleration.
This distinguishes information recoverable in a
record from information needed by a local integrator.

### 1. An overdetermined estimate on compatible histories

Write `p=dφ,r=dχ`, `u=−p^♯/√(−p²)`, and let ∂
denote all four derivatives evaluated on the initial
bath slice. Fix h nonzero. Assume smooth solutions
near that slice with `p−dt,r−dt,F` in L⁶, their
first spacetime derivatives in L² and L³ there, and

    ‖(p−dt,r−dt,F)‖∞ + ‖∂(p,r,F)‖₃ ≤ d.

All norms are spatial and components use Euclidean
norms in this apparatus. The second bound is scale
invariant under spatial and temporal dilation of a
profile of gradients. For two such histories, write
δ for their difference. For d sufficiently small
depending on h,

    ‖∂δ(p,r)‖₂ + ‖δ(p,r)‖₆
        ≤ C_h (‖∂δu‖₂ + ‖∂δF‖₂).

Indeed use the exact [AT229 currents](AMT-NULL-TWO-CONE.md#1-action-and-accounting).
Replace the divergence of M in each clock equation
by minus that of N_F using the gauge equation. The
other wedge derivatives vanish against symmetric
Hessians. At rest the resulting two scalar principal
rows are just `3 S₀₀−tr S_sp` for the respective
clock Hessians S: N is fourth order in F. This
replacement uses the scalar reaction, not a pair
of externally prescribed clocks.

For clarity write `P=∂δp`, `Q=∂δr` (symmetric).
Freeze all coefficient matrices at the uniform bath,
but keep the differences of derivatives as unknowns.
The following list gives the constant rows controlled
by the data and the nonlinear error:

    P_μi                         from ∂u (spatial i),
    3P₀₀−tr P_sp, 3Q₀₀−tr Q_sp   from the two clock rows,
    h tr(Q_sp−P_sp), h(Q₀i−P₀i)  from gauge divergence.

The axis rows have leading sign minus. For the last
line the electric variation of G at rest is
`δE_F−h(δr_sp−δp_sp)` and the magnetic variation
is unchanged. Thus Gauss and Ampère give exactly
the displayed rows up to sign and measured derivatives
of F. No unmeasured time derivative of the first
axis scale was set to zero.

The sum of the L² row norms controls `‖(P,Q)‖₂`
with constant `C(1+1/|h|)`: first recover P by
symmetry and the scalar row, then the spatial trace
of Q and its mixed and temporal slots. Finally

    ‖Q_sp‖₂=‖tr Q_sp‖₂

by Plancherel since each nonzero spatial frequency
has Hessian direction `n⊗n`. This is where a
**whole** slice enters. There is no L² harmonic
remainder. It is not an instantaneous force law.

To quantify freezing, put `Z=(p,r,F)`. Each nonlinear
row has form `A(Z)∂Z` equal to zero or a measured
axis derivative. Subtracting two such rows leaves
an error relative to the bath matrix bounded in L² by

    sup ‖A′‖ (d ‖∂δZ‖₂ + ‖δZ‖₆ ‖∂Z_second‖₃)
      ≤ sup ‖A′‖ (1+C_S) d ‖∂δZ‖₂.

Here the supremum is on a fixed convex regular chart,
C_S is the spatial Sobolev constant and the L⁶
condition fixes the exterior mode. If the sum of
these error coefficients times the constant inverse
bound above is less than 1/2, absorption proves the
estimate. This gives uniqueness and stability on the
image of actual solutions, not existence for arbitrary
arrays. Equivalently use the constant left inverse
on the rows (the spatial Hessian multiplier is
`n⊗n` on the trace) to reconstruct from the measured
rows plus the nonlinear residual at a compatible
fixed point. No L² bound on the undifferentiated
state from the rate norms alone follows: undoing a
gradient loses one power at low spatial frequency.

### 2. Same visible patch, different next derivative

Set φ flat with rate one, χ rate one, and on an
open ball give χ the initial value

    f(x)=κ(x₁²−x₂²)/2

for small nonzero κ. Set original F zero there.
Then `g=∇f`, `Δf=0`, `b_G=0`, `D=−h g` on the
patch. This satisfies both divergences. Realize it
as compact smooth data by extending f with a cutoff
and extending D by the curl of a cut-off potential
for `−h g` on a larger ball. Such a potential exists
by the divergence identity there. Take magnetic F
zero everywhere and invert the electric constitutive
law for the initial E_F outside as well. The regular
time block gives a local smooth solution for these
data, with the required smallness by taking κ small
at fixed geometry. This is an inverse test, not a
spontaneous launch.

On the patch the clock equations reduce at that
instant to the pure pressures because the overlap
efforts and their first derivatives vanish at F zero.
Consequently `φ_tt=0` and

    χ_tt=−2 gᵀ(∇²f)g/(3+2|g|²).

This follows by contracting the second clock Hessian
with `−η⁻¹+2 r^♯⊗r^♯/(3+2r²)` using zero mixed
slots. The axis and its first derivative are those
of rest. Ampère gives `D_t=0`, and the electric
wedge derivative is zero since both rates are
spatially constant and `φ_tt=0`. Faraday gives
zero magnetic rate. Hence **F and its rate vanish
on the entire patch**, exactly as in undisturbed rest.

Differentiate once more. The overlap field effort
is cubic, so even its second derivatives vanish
there. The differentiated first pressure equation
gives `φ_ttt=0` because the spatial derivatives of
its initial rate and acceleration vanish there.
Also `b_G,t=curl(−h g)=0` and `D_tt=0` by the
curl equations. Thus

    ∂t² E_F=h ∇χ_tt.

This is nonzero for example at `x₁≠0,x₂=0` inside
the ball. A local rule from the visible data and
any number of their spatial derivatives would have
to predict the rest acceleration instead. This
does not imply superlight dynamics: the two full
local states differ already at release, in the
second gradient and the canonical displacement.

### 3. Recording and physical scope

With no visible rates, even flat compact χ rate
variations at zero field are invisible to the initial
axis and F. With rates and the stated whole-slice
conditions, a separate stored clock-gradient copy
is redundant for exact reconstruction. This does
not prescribe a minimal numerical encoding or a
stable local tensor-only evolution. The measurement
includes the normalized first axis explicitly; an
optical metric at zero load need not supply it.
The inverse and witness use the same specified
spacelike cut and bath under joint boosts. Neither
establishes PP's velocity lift, rotation or physical
admission. Analytic deduction after `42de1d7`.
