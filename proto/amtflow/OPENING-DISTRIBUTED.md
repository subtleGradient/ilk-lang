# Distributed release: a consistent short-time mixture, not a cavity law

2026-12-12 · [Work order](../../.tasks/task-opening-distributed.md) · OURS, conditional, paper only.

**Yes for the local balance equations; no for a resolved opening.** Independent
release at each exhausted label escapes the [single-cut obstruction](OPENING-OBSTRUCTION.md).
There is an explicit short-time continuation with continuous states and no
energy loss. Its pressure law is **exactly the previously excluded zero-pressure
plateau**. Calling the extra volume empty gives a new interpretation, not
independent evidence for that law. Keep the strict stop.

## What must be assumed

Planar unit area, material mass coordinate m increasing to the right, position
x, velocity u = x_t, specific volume v = x_m > 0. Derivatives in t here hold
m fixed. Use a single velocity, no other stresses, no surface or void energy,
and instantaneous mechanical equilibrium. Write

    v = w + h,      0 < w ≤ b = 1/ρ_b,      h ≥ 0,
    P = p(w) ≥ 0,   p(b) = 0,   p′ < 0,     P h = 0,
    v_t = u_m,      u_t = −P_m.

w is liquid length per mass; h is empty length per mass, **not** a volume
fraction (that is h/v). Complementarity alone does not give the liquid law
or the single-velocity assumption. Together the hypotheses force:

| total v | w | h | P | specific internal energy e |
|---|---|---|---|---|
| v < b | v | 0 | p(v) | integral of p(z) dz from v to b |
| v ≥ b | b | v−b | 0 | 0 |

The energy reference is e(b) = 0. Equivalently minimize the liquid energy
over 0 < w ≤ b and w ≤ v, assigning zero cost to the remainder. This is
an assumption about costs, not a derivation of zero cost. There is no
independent evolution or memory in h.

In terms of bulk density ρ = 1/v, S and K give precisely the positive part
of ρ−1/2 and 1/2+log ρ respectively. Below ρ_b the bulk sound speed is zero
and e constant. This is the pressure, sound-speed and energy branch of the
[strict audit, §2](SHATTER-STRICT.md#2-inventory-every-regularization-in-the-shatter-path-and-what-strict-does),
not a justification for clipping, a density floor, a damage flag or any of
the other numerical interventions. At equality there are two one-sided
stiffnesses. A signed liquid solution with only its plotted pressure truncated
would generally violate momentum. The evolution must change too.

## Uniform expansion

Start at threshold with x(m,0) = b m and u(m,0) = g b m, g > 0, in a
comoving frame. Then exactly, before any external disturbance,

    x = b(1+gt)m,    u = gbm,    w = b,    h = bgt,
    ρ = ρ_b/(1+gt),  h/v = gt/(1+gt),      P = 0.

Every label coasts. Momentum and kinetic energy of each material interval
are constant; the pressure does no work. This also joins a spatially uniform
compressed affine motion before t = 0 (with boundary work on a finite
interval). All points release simultaneously. Translation symmetry cannot
select a first hole, spacing or number of holes. A positive mean density
persists at every finite time.

## Isolated onset: construct the moving match

Use the smooth data of the [obstruction](OPENING-OBSTRUCTION.md) at m = 0.
Let the incident liquid solution be (x⁻,u⁻,v⁻), with P initially Bx² to
leading order, u_x = g > 0 at the origin. Assume enough smoothness for the
following derivatives. Put

    C_b² = −p′(b) = ρ_b² a_b²,      G = bg,      A = C_b²G = ρ_b a_b²g.

C_b is acoustic speed **in mass labels**, not physical speed. Since
u⁻_m(0,0) = G and P⁻_t = −C_b²G there, first arrival at v⁻ = b defines a
smooth graph t = T(m) by the implicit function theorem:

    T(m) = α m² + o(m²),    α = B b²/A,    T′ = 2αm + o(m).

One may use a smooth mathematical extension to locate this graph. Only
the incident side t ≤ T is used. Locally |C_b T′| < 1: both liquid
characteristics arrive from the incident side when traced backwards from
the graph. No condition propagated from the released region is needed to
obtain these incident traces. The outward threshold speeds dm/dt = 1/T′
diverge at birth; the locus is not a material face or a signal.

Set X(m) = x⁻(m,T(m)), U(m) = u⁻(m,T(m)). For t ≥ T(m) take

    x = X + U(t−T),    u = U,    v = b + U′(t−T),    h = U′(t−T).

Indeed X′ = b + U T′, so differentiating x gives exactly this v, with no
unaccounted length at either edge. Differentiating v⁻(m,T(m)) = b gives
v⁻_m = −u⁻_m T′. Thus P⁻_m = C_b² u⁻_m T′ and

    U′ = u⁻_m + u⁻_t T′ = u⁻_m (1 − C_b² T′²)      at arrival.

**Sharp sign test.** For expanding incident traces u⁻_m > 0, this is
positive near the origin, so h ≥ 0, x_m ≥ b and P = 0 behind the match.
At a sonic sweep it vanishes. A slower sweep would give h < 0 immediately
and invalidate this unmodified incident/coasting construction. It would
also admit feedback into the liquid. This is not a criterion for all possible
phase fronts. At fixed t the edge velocity in space is U + b/T′, not U.

Across each moving edge v, u, P and e are continuous, though their derivatives
need not be. With [·] meaning right minus left and s = dm_edge/dt, the
balance tests are

    s[v] = −[u],    s[u] = [P],    s[E] = [Pu],    E = u²/2 + e(v).

All hold. Inside each region e′ = −P implies E_t + (Pu)_m = 0. The graph
t = T(m) is regular even at m = 0; continuous bounded traces give no point
source there. For moving integration limits include the transported u and E
as labels join the released interval. Its growing kinetic energy is not
creation of energy. There is no shock loss or latent heat in this match.

### What grows

Released labels lie between m_± ∼ ±√(t/α); their spatial edges are
x_± ∼ ±√(At/B). To leading order inside, h = G(t−αm²) + o(t).
The integrated empty length per unit area in the planar description is

    L_empty = ∫_{m_−}^{m_+} h dm
            ∼ (4/3) G t √(t/α) = (4/3) g √(A/B) t^(3/2).

An independent balance check is dL_empty/dt = U(m_+)−U(m_−), since h
vanishes at the edges. The released band has width of order √t, with mean
empty fraction ∼ 2gt/3. It contains mass m_+−m_−. Neither its width nor
L_empty is the separation of two material faces. These scalings concern
a nondegenerate quadratic minimum; the uniform case is not the B → 0
limit on a fixed local patch.

## What the conservation test cannot certify

- **Entropy and degeneracy.** E is convex, C¹, but flat in v on the
  plateau. Mechanical admissibility E_t + (Pu)_m ≤ 0 is saturated here.
  The flux (−u,P) has liquid eigenvalues ±√(−p′) and on the plateau a
  double zero with only one eigenvector. In the latter region
  δv(t) = δv(0) + t ∂_m δu(0): small velocity amplitude alone does not
  control the volume response. Two different stationary h profiles at the
  same constant u cost identical energy. These facts limit energy estimates;
  they do not prove nonuniqueness for the smooth data above.
- **A finite jump cannot just be inserted.** Between two plateau states,
  the jump equations force [u] = 0 and s[v] = 0. A moving jump from a
  threshold liquid trace to finite h is therefore impossible. For a
  liquid/plateau jump with positive liquid pressure one needs
  s² = −[P]/[v] and entropy production
  [Pu]−s[E] = −s([e]+(P_L+P_R)[v]/2) ≤ 0. For convex S or K pressure
  as a function of v, the trapezoid exceeds the pressure integral across
  the kink: an outward right-moving jump with plateau left and compressed
  liquid right has [v] < 0 and **violates** this inequality. Reflection
  gives the other edge. The continuous threshold construction avoids it.
- **Return and memory.** A patch with h₀ > 0 and U′ < 0 coasts only until
  h₀ + U′t = 0 in the absence of incoming disturbances. Continued coasting
  would violate the split. The algebraic law reloads immediately, with no
  hysteresis. It supplies neither a resolved impact law nor a heat account
  for dissipative shocks. Measured hysteresis, nonzero plateau sound speed
  or a finite opening cost would falsify this closure in its stated regime.
- **Geometry.** Here dx = (w+h) dm is absolutely continuous. A true open
  interval with zero mass would require a jump in x at a label m*, i.e.
  a length atom in dx. None is present. Indeed at any fixed label the
  growth rate of such a jump would be [u], zero in this construction.
  At coarse resolution the same
  empty length in a bin could be distributed among many gaps or one, in
  different places. A cellwise gap prescription would choose a scale by
  discretization. With a positive fixed cost per new face, unlimited
  subdivision would even cost unbounded energy. The reversible balance
  above has no such budget.

**Decision before compute:** retain only a conditional mixture benchmark.
To predict a cavity one needs an independently justified normal stress
and exhaustion law, a mechanism selecting localization and scale (or
evolution of concentrated length), and the corresponding momentum and
energy exchange at formation and recontact. Unresolved velocity variance
would also carry stress and kinetic energy absent here. The
[traction audit](OPENING-TRACTION.md) explains why the source identification
is separate. No solver change or physical opening claim follows.
