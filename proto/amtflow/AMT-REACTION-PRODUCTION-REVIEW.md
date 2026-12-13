# Independent audit of quadratic production

## Freeze AT170

Review [AT170](AMT-REACTION-PRODUCTION.md), working blob
`c91f954863171eda8c09457d7dae769b26443c93`. Analytic falsifier only,
in the same launch bath with apparatus jointly transformed; see
[admission](../../.tasks/task-shatter-relativity.md).

Try to retain a resonant undifferentiated source, reverse the taper
sign by shifting both endpoint values, or recover a quartic term from
derivative work, nonlinear work or principal mixing. Recompute the
weight-three coefficient independently. Reject the contradiction
if an allowed term can change its sign; flag any extra hypotheses.
Check the pure pressure limit and a nonsymmetric derivative block.

## Verdict · the contradiction holds

The nonnegative quantity is the **coefficient** left after combining
wave and return, not the work on the tapers. In fact one can arrange
zero net taper work and recover the same coefficient. I use the free
signed data, smooth finite-jet work and continuous symmetrizer of
[AT168](AMT-REACTION-BIDIRECTIONAL.md) and
[AT169](AMT-REACTION-COMPRESSION.md), with AT170's additional scalar
positivity and cone assumptions. This tests a proposed law at release,
not physical admission.

### Can a resonant source survive?

For the cold +1 space E the restriction of `H(I−P_char)` is positive
semidefinite to first order for either sign of the amplitude. Its
linear coefficient must vanish: the cold right factor kills E, so
continuity of H suffices. Since `H₀` preserves E and is invertible
there, the entire E-to-E principal correction vanishes, including
off-diagonal entries. On outgoing data this kills `d_i s+2c_i p`
in each resonant row. On scalar data it kills the reverse coefficients
of `p z` and `p z_x` separately. It says **nothing directly** about b.

Test independent amplitudes ε for the wave and η for a scalar
plateau. In the translated derivative the linear residual `η G z_x`
is supported away from the wave. Thus no cubic density, even with
derivatives, contributes at `ε²η`. The quadratic work gives the vector
identity

    (μ l+M b) ∫s² + (ν l+M c) ∫p² = 0.

Here the plateau is constant wherever f is supported, and `∫sp=0`.
Dilation separates the coefficients. Linear conservation gives
`[K,Λ]∂x=0` as a polynomial identity on arbitrary compact data,
so M cannot mix distinct speeds. In the resonant block `c=0` now
forces `l=0`, then `b=0` by positive definiteness. This does not
kill m, but the resonant gradient is set to zero. There is no
division by a vanishing gap.

### Reverse the return

On the slower blocks put `D=G⁻¹∫f dx`, `T=MG`. For left and right
collar values `L,R=L−D`, direct integration from left to right gives

    exterior = (LᵀT L−RᵀT R)/2 = (L−D/2)ᵀT D.

Thus `L=0` gives a negative return for nonzero D, `L=D` a positive
one. A common shift k changes it by `kᵀM∫f`, exactly opposite to
the change in wave work by the plateau identity. For `K_i ∂x^i`,
`i≥1`, put `y=Z_x` on one taper. Its pairing is
`∫(∂x^(i−1)y)ᵀ K_iᵀ G y`. Transposition and integration by parts
multiply it by `(-1)^i (-1)^(i−1)=−1`; y is flat at both ends.
For example a skew first-derivative matrix in a repeated speed
block gives zero pointwise even if the taper turns in scalar space.

### Audit at a centered return

Choose `L=D/2`. Fix the entire compact preparation before taking
δ small. For `F+U_x` the wave scalar residual starts at order
four: order two cancels and the half-turn excludes odd powers
along `(δs h,0,δ² Z)`. The scalar work variation starts at two,
including variation of cubic work. Both transverse residuals start
at three; only outgoing quadratic work has a nonzero order-one
variation, parallel to h. On the exterior scalar variation and rate
start at two each; nonlinear corrections start at four each.
Transverse rates there vanish by symmetry. Thus the centered return
removes the entire exterior quartic integral.

Write `q=lᵀZ`, `W=μs²+νp²`. The remaining wave coupling is

    ∫(μs−νs_xx)s q = ∫W q + ν∫sp q_x.

Since `M f=−l W+M d sp`, one has
`W q=(ZᵀT Z/2)_x + ZᵀM d sp`. The endpoint difference is zero
by centering. The second term integrates to `½∫s² dᵀM G⁻¹ f`,
of weight at most two. Meanwhile

    q_x = (lᵀG⁻¹M⁻¹l) W − (lᵀG⁻¹d) sp.

Only the `νp²` part of W contributes at weight three in `νsp q_x`.
This gives **plus** `ν²‖G^(−1/2) M^(−1/2) l‖²` since G and M
commute. No scaling assumption about the nonlocal Z is needed:
dilate only after eliminating it. For `b=c=0` the plateau forces
`l=0`, `D=0`, and the preparation reduces to AT169.

Finally, varying p at fixed state changes the prepared gradient
by `δ(h,0,−δG⁻¹ f_p)`. The order-two cancellation holds identically
in p, so after division by δ the whole translated principal image
is `O(δ²)`. Thus `H−H₀=o(1)` cannot affect the limiting quotient.
The h projection differentiates `P` including `−s mᵀG⁻¹f`, **not**
the offset q. This gives `A≥1/a`, `3C≥1/a` on the two axes.
In work, `−∫s_xx s²p=∫sp³`; a smooth rise and twice-stretched
reverse leave three quarters of the rising integral. The isolated
coefficient `μC+νA+ν²lᵀG⁻¹M⁻¹l` must vanish but is strictly
positive, even with no slower rows. No extra hypothesis found.
