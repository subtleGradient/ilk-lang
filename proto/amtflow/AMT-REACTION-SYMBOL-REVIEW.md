# Independent review of AT172

## Freeze

Audit [AT172](AMT-REACTION-SYMBOL.md) analytically. Reconstruct
the averaged symbol and plateau identity including pressure and
handed terms. Check the prepared launch, derivative count and
compact Euler witness, including the exceptional order. Test the
claimed open corner against the inherited hypotheses and distinguish
a free pairing from a conserved law. No simulation.

## Verdict · passes for the stated launches

Reviewed the AT172 text at Git blob `eac85ca`. The higher-order
contradiction holds. At order zero, resonant production remains
unresolved by this test. The distinction is between orders of the
integrated quadratic work **after** eliminating time derivatives and
divergences, not orders visible in a particular density.

### Symbol and plateau

A compact profile with positive cost still has positive cost for
rotations near the identity, so averaging cannot kill the form.
With `D=∂x`, the coefficient of `D^j` has transpose parity `(-1)^j`.
Intersecting with the rotation commutant leaves I at even orders
and J at odd orders. On real rotating waves with a long smooth
cutoff the two costs per unit envelope norm approach `A(k)±B(k)`,
with A even and B odd. Thus `A≥|B|` everywhere. A is nonzero,
has positive leading coefficient and strictly outranks B when B
is present. At degree two this permits a zero minimum: the
[AT171 twist](AMT-REACTION-TWIST.md) still gives a strictly positive
speed contribution `ν(1+κ²)/a` there.

The key plateau check is that the [signed principal test](AMT-REACTION-COMPRESSION.md#2-check-the-resonant-row-first)
annuls the **whole** outgoing gradient block on scalar jets.
Otherwise a term proportional to `p J h` times the plateau could
pair with odd work. What remains perpendicular is proportional to
`s J h`, so odd work integrates to zero by skew-adjointness of
odd powers of D. In the scalar variation only M survives, and the
pressure integral is `[s²/2]` times d, hence zero. The linear
translation residual on the taper has disjoint support from the
wave, so cubic work cannot change this mixed coefficient.

For `s=S(x/L)` the even terms scale as `L^(1−2j)`. For `N≥2`
the unique lowest power forces `μ_N l=0`; the remaining independent
powers give `M b=M c=0`. M is positive definite. The principal
test on outgoing jets separately gives `d_res=0`. Hence the slower
preparation `Z=−G⁻¹d s²/2` is compact and cancels `G Z_x+d s p`
everywhere, with no inversion on resonant entries.

### Node and compact witness

At `s=0`, both Z and its derivative with respect to s vanish.
The order-one principal mixing out of h into scalar rows is zero
there since `f_p=d s`; transverse quadratic rates on pure outgoing
data vanish by half-turn symmetry. Thus `(I−P_char)h` starts at
order two, and the continuous cold symmetrizer projects that order
onto h in the speed quotient. The [AT168 load](AMT-REACTION-BIDIRECTIONAL.md#1-which-two-way-laws-are-tested)
requires `3C p²≥p²/a`.

After subtracting translation all rates start at least at order
three in amplitude. Only the outgoing variation has a linear term:
rotation excludes scalar cross work and distinct speeds exclude
incoming cross work. Substitution of Z and `Z_x` adds at most one
spatial derivative to a cubic monomial. Even a perpendicular cubic
with three derivatives paired with odd work reaches only `2N+2`.
Taking the amplitude coefficient first, the unique weight `2N+3`
therefore tests `C ∫D^(2N)s p³`.

For a concrete witness set `m=2N≥4` and multiply
`x+x²/2+x^m/m!` by a smooth compact cutoff equal to one near zero.
At zero the only nonzero derivatives of p have orders `0,1,m−1`,
each with value one. In `D^m(p³)` the only surviving partitions
are permutations of `(m−1,1,0)`, giving `6m`. The other Euler
term `−3D[(D^m s)p²]` gives `−6`. A nonnegative nonzero bump
supported sufficiently near zero thus yields a strictly positive
first variation. If the original integral vanishes, adding a
sufficiently small positive multiple of this bump makes it nonzero.
At `m=2` the integrand is `D(p⁴)/4` instead.

### Endpoint

At `N=0`, `c=0` but `M b=−μ₀ l` permits a resonant b.
Without it the [AT170 return](AMT-REACTION-PRODUCTION.md#3-the-exterior-term-and-its-sign)
leaves only `s² dᵀ M G⁻¹ f/2` beyond the local pairing, of
weight at most one here. The weight-three coefficient `μ₀ C`
cannot vanish. With it, choose a resonant covector t and include
`(tᵀz) u_x·u_xx` in cubic work. Its linear transport derivative
integrates to zero because all three factors travel together.
On the slower-prepared launch its quartic contribution is
`−(tᵀb_res)∫s p³`, by one integration by parts. This coefficient
can match `μ₀ C` on the collinear test. Conservation for mixed data
would require further identities; this cancellation establishes
no example of a law. The audit assumes unrestricted compact data
at each fixed scale and gives no exclusion for a restricted band.
