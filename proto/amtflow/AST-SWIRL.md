# Can fast swirl hold itself together?

**Speed can carry orbital angular momentum. It does not supply the
inward force or require conversion into internal spin.** A pressure
gradient suffices in a column. Close the ends in a quiet bath and the
same steady perfect-fluid solution fails. Anisotropic stress can pay
the difference even in finite 3D; below is the exact cost in one case.
No evidence yet that the medium produces or maintains that stress.

## S1 freeze · 2026-12-12

Reverse audit from [ordinary rest](STORY.md), after drive removal. Check
the pinned spin and circulation claims against local currents. Derive
radial, axial, energy and angular balances for free azimuthal flow in
flat spacetime. Compare an infinite column and matched annulus with
localized 3D excess over uniform pressure. Test constant pressure,
centrifugal depletion, hoop support, the light-speed limit and the
fixed-radius energy bound, including background subtraction.

Exact controls before any physical interpretation: causal stiff fluid
with rigid rotation on a finite radial interval; reverse the sign, remove
the pressure slope, truncate axially, and substitute uniform pressure
with compensating hoop stress. Check boosted entries, fluxes and bound
at signed rational speeds including near-light; require a counterexample
to applying the total bound to excess alone. No tolerance, integration
campaign, evolution or discovery credit. A failed identity reopens the
derivation; a pass cannot establish formation or stability.

## What would count as storage in AST?

At [the audited pin](AMT-CHANNELS.md#source-and-assumption-ledger)
`02617fb634d5f106eee3da2daedf8ab296c72378`, distinguish three readings:

* [PP 192](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L192)
  gives spatial skew `A_ij = −α t_p Ω_ij`, a dimensionless wedge.
  Even identifying its rotational one-form with ordinary circular flow
  **by assumption**, `Ω_xy = ∂r(rv)/r` for a column. `v=K/r` gives
  zero wedge on an annulus with nonzero orbital momentum; `v=ωr`
  gives a constant wedge right up to the timelike limit. Neither
  identifies the wedge with a store of angular momentum.
* For conserved `T` in coordinates `(ct,x,y,z)`, first index the flux
  direction, product differentiation gives
  `∂μ(x T^{μy} − y T^{μx}) = T^{xy} − T^{yx}`.
  [PP 1004–08](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1004)
  assigns `2P_c A^{xy}` to this **torque density**. Internal density
  `Σ^{0xy}/c` and flux `Σ^{ixy}` must then balance its negative.
  A steady isolated spin store needs zero integrated torque if no
  spin crosses the boundary. A nonzero local torque needs transport
  or accumulation. [Lean 2417–26](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L2417)
  takes the balance and zero residual as hypotheses.
* [PP 1803–07](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1803)
  and [Lean 4613–21](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4613)
  do offer a torsion expression proportional to a **derivative** of
  the wedge. In the flat partial-derivative reading a stationary wedge
  has zero time component; a constant one has zero divergence too,
  unable to cancel nonzero bulk skew torque. See the independent
  [spin-flux audit](AMT-SPIN-FLUX.md). A different connection or spin
  channel needs its own balance, energy cost and boundary law.

## OURS: a free relativistic comparison

Flat inertial bath frame, pressure positive in compression. Use a
symmetric conserved total current, no independent spin, no external
force, no rest-frame heat flow. This is a test of material motion,
not a boost of PP slip. In orthonormal cylindrical axes let rest
energy density be `e`, principal pressures `p_r,p_φ,p_z`. Boost only
along φ with signed `b=v/c=tanh η`, `γ=cosh η`, `w=e+p_φ>0`.
Boosting the diagonal time/φ block gives

```text
u = T⁰⁰ = e + D                 D = w sinh²η = v g
g = T⁰φ/c = w γ² b/c           H = Tφφ = p_φ + D
F_E,φ = c²g                    ℓ_z = r g
```

`D` is an entry difference at fixed proper state, not the work of
accelerating a fixed parcel. In axisymmetry write `div₂ f` for
`∂r(r f_r)/r + ∂z f_z`. Before imposing pure flow, conservation gives

```text
∂t u   + div₂(c T^{i0}) = 0                      i = r,z
∂t ℓ_z + div₂(r T^{iφ}) = 0
∂t g_r + div₂(T^{ir}) − H/r = 0
∂t g_z + div₂(T^{iz}) = 0
```

The radial term comes from turning the φ basis; the extra `r` in
angular flux follows from the Cartesian moment above. Integrate with
`2πr dr dz`: changes in energy and J equal minus outward fluxes.
Uniform ambient `p₀` contributes no net torque on a closed surface.
For stationary pure swirl the two meridional energy and J fluxes
vanish, but azimuthal fluxes `c²g,rH` circulate. Force balance requires

```text
r ∂r p_r + p_r − p_φ = D,          ∂z p_z = 0.
```

Without those stresses, positive `D` gives outward radial momentum
growth. Inward acceleration turns momentum without doing power on the
steady flow. The speed bound alone supplies no restoring response.

### Column or annulus: pressure pays

For a perfect fluid all three pressures are `p`. Thus `p` rises
outward, and between matched radii `a,R`

```text
p(R) − p(a) = ∫ₐᴿ D d ln r
∫_{p(a)}^{p(R)} dp/(e(p)+p) = ∫ₐᴿ sinh²η d ln r    (barotrope).
```

Equal inner and outer pressures exclude swirl even with reversals.
A free inner vacuum face without surface stress needs `p(a)=0`;
one must actually reach that state with the available head and EOS.
A regular filled axis needs smooth `v=O(r)`. For a fast band of
log-width `L` with `w≥w_min>0` and `|η|≥η_min`, the required drop is
at least `L w_min sinh²η_min`. Finite head then bounds rapidity on
that band, not at an isolated point. Thinning or loss of enthalpy
changes the estimate. `|v|<c` allows unbounded rapidity; at fixed
positive `w` both `D` and `c|g|` diverge. This says nothing about
the material's characteristic speeds.

Example: `e=p>0` (sound speed c), `b=B r/R`, `|B|<1`. Integrating gives
`p=p₀(1−B²)/(1−b²)` for `p(R)=p₀`. Match to resting fluid outside
by inviscid tangential slip, no wall. Pressure stays positive but
the axis depletes as the rim speeds up. This solution has no vacuum
face at finite B. The rim energy density diverges in the limit, yet
with `d=1−B²` the **disk average** is
`⟨u⟩/p₀ = (d/B²)∫₀^{B²}(1+x)/(1−x)² dx = 2 + d ln(d)/B²`
for nonzero B. Local divergence need not mean infinite integrated
cost. The column has only per-length budgets and no demonstrated
stability against shear.

The [condensed TeX 2759](../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L2759)
distinguishes material shear from a crest at c. Its prescribed
circulation and `1/r` wake are not a consequence of J conservation.
Kelvin transport concerns material loops (canonical enthalpy-weighted
momentum for an isentropic relativistic ideal fluid), not equality
across different radii. A nonzero `1/r` velocity tail in a bath of
finite positive limiting enthalpy gives logarithmically divergent
`∫D r dr` and quadratically divergent J per length. An initially
zero canonical circulation remains zero for smooth unforced
isentropic ideal transport; identify any source during preparation.

### Finite isolated disturbance: the ends matter

Require rest at spatial infinity, not just as `r→∞`. At every fixed
r, axial balance forces `p=p₀` all the way down from infinity.
Consequently `D=0`. Cutting the column off instead leaves unmatched
end traction wherever `p≠p₀`. More generally for stationary localized
stress excess `ΔT` with vanishing first-moment boundary flux,
integrate `∂k(x_i ΔT^{kj})` to get `∫ΔT^{ij}=0`. Subtract the zz
identity twice from xx+yy:

```text
∫ D dV = ∫ (2p_z − p_r − p_φ) dV .
```

Thus even in an integrated test scalar depletion cannot pay for
finite stationary pure swirl. With meridional shear include its
divergence locally; it drops out of this trace difference. Axial
motion, moving rings, time-dependent stresses, interfaces carrying
stress or nonvanishing boundary terms change the hypotheses.
Compare [static core virials](AMT-CORE-STATIC.md).

**Exact support countercontrol.** Set `p_r=p_z=p₀` throughout. Solve
`H=p₀` for the proper hoop pressure:

```text
p_φ = p₀ − (e+p₀)b²,     D = (e+p₀)b²,     cg = (e+p₀)b.
```

Take `e=p₀>0` and any smooth compact axisymmetric `b=r f(r²,z)`
with `|b|<1`. Lab spatial stress is exactly uniform; the azimuthal
energy current is divergence-free. All four balances hold in 3D.
Relative hoop tension is necessary here, absolute tension only for
`b²>1/2`. As speed rises, `e+p_φ` vanishes in the limit, avoiding
the fixed-enthalpy divergence. The amplitude, shape and radius are
arbitrary. This **inverse stress construction** supplies no compatible
strain, label budget from rest, causal tangent, relaxation law or
stability. Differential rotation could wind up an elastic material.
It does show why a conservation-only argument cannot rule out all
finite swirl or select a species.

### How much J fits?

For matter inside cylindrical radius R with causal total energy
current (`u≥c|g|`, e.g. `e≥|p_i|` here), about the chosen axis,

```text
c|J_z| ≤ ∫ r c|g| dV ≤ R E,       E = ∫ u dV .
```

Equality for nonzero J needs coherent null transport at the rim.
At fixed E and R there is no unlimited orbital store; at fixed J
the lower energy bound decreases on spreading. No preferred radius
follows. Include all carriers before using this on an isolated object;
it does not bound a separately postulated intrinsic spin current.

An infinite bath has infinite total energy. For a finite observation
volume its background energy counts in E. In the compact control
choose `b=B(r/R)h`, `0≤h≤1`, `0<B<1`. Wherever moving,
`Δu=2p₀ b² < (r/R)2p₀ b = cℓ_z/R`. Integration **reverses** the
proposed excess-only bound. Excess scales quadratically, J linearly.
This is a current counterexample, not a launch from rest. A zero-net-J
drive must leave compensating J elsewhere for a one-sign survivor.

## Receipt and next discriminator

[S1 exact checks](shatter/ast_swirl_check.py) after freeze `beaea47`,
cake, private `amt-swirl.xx25Xpcu` lane, `nice -n 15 python3
ast_swirl_check.py`: **18 signed pairs passed** (three radii, both
signs, rim speeds 0.1, 0.6, 0.999999 c). Local algebra only; the
integrals and axial obstruction above are analytic.

For a future generic 3D disturbance, reconstruct signed J, energy,
radial and end tractions and their boundary fluxes from the admitted
law. Track core and compensating exterior after switch-off. A claim
of conversion needs measured loss of orbital J after flux correction
matched by spin gain and spin flux, with the same energy ledger.
Test restoration under both signs of perturbation and loss to waves.
Neither a large wedge nor long-lived prescribed circulation meets
that test.
