# Independent audit of the AT242 optical readout

## Freeze

Review the [AT242 draft](AMT-NULL-TWO-READOUT.md) through its
`8a55d93` attribution. Exact analysis of the fixed comparison law only.
No physical run or [relativistic admission](../../.tasks/task-shatter-relativity.md).

1. Try nonparallel clocks at zero F. Require constrained compact signals
   in every direction, not just a root of a gauge symbol. Test the cone
   argument without assuming the assigned rest frame.
2. Try to separate the [AT240 pair](AMT-NULL-TWO-INVISIBLE.md) by a
   covariant skew slot, including the dual, or by early metric derivatives.
   Check precisely which late observable separates the histories.
3. Rebuild the signed scalar and rate rows of the
   [AT241 inverse](AMT-NULL-TWO-ENERGY-INVERSE.md). Reject a lost
   frequency, derivative loss or uncontrolled zero mode. Test sign erasure.
4. Check the determinant and rate for a moving reciprocal metric and
   a common patch. Distinguish recovery from null data, full tensor
   recovery and a law for physical intervals.

## Result · passes on the stated domain

Draft blob `9eeb76304cf0`. The obstruction concerns a fixed normalization
at unit speed. The successful encoding uses the full symmetric tensor
relative to a known baseline, together with **F itself** and both rates.

### Exact front test

Keep any allowed constant p and r, even with `p∧r ≠ 0`. For unit n set
`l=d(t−n·x)` and choose either transverse spatial polarization e. Take

    F = f(t−n·x) l∧e

with a weak smooth pulse supported from phase zero and nonzero arbitrarily
close behind that edge. This is closed and divergence free by `l²=l·e=0`.
Both field invariants vanish, so `R=I²+J²` and its first variation vanish.
The [overlap](AMT-NULL-CLOCK.md) contributes neither gauge nor clock
current. G differs from F by a constant; the wedge currents in
[AT229](AMT-NULL-TWO-CONE.md#1-action-and-accounting) have zero divergence
by Maxwell and constant clocks. This is an **exact** moving front with
F zero on the edge, not just a transverse eigenvector.

For compact perturbations of that background, take the initial increments
in D and magnetic field, both transverse profiles. Each `v f(−n·x)`
is the curl of `(n×v) H(−n·x)` with `H′=f`. Cut off the potentials
outside a ball larger than the backward unit cone, then take curls.
Keep clock data fixed and solve for E by the positive electric block;
cutting off E directly could violate nonlinear Gauss. For fixed geometry
and sufficiently small amplitude, local existence and the AT229 outer
bound preserve the planar patch through a short observation interval.
Only the perturbation has compact support. No preparation from a uniform
bath of every nonparallel background is needed for the local cone test.

Every `(1,n)` must therefore be on the metric boundary: an interior
point there would admit baseline-spacelike neighbors. Opposite n kill
the mixed coefficients; coordinate axes and their normalized pair sums
give `g_ij=−g_00 δ_ij`. With the chosen signature this is positive
scale times η. In a reciprocal rest frame `q=1/q` forces positive q
to be one. No choice of moving frame changes that conclusion.

### Where the ambiguity ends

On `p=r,F=0`, rotations fixing p fix the inputs. Both the electric
vector and spatial dual of any output two-form must vanish, even with
orientation available. With fixed unit-cone normalization the tensor is
constant throughout such a patch, so differentiation cannot expose the
packet. In [AT240](AMT-NULL-TWO-INVISIBLE.md#1-hide-motion-not-work)
the probe regions are identical and the differing common regions are
disjoint from them for `t<a−1`. Smooth gluing gives equality of the
early movies, not just equality on release.

At the collision the AT240 mixed gradient contributes `4AB/c` and
the rate-gradient determinant adds `2AB/c`. With `A=B=1/2` this gives
`ΔE=3h δ²/(2c)+O(δ³)`. Factoring the difference of fourth powers
at `E_II=hδ/(2c)+O(δ²)` gives `ΔR=3h⁴δ⁵/(16c⁴)+O(δ⁶)`.
These distinguish the original field and load. A constant η and zero
skew would satisfy containment everywhere yet never distinguish the
outputs. The obstruction is to predicting the required observables.

### Signed channel and its rate

Write `Z=(p,r,F)`, `P=∂δp`, `Q=∂δr`, with δ a history difference.
For `S=−3(p²+r²+2)/2`, `∂μ S=−3(p·∂μ p+r·∂μ r)`. At the bath
the difference row freezes to `s_μ=3(P_μ0+Q_μ0)`. Denote the two
reduced clock rows by `a,b=3P₀₀−tr P_sp, 3Q₀₀−tr Q_sp` respectively.
Removing measured field derivatives and choosing signs, Gauss gives
`d=h tr(Q_sp−P_sp)` and Ampère gives `v_i=h(Q₀i−P₀i)` from the
electric shift `−h(r_sp−p_sp)` to first order. Thus

    2 tr P_sp = s₀−a−b−d/h,    2 tr Q_sp = s₀−a−b+d/h,
    2 P₀i = s_i/3−v_i/h,      2 Q₀i = s_i/3+v_i/h.

The clock rows now give the time-time entries. Spatial Hessians are
their traces times `k⊗k/|k|²` at nonzero frequency by compatibility.
The [AT239 exterior and derivative conditions](AMT-NULL-TWO-INVERSE.md#1-an-overdetermined-estimate-on-compatible-histories)
exclude constant gradient offsets and harmonic Hessian tails.

For bath deviation bounded as there by ε, the new row error in L²
is at most `3ε(‖∂δZ‖₂+‖δZ‖₆)` by bilinearity and Hölder. With L²
perturbations the extra low-frequency check is the temporal remainder:
substitute `Z_t=Σ B_j(Z)∂j Z` **only in that remainder**. Its coefficients
`C_j=(DS−DS_bath)B_j` vanish at rest and have bounded derivatives.
In the difference move ∂j off δZ by the product rule. The divergence
costs `O(ε)‖δZ‖₂` in homogeneous H⁻¹; both coefficient terms cost
the same by `L³·L² ⊂ L^(6/5)` and dual Sobolev. Spatial rows need
only the L² bound on the undifferentiated quadratic difference.
Hence [AT241 absorption](AMT-NULL-TWO-ENERGY-INVERSE.md#2-a-low-frequency-norm-for-actual-finite-work)
works after shrinking ε for fixed nonzero h. No raw L² rate bound
or pointwise inverse follows.

Two controls on the exact common branch:

* With rate one and opposite compact common potentials `±λ f`, both
  have `S=−3λ²|∇f|²`. The rates differ: the linear clock equation
  gives `S_t=±2λ Δf+O(λ²)` for fixed nonconstant f.
* With flat potentials and common rates `√(1±w/3)` for a small smooth
  compact bump w, `S=±w` and `S_t=0` because the scalar acceleration
  vanishes at zero spatial slope and zero spatial Hessian. Recording
  `S²` and its rate loses injectivity even with the full zero F movie.

### Conformal bookkeeping

For the reciprocal metric `det(η⁻¹g)=q⁻²` also after a joint boost
(similarity). Thus `g₁=√q g` and `g₂=exp(S)g₁` have mixed determinants
one and `exp(4S)` respectively. In inertial coordinates
`S_t=tr(g₂⁻¹ ∂t g₂)/4`; the q and frame rates cancel. Use the symmetric
part before taking this determinant. On the common branch `g₂=exp(S)η`,
so a timelike interval scales by `exp(S/2)` if interpreted literally.
Null directions alone discard this entire channel. S is reconstructed,
not another stored field. Transform the apparatus and slice with the
state; a scalar value does not make its time derivative observer free.
No physical clock coupling or feedback follows from the encoding.
