# Independent audit of AT278: the planar cold front

## Freeze

Review [AT278](AMT-CONE-NULL-BIRTH.md), working blob
`4051959a4621a695d743d4a674cc63bad3213343`. Exact local identities
and one-sided bounds only. No numerical tolerance or physical run.

1. Reconstruct the rest eigenvalues and both signed first-index
   balances. Transpose the current as a negative control. Check all
   boundary jets separately from regularity of the axis.
2. Invert the symmetric metric and solve its axial null quadratic.
   Check the unboosted speed, normal at the edge and cone inclusion.
3. Recover signed slip from a lower Cartesian rest entry, then test
   the load inequality uniformly for fixed positive coupling.
4. Trace the spatial derivative in the moving baseline rest frame.
   Require a strict nonzero residual on load, not just a limiting
   ratio at vacuum. Check freedom to adjust the skew.

Score each claim separately under [relativistic admission](../../.tasks/task-shatter-relativity.md).
The reverse construction supplies no evolution, launch or feedback test.

## Verdict · current and cone pass; projected slip fails

The draft's conclusions hold for the specified planar skew and independent
axis. The failure can be signed on the entire open centre line, even
though the residual tends to zero at the cold edge.

### Reconstructing the current

With `η_sr=−1/2`, change contravariant components to the instantaneous
rest frame by multiplying the s and r legs by `exp θ` and `exp(−θ)`
respectively. The two diagonal null entries both become `√(AC)=d`;
the cross entries stay `B±K`. Returning to Cartesian rest coordinates
gives the raised longitudinal block

    2 J_rest = [ d+B    K   ]
               [ −K     d−B ].

Since `√(4+d²)=q+1/q`, the symmetric rest entries are `1−q` and
`1/q−1`, the latter also on both transverse axes. Thus the mixed
symmetric eigenvalues are `−e,p,p,p`. This transformation is pointwise;
take derivatives in the original affine coordinates.

In fact the two columns in `(s,r)` are stream currents `(ψ_r,−ψ_s)`
with potentials

    ψ₁ = −a f′ − 2∫₀ˢ B(σ) dσ,       ψ₂ = −a′ f.

Using `f″=−1/f` gives `(A,2B+a′f′)` and `(−a′f′,C)` respectively.
Mixed derivatives commute and the transverse columns have zero
divergence. Transposition instead gives `2a′/f>0` in the first balance.
Both potentials extend by zero with all jets zero: on the chosen
compact interval the r derivatives are bounded, and every fixed
inverse power of s is beaten by `a`. The same holds for `d,p,q−1`
by smooth composition. Constant baseline lowering therefore introduces
no sheet. In contrast `exp θ ~ √f/s` and `J^tt ~ af/(4s⁴)` at fixed r:
the divergent boost costs vanishing bath density here.

### Direct cone test

The lower symmetric part of U has rest diagonal `−q,1/q,1/q,1/q`.
Its inverse is `qη⁻¹−d u⊗u`, so the normal `ds` has squared norm
`−A`. The lower longitudinal block in null coordinates is
`[C,−(q+1/q); −(q+1/q),A]/4`, with determinant `−1/4` even
at the smooth cold limit. For `h=ds/dr` its null equation reads

    C h² − 2(q+1/q) h + A = 0.

The reduced discriminant is exactly four. The smaller root is
`A/(q+1/q+2)`, giving `(1−q)/(1+q)` at zero boost and hence speed q.
It extends smoothly by zero, so local ray uniqueness holds at the
edge. In the rest frame every causal tangent satisfies
`|d𝐱|≤q |dt|`; baseline Lorentz transformations preserve the resulting
inclusion in the baseline cone. This says nothing about PDE characteristics.

### What the skew buys and what it cannot buy

Lowering the rest block yields `U₀ₓ=−K/2`. Thus the
[PP slot and ledger](AMT-CHANNELS.md#from-fields-to-a-sample-and-back)
give `V=K/(2α)` and a zero spatial wedge. With `M=max |f′|`,
`d≤a′≤16 exp(−4)<1` since `a″>0`. Hence `q>1/2`,
`|K|≤(√2 M+1/4)d` and

    V²/(α e) ≤ 3(√2 M+1/4)² d/(4α³).

This tends uniformly to zero for each fixed `α>0`. The remaining
load can fund a longitudinal magnitude algebraically; no potential
or identification with the bath drift follows.

For the baseline spatial projector `η⁻¹+u⊗u`, trace the derivative
of `V n` along `n,y,z`. The transverse terms vanish and
`∂_n n=n(θ)u` drops out. At `r=0` the trace is therefore

    exp(θ) a′/(2α) [1 − d(1−2s−s²/(1−2s))/√(4+d²)].

Here `K_r=a′`, `K_s=d d′/√(4+d²)` and `exp(−2θ)d/a′=s²`.
The factor multiplying d in the numerator lies between `3/8` and
one for `0<s<1/4`. The bracket exceeds `1/2`, proving strict failure
on load without dividing by a vacuum value. A spacetime divergence
would also count `V u(θ)` and is a different test.

Two planar solutions with these symmetric slots differ in K by a
constant since both partials of the difference vanish. Cold matching
sets it to zero. This does not exclude other symmetric profiles or
transversely varying skew. The obstruction concerns this flat rest
projection, not a divergence built from the physical metric connection.
