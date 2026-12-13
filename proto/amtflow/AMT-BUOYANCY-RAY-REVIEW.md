# Independent check of AT296

## Freeze · 2026-12-13

Against the [AT296 brief](AMT-BUOYANCY-RAY.md) at `ce00af9`
(result draft visible), rederive the longitudinal symbol at fixed
electric displacement and compare it with the relative-work flux.
Check signs, magnetic mixing, degeneracy, signed weights, moving
center, loaded cone, stress and the [AT295](AMT-BUOYANCY-LAUNCH.md)
specialization. Test whether Lorentz invariance forces the multi-rate
one-form to close. Reject the corresponding inference on any mismatch.
Analytic only; no solver or physical admission.

## Verdict · pass for a straight rate line

Checked draft blob `86614a5`. The same constrained stiffness enters
both calculations. The bound assumes the cone holds at **each**
intermediate rate. A reference-state speed alone would not suffice.

### Eliminate the longitudinal field twice

In [AT287 conventions](AMT-FILLED-OVERLAP.md#1-a-common-scalar-load-and-a-reciprocal-action),
take a nonzero spatial Fourier covector along n. Compatibility leaves
only `h=δg_n` for the clocks and Gauss removes `δb_n,δD_n`.
At isotropy every vector-vector Hessian block is proportional to the
spatial identity, even without reflection symmetry. Thus neither
`g·b` nor `E·b` mixing connects h to a transverse field. Scalar-vector
blocks vanish. With `u=δp, w=δE_n`, the longitudinal quadratic action is

    2L₂ = uᵀM u − hᵀ(K+CCᵀ/ε)h + ε(w+Cᵀh/ε)².

The square vanishes by Gauss. In mass-normalized variables each
eigendirection of `M⁻¹ᐟ² B M⁻¹ᐟ²`, `B=K+CCᵀ/ε`, evolves by the
matrix `[[0,λ],[1,0]]` multiplying the normal derivative. Hence
`speed²=λ`; at zero the matrix is defective, not two independent
stationary modes. Real speeds alone give nonnegativity; strong
hyperbolicity in these variables gives strict positivity.

Independently, on the actual inhomogeneous slice, H and E vanish
everywhere, hence both curls vanish. Consequently
`0=D_i,t=ε E_i,t+Cᵀ∂i p` and `j_i,t=−K∂i p+C E_i,t`.
There is no derivative of a coefficient multiplying a nonzero
background vector. With `y=p−p₀`, differentiating the relative
Hamiltonian gives

    e_t = yᵀπ_t − Σ j_iᵀ∂i p + E·D_t + H·b_t
        = −div(yᵀj) + div(E×H).

Both factors in the cross product vanish at launch, so
`J_i,t=−yᵀB∂i p`, in agreement with the symbol.

### Normalize before comparing speeds

Along the straight line the work derivative is `a dᵀM d` and the
flux primitive derivative is `a dᵀB d`. Both primitives vanish at
zero. Integrating with `s=τa` gives the same factor `a²τ` for either
sign. In an orthonormal symbol eigenbasis `v_j` the weights are

    a²τ |v_jᵀ M¹ᐟ² d|² dx dτ / W.

They sum and integrate to one. Since `e_tt=ΔG`, transferring the
Laplacian onto the squared distance gives six; transferring it onto
each coordinate gives zero. The centroid also starts at rest, so
centering costs nothing at this order. Thus the curvature is six
times the weighted mean of `c²λ_j`, bounded as stated when each
physical speed magnitude lies between `v_min` and `cq(s)`.

For AT295 hold the filled clock fixed and vary χ only. The launch
Lagrangian is `1/2+s²/2+2s⁴`; the χ spatial and electric quadratic
terms from `2Q²` are `4s²(|h|²+2κ h·E+|E|²)`. Adding the free terms
gives `Mχχ=1+24s²`, `Kχχ=1−8s²`, `Cχ=8κs²`, `ε=1+8s²`.
This reproduces `e=a²/2+6a⁴` and the AT295 flux bracket without
assuming χ is a normal mode.

The translation stress reduces to `L Id` on this slice. Its scalar
pressure above the tangent is `a²∫₀¹(1−τ)dᵀM(τa)d dτ`, positive but
generally different from relative work. The unsubtracted change can
have either sign if the reference has a linear term.

### Lorentz invariance does not restore path independence

Take two clocks with `X=−Σ_A (∂φ_A)²/2` in signature `−+++`,
`L=X+βX²` plus free Maxwell, `β>0`. At flat launch
`B=k Id`, `M=k Id+2βppᵀ`, `k=1+β|p|²`. Squared clock speeds are
`1` and `k/(k+2β|p|²)`, both causal. Yet for `p₀=(1,0)`,

    d(k y·dp) = 2β p₂ dp₁∧dp₂.

Thus even a causal launch symbol permits a nonclosed one-form.
This defeats the general primitive argument; it does not by itself
establish inward motion or binding.
