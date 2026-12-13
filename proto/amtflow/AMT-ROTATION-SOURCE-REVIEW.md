# Independent audit of the neutral axis source

## Freeze AT97 review

Review [AT97](AMT-ROTATION-SOURCE.md), draft blob
`542ecc56cee30ea1e220bdc892e3c6e4c523e0a0` over `673451f`.
Use the [AT65 action and constraints](AMT-ROTATION-RECOIL.md)
and [AT36 kinematics](AMT-ENTROPY-CURRENT.md). This is an exact
analytic falsifier for **OURS** under [relativistic admission](../../.tasks/task-shatter-relativity.md).

Reconstruct both reciprocal rows in fixed inertial components.
Check that a nonzero source admits a zero-field event and that
the longitudinal variation lifts through Gauss and curl. Require
a real constrained front outside baseline light, not just a
negative quadratic value or a massive phase speed. Independently
classify cancellation on the shape manifold; test a conserved
current and a neutral subtraction. Reject the inference if a
constraint removes the mode, the reciprocal signs differ, or a
nontrivial neutral reduced current cancels on the open domain.
Separate this result from forced access, full energy closure and
couplings with extra state. No simulation or precision tolerance.

## Verdict · AT97 holds on its stated weak open domain

The obstruction is already present in the longitudinal sector.
Where the coupling fails to cancel, there is exactly one positive
speed above one in that block near strictly subluminal material
rest. No change to the AT97 conclusion is needed.

### Recover the reciprocal sign

Freeze at material rest with `R=K=0`. Write X for displacement,
`L=∇X` (derivative second) and `P:L` for the induced change in f:

    P:L = −n f_n tr L + D_B f[LB+B Lᵀ−(2/3)B tr L].

Specific entropy and natural metric have stationary principal
rows, hence no independent amplitude at nonzero speed. In a
fixed frame the mixed action density divided by N is
`δR₀ P:L + f δR_space·X_t`. For the gradient polarization put
`δR=(φ_t,∇φ)` at leading order. Integrate the second term by
parts once in space and once in time. The result modulo boundary
terms is **plus** `f φ_t div X`. Derivatives on background
coefficients are lower order. This substitution computes the
principal coupling, not an exact pure-gradient massive solution.

For phase covector `(-λ,l)` set `h=−λ φ` in amplitude notation,
`b_l=(P+f I)l`, and let ξ denote the amplitude of X. With M the
material inertia and A the directional acoustic stiffness, the
two rows are

    (λ² M−A) ξ + N b_l h = 0,
    b_lᵀ ξ + (1−λ⁻²) h = 0.

The first follows by varying X in the integrated expression.
For the second, contract the phase covector with the perturbed
current `(h+P:(ξ⊗l), l h/λ−λ f ξ)` and divide by `−λ`.
This independently recovers the same sign. Neither material
diagonal nor kinetic inertia changes at zero R,K. The Maxwell
quadratic part has no mixed derivatives here.

### Check both levels of compatibility

Locally choose a constant isotropic label dilation `F=s^(−1/3) I`
with `ζ=1`, `s=n`, and natural metric `γ=B⁻¹`. This realizes
the requested state; cut off the displacement from identity,
not F independently, and interpolate log γ to zero. Smallness
keeps the map invertible. With material at rest, spatial R and
magnetic field zero, cut off `d=−f x/3` outside the inner ball.
Set `p=div d+f`, `g=1−a(|d|²+p²)`, `R₀=−gp`, `E=gd` using
the actual extended f. Thus Gauss holds everywhere, and at the
origin both p and d vanish. Neutrality makes the exterior quiet.
The temporal current equation fixes a rate, not a further
initial restriction.

For the frozen linearized constraint at this event, take a cosine
wave of spatial frequency k along l with temporal potential h
and material variation δf as cosine coefficients. Choose

    δd = −l (h+δf) sin(k l·x)/k.

Its divergence supplies Gauss exactly while its amplitude tends
to zero. Take spatial δR as the gradient of
`−h sin(k l·x)/(λ k)`, so curl vanishes, and use
`δR_space,t=∇δR₀+δE`. The electrical correction is subleading.
Equivalently localize the displacement and scalar potentials
before differentiating, then recover R₀ by Gauss. There is no
order-one electric constraint cost. This is a symbol check, not
a finite-frequency solution on an inhomogeneous background.

### Locate the root and classify the exception

Near the strict AT65 mechanical reference, `M>0` and `M−A>0`
uniformly in l. For `z=λ²≥1`, eliminate ξ. A nonzero h requires

    S(z) = 1−1/z − N b_lᵀ (z M−A)⁻¹ b_l = 0.

For nonzero b_l this starts negative, tends to one and has
derivative `1/z² + N yᵀ M y > 0`, `y=(z M−A)⁻¹ b_l`.
The root is a principal characteristic with the other field
polarizations decoupled. Its excess survives the high-frequency
limit. The rest-frame violation compares cones at one event;
jointly boosting the state and baseline cannot remove it.

Vanishing for every l is equivalent to `P+f I=0`. Equivalently
the differential of `f/n` vanishes on all induced variations.
For arbitrary density increment t and symmetric tangent C with
`tr(B⁻¹ C)=0`, choose

    L = (1/2) C B⁻¹ − (t/3n) I.

This gives exactly `(δn,δB)=(t,C)`; general L is allowed by
linearity and rank-one spanning. Thus `f/n` is constant on the
connected domain and zero by neutrality. One symmetric shape
supplies no hidden vector: rotations by π about its principal
axes have no common nonzero fixed vector, even at degeneracy.

For `f=c s`, the gradient coupling is a boundary term by exact
label conservation. For `f=c n` only principal cancellation is
guaranteed because entropy can be produced. For `f=c(n−1)`
one gets `b_l=−c l` even at reference. These distinguish the
axis variation from a prescribed temporal source.

This excludes an active neutral term only with the unchanged
zero-field quadratic block, reciprocal action, algebraic rates
and all compatible weak states in the tested neighbourhood.
A smooth term zero throughout that neighbourhood is untested
outside it. Independent specific entropy would leave its value
fixed along these variations, so the constant-ratio argument
would apply only leaf by leaf. No nonlinear exchange law,
mechanical launch history or physical admission follows.
