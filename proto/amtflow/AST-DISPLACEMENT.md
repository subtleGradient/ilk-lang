# How far can a material parcel travel without a repeating pattern?

**A finite-time necessary bound, not a decay law.** In three dimensions
the maximum parcel displacement over time T is at most of order `T^(2/5)`
if total relative energy and the spatial Lipschitz constant of the
endpoint flow map stay bounded. No exact recurrence, compact support,
uniform positive density floor or bound on label excess is needed.
This complements the [return-map proof](AST-TRANSPORT.md).

## Work in the far-rest lab frame

Use `c=1`. Assume smooth intact SC-1 or [AST-HEAT](AST-HEAT.md), a
complete material flow on the slab, no further forcing and total lab
relative energy at most E throughout. Subtract the resting energy and
the resting chemical potential times the **lab** label excess as in
[the energy estimate](SC1-LIMIT.md#2-close-the-global-budgets-from-initial-data).
With lab label density `ρ=sΓ`, material three-velocity w and `m₀>0`
the mass coefficient, that estimate gives

    R ≥ (ρ−1)²/2 + m₀ρ(Γ−1) ≥ (ρ−1)²/2 + m₀ρ |w|²/2 .

This bound uses the constitutive energy, not the particular memory
rate. In the heat model the added upper field component `T_f^00` is
nonnegative: the lab time covector is timelike for the optical inverse
metric since the optical cone lies inside η, so Maxwell energy positivity
applies. Assume the total budget, for example by conserved total flux
with vanishing boundary terms. Use no separately conserved mechanical
energy in a field.

Write `φ_t(x)` for the material flow from the initial slice and
`u(x)=φ_T(x)−x`. Label continuity gives `φ_t*(ρ_t d³x)=ρ₀ d³x`.
Integrate Cauchy–Schwarz in lab time and then change variables:

    ∫ρ₀ |u|² ≤ T ∫₀ᵀ ∫ρ_t |w|² dt ≤ 2 E T²/m₀ .

Handle arbitrarily dilute starts without dividing by ρ. Since `|u|≤T`
and `1≤2ρ₀+(1−ρ₀)²` identically,

    ∫ |u|² ≤ (4/m₀+2) E T² = B T².

For initially uniform `ρ₀=1`, use `B=2E/m₀` directly. These are exact
bounds for the stated normalized variables, not numerical tolerances.

## Displacement costs volume

Let `K=1+Lip(φ_T)` in lab spatial distance. For any parcel p set
`D=|u(p)|`. Throughout the initial ball of radius `D/K` about p,
`|u(x)|≥D−K|x−p|`. Integrating the square gives

    4π ∫₀^(D/K) (D−Kr)² r² dr = 2π D⁵/(15 K³) ≤ B T².

Thus **even one parcel** with `D≥v T`, `v>0`, requires

    K ≥ [2π v⁵/(15 B)]^(1/3) T                         (B>0).

If E is zero the displacement vanishes directly. A uniform K bounds
time at this mean speed by `K [15 B/(2π v⁵)]^(1/3)`. This measures
net displacement, not path length or rotation count. For a parcel
remaining within radius R of a center translating at speed v, use
`D≥vT−2R` once positive. No fit to a trajectory is needed.

## What licenses a distortion bound?

With transported positive memory, `φ_T*G(T)=G(0)` for the reconstructed
spatial metric G in the [independent review](AST-TRANSPORT-REVIEW.md).
If `G(0)≤Λ I` and `G(T)≥λ I` with positive λ, then
`Lip(φ_T)≤√(Λ/λ)` on full space. Neither metric has to repeat.
The same bound does **not** follow from volume preservation, or from
bounded elastic strain if the natural metric is remodeling. For a
general history use the actual endpoint distortion or a justified bound
on it. Estimating K from a history tests that history, not a forecast.

The estimate excludes sustained ballistic **material** transport under
sublinear K growth. It permits rapid waves that exchange constituents,
bound rotation, slow drift and large accumulated shear. It applies in
the stated frame, not after adding an unremoved uniform velocity to the
whole bath. No trajectory or physical run is claimed here.
