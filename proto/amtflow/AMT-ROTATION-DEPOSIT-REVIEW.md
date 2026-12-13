# Independent check of entropy-driven onset

## Analytic freeze

Review [AT98](AMT-ROTATION-DEPOSIT.md), working blob
`509732c5591994cad15080b14d45581ec489dde9` over `a68527a`.
Use the [relativistic admission criteria](../../.tasks/task-shatter-relativity.md)
for an analytic model comparison only. No runs or admission.

* Derive the signed off-shell one-form contribution independently;
  check the metric variation, power, production and old-temperature residual.
* Reject principal equivalence for any uncompensated derivative, lost
  constraint or extra freely specifiable temporal mode. Check the precise
  domain of the inherited support claim.
* Reconstruct the right time jets from homogeneous data, including
  acceleration in the strain and observer mixing in every leading rest
  coefficient. Require exact coefficients with smooth higher-order
  remainders, a compact potential with nonzero rest response, and
  cancellation at zero production or zero coupling. Check the proposed
  perpendicularity test separately from curl.

## Verdict · pass within the weak analytic model

The frozen text landed in `4c6c6ef`. The interaction starts a nonzero
rest field, but fails exact `d⊥r`. Its cost is a signed coupling k and
access to s separately from n (or ζ separately from n). The full label
formulation already has this information; no independent h history is
needed. This is an added constitutive choice, not evidence of PP
equivalence, radiation or survival.

### Power and force

Use the [metric convention](AMT-ENTROPY-EXCHANGE.md#2-all-components-of-the-hilbert-current)
and vary the **old** action under a compact generator X. Write J for
its R Euler derivative including N. The metric gives `−X·div T` after
integration by parts. The covector variation gives

    J^μ (X^ν ∇ν R_μ + R_ν ∇μ X^ν)
      ≃ X^ν [J^μ (∇ν R_μ − ∇μ R_ν) − R_ν ∇μ J^μ]

modulo a divergence. Thus the bracket enters `div T` with a plus.
On the new equations let `P=Q/Θ_eff`. Then `J=−N k h u`,
`div J=−N k P` and the bracket is

    F_ν = N k (h K_νμ u^μ + P R_ν).

At rest `F_i=N k(h E_i+P r_i)` and `u·F=N k P w`. The old
projected material rows therefore take `H_u(f_ext−F)`. The time
row reads `−Θ P+Q+N k w P=0`; substituting `P=Q/Θ` instead leaves
`+N k w Q/Θ`. In signature `−+++` this contraction is minus the
rest energy balance. The lab force has `f⁰=v·f_space`, so the
external power has the stated sign.

Cross-check on the new action: its extra volume density is the
contraction of `N k (ζ−1) R` with the metric-independent densitized
label current. At fixed labels and covector it adds no Hilbert stress,
adds `+N k s w` to the scalar Lagrangian's ζ derivative and has no
natural-metric derivative. This gives the same time row, including
`Q≥0` and `P≥0` for `Θ_eff>0`.

### Constraints and front

For `G=div D+j+k h u`, antisymmetry and the evolved rows give
`div G=−k P+k P=0`. With the spatial projection zero, `G=λu`
and `D_u λ=−λ div u`. Initial Gauss kills λ; the same argument
for `div *K` gives `dK=0`. Now `i_u(dR+K)=0` implies
`ℒ_u(dR+K)=0` by Cartan. Closed label gradients propagate by the
same transport argument. On a lab slice with electric displacement
`D^{i0}` given, Gauss fixes `j⁰=−∂i D^{i0}−k h u⁰`. The joint
map from lab electric entries and temporal potential to displacement
and `j⁰` at fixed material and spatial data has identity Jacobian at
reference, hence local inversion. In particular no elliptic update
or free scalar datum was introduced.

Use P and F algebraically even off constraint. This avoids differentiating
h in the scalar row or R in the reaction. The [stationary parameter
shift](AMT-DIRECTION-LOCAL.md#3-absorb-stationary-gradients-and-bound-the-cone)
and [AT65](AMT-ROTATION-RECOIL.md#3-strict-coefficients-pass-locally)
principal blocks then survive, including the longitudinal pair.
For `ρ²=d²+p²+b²+r²`, `q−g≥(a−α⁻³)ρ²`; the field lower bound
`N(q−g)(q+g)/(g q²)` dominates the `O(ρ⁶)` mixed-block cost for
fixed strict a and sufficiently small nonzero ρ. At zero the mixed
block vanishes. This uses a strict material acoustic gap, positive
regular branch and temperature, and smooth states near reference.
It bounds support by the local two-load cone boosted with u, not
by a fixed lab speed q. It supplies no large-state continuation.

### Independent right jets

Take the stated forward drive. Reference inertia is `m+1`, so
`v_t(0)=A`. A spatial tetrad leg has time component `t A_j+O(t²)`;
acting on the velocity gives `L_ij=t(∂j A_i+A_i A_j)+O(t²)`.
Thus the [shape equation](AMT-ENTROPY-CURRENT.md) gives
`B_t=2t S+O(t²)` in a rotation-free boost frame, with
`S=dev(Hess φ+A⊗A)`. Relaxation enters only at the next order.
Consequently `P=5 C t⁴+O(t⁵)` where
`C=α tr(S²)/(10τ(m+1))`. Integrating
`∂t(h u⁰)=P−div(h u_space)` gives `h=C t⁵+O(t⁶)`.

Use smooth spatial jets throughout. The field system has zero data,
homogeneous principal evolution and first forcing at order four;
successive time differentiation gives `R,K=O(t⁵)`. Axis independence
at quadratic order makes the constitutive errors in lab j,D at least
`O(t¹⁵)`, hence at worst `O(t¹⁴)` after differentiation. With lab
subscripts suppressed, Gauss and compatibility therefore give

    w = −k h u⁰ − div E + O(t¹⁵),    r_t = ∇w+E,    b=curl r.

From `E_t=−curl b−r+k h u_space+O(t¹⁴)` first obtain `E,r=O(t⁶)`,
then `b=O(t⁶)` and `E=O(t⁷)`. Hence `w=−k C t⁵+O(t⁶)` and
`r=−k ∇C t⁶/6+O(t⁷)`. The leading gradient has zero curl, so
`−curl b` cannot contribute at sixth order. With `U=C A+∇C/6`,
`V=∇C×A`, integration gives

    E_L = k U t⁷/7 + O(t⁸),       b_L = k V t⁸/56 + O(t⁹)

since `curl U=V` and `b_t=curl E`. This route uses Gauss rather
than the scalar rate to fix the leading temporal sign.

Projecting the covector gives `w=γ(w_L+v·r_L)=−k C t⁵+O(t⁶)`
and `r=r_L+v w_L+O(t⁸)=−k U t⁶+O(t⁷)`. Here γ is the boost
factor. Electric mixing starts at order nine, so `d=E/g` retains
`k U t⁷/7+O(t⁸)`. The magnetic boost adds `v×E_L`, contributing
`−k V t⁸/42`; thus `1/56−1/42=−1/168`. Taking a spatial curl
of components in a varying rest basis would not implement this test.

For the cut-off polynomial in AT98 put `c=α/(10τ(m+1))`. At zero
`Hess φ+A⊗A=diag(1,1,0)`; its y derivative has yy entry one
and symmetric xy entries one. Only yy contributes to twice the
contraction with S. Hence `C=2c/3`, `∇C=(2c/3)e_y`,
`U=c(2/3,1/9,0)` and `V=−(2c/3)e_z`. The cutoff preserves this
jet and the integrated force and torque vanish by parts. For positive
c and nonzero k, `d·r=−k² |U|² t¹³/7+O(t¹⁴)` excludes perpendicular
slip to r for sufficiently small positive times. `U·V=0` gives no
such exclusion against b. At k zero, or with P identically zero
and h initially zero, uniqueness keeps the field zero. Turning off
production after deposition does not reset h.
