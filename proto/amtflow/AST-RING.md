# Does the light cone turn with the swirl?

**OURS · analytic reverse diagnostic.** A rotating observer can measure
unequal return times for opposite light paths even with zero internal
vorticity. The more discriminating question is whether the **frame in
which light is isotropic** turns with the material. At the same load
the two assignments below give opposite changes in the timing asymmetry.

## Separate coordinate mixing from new material strain

[PP §10.3](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1439)
transforms a time–space entry by adding an angular velocity times a
spatial entry. [Lean theorem 68](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L3893)
assumes the transformation and substitutes two Jacobian values. Neither
step is spin-up dynamics. In particular, transforming a symmetric tensor
by `JᵀSJ` cannot create a skew component. Even flat spacetime produces
a **symmetric** mixed term from the azimuthal diagonal in rotating
coordinates. Transforming both U and η also preserves `U−η=0` when
it holds initially. No energy or torque has been supplied by that change.

## One clock, two pulses, no remote synchronization

Use `c=1`, a stationary circular path of baseline circumference L and
baseline arclength coordinate x modulo L. The path is an ideal timing
instrument, not a free null geodesic or a mechanism supporting a vortex.
Assume equal path geometry, no additional propagation delay or dispersion,
and constant load `0<q≤1`. Use [PP's S](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L166)
with unit η-timelike u of signed tangential speed d. Extend the
[null-wave prescription](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2151)
to both pulse fronts on the guide. This is conditional: phase speed
alone would not establish it. The detector moves at signed speed β.
In these coordinates

    ds² = [−q(dt−d dx)² + (dx−d dt)²/q]/(1−d²)
        = −A dt² + 2B dt dx + C dx²,
    B = d(q²−1)/[q(1−d²)],   C = (1−q²d²)/[q(1−d²)],
    AC+B² = 1.

In detector coordinates `y=x−βt`, replace A by `H=A−2βB−β²C`
and B by `K=B+βC`. Then `HC+K²=1`. Require `H>0`, equivalently
`|K|<1`; a null or spacelike detector is not a clock. The two roots
are `dy/dt=(−K±1)/C`. Thus an S-clock on the detector reads

    τ± = L(1±K)/√H,       (τ+−τ−)/(τ++τ−) = K.

Any constant common clock-rate factor cancels in the ratio. The mean
time equals the circumference obtained by adding detector-congruence
local rest lengths: `L√(C+K²/H)=L/√H`. This local sum does not require
a global simultaneity slice around the ring.

| Assignment at the same q and β | K | Detector domain |
|---|---:|---|
| No load, q=1 | β | `|β|<1` |
| Cone frame fixed in baseline, d=0 | β/q | `|β|<q` |
| Cone frame follows the detector, d=β | qβ | `|β|<1` |

For positive β the first loaded assignment increases the asymmetry,
the second decreases it. In the latter case one pulse may even travel
forward in baseline x while going backward relative to the detector.
Using the sign of the baseline speed to count laps would miss it.
The two cases are distinct physical assignments of u, not a coordinate
transformation between observers of the same apparatus.

## What is identifiable?

One ratio cannot determine both q and d. In principle take two passive
detectors at distinct independently known baseline speeds on the **same**
unchanged ring. The slope of K versus β gives C, the intercept B.
Then `A=(1−B²)/C`. Use the invariant `A−C=q−1/q` to recover
the unique positive q.
For `q<1`, `B/(A−C)=d/(1−d²)` determines a unique `|d|<1`.
At `q=1` the preferred frame disappears from S. A ratio outside the
clock domain or an inferred q above one rejects the respective assumptions.
Without independently calibrated baseline speeds this inversion is
not an operational determination of an absolute frame.

These measurements probe S, not the skew part: `A_skew(X,X)=0`.
Even perfect ring timing and a known material velocity would not
resolve the [channel ambiguity](AST-LOOP.md). To use the result in a
physical law one must say whether the material, baseline or another
field supplies u, and derive how applied torque changes q and d.
