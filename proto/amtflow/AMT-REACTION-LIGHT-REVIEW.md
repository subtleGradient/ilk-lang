# Independent check of the infrared light block

## Analytic freeze · AT162

Review [AT162](AMT-REACTION-LIGHT.md), draft blob
`6bd9928b94cef2b2af47c5bf68f79823fd8f7a23` seen before this freeze.
Try to retain a damped or mixed gapless eigenvector at either light
slope by bounding the reduced resolvent and separating the remaining
slopes. Check the primitive penalty, transverse signal and distinctions
between front, phase and group. Test the proposed exception by explicit
polarizations, compact data, energy charges and off-constraint evolution.
Analytic linear audit only; no physical admission.

## Verdict · pass in the stated class

### A strict gap outside the transport space

Fix n and either sign σ. In AT162 notation, `ker H₀ = ker K ∩ ker L`
by taking imaginary parts and using positive semidefiniteness. The
same test gives the identical kernel for the adjoint. Thus the common
eigenspace T of H₀ at zero and A at σ reduces both. Work on its
orthogonal complement, with P now projecting onto the remaining
zero modes of H₀ and Q onto the fast space there.

Write a unit eigenvector as `u+v`, in P and Q respectively. If Q is
nonempty let m be the least singular value of H₀ restricted to Q.
It is positive, even for defective fast modes. For `|ω|+k < m/2`,
the Q equation gives

    (m−|ω|−k) ‖v‖ ≤ k ‖u‖.

Hence u cannot vanish (if P is empty there is no such eigenpair).
On the remaining slow unit sphere the minimum δ of `z*(I−σA)z`
is strictly positive: a zero would put z in T. Taking the inner
product of the P equation with u gives

    σ Re(ω/k) ≤ 1−δ + ‖v‖/‖u‖,     |Im(ω/k)| ≤ ‖v‖/‖u‖.

The error is at most `2k/m`, or zero for empty Q. This excludes
even a vanishing admixture: any nonzero projection onto this
complement is itself an eigenvector at the same frequency after
normalization. What remains is exactly `ω=σk` with no loss.
Constraints can remove this mode. The all-k block belongs to the
extension; the same polarization need not satisfy k-dependent
constraints at every k.

### Signal and speed checks

For a unit slow limit y, `s=y*Ay` follows by projecting onto the
full source kernel before taking the limit. With E the zero spectral
projector of A, `RA=0` gives `R=RE` by spectral decomposition and
`|s|≤‖(I−E)y‖²`. This yields the stated squared penalty, also for
the transverse readout alone. On physical waves
`n×(e+iωr)=0` by induction and compatibility. Thus zero transverse
r kills both b and transverse e for nonzero k. The enlarged
[AT161 equations](AMT-REACTION-HYBRID.md#2-a-comparison-attaining-the-missing-count)
do have a derivative-free r row.

For Hermitian H the normalized left eigenvector is the adjoint of
the right one, so differentiation on a simple branch gives `ω′=x*Ax`.
Equality at either endpoint fixes x as an A eigenvector and hence
also an H₀ eigenvector. The affine eigenvalue can have an intercept;
the front alone fixes even less. For example `A=diag(1,−1)` with
K exchanging the two coordinates and L zero gives unit fronts but
`ω²=1+k²`. No group-speed inference for damped modes is needed.

### The constrained exception has a signal

Put `d=N·n`. For either transverse polarization a the translated
wave has amplitudes and frequency

    (r,e,b)=(a,−ikd a,ik n×a),     ω=kd.

Both skew entries are nonzero for `n=±N`, with opposite phase
slopes in the two directions. Their norms tend to zero with k at
fixed primitive amplitude; this refutes exact extinction, not an
order-one infrared residue. At `d=0` the solution is static and
`−curl b=−k²a` differs from `e_t=0`, confirming the missing Maxwell
equation away from the axis.

For a compact witness take `r₀=curl(φ a)` with constant `a⊥N`
and a smooth compact bump φ varying along N with a transverse
plateau. On that plateau a nonzero second longitudinal derivative
gives both e and b. Translation by Nt commutes with all constraint
operators and carries the support exactly. The current `(W,NW)`
for `W=|r|²+|e|²+|b|²` is conserved and null in the rest cone.
Its first two terms cover the [AT160 charge](AMT-REACTION-INFRARED.md#1-necessary-work-identity),
but zero initial r forces zero initial e. Replacing only the r row
by `r_t=e` admits off-constraint spatially uniform states with
constant nonzero e and linearly growing r, incompatible with any
fixed positive passive quadratic norm.

This is a directional linear control with a specified bath, not a
PP balance or a test of loaded observers. The [relativistic admission
gate](../../.tasks/task-shatter-relativity.md) remains unsatisfied.
