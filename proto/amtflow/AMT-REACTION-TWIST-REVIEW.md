# Independent audit of AT171: rotating polarization

## Freeze

Check [AT171](AMT-REACTION-TWIST.md) against the hypotheses of
[AT170](AMT-REACTION-PRODUCTION.md). Recompute the unrestricted variation,
positivity at fixed pitch, resonant and plateau identities, local cone
direction, and exterior work through the envelope weight-three coefficient.
Reject the reduction if it requires a local rotation symmetry, misses a
transverse or scalar contribution, or loses strictness at marginal work.
Analytic launch test only.

## Verdict · passes within the stated launch class

Reviewed AT171 at `eb08c48` against AT170 at `9c61155`. The twist removes
the perpendicular work variation **without** removing the perpendicular
velocity from the cone load. The latter strengthens the contradiction.

### Check the unrestricted variation first

The transverse rotation commutant is spanned by I and J. Symmetry removes
J from each diagonal quadratic block; the I cross term is a divergence.
For the remaining cross term `χ u_x·J u`, integration by parts and
`Jᵀ=−J` give two copies of `−χ J u_x`. At arbitrary pitch k, on `u=s h`,
`h_x=k J h`, the full Euler derivative is therefore

    μu−2χ J u_x−νu_xx
      = [(μ+2χk+νk²)s−νs_xx] h − 2(χ+νk)p J h.

At any other pitch the last term could pair with a gyroscopic rate.
At `k=κ=−χ/ν` it vanishes identically. Nonnegative quadratic work on
`s=S(x/L)` then requires `μ_*=μ−χ²/ν≥0`: the mass term scales as L
and the envelope gradient term as `1/L`. This uses positivity as a
hypothesis, not a consequence of stationarity. The pitch stays fixed.

### Audit the change of jets

At each point a **constant** rotation takes the transverse jet to
`(s h₀,p h₀+κs J h₀)`. For example the handed invariant `u_x·J u`
becomes `κs²`, so one must recompute b in `f=b s²+d s p+c p²`.
No derivative of a rotated evolution law is being taken. Subtracting
translation means using `F+U_x`, including `κs J h` in the outgoing
gradient and translating the scalar data too.

By the [signed principal test](AMT-REACTION-COMPRESSION.md#2-check-the-resonant-row-first),
the cold +1 compression of the first principal correction vanishes.
On scalar jets this excludes **all** outgoing-gradient times scalar
couplings in the outgoing block, including J multiples. On twisted
outgoing jets it gives `f_p=0` in resonant rows. The projected reverse
rate is thus `s(lᵀz+mᵀz_x)`. A constant scalar plateau overlapping
the wave leaves no linear translation residual there. Its mixed work
coefficient is

    zᵀ [(μ_* l+M b) ∫s² dx + (ν l+M c) ∫p² dx].

Both columns vanish by dilation. Since M preserves speed blocks and
is positive, resonant `c=d=0` implies `l=b=0` there even at `μ_*=0`.

### Compare speed and work on the same preparation

On slower blocks set `Z_x=−G⁻¹ f`, `G=I−Λ`. At fixed s, h and Z the
gradient derivative in p divided by δ is `w=(h,0,−δG⁻¹ f_p)`.
The translated scalar quadratic residual cancels for every p; the
transverse quadratic residual vanishes by half-turn symmetry. Thus
`(I−P_char)w=O(δ²)` in **every** block. In the symmetrizer quotient
only the cold outgoing h projection survives at order two, giving
`∂p P` including the derivative of `−s mᵀG⁻¹ f`. Meanwhile
`r_t=−δ(p h+κs J h)+O(δ³)` under the
[rest-bath bound](AMT-REACTION-BIDIRECTIONAL.md#1-which-two-way-laws-are-tested).
The two axes give `A≥(1+κ²)/a` and `3C≥1/a`.

On the wave the scalar variation starts at order two and its residual
at least at three. The incoming variation has no linear term on this
launch by opposite transport. On each exterior taper only quadratic
scalar work contributes at order four. For derivative order i positive,
pairing `∂x^(i−1)Z_x` with `Z_x` gives sign `(-1)^(i−1)` by parts
and `(-1)^i` by matrix transpose since K commutes with G. Flat ends
therefore leave only the endpoint term from M, equal in sum to
`+∫wave Zᵀ M f dx` by `G Z_x=−f`.

After integrating the `−νs_xx s lᵀZ` term by parts, the plateau
identities cancel the undifferentiated Z terms except `s p dᵀM Z`.
Integrating that term once gives `½s² dᵀM G⁻¹ f` of weight at most
two. The other remainder `−νs p lᵀG⁻¹ f` contributes `−νlᵀG⁻¹c`
at weight three. Taking the amplitude coefficient before dilating the
envelope, the [asymmetric rise and fall](AMT-REACTION-GRADIENT-SPEED.md#2-isolate-one-term-in-the-work-derivative)
therefore requires

    0 = μ_* C + ν A + ν² lᵀG⁻¹M⁻¹l ≥ ν(1+κ²)/a > 0.

The square uses only slower blocks and is absent if there are none.
This confirms the obstruction even at marginal positivity. It requires
freely preparable rotating profiles and scalar returns, and the loaded
cone on those profiles; a cone tested only on collinear jets would
not suffice. No material-frame rotation or physical evolution follows.
