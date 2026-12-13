# Can a smooth tensor hide a singular frame at unloaded rest?

Binyamin [charges longitudinal speed squared against ambient pressure](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L139-L156)
and [assembles symmetric strain with a normalized time axis and its
spatial projector](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L158-L177).
In the [shear-free Minkowski example](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L449)
the boost also sets the reserve: `α_g=1`, `P_shear=0`, `q=α_s²=γ⁻²`.
The two mixed terms cancel at linear order. The isotropic pressure starts
at second order in speed, signed momentum at third, convective stress at
fourth. Using the [comoving matrix](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L195-L203)
at every site as if it were in one common chart would erase the sign.

**Our inverse result.** On that tied branch the frame is continuous with
a sharp cube-root bound. A `C²` tensor can still hide an unbounded frame
derivative. `C²,¹` (locally Lipschitz second derivatives) suffices for a
locally Lipschitz frame, but even then a derivative at rest needs a signed
test. These are statements about neighboring samples, without imposing
[stress conservation or envelope continuity](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L452-L479).

## What is tied?

Given ordered lower tensors in one fixed Minkowski chart (`−+++`, `x⁰=ct`),
take `S=sym U`, `pᵢ=S⁰ⁱ=−S₀ᵢ`, `q=1/√(−det S)` on the
[positive projector image](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L180-L185).
Use the [common-frame inverse](../report/cm-front3/TENSOR.md) and check
the whole projector and the tie, not the determinant alone. Write

```text
u = γ(1,W),        a = 1−q = |W|² = P_dyn/P_c,       0 ≤ a < 1,
b(a) = (2−a)/(1−a)²,           f(a) = a b(a) = γ⁴−1,
S₀₀ = f(a)−1/q,    p = f(a) W,    S_spatial = I/q + f(a) W Wᵀ.
```

Here `p` is raised symmetric strain, momentum in units of `P_c` in
[PP’s weak stress reading](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L425-L435).
We use the exact projector factor, not its truncation; compare v6.1
[`weak_field_gamma_expansions_with_remainder`](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1283-L1298)
for `beta_sq ≠ 1`. The following quantities are smooth functions of the
tensor near rest, including at `a=0`:

```text
m = p/b(a) = a W,          R = (S_spatial−I/q)/b(a) = a W Wᵀ.
```

For `a>0`, `W=m/a`. At `a=0` **the tie** forces `W=0`. The
[generic frame chart](../report/cm-front3/FRAME-CHART.md) rightly stops
there: independently of the tie, `S=η/q+(1/q−q)u♭⊗u♭` tends to `η` for
*any* fixed finite boost as `q→1`. The [earlier curvature test](../AMT-FRAME-RECOVERY.md#L185-L215)
assumes a smooth extension and recovers an **axis value** from nonzero
load curvature. It does not recover its derivative. Here the tie must
hold in every sampled direction; a spatial slice cannot license a time
derivative through a change of branch.

## Sharp two-sample bound

For two tied samples let `d=|W₁−W₂|`, using Euclidean spatial norms. Then

```text
|p₁−p₂| ≥ d f(d²/4) ≥ d³/2,       d ≤ (2 |p₁−p₂|)^(1/3).
```

For `d>0` project onto the unit difference direction. The boosts have
the same perpendicular part of length `r`; their parallel coordinates
are an interval of length `d`. Projected momentum is `g(t)=t f(r²+t²)`.
Its derivative `f(r²+t²)+2t² f′(r²+t²)` is even and increasing in `|t|`
and `r` since `f′,f″>0`. Its integral is least on the centered interval
at `r=0`. This gives the first bound; `b≥2` gives the second.
Opposite boosts `±d e/2` attain the first and approach equality in the
second as `d→0`. Even their full symmetric tensors differ only in the
mixed pairs, so no larger uniform Hölder exponent works with zero skew.

Against **rest alone**, `|W|=√a` and `|W|³≤|p|/2`. Thus the full tensor
gives a better square-root estimate from that base point, not between
arbitrary neighbors. Near rest `u` is a smooth function of `W` with
bounded derivative, so the regularity conclusions also apply to the unit
axis. That change of variables is not uniformly Lipschitz as `q→0`.

## Signed derivative at a cold sample

Let `h` be a signed step on a fixed line through rest, in fixed units.
There is an exact test, including the zero case:

```text
W′(0)=v    ⇔    m(h)/h³ → L=|v|² v    ⇔    p(h)/h³ → 2L.
v = L/|L|^(2/3) if L≠0, and v=0 if L=0.
```

Indeed `m(h)/h³` is the continuous, continuously invertible radial
cube of `W(h)/h`. For the last equivalence `a→0` follows even from
`p→0`. When Taylor derivatives exist, `a″(0)=2|v|²` and
`p‴(0)=12|v|²v` for such a crossing. Thus if `a″(0)>0` the signed
answer is `v=p‴(0)/(6a″(0))`. Conversely `C³` tensor data on
the line suffice: the interior minimum gives `a=O(h²)`, so `p=O(h³)`
and the cubic Taylor coefficient supplies the limit. At a one-sided
endpoint the vanishing lower orders must be checked separately.

Take zero skew and a fixed spatial unit `e`. The following are algebraic
controls assembled by the displayed projector, not trajectories:

* `W=he`, `−he` and `|h|e` all give `a=h²`, identical diagonal blocks
  and the same tensor through second derivatives at zero. The first
  two have opposite derivatives. The last has `m=|h|³e`, a `C²,¹`
  tensor and opposite one-sided slopes. A centered difference alone
  would report zero. Compare **both** signed quotients under refinement;
  one finite stencil cannot establish a limit. For the `p/h³` test,
  absolute momentum errors must be `o(|h|³)` to guarantee vanishing
  quotient error.
* `W=|h|^λ e`, `1/2<λ<1`, gives a `C¹` tensor but infinite slope magnitude
  at rest. Even `C²` need not bound nearby slopes: for `h≠0` set
  `W=h²(cos θ,sin θ,0)`, `θ=|h|^(−3/2)`, and set `W(0)=0`. Now
  `a=h⁴`, `m` has amplitude `h⁶` and `R` amplitude `h⁸`. Two derivatives
  cost at most `O(|h|⁻⁵)` in the oscillatory factors, so the tensor is
  `C²`. Yet `|W′|≥3/(2√|h|)` off zero while `W′(0)=0`. This can
  be a time line with spatially uniform samples.

## Bounding derivatives in a neighborhood

Work locally in an open patch about rest, in fixed coordinate units.
On `a>0` differentiation of `m=|W|²W` gives, for any unit direction `E`,

```text
∂_E m = (a I + 2 W Wᵀ) ∂_E W,
a |∂_E W| ≤ |∂_E m| ≤ 3a |∂_E W|.
```

Thus a tensor-only bound `|∂_E m|≤C a` is necessary and sufficient for
uniformly bounded loaded derivatives. It follows automatically if
`a` is `C¹,¹` and `m` is `C²,¹` (in particular if `S` is `C²,¹`):

1. Nonnegativity gives `|∂_E a|=O(√a)`: Taylor expand toward decreasing
   `a` by a distance `s=√a` with bounded quadratic remainder. Shrink the
   patch so both steps fit. Thus `a(x±sE)=O(a(x))`.
2. Since `|m|=a^(3/2)`, the centered quotient of `m` over these steps
   is `O(a)`. The Taylor error in this quotient is `O(s²)=O(a)` by the
   Lipschitz second derivative. This bounds `∂_E m` as required.
3. Integrate on loaded segments. If a segment meets the zero set, use
   continuity and `W=0` at its first and last zeros to bound the endpoint
   difference by the same constant times length. Hence `W` is locally
   Lipschitz, with bounded derivatives wherever they exist. The cusp
   above prevents an everywhere classical conclusion.

## When do the directional answers form a gradient?

For `C³` data at an interior zero let `A₂` and `M₃` be the quadratic
and cubic Taylor terms of `a` and `m` in the increment `y`. A full
derivative exists **iff** `M₃(y)=A₂(y) Jy` for some linear map `J`.
Necessity follows by expansion. Conversely `|M₃|²=A₂³`, so the identity
implies `|Jy|²=A₂(y)` by continuity where `A₂` is not identically zero.
Then `m(y)=|Jy|²Jy+o(|y|³)` and the radial cube inverse gives
`W(y)=Jy+o(|y|)` uniformly in direction (rescale by `|y|` before
inverting). If `A₂≡0`, `W=o(|y|)` directly.

The distinction matters even for `C³` tensors. In a two-coordinate
plane identify two boost components with a complex number. Set
`a=|z|²`, `m=z³`, `W=z³/|z|²` off zero, `W(0)=0`. Then `R=m mᵀ/a`
in real components is homogeneous of degree four and smooth off zero,
hence `C³` at zero. The directional answers triple the angle and are
not linear. This tests only the algebraic tie, not a spatial potential
flow condition.

**`C⁴` symmetric tensor data suffice for a bounded classical derivative
everywhere locally.** The preceding neighborhood bound applies. At
each zero `R=O(|y|⁴)`, so its Taylor expansion starts at order four.
Call that term `R₄`.
The exact identity `m mᵀ=a R` gives `M₃ᵢ²=A₂ R₄ᵢᵢ`. A nonnegative
quadratic form of rank at least two is irreducible over the reals
(two nonproportional linear factors change sign), so it divides every
`M₃ᵢ`. For rank one, `A₂=ℓ²`, the bound `|M₃ᵢ|≤|ℓ|³` forces each
component to contain `ℓ³`. Either way division gives a linear `Jy`;
rank zero was handled above. This uses the spatial block as well as
momentum, without dividing a measured zero by zero.

## What the derivative measures

[PP’s longitudinal one-form](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L100-L112)
and the boost have equal **speed** on this branch. The scalar tie does
not prove vector alignment. [PP’s transport calculation](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L435-L478)
uses the boost in the flux; see the [common-field reading](TENSOR-TRANSPORT.md).
Only with a neighborhood identification of `cW` as material velocity
does `c sym ∇W` give the [material deformation rate](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L396-L408).
It is neither accumulated strain nor a launch law. A prescribed
[boundary translation](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1417-L1435)
is separate drive provenance, not a replacement for unresolved mixed
entries. Keep observed motion for comparison. The [tensor guide](wiki/tensor.md),
[axial rate test](TENSOR-AXIAL-RATE.md) and [rest balance](FRONT-MOMENTUM.md)
address different steps: selecting a frame, interpreting its gradient
and constraining its acceleration.
