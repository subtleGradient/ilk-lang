# Can a noncanonical curl flux pay for transverse slowing?

## Freeze AT75

Drop [AT74](AMT-ROTATION-MOMENT.md)'s canonical equations.
Keep `r_t=d`, `b=curl r`, `d_t=−r−curl F(d,r,b)` and arbitrary
compact solenoidal data. Allow an independent smooth stored energy
and local flux in these entries. Test exact work, induction and
propagated constraints through leading nonlinear order, both
velocity loads and compatible high-frequency probes. Use the
same symmetries, unit cold mass and Maxwell normalization as
AT74. Do not assume the force is a variational derivative.
Analytic only.

## Result · local work enforces the missing reciprocal restriction

The noncanonical force preserves both divergences, but a smooth
local energy and current still allow only a magnetic cubic
correction in F. This follows from **independent spatial jets**
of the two transverse entries, without assuming a Hamiltonian,
a multiplier or even the existence of compact returning waves.

### 1. Exact system and symmetries

Work on the fixed inertial rest slices of [AT74](AMT-ROTATION-MOMENT.md).
The proposed equations propagate `b=curl r` by `b_t=curl d`;
`div r,div d` obey the pointwise unit oscillator. Assume a local
conserved density `H₂+P+...`, `2H₂=|d|²+|r|²+|b|²`, with P
quartic, and `F=b+F₃+...` axial with cubic correction F₃.
Only entries d,r,b are allowed in the energy and spatial current,
not their derivatives. Use canonical time reversal on *entries*
(d odd, r,b even), spatial inversion (d,r odd, b even) and
joint sign reversal. A current may be averaged with its transforms
since conservation is linear in the current, with a minus sign
on its spatial part under time reversal. Thus P is separately
even in each vector. F₃ is odd in b and even in d,r.

The derivative of H₂ plus the divergence of `−d×F` equals
`(b−F)·curl d`. Therefore at fourth order the remaining flux
Q must satisfy

    P_r·d − P_d·r − P_d·curl b + (P_b−F₃)·curl d + div Q = 0.

Here Q is the quartic part of the actual energy flux **plus**
`d×F`. It is odd separately in d and b and even in r. The
identity follows by scaling arbitrary compatible spatial data,
not by assuming that the nonlinear rates are small at late times.

### 2. Rigidity of the flux

At fixed values the trace-free derivatives of b,d are free,
as is the symmetric trace-free part of the spatial derivative
of r by [AT72's jet construction](AMT-ROTATION-TRANSVERSE.md#1-scope-and-exact-tangency).
Taking the symmetric trace-free derivatives of b and d in turn
shows that each Jacobian `Q_b,Q_d` has symmetric part proportional
to identity, since the other derivative terms are curls.

For completeness, in three dimensions such a vector polynomial
in a variable x has degree at most two. If
`∂i Q_j+∂j Q_i=2δij f`, differentiation and permutation give

    ∂i∂j Q_k=δjk ∂i f+δik ∂j f−δij ∂k f.

Taking the k divergence gives `3 f_ij=2 f_ij−δij Δf`.
Tracing forces `Δf=0`, hence every third derivative of Q
vanishes. Apply this with the other variables held fixed.
Oddness makes Q linear separately in b and d, hence quadratic
in r. This already rules out compensating currents cubic in
one of the transverse vectors.

Compare the skew derivatives of b. Since
`div(−P_d×b)=P_d·curl b−b·curl P_d`, the skew part of Q_b
determines P_d uniquely, independently of b. In detail the
coefficient matrix of `∂i b_j` from `−P_d·curl b` is skew,
and Q_b is independent of b. Thus

    P_d=M(r)d,       Q=−(M d)×b+(c(r)·d)b

for a symmetric quadratic matrix M and vector c, the last term
being the undetermined trace part. Now the symmetric part of
Q_d must be scalar for all b. Diagonalize M at the point in
an oriented orthonormal basis and put b successively along each
basis vector. For b along axis one the diagonal entries are
`(c₁,0,0)` so `c₁=0`; the symmetric 23 entry forces the second
and third eigenvalues equal. Cycling gives c zero and `M=m(r)I`.

Finally the derivative of Q with respect to r is the outer
product of `−d×b` and `∇_r m`. Its symmetric trace-free part
must vanish since the skew part of the r gradient is already
fixed by b. Choose d,b with cross product parallel to any
nonzero proposed gradient. The resulting rank-one symmetric
matrix cannot be scalar identity. Hence m is constant and by
homogeneity zero. In particular `Q=P_d=0`.

### 3. Remaining force and speed

The skew derivatives of d now give `F₃=P_b`, and then
`P_r·d=0` for all d implies `P_r=0`. Isotropy leaves

    P=C |b|⁴/4,       F₃=C |b|² b.

This freedom is real: retaining only these terms gives exact
work with flux `−d×F`. No term quadratic in velocity multiplying
b survives, even though the proposed curl force would have
preserved both divergence conditions for any such coefficient.

Take a small constant slip D on a ball with `r=b=0`, realized
by a cut-off vector potential. At that event `F_b=I+O(|D|⁴)`
and `F_d=F_r=0` by parity in b. The transverse curl pair has
unit speeds up to `O(|D|⁴)`; its magnetic amplitude is supplied
by an inverse-frequency transverse r as in [AT74 §4](AMT-ROTATION-MOMENT.md#4-can-the-surviving-terms-affect-the-tested-cone).
Equivalently the transverse squared-speed matrix is the
restriction of F_b to that plane, symmetric here by isotropy
and reflection symmetry with only D present. The algebraic
restoring term does not affect it. Both speeds exceed the
required `q≤1−|D|²/α³` at small nonzero D. A joint boost
transports the material tetrad and the failing cone comparison.

This is a local work obstruction, not a general restriction
on noncanonical dynamics. A reaction on another evolving
channel, derivative stresses, a different induction or a
different instantaneous load changes the problem. An externally
prescribed speed in the curl row without reciprocal work does
not solve it. Analytic deduction after `94a64e9`.
