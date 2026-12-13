# Can a packing rate recover axial deformation?

[Onset](wiki/onset.md) · [Signed axial strain](TENSOR-AXIAL-READING.md) · [First-slip event](TENSOR-FIRST-SLIP.md#minimal-discriminating-control-a-transverse-drift-through-compression)

In [CM’s elastic continuum](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L141-L151),
Binyamin uses displacement divergence for dilation and the traceless strain
for shape change. [Axial shortening and lateral expansion](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L169-L188)
give a normal difference that resolves into maximum shear at 45°. The
offset streams then turn the intervening material. In the [spin argument](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L396-L408)
the vortex is already in the trough: the symmetric **velocity** gradient
measures deformation rate and the skew part gives rotation. The half in
that split does not prescribe how much of a launch rolls up.

[PP’s load budget and projector](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L145-L177)
give isotropic [packing](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L713-L718)
in the comoving frame. [Shear-free translation](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L449)
already adds a directional spatial term in a common frame. **Our test**
extends the half-difference extraction to that full block. Neither its
fixed-position nor its material derivative generally equals the symmetric
velocity gradient, even retaining the boost term exactly.

## What neighboring samples give

Use ordered tensor samples in one Minkowski chart, `x⁰=ct`, with sampling
coordinates and separate drive provenance. Symmetrize and raise with η.
On a smooth weak shear-free spatial patch take PP §5’s `α_g=1`,
`q=α_s²=1−|W|²`, `u=γ(1,W)`. To leave the **time** tangent free, first
write the [general projector](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L177):

```text
r = 1/q,    B = (r−q)/(1−|W|²)
S⁰⁰ = B−r,    Mᵢ = S⁰ⁱ = B Wᵢ,    Sˢᵖ = r I + B W Wᵀ
K = (Sˢᵖ−I)/2.
```

For `0<q<1`, the repeated transverse spatial eigenvalue is `r` (all
three agree if at rest). Recover `B=S⁰⁰+r`, then `W=M/B`; check the
projector and speed tie on the samples. At `q=1` the projector loses
boost information; do not divide by zero. Only **if** this recovered
boost is material velocity divided by `c` throughout the neighborhood,
form `Dᵢⱼ=(∂ⱼWᵢ+∂ᵢWⱼ)/2` from spatial neighbors as a material rate.
Compare with `L K` using time neighbors and either `L=∂₀` or
`L=∂₀+W·∇`. Both sides have units of inverse length; multiply by `c`
for rates per second. Hold the axes fixed across samples.

## A normal difference independent of every time rate

Take `0<|g|≪1`, `p≠0` (`p<0` for compression). At the event set
`r=(1−g²)⁻¹`, `b=r²−1`. The nonzero raised sample entries and spatial
derivatives, including symmetric partners, are

```text
S⁰⁰=b−r,   S⁰ᶻ=bg,   Sˣˣ=Sʸʸ=r,   Sᶻᶻ=r+bg²
∂ₓS⁰ˣ=bp,  ∂ₓSˣᶻ=bgp.
```

Thus `W=g e_z`, `∂ₓWₓ=p`, all other spatial velocity derivatives zero.
The tie gives `∇q=0` since drift and velocity change are perpendicular.
Equivalently the spatial data are realized locally by the projector with
`W=(px,0,g)` at `x=0`. This is a symbolic fixture with zero curl, not
CM’s full Poisson pattern or an admitted [dynamical solution](TENSOR-CONTINUITY.md).

Allow arbitrary `∂₀q` and `∂₀W`. For either derivative the product rule gives

```text
2 L K = (Lr) I + (LB) W Wᵀ + B [(LW) Wᵀ + W (LW)ᵀ].
```

Contract with `H=e_x e_xᵀ−e_y e_yᵀ`. Since `tr H=0` and `H W=0`
at the event, every term vanishes, including those from turning the
boost. In fixed components:

```text
H : L K = L(Kxx−Kyy) = ½ L[B(Wx²−Wy²)] = 0
H : D   = ∂ₓWₓ−∂ᵧWᵧ                    = p.
```

The advective contribution also vanishes separately here (`g∂z K=0`).
Imposing the speed tie in time would only restrict the rates already
eliminated. No weak-order truncation or conservation equation produced
the mismatch. This necessary test rejects both proposed identities for
this event; it neither generates slip nor rules out a more restricted
class of motions.

## A rate is not a history

For [infinitesimal displacement](../../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L4120-L4129)
`d`, differentiating `sym ∇d` at fixed coordinates gives `D` if
`∂₀d=W` there. Integrating `D` at a fixed point would then give a
**change** from a reference strain. Integrating along `dX/dx⁰=W`
instead samples successive positions of a material element. Even for
`K`, the two endpoint differences are respectively at the same position
and along that path. If either proposed equality held over an interval,
its corresponding difference would equal the integral of `D` there;
the event disproves that inference already to first order in the interval.

Neither integral supplies an initial signed strain. Nor can one simply
commute the material derivative through a displacement gradient:
`[W·∇,∂ⱼ]dᵢ=−(∂ⱼWₖ)∂ₖdᵢ`. [CM’s finite strain](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L764-L768)
also subtracts `½(∇d)ᵀ∇d`. Recovering finite shortening would require
a supported reference and a rule relating successive configurations.
Leave that recovery open; add no displacement or transported strain
state. Reserve observed shortening, slip and roll-up for comparison
after predictions are frozen.
