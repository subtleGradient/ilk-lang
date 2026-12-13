# Does one scale rate predict general polarization?

## Analytic freeze · after `3cf70f4`

OURS. Test [AT11](AMT-SCALE-RATE.md) beyond its known azimuthal
class. Keep its leading inertial bath, units, zero other loads,
`div r=0`, `ṙ=e`, `b=curl r`, `ė=−curl b` and a spatial
`r=l grad β` lift throughout a local spacetime patch. Compare
smooth open-slice germs of `(e,b,D,D_t)`; require exact equality
and a different future inside the common η cone to disprove local
prediction. Try planar stream functions with harmonic differences.
Check `e·b=0` separately, distinguish an unknown axis within AT11
from general polarization, and state any stronger chart, support
or reachability assumptions left open. Control with full-slice
recovery. Under [admission](../../.tasks/task-shatter-relativity.md)
and the [source distinctions](RELATIVITY.md) this is a mathematical
falsifier only: no nonlinear stress, reaction or physical run.

## Result · one rate fails even for perpendicular slip and wedge

Write `H=α³D−|e|²=|r|²`. Two lifts with the same e and b on
an open ball differ there by a curl-free, divergence-free field h.
Inside the shrinking ball the free curl pair agrees by wave
uniqueness, so h stays fixed (`ṙ=e`). Equal H and `H_t` initially
say that h is perpendicular to the mean lift and to e. They do
not say it is perpendicular to `ė=−curl b`. In fact

    α³(D₊−D₋)_tt = 2 h·ė,      h=r₊−r₋.

### An exact polynomial pair

In Cartesian bath coordinates put `J grad ψ=(−ψ_y,ψ_x,0)` and
use z-independent streams

    u=(x²−y²)/2,   v=xy,   S=x²+y²,
    ψ± = ±u + v²/2 + tv + t² S/2 + t⁴/6,
    r± = J grad ψ±.

Here `Δu=Δv=0`, `grad u·grad v=0`, `Δ(v²/2)=S` and `ΔS=4`.
Thus `ψ_tt=Δψ=S+2t²` and both lifts are solenoidal free waves.
Their common fields are

    e = J grad(v+t S),       b = (S+2t²) ẑ.

These obey both curl equations, with `e·b=0` throughout. At zero
time `H±=S(1+v²)` and `H±_t=2vS`. Thus the tensor entries **and
their first rates** agree as functions, including every spatial
derivative. Yet

    α³(D₊−D₋) = 4 grad u·grad(t² S/2) = 4t²(x²−y²).

Take a small ball about `(2,1,0)`: e, b and the common H rate
are nonzero initially and the difference starts immediately at
its center. Even knowledge of the common normal to the plane
does not help. Both e and b agree for the entire comparison;
it is their contribution to the *change in r*, projected against
the hidden offset, that separates the loads.

**Spatial lift.** Both streams have nonzero spatial gradient
near this event. At each t use the planar flow of `grad ψ±`
from a fixed short transverse segment, and let β label the
starting point on that segment. The flow chart is regular and
smooth in t by local ODE dependence. Then `grad β` is nonzero
and parallel to r; `l=(r·grad β)/|grad β|²` gives `r=l grad β`
and `grad l × grad β=b`. This supplies single-valued local
charts even with nonzero wedge. It does not impose a spacetime
potential equation or the extra orthogonal-gradient condition
in the [radius rewrite](AMT-CHANNELS.md#from-fields-to-a-sample-and-back).

In fact that stronger condition fails here. It would imply
`Δβ=0` by `div r=0` and `l≠0`. A local planar harmonic conjugate
of β would then have gradient parallel to `grad ψ`, hence be
`f(ψ)` with `f′≠0`. This requires `Δψ/|grad ψ|²=−f″/f′` to
depend only on ψ. Initially the ratio is `1/(1+v²)`, whereas
`ψ=±u+v²/2` and `(u,v)` are independent coordinates there.
The stronger class remains open beyond AT11.

### If only the azimuthal axis was withheld

For the [AT10 class](AMT-ORTHOGONAL-RADIATION.md) with an
unspecified fixed straight axis, both e and `−curl b` are
azimuthal. If either is nonzero anywhere on the comparison ball,
it is nonzero on a subpatch. There its directions span the
plane normal to the axis (azimuth varies on any open set).
That determines the unoriented axial direction. Project onto
that plane: the radial lines through two projected points
perpendicular to their nonparallel field directions intersect
at the projected axis. Thus both lifts have the same axis and
[AT11](AMT-SCALE-RATE.md) applies. If both fields vanish on
the ball, e has zero wave data and stays zero in its cone;
r and b are stationary there. This proves local uniqueness on
compatible germs, not stable axis estimation from noisy data.
Merely supplying a direction without azimuthal polarization
does not give AT11's reduction.

### Scope and control

The polynomial is local. One can multiply each initial stream
and its rate by a smooth compact 3D cutoff equal to one on the
ball **before** applying `J grad`. Divergence still cancels and
the vector wave reproduces the example inside the cone. This
extension need not retain perpendicularity or Clebsch lifts
outside it. No globally constrained compact pair or reachability
from zero r is claimed. On a whole smooth decaying slice the
difference of two lifts with equal b is harmonic componentwise
and vanishes by decay. With a known zero-r release, integrating
e also recovers r using history. Neither is a local snapshot.

All comparisons use the leading η cone and the first nonzero
load coefficient; transport bath, slice, derivatives and data
together under boosts. The result excludes this particular
scalar rate as sufficient local data, not every scalar encoding
or every restriction on allowed histories.
