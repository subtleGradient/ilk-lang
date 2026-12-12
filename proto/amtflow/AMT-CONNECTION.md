# Does the full AMT connection supply the missing recoil?

2026-12-12 · [Channel task](../../.tasks/task-shatter-channels.md) ·
[Original C2 packet](AMT-CHANNELS.md#c2--the-symmetric-current-cannot-carry-the-changing-load) ·
[Exact solver](shatter/amt_connection.py) · [Checks](shatter/amt_connection_check.py)

**Neither tested connection restores balance.** Solving
the preprint's implicit torsion equation with metric compatibility leaves
nonzero energy and normal-momentum residuals. So does fixing the symmetric
connection to Levi-Civita instead. The Lean torsion prescription differs
from both the preprint and its own raised-index comment.

The crossing packet is **not** a full source-free solution even before
testing conservation. Its one-way constituent **does** satisfy the full
flat wave equation and still fails balance. For that wave even arbitrary
smooth second-order skew corrections leave a scalar obstruction `40k > 0`.
Without a rule for the symmetric part of the connection, local conservation
can instead be imposed with 36 connection components still free. That
does not predict recoil.

## Which inputs are admissible?

Same [upstream revision](https://github.com/lilalittle/asymmetric-tensor/tree/02617fb634d5f106eee3da2daedf8ab296c72378)
`02617fb634d5f106eee3da2daedf8ab296c72378` and
[subtree and conventions](AMT-CHANNELS.md#source-and-assumption-ledger).
PP denotes the preprint, L6 the standalone v6.1 Lean file. The
[Lean entry point](../../repos/asymmetric-tensor/AsymmetricTensor.lean#L8)
imports the modular files. The checks pin nine source blobs and the two
[packet](shatter/amt_channels_check.py#L52) and [ledger](shatter/amt_channels.py#L72)
files from `52d44bd`. This is an executable audit of definitions and
hypotheses, not a Lean proof.

Use the fixed metric-rest frame, `η = diag(−1,1,1,1)`, `ℓ = c t_p`.
Write `∂₀,∂₁` below for derivatives in `τ = ct/ℓ, X = x/ℓ`; Γ and torsion
are likewise multiplied by ℓ. Put `z = X−τ`, `w = X+τ`. The fields are
smooth local profiles, evaluated at `z=w=1`, with no bulk or background
load. In speed units:

    β = y,   λ = r = σ(p(z)+g(w)),   V = −p′+g′,   B = ∂₁r = σ(p′+g′),
    slip = V dy,   rotation = r dy,    ∂₀r = σV,
    q = 1 − (V²+r²)/(αc²),           S = diag(−q,1/q,1/q,1/q).

Here `B = ℓ Ω_xy` uses the spatial Clebsch wedge. The profiles supply the
time-dependent integration mode of r; induction alone does not fix it.
Let `k = δ²/(αc²)`, `ε = αδ/c`, so `ε² = α³k`.

| Test | p, g | `(V,r,B)/δ` | `q` | `(∂₀q,∂₁q)/k` | `ℓ² □q/k` |
|---|---|---|---|---|---:|
| cross | `δz², δw³` | `(1,2σ,5σ)` | `1−5k` | `(−20,−28)` | 48 |
| right | `δz², 0` | `(−2,σ,2σ)` | `1−5k` | `(12,−12)` | 0 |

* **Kinematics and load.** `div V=0`; the spatial gradients of λ and β
  are orthogonal and nonzero here. Both packets satisfy the channel-square
  ledger and the radius rewrite of [PP 103–124](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L103),
  [149–155](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L149)
  and [L6 806–817](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L806).
  The shear load is weak too: `5k = 685/9000000`. Slip is perpendicular
  to the wave normal and to the axial vorticity. It is **collinear** with
  `dβ`: `V r ≠ 0`. If “orthogonal conjugate components” at PP 103 requires
  pointwise orthogonality of slip and rotational velocity, neither packet
  qualifies. That is distinct from L6's `h_orth` on the gradients.
* **Wave operator.** Both satisfy `□A=0` and the second-order slip wave
  assumed as `h_wave` in [L6 4695–4712](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4695)
  and [modular 58–75](../../repos/asymmetric-tensor/AsymmetricTensor/Applications/WavesForces.lean#L58).
  But [PP 838–843](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L838)
  also sets `□U=0` in the source-free limit. For cross, apply
  `ℓ² □ = 4∂z∂w` to `q = 1−k[(−2z+3w²)²+(z²+w³)²]`: even `U₀₀` fails.
  For right every entry, including `1/q`, depends only on z. This is a
  Minkowski null wave; `S⁻¹(dz,dz)` in scaled coordinates is `q−1/q`,
  nonzero at this load. The [optical speed](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L984)
  `cq` differs from c at order δ², which shifts an order-δ wave at order
  δ³ on fixed scales.
* **Defect-free.** No core, plasma, exterior decay radius, or averaging is
  supplied. [PP 379–401](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L379)
  exempts locally polarized dynamics from smoothing; [PP 1812–1817](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1812)
  discusses a confined defect's far field. Give torsion its strongest
  chance by allowing local wave gradients to source it. If defect-free
  instead demands zero torsion, that condition conflicts with the gradient
  prescriptions under either completion here. No flat-connection theorem
  applies: `∂S ≠ 0` and `T ≠ 0` at both events.

### Orientation, time slots and the Lean hypothesis

Write `A₀y = −αV/c`, `A_xy = −e αB/c`. In [PP 166–176](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L166),
[191–203](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L191)
and [L6 735–749](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L735),
[846–862](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L846),
`e=+1`. The [modular axial component](../../repos/asymmetric-tensor/AsymmetricTensor/MatrixAlgebra.lean#L188)
uses the **yx** wedge in [the same matrix slot](../../repos/asymmetric-tensor/AsymmetricTensor/MatrixAlgebra.lean#L222),
so `e=−1` relative to the **xy** wedge. The profiles solve
`∂₀V=σ∂₁B, ∂₀B=σ∂₁V`. The η-raised divergence and ordinary exterior
derivative instead require `∂₀V=e∂₁B, ∂₀B=e∂₁V`. At cross:

    ∂μ A^μy = 8(1−eσ) ε,       (dA)₀xy = 4(1−eσ) ε.

[PP 1852–1874](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1852)
prints `σ=−1` for the first-order pair with its `div dV` convention.
With PP's matrix this fails both identities, by `16ε` and `8ε`.
The y residual of the **full** η-raised stress remains `>15ε` in all
eight connection tests. For the most favorable comparison use matched
`(e,σ)=(+,+)` or `(−,−)`: both identities then hold and the matrices
and derivatives coincide, though r changes sign. This does not reconcile
the two literal PP statements.

For torsion also construct `W = −e α t_p d₄λ ∧ d₄β` using physical
spacetime derivatives. Its mixed entry is `−eσ αV/c`; thus `W=A` on
the matched profiles, including derivatives. This is a **packet identity**.
In the matrix the wedge is spatial and slip supplies the mixed entries.
Feeding full gradients into [L6 `U_covariant`](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L661)
or [modular `U_covariant`](../../repos/asymmetric-tensor/AsymmetricTensor/MatrixAlgebra.lean#L109)
as well as slip would double the matched mixed entry. The comoving
[L6 bridge](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1378)
and [modular bridge](../../repos/asymmetric-tensor/AsymmetricTensor/FieldCalculus.lean#L441)
require zero time entries of both gradients; unprojected `∂₀λ=σV ≠ 0`.

**Neither packet is a Lean `DynamicClebschFields` witness.** [L6 1166–1206](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1166)
and [modular 233–272](../../repos/asymmetric-tensor/AsymmetricTensor/FieldCalculus.lean#L233)
require zero **partial** divergence of the supplied `U_hat` entries
without `raiseBoth`. Cross gives `(20k,28k/q²,−8(1+eσ)ε,0)`. Right
also fails. Even passing raw `U_hat` to the full Lean divergence with
the completed Lean connections gives nonzero results. Neither operation
is the covariant divergence of the raised stress deviation.

## What determines the connection?

Use `Γ^r_ij` in **output, derivative, transported** order (r here is
an index), fixed by
[PP 1821–1825](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1821)
and the contractions in [L6 4497–4566](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4497)
and [modular 779–849](../../repos/asymmetric-tensor/AsymmetricTensor/Applications/Geometry.lean#L779).
Let `T^r_ij = Γ^r_ij − Γ^r_ji`, `C = LC(S)`, `K = Γ−C`.
[PP 1775–1784](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1775)
gives C explicitly. Test four right sides for T, each with 24 independent
index triples (`i<j`):

| Solver name | `T^r_ij` (no sum on r) | Interpretation |
|---|---|---|
| `PP-S` | `S^rr (∂r A_ij − Γ^b_ri A_bj − Γ^b_rj A_ib)` | [PP 1798](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1798), raising with `S⁻¹` |
| `PP-eta` | same with `η^rr` | background raising as in [PP 669–701](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L669) |
| `Lean` | `∂r W_ij` | [L6 4603–4623](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4603) uses minus, [modular 886–889](../../repos/asymmetric-tensor/AsymmetricTensor/Applications/Geometry.lean#L886) plus, both on the [full wedge](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1258) |
| `raised-partial` | `η^rr ∂r W_ij` | diagnostic reading of the Lean comments, still without Γ on the right |

PP's equation contains the **unknown Γ itself**, linearly at a given
event. Both Lean definitions use a coordinate basis derivative with no
index raise: `T^0_0y = −8ε` at matched cross, versus `+8ε` for the
raised partial. We explicitly equate the Lean Clebsch tensor to
`torsionTensor Γ` for the test. A definition of each and the algebraic
decomposition of any Γ do not impose this equality. Enforcing both PP
and literal Lean torsions at once is inconsistent under either completion.

[PP 1803–1807](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1803)
starts from a **spatial** substitution for spin. Extending it with W works
on the matched packets; imposing both covariant gradients on the literal
PP crossing pair is inconsistent. Projecting before differentiation is
also different: `∇₀ A_xy − ∇₀(A_spatial)_xy = −Γ^0_0x A₀y ≠ 0` here.
The spin normalization multiplies T; it supplies no missing symmetric
connection or extra energy flux.

### Two completions and the free case

* **metric:** impose `∇ᵢ S_rj = 0` as the Einstein–Cartan interpretation.
  With the first index lowered by S, `K_rij = −K_jir`, so cyclic
  elimination gives `2K_rij = T_rij + T_jri − T_ijr`.
* **half:** impose `Γ^r_(ij) = C^r_ij`, hence `K^r_ij = T^r_ij/2`.
  This is the conditional case of PP 1779 and Lean's `h_sym_lc`,
  not a consequence of just defining torsion. It need not preserve S.
* **both:** would require a fully antisymmetric lowered contortion.
  In particular `T₀₀y` must vanish. Even the leading PP gradient gives
  `T₀₀y = −8ε` at cross. Exact elimination rejects both together.
  Taking only the axial part changes the equation: the leading PP
  cyclic gradient vanishes by `dA=0`, not the full gradient.

For `J` the twice-raised [PP stress](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L230)
divided by `P_c`, compute [PP §5](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L423)
directly:

    J = H (U−η) H,      H = η or S⁻¹,
    D^ν = ∂μ J^μν + Γ^μ_μb J^bν + Γ^ν_μb J^μb.

The η lift follows the previous C2 test. For `H=S⁻¹` differentiate
both factors, `∂H=−H(∂S)H`. The physical residual is `P_c D/ℓ`
(multiply its time component by c for power density). Do not drop η
inside a covariant derivative. Also [PP 454](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L454)
uses `Γ^μ_bμ = −∂b log q`, valid for metric compatibility. D uses
`Γ^μ_μb = Γ^μ_bμ + T^μ_μb`; the two traces actually differ in both
metric PP solves on each packet.

The [elimination](shatter/amt_connection.py) keeps all 64 Γ entries.
For **each** matched event and each torsion choice, with the η lift:

| Equations | Coefficient rank | Result |
|---|---:|---|
| torsion alone | 24 | 40 free |
| torsion + conservation | 28 | 36 free |
| torsion + conservation + PP 454 volume trace | 32 | 32 free |
| torsion + metric **or** half | 64 | unique, verified by substitution |
| torsion + metric **and** half | 64 | inconsistent |
| torsion + either completion + conservation | 64 | inconsistent, also for S lift |

Free counts are local affine dimensions, not a claim of global smooth
evolution or of a small connection in the zero-load limit.

## Residuals and order of the obstruction

Selected exact integer bins `floor(10⁶ D/k)`, components `(0,x,y,z)`.
A bin of zero alone does not establish an exact zero.

| T | Completion | Lift | cross | right |
|---|---|---|---|---|
| PP-S | metric | η | `20003040 28004276 −98 0` | `−12001828 12001826 48 0` |
| PP-S | metric | S | `20009130 27995751 778 0` | `−12005481 11998173 214 0` |
| PP-S | half | η | `20003040 28004276 −292 0` | `−12001828 12001826 0 0` |
| Lean | metric | η | `20003056 28004245 −487 0` | `−12001831 12001823 −49 0` |
| Lean | half | η | `20003052 28004261 −390 0` | `−12001829 12001825 −25 0` |

Across all 32 combinations, `Dˣ > 10k`, `D⁰ > 19k` at cross and
`D⁰ < −10k` at right; `Dᶻ=0` exactly. These are rational inequalities.
The controls include rest (`Γ=D=0`) and `p=δz, g=0`: constant A has
zero **partial** torsion but nonzero PP covariant torsion; energy still
fails. The earlier flat passing control `p=δ sin z, g=0` at
`(sin z,cos z)=(3/5,4/5)` has constant q. Contrary to the initial
expectation, with η lift it passes only **half** with `PP-eta` or
`raised-partial`; nonzero Γ there gives exactly zero D.

### Could neglected higher orders cancel this?

The printed weak wave alone need only work at first order. Consider a
regular amplitude expansion on fixed length scales about uniform rest
with the same leading fields, no other order-δ velocity, and the linear
stress law. Let L be the quadratic part of `1−q`. Then `A₁ = O(δ)`,
`S−η = (1−q) I + O(δ⁴)` in this frame, `C = O(δ²)`, `J₀=0`.
Both stress lifts agree through second order. The implicit `Γ A` in PP
torsion affects Γ at second order but D only at third or higher. **Keep**
the order-δ connection acting on the order-δ skew current.

Let `a` denote η-raised `A₁`, `κ=1` for metric or `1/2` for half.
Separating an arbitrary unknown second-order skew current `a₂` gives

    D₂^ν = ∂μ a₂^μν + R^ν,
    R^ν = ∂ν L + κ T₁^μ_μb a^bν + (1/2) T₁^ν_μb a^μb.

Here `∂ν L` is the ordinary coordinate derivative (the raised diagonal
deviation is `L I`). For PP or raised partial, `T₁^r_ij = ∂^r A₁_ij`,
the trace vanishes by the matched wave identity, and the last term is
`∂^ν(A₁:a)/4`. For Lean the derivative index is unraised, so the trace
survives. Cross has `T₁^μ_μy = −16ε`. Substitution gives:

| Packet and prescription | `(R⁰,Rˣ)` | `∂ν R^ν` |
|---|---|---|
| cross, PP or raised partial | `(20k−12ε², 28k+36ε²)` | `300k+96ε²` |
| cross, Lean | `(20k+(12+16κ)ε², 28k+(36−80κ)ε²)` | `300k+48(1−κ)ε²` |
| right, PP or raised partial | `(−12k, 12k)` | `40k` |
| right, Lean | `(−12k−8κε², 12k−8κε²)` | `40k` |

**Necessary compatibility:** `∂ν∂μ a₂^μν=0` by antisymmetry and commuting
partials. Thus the last column would have to vanish even if the correction
were three-dimensional. For right, `L=k(4z²+z⁴)`, so the diagonal term
gives `2L″(1)=40k`; the PP invariant is null and the Lean trace terms
cancel under this second divergence. The checks compute the first
contortion independently and differentiate the degree-at-most-five R
by exact polynomial interpolation. A small change of normalized rest
velocity at order δ changes S only at order δ³ and its skew effect is
already allowed in `a₂`. A new leading load, nonregular scaling or an
additional symmetric current is a different problem.

**Boundary terms checked separately.** Weak attenuation does not by
itself justify dropping all quadratic terms. For [PP 235–246](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L235)
and [L6 972–978](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L972)
the extra lower term is `(2C₁/P_c)(U:U−4)U` with η contraction.
At quadratic order on right it adds a multiple of `4L η`, whose double
divergence vanishes by `□L=0`. [Modular 53–60](../../repos/asymmetric-tensor/AsymmetricTensor/FieldCalculus.lean#L53)
instead adds `(χ/P_c)(UηU−η)`, changing even the linear skew response.
For each extension separately, on the **exact supplied fields**, let h
be D of the unit correction. In all 32 cases `D⁰ hˣ − Dˣ h⁰ ≠ 0`.
No constant coefficient cancels both components. This last test does
not assume an activation function or prove a perturbation theorem for
the modular extension.

## Replay and gate

```sh
tools/ilk-remote --lane amt-connection --no-merge tosh -- nice -n 10 env \
  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
  ilk-python -B proto/amtflow/shatter/amt_connection_check.py
```

2026-12-12, tosh, one thread: **10/10 OK**, including reproduction of
the failures. Append `--fractions` for unrounded residuals or `--bins`
for the integer table. Rational test units `c=3, ρ=2, α=1/137, t_p=2,
δ=1/1000`. No solver tolerance or singular continuation.

**C2 stays open.** The packet does not meet every source hypothesis;
this tests compatibility of specified equations, not a contradiction
of a Lean theorem. A repair needs an admissible leading state, a
connection rule and a symmetric transport or load law that passes the
second-order compatibility test as well as all four balances. Keep the
[channel gate](AMT-CHANNELS.md#reproduction-and-gate) closed.
