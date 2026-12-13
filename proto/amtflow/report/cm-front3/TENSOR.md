# Tensor samples are the state

[PP §3](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L158-L209) starts with a normalized timelike direction and projects onto the space orthogonal to it. One pressure reserve determines the symmetric rest diagonals; transverse slip and rotational shear occupy oriented skew pairs. [PP §5](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L435) evaluates the symmetric mixed term in a moving, shear-free example. Reversing the motion reverses that term. Treating every point as already at rest in the same coordinates loses this distinction.

**Engineering decision.** Sample the tensor in a common coordinate system. No evolving velocity, pressure, potentials, particles or walls alongside it. Physical observables must be recoverable from tensor samples, including neighbors and earlier times where needed. A derived surface is disposable [display geometry](../../shatter/face_index.py). The [displacement test](BACKEND.md) is a separate instrument. Its velocity archive cannot initialize this simulator.

## Two representations, different scopes

| Float64 coordinates | Bytes/sample | Scope |
|---|---:|---|
| `q, U01, U02, U03, U23, U31, U12` | 56 | [Known comoving frame](../../shatter/amt_packed.py) only |
| `q, S^01, S^02, S^03, A01, A02, A03, A23, A31, A12` | 80 | [Common-frame candidate](../../shatter/amt_sample.py) for the subcritical PP §3 family |
| All entries | 128 | Full lower matrix for comparison |

Here `q` is minus the **rest** temporal tensor component, not a pressure field kept beside the matrix. `A` entries have lower indices. The sign of the time-space symmetric part changes on raising both indices. The following inversion is ours, with Minkowski signature `−+++`:

- For `0 < q ≤ 1`, the mixed trace `η:U = q + 3/q` selects the smaller root. With `d = 1/q − q` and `pᵢ = S^0i`, normalization gives `k = d γ²`, `p = k β`, so `k = d/2 + hypot(d/2, |p|)`.
- For `k > 0`, recover `β = p/k`, `S₀₀ = −q + p·β`, `S₀ᵢ = −pᵢ`, `Sᵢⱼ = δᵢⱼ/q + pᵢ βⱼ`. This is the symmetric sector's frame, not an identification with every material velocity. At `q=1`, `p=0` the symmetric part is Minkowski; no unique frame can be read there. At `q=0` the reciprocal representation stops.
- Derive `P_static = Pc q` from [PP §2](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L149-L157). In the [flat weak limit](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L225-L246) differentiate symmetric and skew terms separately. Forming a rounded sum first can erase small skew signals. Importing a rounded matrix cannot recover bits already lost. No claim of conditioning arbitrarily close to rest or yield.

## Recording contract

[AMTGRID1](../../shatter/amt_record.py) streams every node of a fixed Cartesian grid at regular intervals. The entire header is 40 bytes: eight-byte format identifier, four little-endian uint32 counts `(nt,nx,ny,nz)` and float64 spacings `(c Δt, Δx)` in metres. Equal spatial spacing, zero origin, common frame and component order are format conventions. Payload: little-endian float64 `[time,10,x,y,z]`, 80 bytes per node per time. No per-node coordinates, frame counters, cavity IDs or second field histories. Keep the experiment recipe and provenance separately.

Read patches with a read-only memory map; include one neighboring sample on either side in each differentiated direction for centered differences. The [recording checks](../../shatter/amt_record_check.py) on both hosts recovered five synthetic 33³ grids and a selected patch byte-for-byte, including a tiny skew component. Patch pressure and interior divergence matched full-grid reads exactly. Invalid spacings, incomplete or overlong writes, trailing bytes and zero reserve were rejected. This is a lossless recording of supplied tensor coordinates, not a physical trajectory or an admitted post-yield format.

## Evidence and limits

Preprint blob `03763aebdefad695680bbf4619936bdbfe4d0572`. Run from repo root on each remote:

```sh
nice -n 10 ilk-python proto/amtflow/shatter/amt_sample_check.py
nice -n 10 ilk-python proto/amtflow/shatter/amt_record_check.py
nice -n 10 ilk-python proto/amtflow/shatter/amt_packed_check.py --bench
```

All six [common-frame algebra checks](../../shatter/amt_sample_check.py) passed on tosh and cake. Eight independent transformed matrices on a 2³ grid: max absolute entry error `8.88e-16`, max dimensionless frame error `3.34e-16` or less. Flat rest was exact. A synthetic 4×5×6×7 spacetime stencil matched the explicit raised-matrix divergence within `1e-13`. Two skew contributions cancelled; reversing one sign gave `−2e-25` instead of zero. This tests arithmetic, not the physical magnitude of a signal.

All three [rest-frame checks](../../shatter/amt_packed_check.py) passed. Contiguous component planes beat interleaved samples on both CPU read reductions at 33³, 65³ and 129³. At 129³ the mixed read took 11.76 vs 29.82 ms on tosh, 3.47 vs 9.91 ms on cake (median of ten alternating batches, excludes packing). Start with component planes; benchmark the eventual update separately. These tests establish neither a globally optimal layout nor sufficiency for the [next time step](../../../../.tasks/task-tensor-step.md).
