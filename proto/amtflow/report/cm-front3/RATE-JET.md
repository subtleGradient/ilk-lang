# Can two independent tensor rates balance the compression jet?

Binyamin [subtracts motion and shear loads from ambient capacity](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L145-L177).
The remaining `q=α_s²` weights the timelike direction and its reciprocal
weights the spatial projector. [Linear stress](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L226-L235)
measures the departure from η. In the [unit-ambient shear-free example](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L435),
`q=γ⁻²` ties that weight to the boost and yields momentum even without
skew. Removing the mass-flux term from the expanded momentum equation
[assumes continuity of the dynamic density envelope](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L466-L478).
We relax the time tangent to that example as a mathematical control.

Zero skew **and** zero skew derivatives remove the [torsion source](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1774-L1798).
With zero symmetric contortion that leaves Levi-Civita (LC), which can
still act on stress. Lean v6.1 [`covariant_metric_divergence` and `flat_connection_divergence_limit`](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4520-L4539)
give both ordered connection terms and require **all** Γ zero for that
reduction. See the [tensor guide](../../sources/wiki/tensor.md).

## Frozen protocol

* Given the [synthetic tensor and spatial jet](../../sources/TENSOR-FIRST-SLIP.md#minimal-discriminating-control-a-transverse-drift-through-compression)
  of the [covariant test](../../sources/TENSOR-COVARIANT-JET.md), take `h=0`,
  constant `Pc`, no drive, dot `=∂₀` with `x⁰=ct`. Cross `g=±1/8,±1/32,0`
  with `p=−1/16,0`. Keep `q=1−g²` at the point, `A=∂A=0` throughout
  the jet. Only the time derivatives of `q` and z boost `w_z=v_z/c`
  are free. No evolution or observations.
* Build exact rational matrices. Raise stress with η, invert lower S
  for LC. For partial and LC separately, extract the constant and two
  columns of the undivided 0,z rows. Report rank before solving. Require
  exact substitution in all four rows and check x,y on each basis;
  distinguish free rates from inconsistency at rank loss. Check drift
  reflection and the zero-gradient control. Stop on any arithmetic,
  inversion or substitution failure.
* Only after solving, score `q̇+2g ż` (boost tangent) and `q̇−g²p`
  (envelope, identifying `1−q` with normalized dynamic load) separately
  by exact zero. Check the tied-row rates against the `h=0` weak-jet
  comparison. Freeze independent results before consulting the separate
  rate-split derivation. Agreement is not a pass criterion.

## Independent results

**Both operators admit a unique pair on each nonzero sampled drift.
Under compression neither pair lies on the boost tangent or meets the
envelope rate.** With `Q=q̇`, `Z=ż=∂₀w_z`, `p=−1/16`, the exact solutions are:

| Rows | g | Q | Z |
|---|---:|---:|---:|
| Partial | 1/8 | −8001/3998720 | −63/7810 |
| Partial | 1/32 | −2094081/17129553920 | −2046/1045505 |
| LC | 1/8 | −127/64520 | −33566529/4163346560 |
| LC | 1/32 | −2047/16760840 | −2199026398209/1123703566369280 |

Reflecting g reverses only Z. For `p=0, g≠0` on the grid both rates
vanish. At `g=0` both p labels supply the same tensor jet: `S=η`,
`∂ᵢS=0`. Both systems have rank one, `−Q=0` and Z free. The two
comparisons then hold vacuously; neither p nor the boost rate is recovered.

### How to reproduce the rows

The [checker](../../shatter/amt_rate_jet_check.py) starts from the lower
matrix and x derivative, reading `q=1/S_yy`, `g=−S_0z/(q⁻²−1)` off rest.
It differentiates `S=η/q+B n nᵀ`, `n=(−1,0,0,z)`, `B=(1/q−q)/(1−z²)`
before setting `z=g`. Substituting `B=q⁻²−1` **before differentiation**
would silently restore the tied rate. It inverts S by elimination,
checks `∇S=0` with lower indices and contracts the full η-raised
deviation `H=T/Pc` in the [ordered divergence](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4520-L4524).
The x,y rows vanish for the constant and both trial columns; substitution
of the solved rates gives four exact zeros in all 20 cases.

Here is an independent simplification of that matrix calculation.
Write `s=g²`, `r=1/q`, `D=r−q`, `M=r−1`, `γ²=r`. Use a **constant**
boost to rest at this point, dividing both transformed divergence rows
by γ. In these coordinates `H=diag(s,M,M,M)` and the derivative covector
of lab time is `γ(1,0,0,g)`. Hence the lower strain derivatives, divided
by γ, have diagonal `−(1,r²,r²,r²)Q` and mixed `0z=−D r Z` for the time
derivative, g times these for the z derivative, and only `0x=−D p` for
the x derivative (include transposes). In particular the LC trace is
`−r ∂λq`. Using [the Christoffel formula](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1783-L1788)
on these matrices gives the following compact system:

```text
−a Q   + g D r d Z + D d p = 0
−g c Q +   D r e Z         = 0

partial: a=d=e=1, c=r²
LC:      a=1+s r/2+3M r³/2, c=r²+M r/2−s q/2,
         d=1+M r, e=1−s q=q²d
```

For example, the two LC corrections to the partial time row are
`−r s Q` from the trace and `s r Q/2+M[D r(p+g r Z)−3r³Q/2]` from
the free-index contraction. The original lab rows are `r` times the
sum of each displayed row and g times the other. Thus their determinant
in `(Q,Z)` is `−r² D (a e−s c d)`. Where nonsingular:

```text
partial: Q = q(1−q²)p/(q²−s),      Z = g q p/(q²−s)
LC:      Q = 2(1−q²)p/(1+q²),      Z = g(2+s−s q³)p/[(1+q²)e]
```

* LC has `a e−s c d = d e(1+q²)/(2q)>0` for `0<q≤1`.
  Partial has `1−s r²`, so the formal extension to `s=(3−√5)/2`
  has rank one: the second row fixes `Z=g r Q/D`, leaving `D p=0`
  in the first. Inconsistent for `p≠0`; one free rate otherwise.
  This pole is outside the weak test. No inverse at `q=0` is used.
* For `0<s<1` away from the pole, Q and `g Z` have the same sign
  for nonzero p. The envelope errors `Q−sp` are `sp/(q²−s)` (partial)
  and `sp(1+2q−q²)/(1+q²)` (LC). Both operators give `Q~2sp`,
  `Z~gp` at weak drift. The envelope comparison uses the extra
  identification of dynamic load with `1−q`; it is not a new load law.
* As a check against the [tied calculation](../../sources/TENSOR-COVARIANT-JET.md#connection-check),
  put `Q=−ṡ`, `Z=ṡ/(2g)` **only now**. For LC the lab coefficients
  of `ṡ` in rows 0 and z/g are `1+6s+O(s²)` and `3+17s/2+O(s²)`;
  both p coefficients are `2s+5s²+O(s³)`. Each operator therefore
  requires `Q~2sp` from time alone versus `Q~2sp/3` from z alone.
  The checker also prints each exact tied Q separately. Allowing two
  rates balances the rows by departing from the example's tangent.
  This does not supply a physical continuation or a skew source.

### Receipt

Base `018b0b81`, [upstream pin](../../sources/README.md#editions-and-navigation)
`b31ebfc`. Protocol prefix Git blob `a886a941ae968affb60e0e24c6a319ec6088775d`.
Run the checker with `python3 proto/amtflow/shatter/amt_rate_jet_check.py`
and assertions enabled. `tools/ilk-remote cake --lane cm-rate-jet --no-merge --rm`
ran Python 3.9.6 at nice +10 with 30 CPU seconds. The first resource-limit
setup failed before execution (`ValueError: current limit exceeds maximum
limit`); successful run used a 512 MiB RSS guard sampled every 20 ms,
reported child peak 10,944,512 bytes, exit 0. Lane removed.

```text
SHA-256
checker   7627605ae7fc33ee7560f061e79972bf322e7db1364ba04735450b8ed37ac564
stdout    04dbbec0e9a66062d3ec48664bd140189f449e4c307718d615dc5c6fce766898
```

## After the independent freeze

The result through the receipt above was frozen as Git blob
`88ed60070733caa6e1b4fb5f6025085bcab40d3d` before reading the
[rate-split derivation at f40992d](../../sources/TENSOR-RATE-SPLIT.md#no-skew-growth-four-stress-rows).
The no-growth results agree: its `h` is `−Q` (not the constitutive
coefficient set to zero in the protocol), `a_z=Z`, and its `(C,N,L,M)`
are `(a,c,d,e)` here. Its positive determinant uses the opposite first
column. The partial rank condition is identical since `q(1+q−r)=q²−s`.

One can also release a transverse boost rate `X=∂₀w_i`, `i=x,y`, in
the algebra. In the same constant rest basis it adds `−D r X` to
`∂′₀S′₀ᵢ` and g times that to `∂′_zS′₀ᵢ`, plus transposes. The partial
row gains `D r X`. The trace is unchanged and the diagonal rest stress
picks out just `s δΓⁱ₀₀=−s q D r X`, so the LC row gains `D r e X`.
Neither longitudinal row changes. Thus zero transverse rates are forced
off rest, and invisible at rest. This last check is algebraic; the
matrix run tested the two-column jet specified above.
