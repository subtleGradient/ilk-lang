# Independent audit of the locked slice inverse

## Freeze · AT260

Check the [AT260 draft](AMT-NULL-TWO-LOCK-INVERSE.md) against
[the locked law](AMT-NULL-TWO-LOCK.md). Recompute the energy current,
Gauss signs and reconstruction kernel. Demand uniform two-history
estimates including the restoring source, with no infrared cutoff,
support constant or derivative loss on the difference. Test deletion
of individual measurements on compatible whole-space data and
distinguish loss of stability from nonuniqueness. Analytic only;
no evolution admission or change to the recording rule.

## Verdict · passes on the stated image

The two-sided estimate holds for fixed nonzero h on the small
compatible class in three spatial dimensions. Each of the five
summands matters for uniform control **within this list**. The
inverse derivative on the field value buys stability even though
the longitudinal value is already determined by F. It is not an
additional independent entry.

### Current and constraint check

Use the [AT229 currents and time block](AMT-NULL-TWO-CONE.md)
and [lower entries](AMT-NULL-PUMP.md). For one clock `(a,g)` write
`M=(3−2a²+2|g|²)^(−1/2)`. Its energy is `Ma²−P` and flux
`−Mag`; at rest `dM=2 da`, `dP=da`. Thus the energy differential
is `3 da` and the flux differential is `−dg`. Maxwell stress in
G starts quadratically, the overlap at fourth order. The source
power `κz(p₀−r₀)` cancels `∂t(κz²/2)` without a flux correction.
Consequently the signed, rest-only subtracted density satisfies
`ρ_t=div(g+l)−div R_sp` with exactly the sign in AT260. Subtracting
the diagonal charge instead would destroy the linear density sensor.

Since `F₀ᵢ=−E_i`, differentiating the gauge action in E gives

    D = E − h(l−g) + R_D,
    R_D = h(vg−ul) + ∂_E N_overlap.

The last term is cubic or higher. Both `div D=0` and `div D_t=0`
hold, the latter by the curl equation. Applying Π with symbol
`kkᵀ/|k|²` and using compatibility therefore recovers
`h∇z` and `h∇(v−u)` as the projected E and E rate **plus**
their projected remainder and remainder rate. This projection is
contractive in both norms. No harmonic L² component survives at
zero frequency; in particular a constant phase offset is excluded.

### Source and norm check

Let `X=‖δV‖₂`. The pointwise local inverse of the canonical time
block takes the opposite momentum sources `(+κz,−κz)` and zero
gauge source to smooth source components. At rest their linear
contributions to `(u_t,v_t,E_t)` are `(κz/3,−κz/3,0)`.
The other source is `z_t=v−u`. Hence `DR_D S` starts with
`−hκz(g+l)/3`; it is not in general a spatial divergence.
For this product and every smooth remainder Q vanishing through
first order,

    ‖δQ‖_{Ḣ⁻¹} ≤ C ‖δQ‖_{6/5}
                 ≤ C (‖V₁‖₃+‖V₂‖₃) X.

The analogous L² bound uses the two sup norms. For a principal
term `C(V)∂j V`, `C=DR_D A_j`, integrate the derivative on δV
against a test function ψ. The term differentiating ψ costs
`C₀ d X ‖∇ψ‖₂` since `C(0)=0`; the two terms containing a background
derivative together cost at most
`C₀ X (‖∇V₁‖₃+‖∇V₂‖₃) ‖ψ‖₆`. Dual Sobolev closes this without
any uniform L² bound on either background. The energy flux error
already has an exterior divergence and costs only `‖δR_sp‖₂`.

Thus N differs by at most `C d X` from

    ‖δF‖₂ + 3‖δ(u+v)‖₂ + ‖δ(g+l)‖₂
      + |h| (‖δz‖₂ + ‖δ(v−u)‖₂).

Here the divergence is an isometry into Ḣ⁻¹ on curl-free L²
vectors, not on arbitrary fluxes. The remaining `|h| ‖δ(l−g)‖₂`
is bounded by `‖δF‖₂+C d X` by Gauss in L². Sum/difference
inversion and absorption give both inequalities; constants need
not stay bounded as h tends to zero. The positive canonical
Hessian with the additional κ block gives the stated distance
comparison by Taylor integration along small chart segments.

### Deletion tests

All data below are smooth near-rest slices; compact profiles
can be evolved locally by the regular locked system.

* **ρ:** equal clocks with zero spatial gradients and equal
  nontrivial rate perturbations versus rest. F and z vanish,
  the flux vanishes, and the equal-clock sector keeps F zero.
* **ρ rate:** equal clocks at unit rates with common spatial
  gradient `±∇f`. Their energies agree by parity, and again the
  field and its rate vanish. Both scalar deletions thus lose
  injectivity.
* **F in L²:** take clocks at rest, `D=0` and magnetic field
  `ε curl A` for fixed compact A with nonzero curl. The time
  inverse for E at prescribed clock rates is regular. The
  linear perturbation is pure Maxwell, so both longitudinal
  measurements and both density measurements are `O(ε²)` by
  the bounds above, against state size of order ε.
* **Longitudinal rate:** the [AT259](AMT-NULL-TWO-LOCK-HIDDEN.md)
  swapped flat releases agree exactly on all other entries:
  scalar energies interchange, flux is zero and F vanishes.
  Their differential rates are distinct. Even replacing the
  negative norm with ordinary L² of the rate loses uniform
  control as the profiles broaden.
* **Longitudinal value in Ḣ⁻¹:** at `π/2` the same pair retains
  order-one phase separation. Its background L³ sizes scale
  as `L^(−1/2)` and derivative sizes as `L^(−3/2)`. The common
  rates and common gradients have vanishing differences in L²,
  as do F and the differential rate, by the scaled linear
  expansion with physical L² error `O(L^(−3/2))` and oscillator
  error `O(L^(−2))`. The remainder bounds above then make all
  four retained terms vanish in the limit. Exact equality of F
  would also fix ΠF's electric value in every finite norm, so
  this deletion cannot destroy injectivity on this image.

### Why some large-scale control matters

Drop only the L³ size hypothesis. Put `g=l=a ∇f(x/L)` where
the gradient is in profile coordinates, f smooth compact and
nonconstant, and a fixed small positive amplitude. Take z,
magnetic field and D zero. Compare unit rates with `u=0`,
`v=L^(−3/2) q(x/L)` for compact smooth q equal to one on the
support of ∇f. These are compatible gradients of common spatial
potential `a L f(x/L)`. The reference has E zero. On the second
slice Gauss is satisfied pointwise by solving D zero:

    E = −h a L^(−3/2) ∇f(x/L) + O_a(L^(−9/2)).

The error follows from the cubic overlap effort and has fixed
scaled support. The two sup norms and L³ derivative norms can
be made uniformly small, each state is L², and X stays bounded.
But the leading E is longitudinal and has Ḣ⁻¹ size
`|h| a L ‖f‖₂`; the error costs only `O_a(L^(−2))` by scaled
dual Sobolev. Thus even the forward bound fails uniformly on
that enlarged class. This tests dropping a hypothesis, not
optimality of L³ among possible multiplier bounds. All conclusions
concern a common bath slice of the comparison law.
