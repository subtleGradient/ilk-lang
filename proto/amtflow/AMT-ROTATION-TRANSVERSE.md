# Can a local restoring law keep slip transverse and slow the waves?

## Freeze AT72

After [AT71](AMT-WEDGE-RANK.md) drop single-pair restrictions.
Test smooth canonical local energies H(d,r,curl r) in the inertial
rest frame of [AT64](AMT-ROTATION-MASS.md) with d transverse.
Require tangency on arbitrary compact solenoidal initial r,d and
the velocity-loaded cone even on a constant-r patch. Include
mixed terms and derivative compatibility, and check the causal
cost of replacing tangency by a transverse projection. No campaign.

## Result · even a causal projection would remove the required slowdown

With the canonical variables below, transverse slip, finite
support and a leading optical response to a uniform rotational
velocity cannot all hold. The obstruction survives dropping the
single-pair restriction. It is not an argument against compressible
matter: the divergence condition here is only on the slip channel.

### 1. Scope and exact tangency

Work in the fixed bath of [AT64](AMT-ROTATION-MASS.md) with
measured slip d, rotation r, `b=curl r`, and smooth H(d,r,b).
Use the canonical work equations

    r_t=H_d,    d_t=−curl H_b−H_r,    b_t=curl H_d.

They conserve H with flux `−H_d×H_b`. Assume a rest solution
and cold transverse Maxwell principal part of speed one in
η units. A linear restoring term in `H_r` is permitted. Test
`div d=0` on all sufficiently small compact solenoidal d,r
at release. This is a subset test even if r need not remain
solenoidal. No assumption about parity or isotropy is needed.

Put `F=H_r`. Local tangency implies `div F=0`. At a point one
can specify d,r,b freely, the gradient of d arbitrarily trace
free, the gradient of r with arbitrary symmetric trace-free
part and skew part set by b, and the gradient of b arbitrarily
trace free. To see the last freedom, for a homogeneous linear
solenoidal b take `−x×b/3` as a quadratic potential. Remove
its linear divergence by adding the gradient of a cubic with
the required Laplacian (for linear L, `Δ(|x|² L)=10L`).
This preserves lower jets. All solenoidal polynomial germs
extend compactly by cutting off their vector potentials before
taking curl. The test only needs small open ranges of jets.

Varying the independent gradients of d and b forces the matrices
`F_d,F_b` each to be scalar multiples of identity: the annihilator
of trace-free matrices is that line. Each component F_i then
depends on d,b only through `d_i,b_i`, so the common diagonal
derivatives are independent of both vectors. Hence

    F=C(r)d+K(r)b+G(r).

Vary the symmetric trace-free part of the r gradient. The
trace-free symmetric part of
`d⊗∇C+b⊗∇K+G′` must vanish. Since d,b are arbitrary, both
scalar gradients vanish (test the vector parallel to the
gradient). Now all trace-free r gradients are available as b
varies. Thus `G′` is scalar identity and again constant. With
the rest condition this integrates to

    H=H₀(d,b)+C r·d+K r·b+M |r|²/2

with constant C,K,M. Conversely these terms pass the stated
instantaneous divergence test. This does not ensure tangency
to any additional constraints later.

At `d=b=0` with r a nonzero constant in a patch the transverse
curl symbol only sees the Hessian of H₀. Derivatives of r in
`curl(C r)` and `curl(K r)` reduce to b exactly. The restoring
term changes frequencies but not the transverse characteristic
speed. Both polarizations therefore still travel at one, above
`q≤1−|r|²/α³`. Such patches are compactly accessible by the
same cutoff construction. Even a prescribed exact gradient
added to `r_t` does not change these curl rows.

### 2. A support test stronger than assuming local tangency

Suppose instead the d equation projects F onto divergence-free
vectors by the all-space Helmholtz projector Π. This would
introduce an elliptic solve and can even change integrated energy,
as the [independent review](AMT-ROTATION-TRANSVERSE-REVIEW.md)
shows, correcting the pressure-flux description at `da783ce`.
Do not assume it always violates causality:
test the necessary support condition. For two compact starts
agreeing outside a ball, finite dependence requires the difference
of their initial d rates to vanish outside that ball. The
unprojected curl row is local. Hence for the compact difference
f of their F values, `Π f` must also be compact. Necessarily

    ∫ f dx=0.

Indeed every compact divergence-free vector integrates to zero
by testing against coordinate functions, and `f−Π f` is a
compact gradient whose potential can be made zero at infinity.
This argument requires the measured d to be a physical local
entry, not a nonlocal diagnostic.

Take a background r constant R on a ball, d,b zero there.
Vary d and r inside it by compact solenoidal D and U, so
`δb=curl U`. Differentiate the integral identity twice in
the variation amplitude. The resulting vector integral is

    ∫ F″[(D,U,curl U),(D,U,curl U)] dx=0

at the constant background. This test is exact for each fixed
frequency. For any vectors h,k choose a unit l perpendicular
to both. With a fixed real smooth bump χ in the ball, take

    D=curl[−(l×h) χ sin(j l·x)/j],
    U=curl[k χ cos(j l·x)/j²].

Then `D=h χ cos(j l·x)+O(1/j)`, `U=O(1/j)`, and
`curl U=k χ cos(j l·x)+O(1/j)` in L² on the fixed ball.
The limit gives `F″[(h,0,k),(h,0,k)]=0` since the squared
cosine averages to one half. The variation derivative was
taken first, so there is no uniform high-frequency amplitude
assumption. Polarization and commuting derivatives now give

    ∂R H_(d,b)(d,b)(0,R,0)=0

where the differentiated quantity is the full six-by-six
field Hessian. It must equal its cold value on all nearby R.
Thus even the weaker requirement of a support-preserving
projection prevents slowing the transverse principal block.

Here the projection on the algebraic F term is order zero,
whereas the d,b curl rows are first order. On a short-wave
transverse test the r perturbation supplying b is one inverse
frequency smaller. At the frozen symbol one may take δr zero
for a nonzero-speed mode since its equation is algebraic in
the entries; longitudinal δd and δb vanish. Equivalently use
the compatible oscillatory variations above. Hence the cold
unit-speed root persists as in §1. For the specific radial
law `H=Z−aZ²`, `2Z=d²+r²+b²`, the field Hessian on this patch
is `(1−a|R|²)I`, so it fails the projection support test:
already the second variation with U zero gives a nonzero
integral `−2a R ∫|D|²`. The projected d rate must change
arbitrarily far away for some compact variations.

### 3. Decision

These are necessary tests in the inertial material frame.
Under a joint boost transport the frame, compact starts, slice
and cone together. No change of coordinates cures an outside
characteristic or an instantaneous spatial tail. The source
[transverse decomposition](AMT-CHANNELS.md#L68) does not itself
posit the projected evolution. The result blocks this particular
Hamiltonian strategy, not all ways to define slip. A canonical
momentum distinct from measured slip, added derivative dynamics,
restricted initial states or a different symplectic structure
change the hypotheses. [AT64's longitudinal mode](AMT-ROTATION-MASS.md)
is a concrete price of relaxing tangency. Analytic deduction
after `0b610ac`.
