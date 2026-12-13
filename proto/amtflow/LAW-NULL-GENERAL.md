# Does the null obstruction survive general strain dependence?

**Yes for the acoustic Hessian. Higher orders depend on the order of
the quantifiers.** These are conditional results for a smooth local
action, not an admission of a material law.

| Required field and strain coverage | What follows |
|---|---|
| For each finite field, some open neighbourhood of relaxed rest | The acoustic Hessian there is field-independent. With objectivity so is the full elastic Hessian. A quartic interaction can still survive. |
| One open patch of static deformations valid for every field, with the stability and symmetry hypotheses below | The entire interaction is field-independent on that patch. The proof needs no assumed bound on the interaction or uniform kinetic gap at infinity. |
| Only isotropic strain tests, restricted field values or only the exactly unstrained trajectory | These arguments do not establish even the first general conclusion. |

## Freeze NG · 2026-12-12

Challenge [the scalar theorem](LAW-NULL.md) with an arbitrary smooth
algebraic interaction stationary and zero at relaxed rest for every
field. Test compatible rank-one strains, anisotropic Hessians and
possible null Lagrangians. Distinguish field-dependent strain
neighbourhoods from a common product domain.

* Seek a proof of field-independent acoustic response and determine
  when this fixes the entire spatial Hessian. Check the role of
  objectivity, inertia, null signs and Gauss.
* Try `D²(E²−r B²)/α`, `r=1/2`, as a fourth-order escape at every
  finite rest field. Require a 3D uniform-in-direction argument, not
  just a positive plane test. Contrast fixed nonzero compression at
  large field. Test both masses and strain signs.
* For a common strain neighbourhood seek a finite upper bound on the
  interaction from rank-one mechanical stability. Try eliminating
  the whole electric field at fixed displacement, and challenge that
  argument with Gauss and incomplete Legendre range. Check exact
  mixed jets and a planted wrong fixed-E inference. No campaigns.

## Extension freeze · common patch

After the first three controls, challenge the stronger proof that no
extra surjectivity assumption is needed on a common strain patch with
all fields, positive electric Hessian and strictly negative reduced
spatial form. Check the Gauss-free magnetic direction in three
dimensions and the algebraic kernel of the mixed light test with and
without rotation covariance. Test a bounded electric-gradient fake
counterexample against the required light signs. The global range
and propagation arguments themselves must be analytic.

## Setting and signs

Use [G1 kinematics](LAW-GRADIENT.md), `−+++`, the [SC-1](SC1-CONE.md)
material and an independent closed two-form. Write `Ψ=(q,P)` for
the temporal column and spatial label matrix, `Z=(E,B)` in a fixed
inertial frame coinciding with the material frame when `q=0`. Here
q is **not** a load fraction. At fixed relaxed memory and heat,

    L = −e(Ψ) + g (|E|²−|B|²)/2 + I(Ψ,Z),           g>0.

I and its first material derivative vanish at `Ψ₀=(0,1₃)` for
**every** Z. Thus `I_Z,I_ZZ,I_ΨZ` vanish there too. Allow material
anisotropy; when invoking covariance, require a Lorentz scalar built
from Ψ, the field and fixed body data, with no fixed laboratory axes
or new independently differentiated fields. A smooth tetrad attached
to the labels is allowed. All conclusions are at the internal data
tested. Varying an independent internal variable needs its own
coverage argument.

Require independent compatible material and Maxwell modes, positive
kinetics, and a real causal physical principal symbol. Algebraic R1
transport does not alter the frozen nonzero-speed argument. By the
[temporal-gauge argument](LAW-NULL-REVIEW.md#2-could-the-negative-direction-be-pure-gauge),
the **whole** action pencil must be positive semidefinite at light
speed for every direction. Equivalently, use a positive longitudinal
electric pivot and positive reduced time matrix. The trial need not
satisfy Gauss before elimination: a negative value only decreases
upon minimizing the auxiliary variable. No gauge root at zero speed
enters this light test.

Consequently for every admitted static P and field Z,

    I_ZZ[N,N] ≥ 0,      N=(p,n×p),  |n|=1, p⊥n.                 (1)

This is a derivative at fixed material. The free Maxwell term is
zero on N. The two signs of n are essential. Equation (1) yields
convexity on any **whole** field line where the hypotheses hold.

## 1. Any rank-one Hessian coefficient at rest

Take `A=v nᵀ` with **arbitrary** vectors v,n (not necessarily the
field propagation direction) and `P=1₃+hA`. The label gradients
are compatible. By stationarity,

    2 I(0,1₃+hA,Z)/h² → H_A(Z) = I_PP(Ψ₀,Z)[A,A].

For any three fixed collinear field points on a null line, (1)
holds on their connecting segment for small h if the admissible set
is open around the compact segment. Alternatively for smooth I
differentiate the expansion twice in Z at each **single** field,
giving `(H_A)_ZZ[N,N]≥0` even for field-dependent sequences of
admissible h. Thus `H_A` is null-line convex. This does not require
a common h on an infinite line.

At rest, covariance and stationarity imply `I_qΨ=0`: differentiate
the simultaneous boost identity at rest. The infinitesimal boost
changes q by `P b` for arbitrary boost b, has no first spatial
change at q zero, and the remaining derivative terms multiply
`I_Ψ,I_Z,I_ZΨ`, all zero. Thus the inertia is unchanged, there is
no time–space mixing, and the field decouples at principal order.
Real mechanical speeds imply

    H_A(Z) ≤ e_PP(Ψ₀)[A,A]       for all Z.

One can instead assume this static stiffness sign directly. The
right side is field-independent. A convex function bounded above
on a complete line is constant. The Maxwell directions span all
six coordinates, so every `H_A` is independent of Z. Polarizing
in v fixes every acoustic matrix, not merely its fastest eigenvalue.

**What about minors invisible on rank one?** Frame covariance under
spatial rotation plus stationarity gives `I_PP[Ω,A]=0` for every
skew Ω by the same differentiation. Hence the spatial Hessian is
a bilinear form on symmetric strains. For the difference at two
fields, write `C_ij kl` with minor and major symmetries. Vanishing
on all `v⊗n` implies `C_ij kl=−C_il kj` by polarizing v and n.
Using minor symmetry, the three entries `C_ij kl, C_ik jl, C_il jk`
are pairwise negatives, hence zero. This fixes all 21 coefficients.
Without the symmetry step a Hessian of a two-by-two minor of `P−1₃`
would be invisible to that inference. This algebraic warning alone
does not make such a minor a causal coupling. Isotropic tests alone
also miss an interaction proportional to a squared shape difference.

## 2. A genuine fourth-order escape when the radius can shrink

**OURS, counterexample to a stronger pointwise theorem.** In G1 units
take

    I = D² Q,       Q=(|E_u|²−r|B_u|²)/α,       r=1/2,
    D=(s−1)²/2+α s² Φ.

Here E and B use the **moving** material normal u; D is the original
cold increment. The extra power of energy density uses the existing
normalized energy unit. The Hessian at rest is zero, but field
feedback is nonzero at fourth order. More generally any field-dependent
cubic term in a smooth Taylor expansion would have to be null-affine
in field arguments by the two signs of (1) once the quadratic
coefficient is field-independent; no need to assume it vanishes for
this example.

**All-direction proof.** Fix any finite background field and a bounded
neighbourhood of it. Use current rest axes and compatible physical
label amplitudes. As in [C2](LAW-G1-CONE.md), `|D_Ψ|=O(√D)` and
`D_ΨΨ` is bounded. Derivatives of the frame and Q on this local
patch are bounded. Thus the interaction material Hessian is `O(D)`,
the mixed Hessian `O(D^(3/2))`, uniformly on unit directions.
Time and negative spatial forms stay positive by continuity from
the uncoupled rest matrices. On either light sign the material
gap stays strictly positive (`m+1>1+4α/3`). The transverse field
diagonal is exactly `2(1−r)D²/α` and the longitudinal electric pivot
is `g+2D²/α`, with zero field cross between them. Eliminating Gauss
subtracts `O(D³)` from the material block; eliminating the positive
material block then costs the transverse block only `O(D³)`.
Hence the light pencil is nonnegative for all sufficiently small
D, including its exact luminal limit. Positive time and negative
spatial forms give the [symmetric companion argument](LAW-GRADIENT.md#why-the-slower-family-nevertheless-has-a-local-3d-cone).
This covers arbitrary small shape and density changes, not just
the plane used to check it. If adding G1-style memory conversion,
the multiplier is now `1−2D Q`, positive locally, not `1−Q`.

**Why this cannot be uniform.** At static isotropic `s=1+h`, pure
`E_y=E`, propagation along x, the longitudinal spatial action entry
is

    s² [−k₀+(2+k₀) h² E²/α],       k₀=1+4α/3.

Differentiate `D²` with `D=h²/2`, `D′=s h`, `D″=s² k₀`. Gauss
has zero correction here, and the transverse spatial diagonal is
negative. For any fixed small nonzero h the first entry turns
positive at sufficiently large E. For `h=±1/10, E=11/20` the time
block is positive and `1−2D Q>0` but the spatial determinant is
negative. The longitudinal/transverse pair closes by reflection
symmetry as in [G1](LAW-GRADIENT.md#an-exact-constrained-mixed-mode).
Its determinant is even in speed (only the off-diagonal has odd
terms); opposite signs at zero and infinite squared speed give
one negative squared speed. A smooth nonzero response can therefore
pass around every rest field without a common operating radius.

## 3. One common open product patch: a finite-strain exclusion

Here is a stronger sufficient set of hypotheses. Let P vary over a
small open box about `1₃`, with **every** `E,B∈ℝ³` allowed at each
P. Set q zero, keep the internal data fixed, and impose the earlier
light tests throughout. Also require:

* Positive `L_EE` and a **strictly negative Gauss-reduced spatial
  form** at every nonzero direction on compatible label and transverse
  potential amplitudes. These are the signs used in C2. The spatial
  sign follows by continuity from rest if the reduced elastic/field
  pencil never has a zero rest-frame speed on the connected patch;
  do not include the separate advected memory modes in this test.
  Real speeds alone in a moving or time–space mixed pencil do not
  assert this sign.
* Smooth covariance as above, including under boosts, and no other
  principal terms or polarization constraints.

No field-independent lower bound on the positive kinetic coefficients
is assumed. The following steps close two possible gaps: a fixed-E
stiffness test is generally wrong, and an inverse electric map need
not be onto just because its derivative is positive.

### 3a. The electric range cannot end at finite displacement

At any fixed P, `L_BB[b,b]<0` for every nonzero magnetic variation
b. Choose a unit n perpendicular to **both** b and `L_EB b`, possible
in three spatial dimensions. A static transverse potential `b×n`
produces b, and Gauss has zero auxiliary source. Strict spatial
negativity gives the sign. This is a statement about the total L.

Fix any base field and perpendicular unit vectors e,b. Let
`h(x,y)=L(P,E+x e,B+y b)` with q suppressed. Pure light tests on
`(e,±b)` give

    h_xx>0,    h_yy<0,    h_xx+h_yy≥2|h_xy|.                    (2)

Suppose `h_x(x,0)→M<∞` as `x→+∞`. Since `|h_xy|≤h_xx/2`,
integrating along oblique segments yields

    h_x(x−|y|/2,0) ≤ h_x(x,y) ≤ h_x(x+|y|/2,0).

Thus `h_x≤M` everywhere, with the same limit for each fixed y.
Integrating `|h_xy|` in x shows that `h_y(x,y)` has a limit `b₀(y)`
with error at most `(M−h_x(x,y))/2`. The limit is independent of y:
for any finite `y₁<y₂` the nonnegative difference
`h_y(x,y₁)−h_y(x,y₂)` is integrable over `x≥0`, since its integrand
in y is `−h_yy≤h_xx` and `∫₀^∞ h_xx dx=M−h_x(0,y)`. Its limit must
be zero.

Subtract `Mx+b₀ y` from h. Now `h_x≤0`, `h(x,0)=o(x)` and
`h_y→0` uniformly on `|y|≤x` by the segment estimate. In particular
`h(x,±x)=o(x)`. But `h(x,±x)≤h(0,±x)`, and the strictly concave
function `h(0,y)` lies below a strictly descending affine bound on
at least one of those two rays. Contradiction. Thus the electric
slope tends to infinity in every direction.

At fixed P,B this gives superlinear growth uniformly in electric
direction: for any target slope use continuity at a finite radius
for each direction, a finite cover of the sphere and monotonicity
on rays. Hence for every displacement J the strictly convex function
`L−J·E` has a unique finite minimum. The positive Hessian gives a
smooth inverse. This argument would fail on a truncated field domain.

### 3b. A correct upper bound uses displacement, not fixed E

Define `U(P,J,B)=min_E [L(P,E,B)−J·E]`. At fixed J,B its curvature
on a compatible rank-one matrix A is

    U_PP[A,A]=L_PP[A,A]−cᵀ L_EE⁻¹ c,        c=L_EP[A].

This is no greater than the spatial material entry with only the
longitudinal Gauss variable minimized out, which subtracts
`(n·c)²/(nᵀL_EE n)` for `A=v nᵀ`. Therefore U is rank-one concave.
Minimizing all electric components here is a mathematical bound,
not a claim that they are all constrained. In contrast `L_PP`
at fixed E need not have the sign: the toy
`L=−h²/2+E²/2+h²E` at `h=E=1` gives `+1` at fixed E and `−3`
at fixed longitudinal displacement.

Start at a base P where both `L−g(E²−B²)/2` and `L_P` are
field-independent. This holds at rest. Along any rank-one segment
to `P+A` in the patch, concavity gives

    U(P+A,J,B) ≤ U(P,J,B)+L_P(P) : A.

Taking `sup_J [U+J·E]` at fixed E recovers L exactly. The Maxwell
terms cancel in the resulting inequality. Thus `I(P+A,Z)` is
bounded above independently of Z. By (1) and the complete null
lines it is constant in Z at that endpoint.

### 3c. Why the bound propagates beyond a single rank-one path

At any such endpoint P the interaction is field-independent for
all fields there, so its pure field Hessian vanishes. The full
light pencil is positive semidefinite with zero transverse diagonal.
Consequently every cross entry with a transverse field direction
must vanish. We need to know that `I_P` itself is field-independent
to repeat the tangent estimate. This is where covariance matters.

At q zero an infinitesimal boost changes q by `P b` and leaves P
unchanged to first order. Because `I_Z=0` for every Z here, covariance
implies `I_q=0` for every Z, hence `I_qZ=0`. The remaining mixed
light identity is

    I_PZ[v nᵀ,(p,n×p)] = 0        for all v, n and p⊥n.

Use both signs of n to separate electric and magnetic tests. For
each fixed label row the matrix M mapping an electric variation
to that row of `I_P` obeys `nᵀ M p=0` whenever `n⊥p`. Every vector
is therefore its eigenvector, so M is scalar. Likewise for magnetic
variations. An electric derivative of `I_P` must have the form
`c pᵀ` for some label vector c. A spatial rotation changes P by
`P Ω`, Ω skew. Since `I_Z=0`, covariance implies
`I_P:P Ω=0` for all fields. Differentiating gives
`cᵀ P Ω p=0` for all Ω,p, hence `c=0` since P is invertible. The
magnetic case is identical. Thus `I_PZ=0`.

Now change one column of P at a time inside the box. Each step is
rank one and restores both base hypotheses. Three steps cover the
box. **No higher-order field feedback survives on this common
product patch**, including smooth terms flat to every order at rest.
A remaining field-independent term only changes the material law.
The argument applies on each internal-data slice meeting the base
hypotheses. It says nothing about a law defined only on a thin
reachable subset or with additional propagating matter variables.

## Checks and implications

```sh
tools/ilk-remote --lane amt-gradient --no-merge cake -- nice -n 15 python3 -B -O proto/amtflow/shatter/g1_general_check.py -v
```

2026-12-12, cake, [exact controls](shatter/g1_general_check.py).
Freeze `27d4814`, **3/3** first run. Includes the moving-frame
quartic at strains `±10⁻⁴` and `±1/10`, an anisotropic shape term
invisible on dilation, and the fixed-E sign error. Extension freeze
`7cf3f21`, **5/5** first run. Rational rank checks find all 21 elastic
coefficients; mixed transverse tests alone constrain 24 of 27 row
derivatives per field type, and rotation constraints raise the rank
to 27. Also checks construction of Gauss-free magnetic variations
and a bounded-displacement fake (`√(1+E²)−1−B²/2` violates (2)).
The global range proof and all-direction fourth-order estimate are
analytic; the manufactured checks do not establish them by sampling.

**Next discriminator:** require a proposed operating domain to state
whether one finite strain tolerance is promised uniformly in field,
whether the reduced static form stays definite, and what restricts
the fields on strained data if either answer is no. The [weak incoming
construction](LAW-NULL-REVIEW.md) can probe arbitrary values on the
exact rest slice, not the full product hypothesis.
