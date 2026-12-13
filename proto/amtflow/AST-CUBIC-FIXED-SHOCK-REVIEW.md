# CR4 audit: does the short-wave obstruction survive at fixed law?

## Analytic freeze · 2026-12-12

Audit [CR4](AST-CUBIC-FIXED-SHOCK.md) at `a556624` (prediction
`9ae2adf`), both material masses, fixed positive proper rate and
fixed [bounded C3](AST-CUBIC.md). Predict a pass for each fixed
deadline, conditional only on the local identities and inequalities
of [CR3](AST-CUBIC-STEEPEN.md) where their hypotheses still hold.
Do not import its rate regime, scalar coercivity constant or lifespan.

Reject if launch control needs the global scaled support volume, if
absolute work or release slopes lose the asserted orders, if a hidden
inverse mass or winding factor defeats absorption, or if a compact
smooth solution could evade the periodic contradiction. Check the
order of choices and the exact meaning of the endpoint. Mathematical
falsifier only; no physical admission, continuation or campaigns.

## Verdict · passes for a deadline-dependent release bound

For each `H>0`, one finite K suffices for the whole sequence. Work
then tends to zero with ε. The proof rules out smooth admitted
evolution through H; it does **not** identify the first failure of
the compact solution. The following checks use scaled derivatives
unless marked physical. Write `λ=ε/K`, `a=νλ=ρε`, `ρ=ν/K`.

### Launch and work in three dimensions

Scaling the labels by `1/λ` preserves their first derivatives.
Dividing the material divergence by k leaves `−H_U·∂U` intact,
including the time component; [R1](SC1-RELAX.md) transport acquires
rate a for both memory and heat. Only the second-order wave equation
puts `λ²` on **both** potential and interaction sources. With b the
normalized scaled bump, the physical spatial force is exactly

    ε w c b(t_phys/λ) ∇phys[ζ(x_phys) cos(x_phys,1/λ)].

This includes the taper gradient. It is a potential drive, not a
claim of nonlinear irrotationality. The time component `v·f` makes
the drive orthogonal to the material four-velocity.

On a scaled unit ball plus a fixed buffer, truncate the forcing
potential outside the backward domain and start from exact rest.
For `b=h⁻¹ b₀(t/h)` use pulse time `t/h`: the principal spatial
matrices acquire h, and the drive has fixed-order spatial Sobolev
norm `O(ε)` in that equation, uniformly for `λ,h≤1`, `ρ≤1`.
The [compatible symmetrizer](AST-CUBIC-REGULARITY.md#L105) is
unchanged: use `(U,U_t,∇U)` with the ordinary wave principal block,
including U by its evolution equation. Lower-order coefficients
are bounded even at λ zero. Thus on a small fixed high-norm ball
the norm N of deviations satisfies the energy bound
`N′≤C(N+ε)` in pulse time, starting at zero. Take enough derivatives
to spare one for spatial evolution and still embed into C³.
Local uniqueness patches the inner balls; a global scaled L²
estimate would incorrectly charge a volume of order `λ⁻³`.

With this bound, the wave source in local norms is at most
`Cλ²(‖U‖+ε³)` by [C3](AST-CUBIC.md#L29). Zero data and the same
wave estimate give `U,∂U=O_h(λ²ε³)` including spatial derivatives;
the equation supplies `U_tt` too. Returning to physical units
costs at most `λ⁻²` for second derivatives of U. Material first
derivatives cost `ε/λ=K`, also in time by the release equations.
The absolute power integral is bounded by
`sup |v| ∫|f_sp| dt_phys dx_phys = O_h(ε²)` since the time integral
removes `λ⁻¹` and the physical support is fixed.

On the plateau the rest momentum coefficient is `−w` on r. Thus
the negative sine force gives `r=+εc sin X₁+O(hε+ε²)`; spatial
evolution costs `O(hε)` and the nonlinear impulse correction
`O(ε²)`. Likewise `p=O(hε)`, `z=O(haε)` in C². Hence h can be
fixed before K so the right-coordinate difference is at least
`cε` for small ε. The periodic spatial impulse has zero mean.

### Fixed period, degenerating scaled mass

On each smooth bootstrap prefix of length at most `T=C₀/ε`, use
the circle of length `2π`. The [potential minimum](AST-CHARGE.md#L40)
gives `2V≥μ²|U|²` with **physical** `μ>0` fixed. For wave energy E
with potential `λ²V`, the work estimate gives

    √E ≤ Cλ²ε³(1+T) ≤ Cλ²ε²,
    ‖U‖∞ ≤ C(‖U‖₂+‖U_X‖₂) ≤ Cλε².

The inverse scaled mass costs one λ, not two. In fact, for
`G=−λ²(V_U+H_U)` the bounds `λ≤ε`, `TV(Y)≤K₀ε` imply

    ‖G‖∞ ≤ Cλ²(λε²+ε³),
    ‖G_X‖₁ ≤ Cλ²(‖U_X‖₁+ε² TV(Y)) ≤ Cλ²ε³.

Null transport of `U_t±U_X` and their spatial derivatives therefore
gives `D=‖∂U‖∞+‖∂U_X‖₁≤Cλ²ε²`, stronger than needed. Translations
preserve the circle norms. The physical mean field momentum costs
`λ⁻²‖U_t‖₂‖U_X‖₂≤Cλ²ε⁴`. The periodic momentum identity uses this
physical normalization, not the scaled wave energy alone.

### Reprice the transport and ray errors

Use the [CR3 frame cancellation](AST-CUBIC-STEEPEN.md#L116):
the mixed term is `CΣ|w_i| Z`, not an estimate requiring `∫Z²`.
The frame and speed gaps are local material properties independent
of a and λ. Initial plus injected absolute transport derivative
mass per period is `O(aε(1+T))=O(ρε)`, also the amplitude bound
for z by transport. A lifted acoustic ray meets each transported
element at most once with a fixed gap, but sees `O(1+T)` copies.
Hence `∫ray Z≤Cρ`. Integrate that bound against initial and injected
acoustic mass P **on the circle**, with no second copy factor.
Even the coarse nonmixed [residual](AST-CUBIC-STEEPEN.md#L112)
integrates to at most

    CT[(a+D)ε + ε²D + ε²D² + aεD] ≤ C(ρε+ε²).

Thus `P≤C_init ε+CρP+Cρε+Cε²`. Mean p stays zero; conserved total
momentum and `J=−wr+O(ε²)` give mean r of order ε². This includes
the `χr` term since heat travels in z. Choose K₀ above the fixed
initial and frame contributions, then shrink ρ and ε to improve
variation and amplitude. No peak derivative enters.

Along a ray the absolute z increment budget is `O(aεT+ρ)=O(ρ)`.
Only the **signed** constant-coefficient integral of dz is bounded
by endpoint amplitudes `O(ρε)`; the coefficient remainder is
`O(ε)` times that absolute budget. The other R terms cost at most
`CT(aε+D)`. Thus the right-coordinate drift and the speed expansion
error including z are `O(ρε+ε²)`. Still `R₋=r+cp+O(ε²)` by
normalization at `y=0` for every z,U. Its signed integral on a
right ray is `O(ε)` by periodic label oscillation, mean drift
`O(Tε²)` and `(λ₊−c)p=O(ε²)`.

Consequently the lifted separation is at most
`π−|g₊|C₀c+C(ρ+ε)`. Fix C₀ with strict margin using the
[cold coefficient](AST-CUBIC-STEEPEN.md#L171) for either mass.
After h and K₀ are fixed, enlarge K to absorb the ρ errors and
make `C₀/K<H`; only then send ε to zero. Neither a fixed-wave-number
weak-loss theorem nor resonance was used.

### Compact transfer

Take a central physical interval of length `4πλ` to include overlap.
Its backward light domains fit because
`2πλ+C₀/K+hλ < H+2` eventually. On every smooth planar prefix,
compatible local uniqueness gives equality there: material speeds
near rest are strictly sublight and the wave block is luminal.
One may use slightly wider cones inside the strict buffer for
spacelike comparison surfaces. The comparison needs only local
uniqueness near the common state, not small edge slopes through H.

For each **fixed** ε, smooth compact evolution through H would
bound every derivative on this closed interior cylinder. At an
earlier planar endpoint the limiting traces match periodically
with all derivatives by overlap, stay near rest, and give compatible
restart data. This also covers an endpoint exactly at the proposed
crossing time. Smooth periodic continuation would contradict the
negative separation. No uniform restart time in ε is needed.
The release slope bound depends on H; higher derivatives need not
stay bounded. No jump law, generic launch or post-failure outcome
follows.
