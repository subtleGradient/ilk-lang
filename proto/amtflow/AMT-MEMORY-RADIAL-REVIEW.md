# Independent AT33 audit: two right rates on a radial return

## Analytic freeze

Check [AT33](AMT-MEMORY-RADIAL.md) (working blob `ded8ba28f4b9`)
against [R1](SC1-RELAX.md) and the [frame reader](AMT-FRAME-RECOVERY.md).
Require exact identities or local existence for all sufficiently small
amplitudes. No numerical tolerance or campaign.

1. Reduce proper strain, relaxation, heat, pressure and inertia to scalar
   functions. Reject matching only to leading order. Test the two shooting
   constraints for rank and nontriviality, including zero drive.
2. Check center extension in Cartesian variables for the whole drive,
   not just zero acceleration at return. Test timelike access, compact
   support, force removal and conservation.
3. Identify which source constraints allow the velocity split. Derive
   full slice right jets independently; test left rates and the first
   signed discriminator. Separate necessary derivatives from existence
   and [relativistic admission](../../.tasks/task-shatter-relativity.md).

## Verdict · passes for the stipulated compressible reader

After freeze `fd83642`, reviewing `88cdd07`: **the whole slice through
second right order loses the sign of acceleration.** The pair is exact
for the controlled R1 release. A universal divergence constraint on
the total velocity would exclude both nontrivial preparations.

### Shoot for log memory directly

Use AT33's label radius r, `ρ=r²`, `z=r u′` and stretches. The inverse
label gradients give `h=F⁻¹(I−vvᵀ)F⁻ᵀ` with F the displacement map's
Jacobian. Thus the proper radial stretch is `Γ f_r`, not `f_r/Γ`.
Write `D(d)=diag(exp(2d),exp(−d),exp(−d))`. Then

    s=1/(Γ f_r f_t²),   C=D(d),   d=(2/3) log(Γ f_r/f_t),   γ=D(l).
    B=exp(2(d−l))−exp(−(d−l)),
    3τ Γ ∂t l=B,        3τ Γ ∂t χ=α s B².

These are label-time equations: subtract the two principal log rates
and use `tr[(dev Y)²]=2B²/3` in [R1](SC1-RELAX.md#L71). From zero
initial data they depend smoothly on `(ρ,u,z)` near rest over the
fixed time interval. Call the final l value L. At return, putting
`x=exp(−2L), y=exp(L)`, [the stress](SC1-RELAX.md#L116) gives

    P=α(−x+10y−9)/6,    N=α(5x+4y−9)/6,
    W=m+χ+1+α(x+2y−3)/2+P.

In particular `P_L=α(2x+10y)/6>0` globally, and `P−N=α(y−x)`.
There is no other zero-pressure-excess branch. Linearizing only the
path inversion, `δd=2g δz/3`, hence `δL=2J δz/3` with AT33's `J>0`.
Invert for `z=Z_L(ρ,u,L)` locally, uniformly on the compact interval
of ρ (here `Z_L` names the inverse, not a derivative).

At rest `T⁰ⁱ` varies as `(e I+S)δv` by a first-order boost. Spatial
and label radii coincide at return. Therefore solve inward from
`u=L=0` at b₀:

    r u′=Z_L,   P_L L′=−2α(y−x)/r−W A.

Heat in W is evaluated on each inverted path. On `[a,b₀]` smooth
dependence holds since the zero solution stays in the inverse chart
and W is positive nearby. At zero the endpoint variation is

    δL(a)=(m+1)/(2α a³) ∫[a,b₀] r³ δA dr.

For AT33's pair, take half-sum and half-difference of the two L
endpoints. Their coefficient Jacobian is now diagonal with this
positive prefactor; the ε derivative vanishes. The implicit function
theorem kills both endpoints exactly with common `c_i=O(ε²)`.
Neither shell can cancel identically at nonzero ε: its moment would
force its coefficient to vanish, leaving `ε f_i`. Disjoint supports
then give equality of squares without assuming an odd stress response.

### Center, access and work

Where A vanishes inside a, `L=0` solves the second equation for every
u. At `ρ=0,z=0` the whole path has `d=l=χ=0` even if u is nonzero.
Thus `Z_L(ρ,u,0)=ρ H(ρ,u)` by integrating its ρ derivative from zero.
`H(ρ,0)=0`; bounded `H_u` gives a finite exponential bound for u
integrating `2u_ρ=H` to zero. Smooth dependence extends through zero
(the scalar formulas are smooth even for slightly negative ρ).
Uniqueness on collars joins both edges, with identity outside b₀.

In Cartesian labels X the motion is `(1+g u)X`. Near zero, `z=O(ρ)`
and `Γ−1=O(ρ)`, so d and l are smooth multiples of ρ throughout,
and `χ=O(ρ²)`. Each anisotropic projector `XXᵀ/ρ` therefore enters
with a cancelling factor. The center can dilate: `s=(1+gu)⁻³` there.
Small ε keeps both stretches positive and `b₀‖g′‖∞‖u‖∞<1`, giving
a smooth global spatial inverse and timelike worldlines.

For applied force `F_ext=∂·T`, [R1's energy identity](SC1-RELAX.md#L129)
gives `F_ext⁰=v·F_ext`. Total work relative to uniform rest is
`∫[χ+α(x+2y−3)/2] d³X` at return. It is positive for either nontrivial
drive (identically zero L would force A zero). The final hold can
require spatial force at zero power. Dropping it by a bounded step
leaves momentum continuous. At ε zero both histories reduce to rest.

### Source boundary and one-sided discriminator

At pin `02617fb`, [PP's split](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L105)
uses spatial derivatives. For a regular rotationally equivariant vector
`w(r)n`, zero divergence makes `r²w` constant, hence zero. This applies
to solenoidal slip and the dual spatial curl, not to a gradient hidden
in the rotational velocity. Choose that velocity zero explicitly,
e.g. constant β, and use [the velocity loads](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L149)
without dividing by `|dλ|`. With zero background and longitudinal v
this gives `q=1−|v|²`. Applying [PP 1973](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1973)
to v itself would instead force `v=0`. The compressible reading,
material axis and separation of mechanical pressure from `q P_c`
are substantive assumptions. Use zero spacetime skew as in the
[spatial reader](AMT-FRAME-RECOVERY.md#source-and-scope); a spatial
curl test alone would not constrain arbitrary time inputs to
[Lean's wedge](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L661).

At fixed bath position let `h=t−T>0`. A smooth free continuation has
`v=h A n+O(h²)` because advection vanishes at rest. In the covariant
reader the coefficient of `(−1,v)⊗(−1,v)` beyond `η/q` is
`q⁻²−1=2h²A²+O(h³)`. Hence

    U=η+h² A² diag(1,1,1,1)+O(h³),    U₀ᵢ=−2h³ A³ n_i+O(h⁴).

The coefficients extend by zero near the center. All spatial
derivatives of the common slice coefficients agree. The mixed slot's
third right derivative is `−12 A³ n_i`, opposite on the differing
shell. Left rates all vanish during the hold, so no two-sided second
rate exists where A is nonzero. This tests necessary free jets, not
smooth PDE existence, unrestricted AMT feedback or recovery from a
[past record](AMT-MEMORY-PATH.md).
