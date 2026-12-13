# Independent audit of the intrinsic two-form obstruction

## Freeze · AT61

Target: [AT61](AMT-DIRECTION-NULL.md), working blob
`a5c37c9ee1cdf256ddbf7235bb71bd05c34a2efc` over `1930932`.
Analytic falsifier only under [relativistic admission](../../.tasks/task-shatter-relativity.md).
Keep the [AT60](AMT-DIRECTION-CONE.md) axis, electric load and cold
normalization. Test fixed smooth local invariant corrections only.

1. Independently construct a common principal null normal. Fail if any
   real field type, polarization or longitudinal cross term escapes the
   cancellation. Check propagation sign with crossed null fields and
   discriminate explicit axis dependence.
2. Trace corrected data, constraints, evolution and fixed-time remainder
   to a nonzero electric event. Fail access if a lower-order source or
   lost well-posedness invalidates separation.
3. Require a strict sign outside the loaded cone with uniform error in
   the chosen normal, then a constrained root of the full symbol. A
   vacuum test alone is insufficient. No numerical or physical run.

## Verdict · passes as a conditional exclusion

The corrected comparison still reaches a state with a physical
characteristic faster than the tested S bound. This does not require
or prove a speed above η light. The corrections and axis identification
are model choices, not deductions from [the sources](RELATIVITY.md).

### 1. Construct the normal in the frozen material tetrad

Take either complex square root `a+i d` of `2(I+i J)`. Then
`a²−d²=E²−b²`, `ad=E·b`. Except at zero field put

    D=b²+a²=E²+d²>0,      l=(a E+d b−E×b)/D.

The numerator has squared norm
`a²E²+d²b²+2a²d²+E²b²−a²d²=D²`. Dotting with E and b gives
`l·E=a`, `l·b=d`; crossing gives `l×b=E−a l`, `E×l=b−d l`.
These are also necessary for cancellation on the whole transverse
plane, and imply the same formula by crossing the first with b.
Thus pure and parallel fields admit the axial normals. For nonzero
null fields the roots coincide: `l=−E×b/b²`, along the energy flux
for this induction sign. For `E=x̂,b=ŷ` the opposite normal `+ẑ`
gives `δI=2` with `p=x̂`, a sign control. At zero take any normal.
No continuous choice through degeneracies is needed.

For transverse potential p and longitudinal electric amplitude z,
`(δE,δb)=(λp+zl,−l×p)` gives at this normal

    w=(δI,δJ)=(λ−1)(p·E,p·b)+z(a,d),
    δ²(I+G)=(1+G_I)[(λ²−1)|p|²+z²]+wᵀ G'' w.

Indeed `δE·δb=0` identically, so even the polarized second variation
of J vanishes within this pencil. At λ one both transverse directions
are in the kernel **against all potential tests**, including z.
This proves the pure-block assertion, not a kernel of the matter
rows. For the axis-dependent control `δ²Z=2` on a unit light probe;
`δ²(a₀ Z²)=2a₀(δZ)²+4a₀Z` breaks the cancellation for `a₀>0`.

### 2. Access without assuming a cone for the corrected evolution

At fixed inertial K the added density has no material derivatives.
Its gauge effort is `G_I(E,−b)+G_J(b,E)` after subtracting the
constant topological coefficient. It is cubic or higher; metric
variation including volume costs at least four fields. Use the
corrected total stress and gauge divergence together in the work
identity: the added gauge Euler term vanishes only as part of the
total equation. No independent conservation of the extra stress
is needed. The parameter rates and explicit parameter force stay
the same. Cold data satisfy both Gauss equations; antisymmetry still
transports their residuals as in [AT54](AMT-DIRECTION-LOCAL.md).

The added Hessian is `O(|K|²)` in all gauge blocks. The stationary
shift using the corrected H remains smooth, and the **bath time**
matrix stays uniformly positive in a small closed neighborhood by
continuity from cold rest. This suffices for the fixed-interval
energy bootstrap `sup ‖state−rest‖_{H^k} ≤ C_T |ε|` for smooth
fixed forcing, `k≥4`: while in the neighborhood the norm derivative
is bounded by `C(norm+|ε|)` and Sobolev embedding closes the bound.
No η lateral flux sign is used.

Insert the **old** fourth-order polynomial of [AT58](AMT-DIRECTION-GENERIC.md)
into the original quasilinear rows with the added action. Its K
and first derivatives start at order four everywhere (the first
polarization needs two shape increments and two density factors).
The extra gauge divergence therefore costs order **twelve**, not
three in drive amplitude. Smooth bounded row reductions preserve
the order-five residual. The symmetric difference estimate with
zero initial error and bounded polynomial derivatives gives
`sup ‖error‖_{H^k} ≤ C_T |ε|⁵` using sufficiently smooth data.
This argument avoids presupposing any improved order for the exact K.

For [AT57](AMT-DIRECTION-EMISSION.md) the mixed spatial derivative
of `(x+y)²(x−y)` is `2(x−y)`, so the linear-in-β moment survives
for nonzero coupling. Projecting perpendicular to that moment at
small nonzero frequency leaves a nonzero outgoing coefficient.
On a late interval the full free shell lies beyond `R+c_L t`.
If its electric coefficient vanished throughout, the magnetic one
would be curl-free and divergence-free globally, hence zero by
finite energy. Fix an event with `e₄≠0`. Material coefficients
through four have only mechanical support by the decoupled cold
tangent and absence of earlier fields. Thus the tetrad shift costs
order five there and `E_rest=ε⁴ e₄+O(|ε|⁵)`. Point evaluation
against this witness is a continuous quartic in the profile, so
the same nonvanishing test is open dense by restriction to lines
parallel to the witness. Smallness thresholds are profile dependent.

### 3. Coupled sign and restoration

Write `r=|ε|`. With [AT60's load](AMT-DIRECTION-CONE.md) one may
take `c₁=|κₑ e₄|²/(4α³)>0` for small r. At `λ=1−c₁r⁸/2>q`,
unit p, z zero and no label increment, the displayed quadratic
form contributes `−c₁r⁸+O(r¹⁶)+O(r²⁴)` since `G_I=O(r⁸)` and
`G''` is bounded. The original optical deviation costs `O(r¹⁰)`
by quadratic material dependence; linear polarization contributes
zero. All bounds are uniform on the unit directions. The positive
longitudinal coefficient `1+O(r⁸)` makes Gauss reduction a minimum.
Hence even a two-dimensional negative subspace survives reduction.

The symmetric reduced pencil has positive leading kinetic matrix
by continuity of the cold Schur complement. Its least eigenvalue
must cross zero above the test speed. Restore z by stationarity;
nonzero speed kills advected parameter amplitudes, potential
increments enforce closure and the rank-one label gradient kills
the stiffness addition. This is a constrained mode. The argument
needs neither an upper η estimate nor equality of the two coupled
speeds. It rejects the loaded identification on these histories,
subject to stopping at any earlier inadmissibility; it grants no
physical admission or verdict on axis-dependent repairs.
