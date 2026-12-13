# Can a reversible skew field shift the relaxed elastic shape?

## Freeze AT44

Test an escape from [AT42](AMT-ENTROPY-AVERAGE.md): let the skew
energy enter the conjugate force for relaxation. For a regular
isotropic local energy quadratic in the skew pair with arbitrary
shape-dependent coefficients, test whether a nonzero trace-free
force is possible at identity and unit entropy density. Require
baseline causality for both signs of homogeneous small anisotropy
on zero-field backgrounds and both polarizations. Include parity
mixing and distinguish the fixed η bound from a moving optical
metric. Check the analogous density slope and conditions for
persistence of the unshifted minimum. Analytic only.

## Result · cold causality removes the quadratic shape force at reference density

If the two cold curl polarizations already travel at the baseline
speed, a smooth reversible shape coupling of this type cannot
move the relaxation minimum at `n=1` for weak fields. This
conclusion is local in density. A mixed density and shape term
can shift the minimum off that slice even while passing the
tested zero-field speed bound.

### 1. The probe and normalization

Use [AT36's rest tetrad](AMT-ENTROPY-CURRENT.md) and `C=log B`
for the symmetric trace-free coordinate of elastic shape. At zero
skew assume the principal transverse block is the [canonical curl
pair](AMT-OPTICAL-HESSIAN.md) with smooth positive quadratic
energy W in polar d and axial b. Assume no terms linear in the
pair, no principal derivative mixing with other fields there,
and no preferred spatial axis besides the shape. Require speeds
in `[−1,1]` on an open neighbourhood of `n=1,C=0`, both signs
of C, with equality in magnitude for both polarizations and both
signs at the reference. This is a necessary frozen test, not a
support proof for the coupled system. A joint boost transports
the entire bath and the η cone.

Allow proper rotations without assuming parity. At the reference
the Hessian is a positive two-by-two matrix K tensored with spatial
identity. The curl speeds are `±√det K`, so `det K=1`. The
constant change from normalized amplitudes to original ones by
`K^(−1/2)` preserves the bracket because any two-by-two matrix
of determinant one preserves the alternating form. Use d,b for
these normalized variables below. This is an invertible test of
vanishing derivatives, not an identification of mixed fields
with the original PP entries.

### 2. Null probes force the whole shape derivative to vanish

At n one the most general first shape variation in direction C is

    2 δW = A d·C d + 2P d·C b + D b·C b.

These are the only isotropic contractions: a symmetric trace-free
matrix kills the trace and antisymmetric parts of each dyad.
The middle term includes the parity-odd possibility.

Fix any unit normal l. On transverse vectors let J be the symmetric
curl speed matrix from [AT24](AMT-OPTICAL-COMMON.md#2-why-one-unmixed-row-suffices),
so J² is identity. For the positive restricted Hessian M the
speed matrix is similar to `M^(1/2) J M^(1/2)`. Bounding both
signs of its spectrum by one is equivalent to

    M⁻¹−J ≥ 0,       M⁻¹+J ≥ 0.

At the reference `M=I`. Each unit-speed eigenspace is the kernel
of one inequality. Differentiating that quadratic form on a
fixed kernel vector in **both** shape directions gives
`δW=0` there because `δ(M⁻¹)=−δM`. No choice of basis at a
multiple eigenvalue is needed. The relevant vectors have unit
d perpendicular to l and `b=±l×d`. In the frame `(d,l×d,l)`
the condition is

    A C₁₁ ± 2P C₁₂ + D C₂₂ = 0.

All three entries are independently variable in a trace-free
matrix; `C₃₃` absorbs the trace. Thus `A=P=D=0`. A single
nonzero coefficient produces a violating sign for some anisotropic
background, however small. This sharpens the [onset test](AST-ONSET.md)
for this particular thermodynamic force. If a physical optical
metric also changes, the comparison is against its own null form;
the argument still applies if η is an independent upper bound.

For a density derivative replace C by the spatial identity in
the three contractions. Only `A+D=0` is required, equivalently
the first derivative of the isotropic speed vanishes. The
impedance and parity mixing can still vary to first order. This
explains why [AT43's zero-slope exception](AMT-ENTROPY-PULSE.md)
cannot simply be dropped when both density signs are allowed.

### 3. Consequence for relaxation and a countercontrol

Take the shape energy `α n²(tr exp C−3)/2+W`. Suppose zero
production requires stationarity in C at fixed n,d,b with a
strictly dissipative mobility on all five shape directions.
At n one the gradient at C zero vanishes for **every** pair by
quadraticity and §2. The mechanical Hessian there is `α/2`
times the trace-free Frobenius metric. The W correction to this
Hessian is bounded by a constant times `|d|²+|b|²`. Thus for
weak enough fields the identity remains the unique stationary
shape near identity by strict local convexity. This does not
rule out other remote minima or quartic skew energies.

There is a real distinction between one reference density and
a whole interval. If every isotropic density in an interval
saturates both speeds, repeat §2 at each density to get the same
zero force there. Otherwise put `h=n−1` and take the comparison

    W=(d·L d+b·L b)/2,      L=I−(h²+tr C²)I+h C.

Near reference L is positive and `L≤I`, since
`|h| ‖C‖op ≤ (h²+tr C²)/2`. Every transverse Hessian is then
positive and bounded by identity, hence passes both speed
inequalities on zero-field backgrounds. At C zero its shape
force gradient is `h dev(d⊗d+b⊗b)/2`, nonzero for nonzero h
and a nonzero pair. The nearby stationary shape has leading
term `−h dev(d⊗d+b⊗b)/(α n²)` at fixed h as the pair tends
to zero. This is an illustrative energy, not a proposed fitted
law. It needs a moving work current and a finite-field signal
test before it could count as a causal escape.

The result constrains changes to the zero-production step, not
all mechanisms of persistence. No source prescribes these added
coefficients, the canonical bracket or a dissipative mobility
on every shape mode. Analytic deduction after `db17833`.
