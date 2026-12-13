# When do tensor samples determine the affine connection?

Binyamin starts with `U=S+A`. On the nondegenerate subcritical interior,
[S fixes Levi-Civita C](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1783-L1788).
Identifying the medium with the grid and A with plastic distortion makes
[the covariant gradient of A the torsion](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1795-L1798).
Reading that derivative with the full connection makes recovery implicit.
It is easy to mistake the [universal symmetric/skew split](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1770-L1779)
for `Γ=C+T/2`: the latter requires zero symmetric contortion.
[Curvature](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1821-L1825)
puts the derivative first in `Γ^b_ri`. See [tensor guide](wiki/tensor.md).

**Our conditional result.** Given common-chart spacetime samples, split
U by transpose and obtain all first partials of S and A in that chart.
Derive C and Γ locally; retain neither as state. Reserve the reader output
for the check below and observations for later comparison. Without a
completion the 24 torsion equations cannot uniquely fix 64 coefficients.

## Choose a lift and a completion separately

Lower the output slot with S throughout. Let `H` raise the derivative:
`H=S⁻¹` uses the local geometry; `H=η⁻¹` tests the background convention
of the [action contraction](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L669).
That contraction does not decide the [§12 gradient](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1798).
Thus `B=SH` is respectively `I` or `Sη⁻¹`; neither changes C.
[v6.1 `clebsch_torsion_tensor`](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4603-L4623)
takes a partial of the wedge without an explicit lift or Γ terms.

For lowered torsion `t_aij=K_aij−K_aji`, write `K=P(t)`:

* **Metric:** `∇Γ S=0` gives `K_aij=−K_jia`. Cycling the torsion
  difference then gives `2K_aij=t_aij+t_jai−t_ija`.
* **Half:** impose `Γ^b_(ij)=C^b_ij`, so `2K_aij=t_aij`.
  Both completions agree exactly for fully alternating t.

These are the [earlier lift](../AMT-CONNECTION.md#L138-L149) and
[completion](../AMT-CONNECTION.md#two-completions-and-the-free-case)
choices, now without diagonal or packet assumptions.

## Sufficient test and proof

Use maximum absolute component for arrays and maximum absolute row sum
for matrices marked `∞`. Set `D=S⁻¹A`, `k=3/2` (metric) or `1/2` (half).
In fixed coordinate units accept uniqueness if

```text
q = 2 k ‖B‖∞ ‖Dᵀ‖∞ < 1.
```

Indeed, put `G_aij=S_ab Γ^b_ij`, `L_aij=S_ab C^b_ij`. The full gradient
with both covariant slots expanded gives (sum repeated indices)

```text
F(G)_aij = B_a^r (∂r A_ij − G_cri D_cj + G_crj D_ci)
G        = L + P(F(G)).
```

Each G term costs at most `‖B‖∞ ‖Dᵀ‖∞` in differences; `‖P‖≤k` by
the displayed permutations. Hence the map contracts on all lowered
arrays, with a unique fixed point, and invertible S recovers Γ.
This chart-dependent bound is sufficient only. At `q≥1` uniqueness
is undecided by this test; singular S is outside the premise.

## Check a reader without assembling its system

For candidate `γ` compute directly from samples and its upper components:

```text
g_aij = S_ab γ^b_ij
u_aij = g_aij − g_aji
r_aij = u_aij − B_a^r (∂r A_ij − γ^b_ri A_bj − γ^b_rj A_ib)
L_aij = (∂i S_ja + ∂j S_ia − ∂a S_ij)/2
d     = g − L − P(u)
```

Report both maxima: `r` checks torsion, `d` the completion. Since the
fixed-point defect is `d+P(r)`, subtract the exact equation and move
the contraction term to the left:

```text
max|γ−Γ| ≤ ‖S⁻¹‖∞ (max|d| + k max|r|)/(1−q).
```

Compare this bound with the required component accuracy for the **same
sample derivatives**. For a rigorous floating-point certificate enclose
all terms outward and require the upper bound on q below one. This
checks algebraic recovery, not differentiation error or evolution.
