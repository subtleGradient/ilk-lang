# Does observer packing reproduce signed axial compression?

[PP’s ledger and projector](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L145-L177)
charge ambient, longitudinal and shear loads against unity. With positive
capacities, regular remaining `q=α_s²` lies in `(0,1]`. The spatial
projector gets reciprocal weight, so [comoving packing](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L713-L726)
increases equally along all axes as reserve falls. But [shear-free motion
in unit ambient](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L449)
already gives mixed momentum and a directional spatial term when viewed
in moving coordinates. Its special `q=γ⁻²` is not a rule for changing
observers at fixed load.

[CM](../../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L169-L188)
starts with shortening along z and expansion across it. A 45° rotation
resolves the principal difference into maximum shear. Only then do offset
fronts moving oppositely supply the gradient and couple that turn the
intervening material. Mistaking a rotated component for this motion would
skip the second premise. See [onset](../../sources/wiki/onset.md) and
[tensor](../../sources/wiki/tensor.md).

## Frozen readout and prediction

Given one full lower tensor per fixture in orthonormal Minkowski coordinates,
symmetrize before extracting `E=(S_spatial−I)/2`. Extending that readout
outside the comoving frame is our test. CM supplies only a later comparison.
No field derivatives, sliding, stress law, evolution or observations enter.

For **any** inertial observer write `w` for the spatial part of normalized
four-velocity in that frame. Substituting `h=η+uu` gives

```
S = η/q + (1/q−q) uu
2 nᵀ E n = (1/q−1)|n|² + (1/q−q)(w·n)² .
```

Both coefficients are nonnegative. Every nonzero spatial direction is
strictly positive for `q<1`; at unity the entire readout vanishes. At zero
the reciprocal is undefined. For boost speed `v` in units of c, the axial
excess over the transverse value is `D=(1/q−q)γ²v²/2`. Reversal leaves it
fixed but reverses `S⁰ⁱ=−S₀ᵢ`. In principal lateral/axial axes `l,a`,
contracting with `(l+a)/√2` and `(l−a)/√2` predicts `−D/2` tensor shear,
`−D` engineering shear, **not** stress. In fixed x,z axes for an oblique
boost along `(3,0,4)/5`, predict `−7D/25` engineering shear instead.

The [exact check](../../shatter/amt_axial_check.py) builds lower samples
by transforming the whole rest matrix, independently of that formula.
Cross `q=1,1/2,16/25` with speeds `0,8/17,3/5`, axial and oblique directions,
both boost signs and rest skew `A₀₁=A₂₃=0,±1/32`. These skew injections
test cancellation only; no claim of ledger admission for arbitrary skew
at fixed q. Include the shear-free tied case `16/25,3/5`. Reject nonpositive
or superunit q, lightlike and superluminal speeds, zero axis, incomplete
sample and repeated plane axis. Freeze the ordered principal rows before
comparison. For `q=1/2,v=8/17` along z predict `D=16/75`.

## Comparison

Use CM’s signed matrix with illustrative `ε₀=4/25, ν=1/3`, chosen to
challenge a magnitude-only test. These numbers never generate a sample.

| Readout | x | z | 45° tensor shear | signed x−z (engineering) |
|---|---:|---:|---:|---:|
| PP observer | 1/2 | 107/150 | −8/75 | −16/75 |
| CM example | 4/75 | −4/25 | 8/75 | 16/75 |

**Equal magnitude, opposite principal difference, opposite axial sign.**
Changing plane orientation can reverse a shear convention but cannot make
the positive axial value negative. This rules out direct identification
of these readouts under the stated assumptions, not CM’s sliding mechanism.

## Receipt

All 18 parameter rows passed the exact checks, including reversal and skew
variants; nine invalid inputs rejected. Synced via `tools/ilk-remote --lane
cm-axial --no-merge cake`. Cake lacked `timeout` and rejected the attempted
data limit. The successful bounded invocation in the synced lane was:

```sh
ssh lila@cake 'cd ~/ilk-lanes/cm-axial && nice -n 10 python3 -I -B -' <<'PY'
import signal, resource, runpy
signal.alarm(15)
resource.setrlimit(resource.RLIMIT_CPU, (10, 10))
print(resource.getrlimit(resource.RLIMIT_DATA))
runpy.run_path('proto/amtflow/shatter/amt_axial_check.py', run_name='__main__')
PY
```

SHA-256, script bytes then pre-comparison `repr` of the ordered rows:

```
92cd25131211008a4366e12208b04b0a36cc31bf3f69979f04176cd6c540a9c5
1db9a78e4b7dc40f0a60dd18f4489b9e07aa75ebb1a34917eb246d10ea17d3f3
```
