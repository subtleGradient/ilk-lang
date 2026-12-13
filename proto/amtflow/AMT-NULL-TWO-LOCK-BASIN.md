# Can the broad ground profile have a uniform stability basin?

## Freeze AT258

Use [AT257](AMT-NULL-TWO-LOCK-LIMIT.md) and a
mass-preserving dilation of a minimizing positive
profile. Test envelope virial failure for arbitrarily
small compressions, and deduce an explicit alternative
for exact compatible parent data in finite slow time.
Distinguish uniform broad stability, fixed-amplitude
instability, actual singularities, and possible
escape into other scales. Check initial work and
charges. Analytic reverse test only.

## Result · arbitrarily small compressions force exit from every fixed broad bound

For the minimizing profile, take any fixed small
compression of its envelope at constant leading
norm. There are compatible flat, zero-field initial
data, even with the **same exact relative work and
diagonal excess charge** as the uncompressed control,
that cannot remain smooth inside any prescribed
[AT257 broad bound](AMT-NULL-TWO-LOCK-LIMIT.md)
through a finite slow time, for sufficiently small ε.
The order of quantifiers matters. This is neither
a singularity theorem for a fixed ε nor a proof that
every perturbation blows up.

### 1. A sharp variational barrier

Use the slow equation `i a_S=−Δa/6−5|a|²a/24`.
Write `M=∫|a|²`, `K=∫|∇a|²/3`, `Q=5∫|a|⁴/12`,
`E=K/2−Q/4`. M and E are conserved by integration
by parts. Choose a real positive optimizer W of
`Q/(M^(1/2) K^(3/2))`, normalized by amplitude
so `K₀=3Q₀/4` with subscript zero meaning W.

For completeness the ratio is bounded by interpolation
of L² and L⁶ followed by Sobolev. Take absolute
values and symmetric decreasing rearrangements
(preserving the Lᵖ integrals and not increasing
gradient norm), then rescale amplitudes and lengths
to fix M and K on a maximizing sequence. Compactness
in L⁴ follows by local Rellich and the radial
decreasing bound `|a(r)|²≤3M/(4π r³)` on the
tail. The nonzero limit attains the ratio by weak
lower semicontinuity; a strict norm loss would
improve it. At the stated amplitude normalization,
variation of the ratio gives

    −ΔW/3+2λ W−5 W³/12=0,    λ=K₀/(6M₀)>0.

Here λ is positive; equivalently check the coefficient
by multiplying the equation by W. Elliptic bootstrap,
positivity and the [AT256 exterior estimate](AMT-NULL-TWO-LOCK-MODULATION.md#2-a-real-growing-mode-not-just-an-energy-comparison)
give smoothness, finite variance and rapidly decaying
derivatives. The minimizing property needed below
is that among states with `M=M₀,K=K₀` the energy
is at least `E₀=K₀/6`. No uniqueness of W is needed.

For `s>1` near one take `W_s=s^(3/2) W(sX)`.
Then M is unchanged, `K=s²K₀` and

    E_s=K₀(s²/2−s³/3),   D=E₀−E_s>0.

The smooth slow evolution from this compression
cannot reach `K=K₀` by the barrier, hence
`K−3Q/4=3E_s−K/2≤−3D`. For the variance
`I=∫|X|² |a|²`, the virial identity is

    I′=(2/3) Im ∫ ā X·∇a,
    I″=(2/3)(K−3Q/4) ≤ −2D.

Indeed the phase-current moment differentiates to
twice the dispersion coefficient times `∫|∇a|²`
minus three halves the cubic coefficient times
`∫|a|⁴`. The identity follows first with cutoffs,
then by the H¹ tails and finite variance, propagated
on smooth intervals by `|I′|≤(2/3)√I ‖∇a‖₂`.
Since the real initial data give zero I′, the
smooth H⁴ lifespan cannot exceed

    S_c=√(I(0)/D).

In particular the H⁴ norm becomes arbitrarily large
before this deadline: the cubic integral equation
is locally Lipschitz in H⁴ by the algebra inequality
and unitarity, so a bounded H⁴ norm would permit
continuation. No assertion of an exact collapse
time or continuation is used.

### 2. Compatible flat data at matched charges and work

In mass units choose the following exact initial
conditions in the [AT250 theory](AMT-NULL-TWO-LOCK.md):

    φ=χ=0,   F=0,     X=εx,
    π_χ,φ=1+ε² W_s(X)²/2 ± ε b W_s(X).

Invert to rates using H′ of AT250. All gradients,
G, z and spatial momenta vanish initially. Gauss
holds, with no imposed electric seed. These smooth
finite-work profiles need not be compactly supported.
The diagonal excess charge is precisely `M₀/ε`,
independent of s,b. In particular the pump is
not a zero-charge excitation. The difference of
charges is not conserved in the locked law.

For the uncompressed control take `s=b=1`.
The relative work function satisfies

    ε 𝓔(s,b,ε)= b² M₀/3 + O(ε²)

also after one b derivative, uniformly near one.
Indeed use the exact sum of H at the two momenta
minus its tangent plane, changing spatial volume
by `ε⁻³`. Odd powers of the differential deviation
cancel and the common deviation is quadratic. The
remainder is bounded by a constant times ε² after
integration by the fourth-power profile bound.
Thus a smooth `b(s,ε)=1+O(ε²)` matches the control
work exactly by the implicit function theorem.
This adjusts **initial data** only, not a coefficient
of the law. The scaled initial difference from the
control goes to zero as `s↓1, ε↓0` in all the
AT257 norms. The amplitudes and radii are those of
a deliberately prepared reverse test.

### 3. Transfer a finite exit test, not a singularity

Fix any broad norm ceiling B above the initial bounds.
Suppose the parent remains smooth with that ceiling
to `S_c`. Its filtered amplitude A has
`‖A‖_H⁶≤3B` by definition. Choose a time `S₁<S_c`
during smooth envelope existence with
`‖a(S₁)‖_H⁴>3B+1`. It is fixed independently of ε.
Then [AT257](AMT-NULL-TWO-LOCK-LIMIT.md) on `[0,S₁]`
gives `sup ‖A−a‖₂≤C_{s,B,S₁} ε` since the initial
difference is `O(ε²)`.

More explicitly choose a finite spectral ball of
radius L retaining H⁴ norm above `3B+1/2` of
`a(S₁)`. The H⁴ error on that ball is at most
`(1+L²)² C_{s,B,S₁} ε`. For ε making this less
than 1/2 the parent ceiling is impossible. Thus
there must be loss of smooth continuation or
departure from the specified broad regime by bath
time `S_c/(m ε²)`. For an arbitrarily small fixed
compression the necessary ε threshold can shrink;
no single fixed-amplitude basin radius was computed.

This excludes a uniform broad stability neighborhood
of the stated limiting preparation even on an
exact matched-charge and matched-work slice. The
control itself need not be a periodic parent state.
Growth of spatial frequencies, common sound or
concentration could invalidate the scaled bounds.
As the [review](AMT-NULL-TWO-LOCK-BASIN-REVIEW.md)
notes, the radial preparations above cannot lose
work to independent Maxwell radiation: symmetry
and regularity force divergence-free radial D and
magnetic flux to vanish. This corrects the broader
list of possibilities in `c0c643a`. No particular
exit is identified by this test. The slow equation is
used only with the controlled error on the indicated
bath interval, with the apparatus jointly boosted.
Analytic deduction after `27cce1c`.
