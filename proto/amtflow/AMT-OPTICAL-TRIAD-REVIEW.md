# AT25 independent audit: which signed probes survive the lift?

## Freeze

Review [AT25](AMT-OPTICAL-TRIAD.md) draft blob
`9528711d1928eaa59a36dd07dfa65a6617bd1840` against the
[AT24 convention](AMT-OPTICAL-COMMON.md#1-hamiltonian-and-discrete-symmetries)
and [canonical shift](AMT-OPTICAL-TRANSFORM.md). Analytic only.

1. Reconstruct each speed operator from the curl equations. Reject
   leakage out of a pair, incorrect drift under normal reversal or
   reliance on a scalar characteristic. Retain arbitrary dot curvature.
2. Test the comparison count on a positive open rectangle, including
   controls dropping a comparison. Separate sufficiency from necessity.
3. Trace the target, slip and curl identifications to their assumptions.
   Check the cylinder as spatial data and linearize the extra lift
   constraints separately. Reject inference of probe freedom from
   background access. No propagation or physical admission by this test.

## Verdict · freeze `76d24c6`, target `57623db`

**Pass for the canonical probes.** Both k roots and the positive i
root suffice. The cylinder supplies the background values but can
lose precisely the i probe needed for this contradiction. The test
does not require two independent polarizations per normal.

### Signed blocks

Use phase `κ(n·X−s t)`, κ positive. With `u=δd`, `w=δB`,
the equations give `s u=n×δH_B`, `s w=−n×δH_d`. Combined
parity and time reversal in AT24 kill the mixed principal rows at
`P=grad Q=0`. Write `A=h_xx, D=h_yy, C=h_xy, U=h_x/x, W=h_y/y`.
The full skew second variation there is

    A u_i² + 2C u_i w_j + D w_j²
    + U(u_j²+u_k²) + W(w_i²+w_k²) + T(y u_j+x w_i)².

Here T is unrestricted: the energy is even in the pseudoscalar.
The last term's **matrix** kills each proposed pair. The other
terms map each pair into itself, so projection hides no leakage.
Taking the curls gives the speed matrices and characteristic equations

    k (u_i,w_j):  [−C −D; −A −C]    (s+C)²=AD
    i (u_k,w_j):  [ 0  D;  U  0]     s²=UD
    j (u_i,w_k):  [ 0  W;  A  0]     s²=AW.

Reversing n with the axes held fixed negates the whole matrix.
In particular the two forward speeds along k and −k are
`√(AD)−C` and `√(AD)+C` by positivity. Testing their average
would miss the drift. For example `h=(x²+y²)/2+εxy` locally
at positive lengths with `0<ε<1` gives mean one but unequal roots
in magnitude. This is a drift control, not a shifted-target fit.

Equal forward speeds in opposite k directions force C zero throughout
the rectangle. Then A,U depend only on x and D,W only on y. Matching
i gives `D(A−U)=0`, hence `x ∂x U=0`. Thus `v²=UD` has zero
x derivative, whereas the target square has derivative
`−4x(Q−x²/α³)/α³<0`. Matching j also forces `y ∂y W=0`.
No scalar speed entered. In fact once centering holds on the
rectangle, i equality along just one fixed y suffices for the x test.

For the omission controls put `z=x²/α³`, `g=y²/2`. With
`f″=(Q−z)², f′(0)=0`, i overshoots in squared speed by
`4z(Q/3−z/5)>0` while k and j pass. With `f′=x(Q−z)²`,
`f″=(Q−z)(Q−5z)` is positive for `0<z<Q/5`, and i alone passes.
These checks do not prove minimality against a single k sign plus i.

### What is identified with the source?

At upstream `02617fb`, [PP 980–984](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L980)
gives coordinate phase speed `cq`; [Lean theorem 45](../../repos/asymmetric-tensor/AsymmetricTensor/FieldCalculus.lean#L1018)
substitutes the index. Neither requires these incremental eigenvalues.
In [packet units](AMT-PACKET-STRESS.md#L26), call the normalized
slip S to avoid overloading e. With `S=αV/c`, `r=αR/c` and no
other loads, [PP 122–155](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L122)
on the orthogonal nondegenerate chart gives

    α³(1−Q)=|r|²+|S|²−|d|².

AT25 takes **S=d**. This is an extra identification. In particular
`P=0` throughout the slice gives `B=b` but does not set the
[lower variational field](AMT-OPTICAL-TRANSFORM.md#1-canonical-map-and-work)
`e=H_d−∂t(Pg)` equal to d: `P_t g` can survive and even `H_d`
need not be d. Imposing induction `b_t=curl d` would require
`curl(e−d)=0` separately. The shifted target tests a proposed
rest-frame cone, not an upper bound or a derived induction law.

### The absent radial probe

Choose `i=ρ̂, j=ẑ, k=−θ̂`, so `r=−m k`. Locally
`grad l=m i`, `grad β=−k/ρ`; their cross product is `m j/ρ`.
Both divergences vanish (`ρ d_ρ=C` constant), and
`ρ=m/y, C=mx/y` realizes the rectangle with `x²<α³−m²`.
This varies patch and data, not two coordinates of one fixed solution.

For `S=d` the ledger gives `α³δQ=−2r·δr`. At fixed Q this
sets `δr_k=0`. For n=i the j component of the frozen curl is
`−iκ δr_k` (imaginary unit in the prefactor); a longitudinal
addition cannot help. Both i eigenvectors need `w_j≠0`.
There is also an exact spatial check: fixed norm throughout this
patch sets `δr_θ=0`, hence

    δb_z = [∂ρ(ρ δr_θ)−∂θ δr_ρ]/ρ = −∂θ δr_ρ/ρ.

Every axisymmetric variation then has `δb_z=0`. For pure radial
phase even the frozen `grad δP × g` vanishes since `g∥i`;
with `δP=0` the entire shift variation vanishes on the slice.

Fixed norm here is an actual extra constraint. Merely dropping
principal δQ in a first-order reduction is insufficient: a variation
of order `1/κ` in Q can have order-one gradient and so can the
curl of a comparably small lift. A coupled lift must track those
orders, `δa=grad δQ`, the shift and the Clebsch constraints together.
Tangency to `d·B=0` alone establishes none of that propagation.
