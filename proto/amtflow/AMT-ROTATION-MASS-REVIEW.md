# Does the loaded bound hold on physical constraint data?

## Independent freeze · AT64

Audit [AT64](AMT-ROTATION-MASS.md), draft blob
`1cc75a9bb1f021f004bcfbe51ac47e37df6be107`. Exact identities only,
in its constant inertial bath, two-load sector and open positive
Hessian domain. Fail a claim on a wrong variational or work sign,
nonpropagating constraint error asserted to vanish without initial
compatibility, excessive speed or unattainable sharpness on compatible
data, wrong moving-boundary sign, indistinguishable mutant spectrum,
or ambiguous replay with the specified rates. Test slice-only replay
and transverse invariance by compact counterexample. Distinguish local
support from global continuation and source fidelity. No campaign or
[relativistic admission](../../.tasks/task-shatter-relativity.md).

## Verdict · passes as a local comparison

The maximum constrained front speed is **g**, including on loaded
states. The two-load budget q is an upper bound, not generally the
front speed. The conserved energy itself also has causal flux. Neither
result establishes a complete PP law or an invariant state domain.

### Work and constraints

Write `(D,B,R,P)=H_X` in `(d,b,r,p)` order. Curl is formally
self-adjoint and the adjoint of divergence is negative gradient.
Thus the canonical derivatives give `r_t=D−grad P` and
`d_t=−R−curl B`. Taking curl and divergence respectively leaves
`b−curl r` and `p−div d` frozen, including any initial error.
The energy rate is

    −D·curl B + B·curl D − R·grad P − P div R
      = div(D×B − P R).

The opposite algebraic products `±D·R` cancel. Put `s=a|X|²`,
`a=α⁻³`. Then `H=Z(1−s/2)`, `g=1−s`, and for `0≤s<1/3`

    |−D×B + P R| ≤ g² Z ≤ g H ≤ q H.

This gives a direct vacuum exterior estimate for compact canonical
data: differentiation to obtain b,p does not enlarge initial support.
The factor `2P_c/α³` pays the [AT49](AMT-ROTATION-INERTIA.md)
quadratic velocity cost but pays the same coefficient on b,p too.
The quartic subtracts energy; positivity does not make this the
printed deviation ledger.

### Sharpness and dependence on loaded backgrounds

The radial and tangential Hessian eigenvalues are `1−3s` and `1−s`.
The symmetric normal map A of AT64 squares to the projector onto
transverse d,b, longitudinal r and scalar p. On this six-space its
trace vanishes, so each sign has dimension three. The speed matrix
`−A M` is similar to `−√M A √M`, of norm at most g. Intersect each
sign space with `X⊥`: at least two directions per sign survive with
speed magnitude g. For a Fourier carrier `exp(i k l·x)` each such
amplitude lifts exactly at initial time by adding

    δr_sub = −l×δb/(i k),      δd_sub = l δp/(i k).

These supply the required curl and divergence without altering the
leading symbol. Localize the potentials before differentiating.
In particular a pure d test is a legitimate instantaneous state,
not a static solution: in a uniform patch `d=u cos(gt)`,
`r=u sin(gt)` with `g=1−a|u|²`. At release any smaller coefficient
than `α⁻³` overshoots q for arbitrarily small nonzero u, even for
negative a by the surviving directions. This proves minimality only
in the specified polynomial family.

For two smooth solutions write `W=X−Y`, take M at X. Subtraction
leaves `W_t=A_j M ∂j W+O(|W|)` with bounded coefficients on a
compact regular patch (the coefficient difference multiplies `∂j Y`).
For `E=Wᵀ M W/2` the outward flux is `F_n=−Wᵀ M A_n M W/2`;
derivatives of M cost at most `C E`. A shrinking region with outward
normal velocity `−v` contributes `−F_n−v E≤0` when `v≥g(X)`.
Thus zero initial difference stays zero there by Grönwall. Use q
along the boundary or the uniform bound 1, not q frozen at release.
For a future time conormal `(τ,ξ)` the energy form is bounded below
by `(τ−g|ξ|)E`, positive for `τ>|ξ|` and nonzero W. This survives
joint changes of coordinates with the bath, not replacement of the
bath. At `s=1/3` coercivity fails even though H remains positive.
No continuation or physical singularity follows from that failure.

### Mutants and source restrictions

At the cold tangent write the coefficients of `|r|²/2,p²/2` as
`m,h`. For nonzero wave number k the transverse pair has
`r_t=d`, `d_t=−(k²+m)r`; the longitudinal pair has
`r_t=(1+h k²)d`, `d_t=−m r`. Hence `(m,h)=(1,1)` gives three
unit gaps with equal dispersion. `(1,0)` leaves a local longitudinal
oscillator; `(0,0)` restores massless transverse waves and permits
longitudinal linear drift. The gap, not the quartic, changes the
cold spectrum. No positive ten-variable Hessian estimate transfers
automatically to the mutants.

With the draft's compactly extended `r=δ(y,x,0)` and zero d,
`−r·grad g=4aδ³xy` inside the patch, confirming immediate loss of
`p=0`. A separate test starts with zero r and solenoidal
`d=δ(cos z,sin z,0)` locally (take curl of a cutoff times `−d`).
Here `curl d=−d`, g is initially constant locally, and

    r·b = −t² g(0)² δ² + o(t²).

Thus even the nonlinear law leaves the single-Clebsch class. Small
δ puts both compact tests strictly inside the domain. The second
also distinguishes `curl(g d)` from unmodified induction.

### Replay

On the stated smooth bath slice compute p from d, then g from q,b,p.
Since `g>2/3`, equal slices and equal `d_t` force equal r by the
momentum equation. Check `curl r=b` and
`|r|²=α³(1−q)−|d|²` before accepting the reconstruction. Opposite
compact gradient lifts at zero d have identical tensor slices yet
opposite `d_t`; even `q_t,b_t` both vanish initially in this test.
The ambiguity is observable immediately. Full `d_t` is sufficient,
not proved minimal. For an independent canonical record `(r,d)`
alone regenerates the slice and rates; do not duplicate derived
fields. Neither replay argument applies to unknown extra loads or
asserts exact differentiation of sparse samples.
