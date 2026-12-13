# Can mechanical driving turn on G1's field?

**No, for a unique smooth evolution from a field-free start with no
incoming field or field source.** This is an invariant sector of
[PROPOSED G1](LAW-GRADIENT.md), not a stability result. It holds even
for spatially varying compression, shear, vorticity and memory.

## Two checks on the invariant sector

1. At fixed material history the excitation `H` is linear homogeneous
   in the two-form `F`. Thus `dF=0` and `∂μ H^μν=0` both hold identically
   for the zero section. Differentiating the moving-frame constitutive
   coefficients cannot generate a term independent of F. Both initial
   constraints hold. At zero F the interaction and its first material
   derivatives vanish, `a=1`, and the material and heating equations
   reduce exactly to [SC-1 + R1](SC1-RELAX.md).
2. Alternatively reverse `F → −F` while keeping the material history.
   Both field equations reverse sign. Stress, momentum, heating and a
   prescribed mechanical drive independent of F are unchanged. For
   identical zero initial field data and sign-invariant boundary data
   with a unique solution, the reversed solution must coincide with the
   original, hence `F=0`. The argument also covers periodic boundaries.
   Stop at loss of regularity or uniqueness; it supplies no continuation.

**Observable consequence.** With the same mechanical data and drive,
all r give the same history in this sector on the common interval of
validity. No mechanical collision in this experiment can measure r.
Parametric growth of a nonzero seed is a different question. Roundoff
is neither an independent physical seed nor a field source.

## What would break the symmetry?

Even adding a term linear in F requires a nonzero material two-form.
Consider local, objective, isotropic algebraic laws using only scalars,
the material velocity, the metric, orientation and **one** symmetric
spatial elastic shape. In a comoving eigenbasis, rotations by π about
each principal axis preserve those inputs. Each electric and magnetic
vector of a putative source two-form must be fixed by all three proper
rotations. Their common fixed subspace is zero. This holds at repeated
eigenvalues too; choosing an eigenvector sign adds information. It
excludes a differentiable linear-in-F source at zero for this class,
not all couplings.

Two noncommuting spatial tensors could supply a skew commutator;
gradients could supply a direction. Either route must derive an actual
nonzero divergence of the excitation at F=0, close reciprocal work and
recheck characteristics. A divergence-free addition alone changes no
bulk equation. An explicitly driven transverse field is a separate
experiment: justify the physical drive, satisfy the two constraints,
and count its work. It cannot demonstrate generation by mechanical
driving alone.

## Consequence for the gate

For the mechanical-only route G1 adds no predictive power over the
material equations. Use zero field as a regression control. For a
separately justified field probe, the unloaded-background transverse
speed in material rest axes is
`c_field²=(g+2rD/α)/(g+2D/α)`. At `D=0` it is one for every r;
at fixed `D>0` it distinguishes r even in the infinitesimal probe
limit. This prediction concerns a probe **on** a field-free background,
not a signal generated **by** that background. No PP load map follows.
