# Independent audit of AT220

## Freeze

Target: [AT220](AMT-NULL-DERIVATIVE-FLUX.md), working blob
`d2a4b60fba06b85502a733f4a5b88fd4009ada8f`. Exact analytic falsifier
of an OURS extension under [relativistic admission](../../.tasks/task-shatter-relativity.md).
No simulation or physical admission.

* Reconstruct the partial transform, curl signs, constraint surface and
  clock momentum. Test the ordinary zero-load waves as a sign control.
* Try to cancel both signs of the kinetic denominator on admissible
  compact data, including the primitive restriction on the clock.
* Check the conserved form independently. Test whether signal support
  bounds generator degree despite constraints or polarization mixing.
* Integrate the resulting identities on the weak chart. Check exact
  shifts and boundary terms, and identify untested jets. Reject a
  counterexample to necessity; flag missing hypotheses as unresolved.

## Decision · pass as a necessary rest-frame jet test

Commit `0b1fd79` matches the frozen blob. I recover `C=0` and
`V=h(Y)D+j(Y)b` assuming regular evolution with finite signal support
for arbitrary compatible linear slab data on every background tested.

### Signs and free data

Write `a` for the electric K slot and `A` for the original density.
Then `D=A_E`, `ℓ=A−D·E` at the stationary E, so

    ℓ_D=−E,    ℓ_b=−H,    C=A_aa−A_aE (A_EE)⁻¹ A_Ea.

In particular a nonzero **original** quadratic coefficient is allowed.
With [the effort convention](AMT-NULL-DERIVATIVE-DUAL.md#1-parent-law-and-physical-variables),
`E=∇A₀−∂t A_vec`, `b=−curl A_vec`. Varying the potential gives
`div D=0`, `D_t=−curl H`; closure gives `div b=0`, `b_t=curl E`.
Both normal perturbations therefore vanish for localized slab data.
There is no analogous restriction on normal E or H. Transverse b has
a spatial potential primitive; the potential need not be localized.
Even imposing zero mean on b would allow a derivative bump at every
nonzero test frequency.

At `p=s dt`, `δa=2s² n v_x` uses no acceleration. The constant full
K pairing integrates away by exactness; `w v_x=∂t(w²/2)` and
`v v_x=∂x(v²/2)` remove the coefficient tilt terms. Thus prescribing
`U,v,D_T,b_T` reconstructs E locally, with `w=U_x`. Put

    r=R f−P v−Q w−L v_x,     d=S w−B v−Qᵀ f,
    π=M v+B w+Pᵀ f−Lᵀ f_x−α v_xx.

The spatial adjoint of `∂x` in the clock variation fixes both minus
signs in π. I get `π_t=d_x`, `f_t=J r_x`, `w_t=v_x`. At zero load
with derivative terms switched off, `J²=1` gives unit transverse speed
and `S/M=1/3` at `Y=1` gives the [AT179](AMT-NULL-EXCEPTIONAL.md)
clock speed squared.

### Two independent support tests

1. At either root of `M+αk²` for `α≠0`, put `u=(Pᵀ−ikLᵀ)J`.
   The forcing rows after division by `ik` are `−Qᵀ−uR` on f and
   `S+uQ` on w. Killing the first leaves the positive Schur complement
   on the second. A narrow bump in the selected flux or in U suffices:
   differentiating U multiplies its transform by `ik≠0`. Finite support
   for smooth evolution forces compact `v_t` initially. The transformed
   **undivided** equation then holds at complex k by entirety, impossible
   even for the imaginary roots. No choice of inverse is needed.
2. For `α=0` the stated energy density e satisfies the local identity

       e_t = ∂x(v d + v Lᵀ f_t + rᵀ J r/2).

   Indeed replacing `M v_t` from `π_t` leaves `rᵀ f_t` after the
   product rule, and J is symmetric. Positivity by the same Schur
   complement gives one k-independent bound on the period-averaged
   evolution, including arbitrary polarization mixtures. At k zero
   the generator vanishes.

   The pure v input is free even with U identically zero initially.
   Its bounded Fourier column defines a tempered kernel; approximate
   identities transfer the cone bound to that kernel. For `a=c₀t>0`
   the cutoff convolution factor is `a χ̂(ak)/(2π)`, whose derivative
   has integral norm proportional to a. Thus differences of the column
   at k and q are bounded by `const·t|k−q|`. Taking the time derivative
   at zero for this fixed pair bounds generator differences globally.
   The flux output `−ikJP+k²JL` violates this bound unless `L=0`.
   This proves the required degree bound without assuming all columns
   admit delta initial data or interchanging high-frequency and time limits.

### Scope and controls

Polarization kills symmetric C. Testing basis directions and their
sums makes each flux Jacobian a scalar matrix. On a product box each
component depends only on its own pair of coordinates, so equality of
diagonal derivatives across independent pairs forces both slopes to be
constant in the fluxes. Proper rotations exclude an intercept; the
chosen time branch permits `s` to be parametrized by Y.

For `A₀(E+h a,b)` the two terms in C cancel and `ℓ` gains `hD·a`.
The other slope is supplied up to convention by `j F∧K`, exact since
`j K=d(J₀(Y)p)` with `J₀′=j` and `dF=0`. Both controls pass. Terms
cubic or higher in K have zero second variation here. The test does
not establish evolution on tilted slices or nonzero Hessians, optical
cone sufficiency, or a classification of general Hessian actions.
