# AT73 independent review: can an exterior detector distinguish release?

## Freeze

Analytic review of [AT73](AMT-ROTATION-CONSTRAINT.md), Git blob
`edeb469b0b104c3b9d065a14ffcd4f2cfeeefd95` (draft visible before
freeze), using [AT72](AMT-ROTATION-TRANSVERSE.md) conventions.
Test smooth radial H with `g=H′=1−2aZ+O(Z²)`, fixed `a>0`, on
the whole three-dimensional inertial slice. Compare compact
`d=εD, r=b=0, div D=0` with cold rest. Require:

1. Differentiate both constraints at general state, keeping all
   multiplier terms. Check curl compatibility and signed work.
2. Establish the initial multiplier class and independently test
   compact support by integrating the constrained rate. Bound the
   remainder strictly below the leading nonzero moment for small
   signed ε. Check the far-field sign.
3. Reject causal support only for an actual measured difference
   before baseline light arrival. Reconstruct both electric conventions,
   magnetic and two-load q jets. Controls: reverse ε and set `g≡1`.

Exact identities and asymptotic bounds only. This tests a proposed
law under [signal admission](../../.tasks/task-shatter-relativity.md);
no solver or physical run.

## Verdict after `5e58634`

**AT73's rejection holds.** The electric acceleration alone rules
out finite propagation. The load acceleration independently detects
the same tail, even though the magnetic acceleration vanishes.

### Nonlinear tangency

Write `p=∇φ`, `u=gd`, `v=gb`, `s=gr` and `g′=dg/dZ`. Then
`(div d)_t=−div s` and `(b−curl r)_t=0`. The two algebraic work
terms `−d·s+r·u` cancel, leaving

    L = b·curl u − d·curl v
    Z_t = L + r·p
    s_t = g²d + g′ L r + (g I + g′ r⊗r)p
    H_t = div(u×v + φ s)       when div s=0.

Thus `div s_t=0` generally involves an anisotropic coefficient.
Its eigenvalues are g transversely and `g+g′|r|²` along r. At
release `L=r=0`, so the scalar coefficient in AT73 is exact,
and the forcing contains **two** powers of g. No global
ellipticity or later solvability follows from this calculation.

### Release and support

Let `K=supp D`, `m=inf g>0`, `A=(g²−1)εD`. For test gradients
the release equation is `∫g p·∇ψ=−∫A·∇ψ`. On the closed L²
space of gradients this bounded coercive form gives exactly one
p, with `‖p‖₂≤‖A‖₂/m`. All whole-space L² gradients belong to
that space: its orthogonal remainder would be both curl-free
and divergence-free, hence harmonic and L², thus zero.

Suppose p were compact. Then `∫p=0` by subtracting the exterior
constant from φ. Also `∫s_t=0` by integrating `div(x_i s_t)`
componentwise, and likewise `∫D=0`. Consequently

    0 = ∫(s_t−εD−p) = ∫A + ∫(g−1)p.

The last integral has norm at most
`|K|^(1/2) ‖g−1‖∞ ‖A‖₂/m = O(|ε|⁵)`. Uniform Taylor expansion
on K gives `∫A=−2a ε³ M+O(|ε|⁵)`, `M=∫|D|²D`.
For the proposed curl, `D=(fh′k,−f′hk,0)`. The mixed term in
`M_x` integrates to zero by the primitive `h³/3`. The disjoint
lobes of h′ cancel in area, but their signed cubic integrals
have ratio `1:−1/4` including the width factor. Hence
`M_x=(3/4)∫f³ ∫w³ ∫k³>0`. For sufficiently small nonzero ε
the combined error is below `a|ε|³ M_x`, a contradiction.
Any compact candidate would already be in the uniqueness class.

For the actual solution set `F=A+(g−1)p`, `P=∫F`. Since
`−Δφ=div F`, convolving with `1/(4πR)` differentiates the
kernel with a **plus** sign. For `R=|x|`, `n=x/R`, this gives
`φ=const−n·P/(4πR²)+O(R⁻³)` and

    p = (3n(n·P)−P)/(4πR³) + O(R⁻⁴).

The differentiated expansion is valid off the compact source
at fixed ε. The leading vector has squared numerator
`|P|²+3(n·P)²`, so even a direction with zero leading potential
detects a field.

### Detector against cold rest

Choose such an exterior x with `dist(x,K)=δ>0`. Initially on
a neighbourhood `g=1`, `g_t=d_t=b_t=0`, `r_t=p`. Therefore
`u_t=v_t=0`, `s_t=p` there, giving

    b_tt = curl u_t = 0
    d_tt = −curl v_t − s_t = −p
    u_tt = d_tt                         (d=d_t=0)
    q_t = 0,    q_tt = −2|p|²/α³         (fixed α>0).

For any smooth continuation, either electric convention differs
from rest by `−t²p/2+o(t²)` and q by `−t²|p|²/α³+o(t²)`.
Both are nonzero for sufficiently small `0<t<δ` in baseline
units. Reversing ε leaves g unchanged at release and reverses
p by uniqueness, flipping only the electric signal of these two.
For `g≡1`, A and p vanish and both signals vanish. Merely setting
`a=0` removes the cubic test, not all higher-order sources.
This obstruction concerns the stated constrained radial law,
not a propagating longitudinal completion.
