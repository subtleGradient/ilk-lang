# AT15 independent audit: when do equal planar loads stay equal?

## Analytic freeze

Target: [AT15](AMT-PLANAR-RATES.md), working-tree blob
`3473cdfbf9b1af6551eef7870e3df0274919e541` at HEAD `8b113d6`.
Check smooth compatible pairs on a common open disk, same fixed
plane, inertial bath and positive constant α, free solenoidal curl
system, velocity load only. Require equality throughout the common
forward domain, not just vanishing formal time coefficients.
Test the gauge, critical points, spatial continuation from a possibly
small wedge patch, and both wedge data zero. Recompute both lower
bounds in vector variables including local liftability; count
consecutive initial time derivatives with e and b supplied.
Exact analysis only. Under [admission](../../.tasks/task-shatter-relativity.md)
and the [source distinctions](RELATIVITY.md) this tests the leading
Minkowski system, not a physical evolution. Conditioning is separate.

## Verdict: both worst-case orders pass

The decisive distinction is whether the initial normal wedge B or
its rate is nonzero **somewhere**. The rate is already known:
`B_t = curl e` in planar scalar notation. Only the harmonic offset
needs analytic continuation. No analyticity of the waves is needed.

### Upper bound by the reciprocal complex derivative

Let `J(x,y) = (−y,x)`. Each r solves the vector wave equation by
`r_tt = −curl curl r = Δr`. Their initial half-difference h has
zero divergence and curl, hence is harmonic, and its initial rate
is zero. The static extension of h therefore is the half-difference
throughout the shrinking disk by wave uniqueness. In particular e
and b remain common. This argument uses no data beyond the disk.

Write `h = J grad u` and the mean as `J grad M` by simple
connectivity. Then `Δu = 0`, `B = ΔM` and `M_tt − ΔM` depends
only on time. Subtract a time-only double primitive from M to set
this residual to zero. The gauges can be taken smoothly by using
the disk center as base point on every slice. With `L = grad u·grad`
the scaled contrast is `4LM`. Its initial derivatives through
order three, divided by four, are

    LM,   LM_t,   LB,   LB_t.

Suppose the first two vanish. Ignore constant u, for which h is
zero. On a regular patch let `f = u + i v` be holomorphic and
`p = f′ = u_x − i u_y`. Each initial profile N from `M, M_t` is
locally a function of v because `LN = 0`. Thus with `s = |p|²`,

    ΔN = s N″(v),     LΔN = (Ls) N″(v).

If `B ≠ 0` somewhere, continuity and isolated zeros of p give a
regular open patch with `ΔM ≠ 0`. Equal second derivatives force
`Ls = 0` there. If B vanishes identically but `B_t ≠ 0` somewhere,
equal third derivatives do the same using `N = M_t`.

On this patch `Ls = 2 Re(p′ conj(p)²)`, so `Re((1/p)′) = 0`.
Holomorphicity gives `1/p = i c z + d` with real c and complex d.
Continue **the product** `(i c z + d)p = 1` across the entire
connected disk. This rules out zeros of p and any interior pole
without dividing at a candidate critical point. In complex vector
notation `grad u = conj(p) = s(i c z + d)`. Hence `L = s X` where
X generates a translation plus a rotation, and `[Δ,X] = 0` since
its linear part is skew. The wave `XM` has both initial data zero
on the disk and stays zero in its cone. This checks the angular
case even with a center on the excluded boundary. Neither a global
inverse for f nor continuation of N from the patch is required.

If both wedge data vanish identically, the two initial M profiles
are harmonic. Their linear interpolation `M(0) + t M_t(0)` solves
the wave equation and is killed by L. Thus order one suffices in
this subcase. It can be necessary: `r± = (t ± 1,0)` have common
constant slip, zero wedge and equal initial D but scaled contrast
`4t`.

### Lower bounds without stream gauges

Put `P=(y,x)`, `Q=(−x,y)`, `W=(−y,x)`, `v=xy`, `S=x²+y²`.
Use `r± = R ± P`. All basis vectors are solenoidal, as is vQ
since `Q·grad v=0`. Their scalar curls are `0,0,2` respectively,
and `curl(vQ)=S`. In both rows `e=R_t`, `B=curl R`,
`R_tt=J grad B` and `B_t=curl e`:

| Mean R | B | Initial e | Scaled load contrast |
|---|---|---|---|
| `(v+t)Q + t²W` | `S+2t²` | Q | `4t²(x²−y²)` |
| `tvQ + (t³/3)W` | `tS+2t³/3` | vQ | `(4/3)t³(x²−y²)` |

Indeed the contrast is `4P·R` since e cancels, `P·Q=0` and
`P·W=x²−y²`. At `(2,1)` the first unequal scaled derivative is
**24** in each row, at orders two and three respectively. All
lower equalities hold on an open disk, including spatial derivatives.
The first row checks the [earlier example](AMT-NONAXIAL-RATE.md);
the second has zero initial wedge but `B_t=5` at the center.

Both signs have nonzero r there initially (squared norms 25 and
5 by row). On a sufficiently small spacetime neighborhood, label
the flow lines of Jr at each time from a transverse segment. The
label β varies smoothly with time and has nonzero gradient parallel
to r, giving `r = l grad β` with `l = r·grad β / |grad β|²`.
Normal b ensures `e·b=0`. These local spatial charts need no
sustained orthogonality of the two Clebsch gradients.

### What is determined

Differentiating `H=|r|²` gives the three projections in AT15,
including the third-order subtraction `3e·e_t` from `H_ttt/2`.
Equal loads need not identify r: opposite nonzero constant offsets
perpendicular to a common constant slip stay indistinguishable.
Decay on a whole plane instead kills the harmonic difference.
Sharpness concerns consecutive derivatives on compatible local
data, not the minimal number of observations in another encoding,
a common preparation, or a closure for arbitrary jets.
