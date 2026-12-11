# Preregistration: his cavity wall

Frozen 2026-12-11 before any run of rung 0b or 0w. The sha256 is recorded in [task-cavity-prereg](../../.tasks/task-cavity-prereg.md). Changes only by dated amendments at the end of [CAVITY-LEDGER.md](CAVITY-LEDGER.md), each saying what had been seen. Readings H1–H27 and departures D1–D13 are defined there. UNRATIFIED.

**Seen before freezing:** rung 0a only (code against Kelvin, Rayleigh and exact solutions in made-up units). **Known before freezing:** the exact solution for law K, a free wall of fixed radius on an infinite line. It is used here only as the prediction in §5.

## 1. Questions

1. **CQ1** In which readings does a hollow line vortex persist in his medium (rung 0b)?
2. **CQ2** Does a cavity in his medium hold a circulating wave at his frequency without radiating it away (rung 0w)?
3. **CQ3** Do two walls at his throat spacing stay apart (rung 1)?
4. **CQ4** Does a ring, and his electron, exist as a steady state (rungs 2, 3)?
5. **CQ5** Are the neutron and proton trefoils steady, and does either outlast the other beyond the floors (rung 4)?
6. **CQ6** Does any allowed, unknotted event leave a persistent trefoil pair (reverse search)?

CQ3–CQ6 keep the criteria of [CAVITY-PLAN.md](CAVITY-PLAN.md) §3 and §5. Their numerical tolerances are added by amendment before each rung runs. The noise floors, mirror rule, amendment rule and SYNTHETIC rule of [PREREG.md](PREREG.md) carry over.

## 2. "Persists", in numbers (rungs 0b, 1, 2)

Circulation at the wall: G(t) = r u_φ in the first shell of the medium, over its start. τ₀ = 0.37758 fm/c.

- **Half-life:** the first time after which |G| stays below 0.5 for at least 5 τ₀.
- **Persists:** G ≥ 0.9 at 100 τ₀, mean radius over the last 10 τ₀ within 5 % of the start, **and** G ≥ 0.5 still at 1000 τ₀ in the continued run.
- **Fails:** half-life under 20 τ₀, or the cavity closes.
- **Slowly dying:** anything between.
- **Core only** (reading "stream"): the medium outside fails while the stream inside, which nothing touches by assumption, goes on. Counted as a failure of the swirl outside, and reported apart.
- Every run with G ≥ 0.5 at 100 τ₀ is continued to 2000 τ₀.
- **Unresolved:** the class differs between 800 and 1600 shells, or G at 100 τ₀ differs by more than 0.02. **Rule-dependent:** the class differs with how the edge of a yielded region is treated (three face rules: mean, min, max).

Tolerances from rung 0a: G within 1e-3 of exact; energy books within 1e-3 (law K). Both are far below the thresholds.

## 3. Readings run at rung 0b: all combinations

| Axis | Values |
|---|---|
| swirl and what holds the wall | **hM**: Γ = h/M, empty, spin against P_c, from a = r_c and from r_t (HIS-R, breaks H4). **hM-stream**: the same, stream inside, a = r_c. **vs-spin**: u = v_s at the wall, empty, spin against P_c (HIS: H1, H5, H19). **vs-budget**: the same against the ambient pressure that spin can hold, ½ρ_τv_s² (HIS-R of H17). **vs-curv**: the same, held by his curvature pressure (HIS at r_c: H18). **vs-stream**: the same, an incompressible stream inside (HIS: H2). Each vs- case at a = r_c and a = r_t |
| how α_s acts | **K** not at all (HIS, H20). **T** viscosity × α_s (HIS, H13). **I** acceleration × α_s (HIS, H12). **N** Navier–Stokes alone with ν = α_s ħ/2M, no elasticity (HIS, H13). **Q** μ_s × α_s² (HIS-R, H15). **S** μ_s and viscosity × α_s (OURS). **Y** no shear stress where α_s = 0 (OURS law for H16) |
| extent of the swirl | **line**: 1/r out to 20 fm. **ring**: cut off at 1.2905 fm, the radius of a ring as long as his neutron's tube (L_n/2π). **trefoil**: cut off at 0.7059 fm, R_max of his neutron. Cut-off: r u_φ = G₀/(1 + (r/R)⁴) |

11 cases × 7 laws × 3 extents = 231 runs, each stored through amtstream. A reading is **HIS-only** if its case and its law are both marked HIS. An extent is not a reading.

**The driven wall (H10):** u_φ(a) = v_s held by hand, seven laws, a = r_c and r_t. It "persists" by assumption. What is reported is the work it costs per fm of wall, and the time until a tube of length L_n has spent the neutron's whole rest energy.

## 4. Controls, and what each must do

| Control | Must do |
|---|---|
| μ_s = 0 (hM at r_c, vs-curv at r_c) | G = 1 to 1e-6 at 100 τ₀ |
| no circulation, empty, against P_c | the cavity closes |
| smooth core of radius r_t at v_s, no cavity | kinetic energy follows the exact shear-wave solution within 1 % |
| medium as a pure solid (t_r → ∞), law K | reported: is the relaxation what kills it? |
| Γ × 0.5 and × 2 (hM laws Y and K; vs-curv law K) | reported: if every Γ does equally well, his quantisation does no work here |
| the other convected rate | identical |

A failed "must" stops the rung until explained.

## 5. Why the infinite line may mislead, and the closed-loop argument

An infinite line has unbounded angular momentum and shears the medium to infinity; a ring or knot has a finite far field. **A failure on the line alone is not reported as ruling out closed loops. Rung 2 decides that.** Besides the cut-off runs, the argument for the closed case, stated now:

1. Outside any closed tube the swirl is irrotational, u = ∇φ. A displacement that grows as u t puts the stress 2μ_s t ∇∇φ in the medium, whose divergence is 2μ_s t ∇(∇²φ) = 0. So to first order the bulk of the medium neither brakes the swirl nor spreads it, for a line, a ring or a knot alike.
2. What is left is the wall. There the stress is about 2μ_s u t/a, and zero traction demands 0. The mismatch leaves the wall as a shear front at v_s. It never feels the far field until it has crossed the loop.
3. Torque per length on the layer it has crossed: 4πμ_s u a t. Angular momentum per length in a layer of width δ = v_s t: 2πρ u a² δ. The ratio says the layer loses its swirl in t ≈ a/(2v_s), whatever the loop's size R, as long as a ≪ R.
4. In a steady state the medium must stop losing energy. His relaxation loses energy wherever the medium is strained, and a steady flow that shears it keeps it strained. So steady flow with D ≠ 0 anywhere in unyielded medium is impossible without a supply of work. Only rigid motion, a stressless (yielded) region, or a wave is exempt.

**Prediction for law K** (exact solution, infinite line, fixed radius): G falls through 0.5 at about 0.35 a/v_s, that is 1 to 3 τ₀, and the swirl leaves as a shear wave. The cut-off runs should agree near the wall. If they do not, the argument above is wrong and the note says so.

## 6. Rung 0w

Medium: ρ_τ, (K + 4μ/3)/ρ_τ = c², μ_s/ρ_τ = v_s², Maxwell relaxation μ(ω) = μ_s(−iωt_r)/(1 − iωt_r), K not relaxing. Traction-free wall at r_c, outgoing waves. Modes are roots ω with Im ω < 0; Q = Re ω/(−2 Im ω).

- **Declared modes:** cylinder m = 0 to 3 (in-plane, and along the axis); sphere l = 0 to 2 (toroidal and spheroidal).
- **In his favour, beyond the plan:** m and l up to 12.
- **Variants:** constant moduli with and without relaxation; and moduli × α_s² (H15) for both his profiles, α_s² = 1 − r_c/r and 1 − (r_c/r)² (H23), with relaxation.
- **Windows:** Re ω within 10 % of c/r_c (his Ω), and also of πc/r_c (his Dirichlet root, H24) and 4.4934 c/r_c (his Neumann root).
- **Alive:** some declared mode in a window has Q ≥ 100. **Dead:** every one has Q < 10, or there is none. **Leaky:** between. Higher m and l are reported beside this, not counted.
- **Checks:** the root count by the argument principle equals the roots found; the incompressible or fluid limit against a known root; variants with a profile converge with the grid.

Expected from H21 alone: a wave at c/r_c carried by shear cannot have Q above ωt_r = 13.4.

## 7. Go or no-go (G1)

- **A HIS-only reading persists at 0b, or a declared mode is alive at 0w:** go on, with that reading fixed as the wall and moduli law.
- **Only readings marked HIS-R or OURS persist:** report which assumption keeps the swirl and where it departs from him. Going on to rung 2 in that reading is for the user and the orchestrator to decide, labelled as such.
- **None persists and no mode is alive:** stop building in his medium. Rung 2 remains the test for closed loops, with the argument of §5 stated as an argument.
- Nothing is adjusted after the runs to make any reading persist.
