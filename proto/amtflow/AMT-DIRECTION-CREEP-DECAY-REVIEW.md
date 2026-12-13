# Can uncontrolled reference distortion hide a visible survivor?

## Independent AT81 freeze

Audit [AT81](AMT-DIRECTION-CREEP-DECAY.md) (draft blob `4bf24a4`)
analytically in the released bath comparison. Reject any constant
depending on the condition number of A, any unpaid derivative of
A, h or C in the spacetime estimate, or a pointwise inference from
negative norms alone. Check both implications and limit order in the
spectral test, rescale every contribution in the solenoidal control,
and check the static reference example against compatibility and
production. Distinguish actual solutions from norm tests and conditional
decay from admission. No campaign.

## Verdict · pass, with a stronger conclusion for K

The stated estimates survive. Even **without** uniform continuity
of h and C, both w and the inertial two-form K decay uniformly.
The distinction is between testing the polarization error on a
slice and testing it over a short interval. This does not establish
pointwise decay of the reconstructed displacement under the weaker
hypotheses.

### 1. Audit of the constants and derivatives

Take the global smooth compatible solution, fixed relative energy
ceiling, coefficients and first spacetime derivative bounds on w,K
of AT81. Smallness is uniform in the four visible entries, not in
the original label map. For each unit deformed direction p a left
strain H gives `δp=(I−ppᵀ)Hp`. Hence the second and fourth moments
are bounded, and the [orientation work](AMT-REFERENCE-DIRECTION.md#2-uniform-derivatives-and-reciprocal-work)
costs at most `2|G_M||H|` by contraction with δM. This says
nothing about a coordinate derivative of M. The [relative current
expansion](AMT-DIRECTION-RETURN.md#2-positive-quadratic-form-at-nonzero-speed)
therefore gives `R ≍ |U|²+|C|²+|K|²`, `|F| ≤ cR` uniformly:
the rest flux variables and K are uniformly equivalent near rest.
Integrate on finite shrinking balls first, using positive bounded
temperature and production, then exhaust space. No boundary trace
of A at infinity is needed.

For a direct shape estimate use the [mobility force](AMT-ENTROPY-EXCHANGE.md#3-close-the-energy-projection-including-anisotropic-relaxation)
`J=dev(B^(1/2) G B^(1/2))`, distinct from the polarization.
Form G at fixed d,b before substituting the actual rest fluxes.
The mechanical contribution is `μ dev(exp C)/2`, coercive in
small traceless C since `μ=α n²` stays positive. The field
contribution costs at most
`c[(|h|+|C|)|K|²+h²|K|]` from differentiating L and the
commutator at fixed M. Absorb `c|C||K|²` and use `|J| ≍ √Q`.
This recovers AT81's bound directly, even along sequences with
degenerate limiting moments. No inverse for the map A to M enters.

In [AT80's cutoff estimate](AMT-DIRECTION-SCATTER.md#2-a-distributional-estimate-for-the-full-mechanical-equations),
continuity differentiates the whole nonlinear current. Momentum
keeps all angular stresses in a divergence; `K ∂P` costs only
`∂(KP)` and `P ∂K`. In the rotation-free legs the transport
term is `div(u C)−C div u`, and the symmetric boost cross term
is `∂t(w⊗w)/2`. Remaining kinematic errors cost
`c‖∂w‖∞ (|C|+|w|²)`. Thus neither h nor C needs a derivative
bound. The cutoff derivative multiplies only slice-controlled
terms (`√Q ≤ c(|C|+|h|+|K|)` also follows above).
With AT80's Y and η this leaves `Y ≤ c₀+c₁ηY` with neither
constant depending on A or final time. The same effort estimate
then gives the AT80 integrable split and negative-order scattering
without differentiating the constitutive map.

### 2. Moving boxes recover the inertial field

For fixed radius r define

    a_r(t) = sup_y ∫_{B_r(y)} (|U|²+|C|²) dx.

This is integrable in time by the high-band and C squared norms
plus the ball volume times the squared low-band sup norm. Thus
any uniformly continuous component of U,C decays uniformly: a
sequence of fixed-height peaks would force a fixed positive
integral on disjoint time intervals. This already covers w.

Write `V=(E_lab,b_lab)`. The algebraic correction satisfies
`|X−V| ≤ cδ (|h|²+|C|²)`. For any fixed smooth bump φ supported
in that ball and fixed length ℓ,

    sup_y ∫_t^{t+ℓ} |⟨X−V, φ(·−y)⟩| ds
        ≤ cδ ‖φ‖∞ ∫_t^∞ a_r(s) ds → 0.

The same left side for X alone tends to zero by [AT80 §4](AMT-DIRECTION-SCATTER.md#4-scattering-and-uniform-decay):
the scattering error pairs with the fixed H¹ norm and the free
datum is transverse by Gauss, excluding stationary longitudinal
modes. Hence the box averages vanish for V. A late peak of any
component of V would retain its sign and half its magnitude on
a fixed forward box by the spacetime derivative bound on K.
Choose a nonnegative bump of integral one there to contradict
the estimate. With the additional continuity of h,C the correction
also vanishes uniformly on slices, as claimed.

### 3. Which norm can still hide energy?

Let `S(t)=exp(t𝒞)` and `D(t)=X(t)−S(t)X_+`. At fixed N,
`‖D_≤N‖₂ ≤ √(1+N²) ‖D‖_{H⁻¹} → 0`. Reverse triangle and
frequency-wise unitarity give

    | limsup_t ‖D(t)‖₂ − limsup_t ‖X_>N(t)‖₂ | ≤ ‖(X_+)_>N‖₂.

The right side tends to zero by the L² datum. This proves both
directions and identifies the defect size. Taking N to infinity
first would give zero for every individual L² slice. Equivalently,
`S(−t)X(t) ⇀ X_+` in L² by density and boundedness, so strong
scattering also amounts to convergence of the flux norm to the
datum norm. This is not a dissipation identity.

For the proposed curl set `R=j^(2/3)`. Differentiating χ adds
an error `O(j⁻²/R)` in sup and `O(j⁻² R^(1/2))` in L².
The full gradient costs `O(1+j⁻¹/R+j⁻²/R²)` in sup. The leading
squared norm is `j⁻² R³ ∫χ(y)² cos²(jR y₁) dy → ‖χ‖₂²/2`.
Curl maps L² to H⁻¹, so the potential costs `O(j⁻² R^(3/2))`
there. Every fixed low band thus vanishes while the high tail
retains the full limiting norm. This tests slice bounds only.

Finally take a nonrigid volume-preserving deformation equal to
identity outside a compact set, with gradient F in material
coordinates. Its inverse supplies exact static labels. Then
`s=ζ=1`, `γ=FᵀF` is unimodular and `B=Fγ⁻¹Fᵀ=I`, although
`A=FFᵀ` can vary. At rest with K zero, the mobility force,
production and angular work vanish, stress is constant and both
Gauss constraints hold. This is an actual stationary record with
zero spectral defect, not evidence for its creation from cold
rest or for an evolving cascade. The result is conditional on
regular evolution of the comparison law, not physical admission.
