# Can cancellation and coincidence persist under compression?

**Only the flat, constant-normalization control for the two minor
solids. Neither SC-1 mass gives coincidence on an interval.** Even
away from unloaded rest, fitting one energy offset at one density does
not fix the neighboring states. A separate transverse test below rules
out nonunit r for this field coupling even when the material is gapped.

## Freeze · 2026-12-12

Before code or checks. Extend [AST-SPLIT S2](AST-SPLIT.md) at zero
field and first order in signed transverse fields, isotropic labels
`λI`, `s=λ³`, `t=s²`, label-derived η-unit u, `β=0`, constant conformal
factor one. OURS, not a source derivation or [admission](RELATIVITY.md).
Use the same Maxwell term and both [I-A/I-B](LAW-INERTIA.md) solids.
Also test [SC-1](LAW-EDGE.md) with **both** `m=1/2,1`, frozen memory,
no heat. Keep an additive energy constant inside the metric volume;
compare with an external subtraction. Require `p(1)=1/2` when claiming
rest calibration. Check positive kinetic coefficient and actual Cauchy
bulk and shear moduli separately from the longitudinal speed.

* Predict cancellation requires constant κ and `tD′=r²(1−r²)`,
  `r²=1/(1+C t)`. Test the loaded two-row map against the full fed
  Hessian including velocity variation, both signs and off-solution slopes.
* Differentiate the material action through second order, including
  the offset and the derivative of the volume. Compare direct dilation,
  simple shear and longitudinal/transverse wave jets. Attempt to defeat
  the interval obstruction by pressure recalibration or a point fit.
  Predict no nonconstant simultaneous solution in these families.
* Distinguish the [PP S metric](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L166)
  from its cone representative. Check the varying conformal factor,
  `0<q≤1`, unloaded `q(1)=1`, and a smooth curved maximum. Distinguish
  a positive gap from coincidence and q from a mechanical pressure ratio.
* Exact rational cases on both sides of unity, `α=1/137`, narrowing,
  widening and flat controls; analytic interval arguments, not a sampled
  proof. No physical run or claim about arbitrary new stored energies.

## 1. Two rows fix a function, not just its slope

Use η coordinates with `c=1`, η-unit label velocity u, `h=Ψη⁻¹Ψᵀ`,
`s=√det h>0`. Write `g=η+D u⊗u`, `r=√(1−D)>0`, `x=r²`, `y=x−1`.
The rest null speed is r in these coordinates. Primes differentiate t;
dots differentiate `log s`, so `dot=2t∂t`. For load `F₀y=E` or
`F_xy=B`, propagation along x, normalize the longitudinal perturbation
as `δΨ=λ ζ e_x⊗(−v,1,0,0)` and take potential amplitude a along y.
The exact Maxwell action on this slice is

    κ/2 [ R(e²−b²) + (1/R−R)(e+d b)²/(1−d²) ],
    e=E−va, b=B+a, d=vζ/(1+ζ), T=t[1+2ζ+(1−v²)ζ²],
    R=r(T), κ=κ(T).

Differentiate at fixed v, **then** set `v=r(t)`. The mixed derivative
is `B X_B+E X_E`, with `j=κ(1/r−r)`:

    X_B = −2trκ′ + tκD′/r  − j r²,
    X_E = −2tκ′  − tκD′/r² + j r.

The drift terms do not acquire t factors. Both vanish iff `κ′=0` and
`tD′=x(1−x)`. Hence `t(1/x)′=1/x−1`, including the constant solution:

    x=1/(1+C t),   D′=C x²,   D″=−2C²x³,
    ℓ=dot r/r=y,   dot ℓ=2xy,   r″=3C²r⁵/4.

One C on a connected interval, `1+C t>0`. No branch switching through
`r=1` at positive density. In particular `r(1)=1` forces C zero.
The [PP load](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L153)
is `q=α_s²`, so the PP cone has **r=q**, not `r²=q`. `0<q≤1` permits
only `C≥0`; positive C already loads the reference state. The widened
control from S2 is outside that domain. This density ansatz is OURS.

## 2. What actually compresses

All stresses below are conjugate to η-volume and η-label motion in
the substituted action. They are not fixed-g variations or an assumed
PP pressure. For isotropic effective energy H define

    W=dot H,   P=W−H,   K=dot P,   L=K+4G/3,   Δ=L−xW.

`W>0` is the kinetic test, `K>0` positive incremental bulk stiffness
(compressibility `1/K`); G is simple-shear stiffness. The squared
speeds are `L/W, G/W`. Thus `Δ<0` means longitudinal clearance only
if the mode is real; `Δ>0` is outside. For input energy e use lower-case
`w,k,g` for the corresponding inertia and moduli. Include a constant U
**inside** e. For the minor solids use the [loaded expressions](LAW-INERTIA.md#5-explicit-finite-strain-existence-check-for-i-a-and-i-b);
`k+4g/3=w`. For SC-1 on isotropic backgrounds

    e=ms+s²/2+U,   w=ms+s²,   k=s²,   g=αs².

With constant conformal factor one, `Ψu=0` gives `H=r e`. For any r,

    W=r(w+ℓe),   P=r[w+(ℓ−1)e],   G=r g,
    K=r[k+2ℓw+(dot ℓ+ℓ²−ℓ)e],
    ℓ=−tD′/x,   dot ℓ=2ℓ−2ℓ²−2t²D″/x.

Equivalently `K=r k+4tr′w+(2tr′+4t²r″)e`. A point fit of D′ does
not specify D″. Inserting the **interval** solution gives

    Δ/r = k+4g/3−w + y(w+2y e).

In particular the offset contributes `2r y² U` to Δ. An external
constant added to H only shifts the pressure oppositely; it cannot
change Δ or K. Calibrating `P(1)=1/2` inside requires
`e(1)=[w(1)−1/(2r)]/(1−y)` when `y≠1`; at `y=1` P is independent
of U. Calibration of P does not calibrate K.

* For either minor solid and `y≠0`, a single coincidence needs
  `e=−w/(2y)`. Then `W=rw/2`, `P=xW/y`: negative on narrowing,
  while on widening at unity `P=w r³/[2(r²−1)]≥3√3 w/4>1/2`.
  Even allowing an external pressure subtraction, no fixed U works
  across an interval. Indeed `w+2ye` has leading term `2B s^(2/3)`
  as `s→0` (B the positive trace coefficient); `y=O(s²)`.
* For SC-1 the residual divided by r starts with `−ms` for either
  mass, including C zero. At flat rest the clearance `xW−L` is
  `m−4α/3>0`, with `K=1`. Cancellation is **not necessary** for
  first-order positivity on a kernel containing light alone. A gap
  instead requires checking the second-order Schur complement.

These interval exclusions use identity of real analytic expressions
on the connected positive branch extending down to arbitrarily small
s. They do not assume the physical material can be diluted that far.

## 3. Keeping PP's volume and rods

Literal `S=g/r` gives `√−S=1/r`, `h_S=r h`. The Maxwell rows are
unchanged in four dimensions, but `H=e(z)/r`, `z=s r^(3/2)`. In general
write `H=f e(z)`, `a=dot log z`, `b=dot log f`. Evaluate lower-case
quantities at z. Then

    W=f(aw+be),   G=f g,
    K=f[a²(k+w)+(dot a+2ab−a)w+(dot b+b²−b)e].

Here `a=1+3ℓ/2`, `b=−ℓ`; retain both derivatives. The offset `U/r`
contributes **zero** to Δ on the cancellation branch (`P_U=−r U`).
Calibrate by adding `U=[P_without(1)−1/2]/r(1)`. For a minor solid
the trace term in H is `3B s^(2/3)` independent of r, with corresponding
`G=2B s^(2/3)`. It contributes `2B C s^(8/3)` at leading order to
Δ for nonzero integration constant C. The other minors start contributing
at higher orders. For SC-1 the mass term `ms√r` again gives `−ms`
at leading order. Thus keeping the conformal factor does not restore
an interval solution.

At an unloaded two-sided maximum, `ℓ=0`, `dot ℓ≤0`. With `P(1)=1/2`,
U is zero in these families. The bulk stiffness becomes `1+e dot ℓ`
for the cone representative or `1+(3w/2−e) dot ℓ` for PP. A mild
negative curvature opens or increases a gap; too much destroys positive
compressibility. Neither changes the interval ODE. Identifying q with
`2P` would additionally require `dot q=2K>0` at rest, inconsistent
with a smooth maximum. This is the [pressure distinction](SC1-DOMAIN.md),
not a density ceiling.

## 4. Additional falsifier after the freeze: transverse drift

Take `F₀x=E` parallel to propagation instead. A transverse y label
perturbation gives `δu_y=rζ_y`, `δt=0`. The y potential wave has
`δF_xy=a_y`, so the rest electric square includes `−2E r ζ_y a_y`.
For Maxwell plus `½c F_g²` at `v=r`, the potential diagonal is zero
(`δF_g=0` and the wave is null), while the mixed entry is

    −(κ+cE²/(2r²))(1−r²)E.

For literal S replace c by `c r²` in this expression. No density
slope can cancel the leading term. For nonunit r and sufficiently
small nonzero E the two-dimensional determinant is negative regardless
of the material diagonal. This violates the [necessary cone test](AST-ONSET.md)
even with a longitudinal gap, assuming these backgrounds are admitted
and positive kinetic response continues. This is a restriction on the
tested field coupling; it is not an exclusion of arbitrary tensor laws.

## Replay

[Module](shatter/ast_interval.py) · [Checks](shatter/ast_interval_check.py).
Five checks passed on tosh, 8.476 s. The loaded-field comparison includes
`κ″,D″` in the longitudinal diagonal and uses the full [S2 jet](shatter/ast_split.py).
Independent material jets differentiate reference energy `J H` under
volume ratio J and simple shear, then the two wave directions. Exact
pressure fits at `√r=0.99,1,1.01` have positive W, K and G; the curved
maximum controls `dot ℓ=−1/10,−4` respectively keep and lose positive K.
These are local algebra checks, not evolution or independent admission.

```sh
tools/ilk-remote --lane amt-split-resume --no-merge tosh -- nice -n 15 ilk-python proto/amtflow/shatter/ast_interval_check.py
```
