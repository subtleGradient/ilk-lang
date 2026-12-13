# Can a quadratic acceleration counterterm remove both dual obstructions?

## Freeze AT220

Use the [AT219](AMT-NULL-DERIVATIVE-VECTOR.md) regular
constitutive chart allowing arbitrary smooth K dependence
in the local action. At zero Hessian and arbitrary weak
mixed loads transform only the electric slot. Test
the residual quadratic K term at fixed D,b, the
transverse couplings to both conserved fluxes, the
full physical propagator and signal support. Classify
the surviving terms through second order in K and
distinguish this from nonlinear sufficiency. Analytic only.

## Result · a two-flux classification through quadratic order

On every weak homogeneous mixed background the electric
Legendre density must have **zero** second derivative
in the electric K slot at fixed D,b. Its first derivative
there can only be `h(Y) D+j(Y) b`. This rules out
cancelling the [AT219 kinetic pole](AMT-NULL-DERIVATIVE-VECTOR.md)
while retaining transverse conversion at this order.
The result is a necessary jet condition; higher powers
of K are not tested by these backgrounds.

### 1. Variables and exact quadratic form

Take a smooth covariant scalar density depending on
`p=dφ,F,K=dY∧p`, metric and orientation, with the
[AT179](AMT-NULL-EXCEPTIONAL.md) law at K zero.
Assume regular electric Legendre inversion near rest.
In a fixed lab chart write the partial transform as

    L = D·E + ℓ(p,D,b,K)

in the parent action, varying D independently so
`E=−ℓ_D`. Elimination at fixed E returns the given
law. This includes regular algebraic effort parents
after any other algebraic eliminations. Take the
clock-rest homogeneous background `p=s dt`, both
fluxes small but otherwise arbitrary. Define V and C
as the first derivative and symmetric Hessian of ℓ
in the electric K entry at K zero there. At this
point K variations from the Hessian span the electric
slot. A choice of off-constraint extension in the
magnetic slot cannot affect these derivatives.

For plane variations with unit normal n let
`w=U_x`, `v=U_t` for the clock displacement U,
and let f collect the four transverse variations
of D,b. Longitudinal variations vanish by the two
divergence constraints on localized data. As in
[AT219 §1](AMT-NULL-DERIVATIVE-VECTOR.md#1-one-vector-captures-the-allowed-coefficient)
the constant linear pairing with the full K is a
boundary, and variations of its coefficient through
p alone give `v v_x` or `w v_x`, also boundaries.
Thus the quadratic part of ℓ, up to divergences, is

    M v²/2 + B v w − S w²/2 − fᵀ R f/2
        + v Pᵀ f + w Qᵀ f + v_x Lᵀ f + α v_x²/2,

    L=2s² (Π_T V_Dᵀ n, Π_T V_bᵀ n),     α=4s⁴ nᵀ C n.

Here P,Q,L are four-vectors, R symmetric. At zero
load M,S are the positive clock coefficients and
R is identity, P,Q zero. By smoothness at sufficiently
weak loads `M>0, R>0, S−QᵀR⁻¹Q>0`, uniformly in n.
This keeps the full background recoil in the ordinary
coefficients and requires no expansion in load magnitude.

### 2. The physical generator cannot have a kinetic denominator

Variation of the potential and D and ordinary closure
give, with `N z=n×z` on the transverse plane,

    J=[0,−N; N,0],       Jᵀ=J,       J²=Id,
    f_t=J ∂x(R f−P v−Q w−L v_x),     w_t=∂x v,
    ∂t[M v+B w+Pᵀ f−Lᵀ f_x−α v_xx]
         =∂x[S w−B v−Qᵀ f].

The signs agree with `D_t=−curl H, b_t=curl E`.
In Fourier space the scalar rate equation becomes

    (M+α k²) v_t = i k { S w−2B v−Qᵀ f
       −(Pᵀ−i k Lᵀ)J [R f−P v−Q w−i k L v] }.

These variables are directly realizable at linear
order on smooth compact slab data: w is a spatial
derivative, v and f are free, and E uses only those
data and `v_x`. The scalar-gradient compatibility
condition requires no initial acceleration in this
rest chart. A compact primitive for w can always be
used in the following test.

If α is nonzero, choose a complex or real root k₀
of `M+α k²`; it is nonzero. If the f row in braces
vanishes there then
`(Pᵀ−i k₀ Lᵀ)J=−QᵀR⁻¹`, so the w coefficient is
`S−QᵀR⁻¹Q>0`. Thus no simultaneous cancellation is
possible. Excite a nonvanishing column by a compact
smooth bump, or its derivative for w, with nonzero
transform at k₀ (choose sufficiently narrow positive
support). A smooth finite-speed evolution would
have compact initial acceleration: outside the data
it is zero on an open time neighborhood to the future.
Its transform is entire, contradicting the displayed
equation at k₀ by analytic continuation. This works
for either sign, even if individual couplings were
tuned to cancel some columns.

### 3. Positive energy turns finite propagation into a degree bound

At α zero the system is an explicit polynomial
generator G(k) on `(w,v,f)`. The positive quadratic norm

    [ M |v|² + S |w|² + f* R f − 2 Re(w̄ Qᵀ f) ]/2

is conserved at every real k. Indeed multiply the
scalar equation by v, integrate by parts in space,
and combine with `w_t=∂x v`: the f_t coefficient
in the energy derivative is exactly
`R f−P v−Q w−L v_x`. Its pairing with J times its
own spatial derivative vanishes. The B term is a
spatial divergence. Equivalently perform this argument
on one Fourier period. The norm is independent of k,
so `exp(tG(k))` is uniformly bounded on the real
axis independently of t.

Only the v input column is needed. If this physical
propagator had signal speed at most c₀, each entry
of that column would have a convolution kernel
supported in `|x|≤c₀ t`: test arbitrary compact v
with w,f zero and use shrinking smooth delta sequences.
For a self-contained derivative bound take a smooth
cutoff χ equal to one near `[-1,1]` and multiply
the kernel by `χ(x/(c₀ t))`, taking e.g. c₀ one
for the outer cone. In Fourier space this convolves
the multiplier with the scaled transform of χ divided
by `2π`. Its first derivative has L¹ norm
`c₀ t ‖χ̂′‖₁/(2π)`. Consequently the multiplier
column is Lipschitz in real k with constant at most
`C t`. Subtract the constant identity column, divide
by t and take `t↓0` at any two fixed frequencies:
the v column of G must be globally Lipschitz in k.

But its f rows contain `−i k J P+k² J L`. As J is
invertible this forces L zero. This argument handles
both polarizations simultaneously, including cases
where higher powers in the scalar row cancel. It
does not infer signal speed from a fast phase alone.

### 4. Integrate the surviving identities

Every direction gives `nᵀ C n=0` and both Jacobian
transposes send n to its span. Hence C zero and
`V_D=h Id, V_b=j Id`. Component i of V can depend
only on `D_i,b_i` at fixed s, yet its two partial
derivatives agree with those of all other components.
On a product box they must be independent of the
fluxes. Rotation covariance removes a constant vector;
overlapping boxes give `V=h(Y)D+j(Y)b`.

The D term is generated by translating the electric
argument by the exact clock shift. At rest the b
term is the electric K slot of a pairing proportional
to `F∧K`, a boundary for a coefficient depending only
on Y. These identifications concern the jets on
homogeneous clock-rest backgrounds. They do not
authorize deleting arbitrary higher-order dependence
or treating a partial Legendre variable as a Lorentz
scalar. The loaded medium and test slabs transform
together; violating even the outer unit cone fails
the narrower optical requirement. Analytic deduction
after `4dbd049`.
