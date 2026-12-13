# Independent review of rigid motion through light speed

## Freeze · AT243

Audit [AT243](AMT-NULL-TWO-LIGHT.md) against the two-clock
action and translation current at `b4bbb2e`. Reconstruct both
curl signs and the moving stress, test a transverse plane mode
and a perturbation off it, and demand uniform absorption on
`3/4 ≤ v ≤ 1` for both actions. Fail if an uncontrolled null
amplitude, clock derivative, tail term or inverse speed gap
remains. Distinguish coercivity modulo the kernel from exclusion
of an exact finite-work kernel. Analytic only; bath-relative
drift, no physical admission.

## Verdict · pass for both actions

Reviewed AT243 blob `74df505`. One zero integral suffices
after combining the three tests. It controls the clock gradients
and the moving Maxwell weight uniformly, **not** the full field
norm uniformly. In §3 read “bounded in absolute integral” for
`I(G)` as `|∫ I(G)|`, not `∫ |I(G)|`. The calculation below
avoids that distinction by cancelling the term pointwise.

### Signs and tails

In the [lower-slot convention](AMT-NULL-PUMP.md), closure of G
and the source-free [gauge equation](AMT-NULL-TWO-CONE.md)
give `b_t=curl E`, `D_t=−curl H`. Both b and D are solenoidal.
Thus `curl(n×q)=−∂₁q` for either, and replacing `∂t` by
`−v∂₁` gives curl-free factors in

    A = D·(E−v n×b),       B = b·(H+v n×D).

Both cross terms are `+v n·(D×b)`. With clocks at rest,
`b=f(x₁−t)e₂`, `E=f(x₁−t)e₃` kills both factors and has
forward momentum `−E×b=f²n`; reversing E fails this test.
This null plane control has infinite work for nonzero f.

By [relative work and translation conservation](AMT-NULL-TWO-VIRIAL.md),
the weak state is L², as are its smooth efforts vanishing at
rest. Thus `∫A=∫B=0` by Fourier orthogonality. Compatibility
gives `∇(a_i+v l_i)=0`, hence `a_i=−v l_i` by L². For the
restricted density L this makes `L_li=j_i1−vπ_i` at fixed G.
The longitudinal moving flux is therefore

    T = T₁₁−v m₁ = L−l·L_l + B−b₁H₁−D₁E₁.

Its integral vanishes: the whole first flux column minus
`v n m₁` is divergence-free and L¹ by quadratic vanishing.
Its continuous Fourier transform has zero first component
along nonzero longitudinal frequencies, hence at zero too.

### One coercive combination

Write `L=C+I(G)+N−V`, C the two background-subtracted
pressures, V zero or the [mechanical subtraction](AMT-NULL-TWO-SUBTRACTION.md).
Set `R=E·N_E+b·N_b`, `z=E−v n×b`. Direct expansion gives

    A−B = 2I(G)+R,
    A+B = P_v−R+2z·N_E,
    A+B−T = P_v/2 − (C−l·C_l) + b₁²+E₁²
            + z·N_E − N + l·N_l
            − b₁ N_b₁ + E₁ N_E₁ + V−l·V_l.

In fact R cancels completely here: `A=E·z+N_E·z` and
`E·z−I(G)=P_v/2`. The radial pairing matters in AT243's
separate estimates. Perturb the plane control locally
to `b=B₀e₂`, `E=(B₀+ε)e₃`. Then `I=B₀ε+ε²/2`, `J=0`.
At fixed small nonzero B₀ the separate contractions with
`N_E,N_b` have opposite linear terms
`±2B₀³ε/(1−W₀)` (W₀ evaluated at ε zero). Their sum is
quadratic, as required since `P₁=ε²`.

For general fields put `u=r+s` as in AT243. The exact square
`P_v=|z|²+b₁²+(1−v²)|b_T|²` controls z and both normal
entries; `P_v≥3r²/4`. The wedge and its l radial derivative
are `O(s)` since both clock perturbations are `O(s)` and
their rest wedge vanishes. Each quadratic invariant Q of F
is `O(d u)` by comparison with `(n×b,b_T)`. Its G radial
derivative is `2Q+Q_F[hK]`, also `O(d u)`; its l radial
derivative is `−Q_F[h l·K_l]=O(d s)`. W is quadratic in F
with smooth first-clock coefficients, so the latter variation
of W costs `O(d s+d²s)` including axis motion. On a fixed
regular chart the quotient rule now gives

    |N_G| ≤ c d² u,    |N|+|R|+|l·N_l| ≤ c d² u².

V and its radial derivative cost `O(s⁴)` by even analyticity.
Thus all corrections in the last two lines of the combination
cost `O(d²(P_v+s²))`. From the [exact pressure](AMT-NULL-TWO-SONIC.md),
`−(C−l·C_l)=[(3v²−1)|l|²+|t|²]/2+O(d s²)`.
The smaller coefficient is at least `11/32`. Consequently

    A+B−T ≥ (11/32−c₁d−c₂d²)(P_v+s²).

All derivatives are bounded on one compact weak chart times
the closed drift interval. Choose d making the bracket positive.
The zero integral forces `s=P_v=0` without a total-work cap.

### Endpoint

Below light the square forces G zero. At light, K vanishes,
`b₁=0`, `D=E=n×b` by nullity. For `ξ_T≠0` the constraints
make `b̂_T` orthogonal to both `ξ_T` and its quarter turn.
The remaining line cannot carry L² mass. This last step
excludes exact rigid profiles only. Joining at `v=3/4`
with AT238 gives the full interval for the original action;
this audit gives no sonic verdict for the subtraction.
