# AT163 independent audit: what can the measured slip tell us?

## Analytic freeze

Review [the doublet](AMT-REACTION-DOUBLET.md), Git blob
`279a6cb8d85de309ace031555430d4ac50418273`. Exact identities only,
no tolerance. Work on transverse data in the uniform rest frame on
ℝ³, smooth compact starts for witnesses and finite energy for uniqueness.
This is a mathematical check of an invented linear system under
[relativistic admission](../../.tasks/task-shatter-relativity.md).
The stipulated load has no feedback term; no physical run is admitted.

1. Derive the current from the equations. Reject a wrong outward sign
   using a travelling profile, any uncancelled work, flux above energy,
   failure of load control or leakage through a shrinking unit cone.
   Check compatibility and the [AT162](AMT-REACTION-LIGHT.md) hypothesis.
2. Reconstruct both branches from the proposed starts for either sign
   of κ, including zero. Check release jets, compactness, broad dilation
   costs and separate work. Distinguish finite signal from a nonvanishing
   infrared fraction and preparation from transfer.
3. Challenge local identification with compact data, including the load
   throughout an open spacetime region. Test global uniqueness by a
   zero-data argument, then test stability at small wave number.
   Distinguish a slice with time derivatives from one without them.

## Verdict after `d1b3a39` · pass within the stated linear comparison

The light component is put in at release. The measured history fixes
the state globally with sufficient derivatives, but does not determine
the proposed energy locally. Neither conclusion requires a loaded cone.

### Current and signs

Write C for curl. For `x_t=−Cy+s`, `y_t=Cx`,

    W_t = y·Cx − x·Cy + x·s = div(x×y) + x·s.

As a sign check take `x=p h(n·X−t)`, `y=−n×x` with unit n and
`p⊥n`. Both source-free rows hold and `−x×y=n|x|²` transports W
along n. The opposite flux fails for varying `h²`. In the massive
pair `s=−m`; `∂t(|m|²/2)=m·e_M` pays exactly this work. Neither
light pair has a source. Thus the three currents add without any
intersector work. Each flux norm is at most its pair energy by
`2|x×y|≤|x|²+|y|²`. Also

    aD ≤ 2(|l|²+|m|²+|e_L|²+|e_M|²) ≤ 4 W_total.

On a ball shrinking at speed one the integrated energy derivative
is `−∮(W_total+F_total·ν)≤0` with outward normal ν. The same bound
holds backwards with reversed flux, including for solution differences.

Indeed `(−Cd,Cl)_t=(−C²l,−C²d)` and `(Cm)_t=C e_M`, so the
derivative constraints propagate. Divergences are constant for the
light primitives and solve a homogeneous oscillator for m. In the
independent evolution `r_t=−Cd+e_M`; substituting `e_L` here uses
a constraint. There is no algebraic primitive row for r on the
unconstrained extension as required by AT162.

### What changes at release?

Set `q=C²f=−Δf`. All operations preserve compact support and
transversality. The two initial velocities of l and m are `−κq`
and `f+κq`. Their accelerations vanish. Since the squared frequency
operators are `C²` and `C²+1`, respectively,

    ê(t) = [−κk² cos(kt) + (1+κk²) cos(√(1+k²)t)] f̂,
    e_tt(0) = κ C²q − (C²+1)(f+κq) = −q−f−κq.

Thus `(r,b,e)=(0,0,f)` and `(r_t,b_t,e_t)=(f,Cf,0)` agree,
as do the load and its zero first rate. For nonzero f, q cannot
vanish since `⟨f,q⟩=‖Cf‖₂²=‖∇f‖₂²`. Either nonzero sign of κ
therefore separates the histories; κ zero leaves only the massive mode.

For [AT160's dilation](AMT-REACTION-INFRARED.md) put
`A=‖f‖₂²`, `B=‖Cf‖₂²`, `Q=‖q‖₂²` before dilation. Twice the
integrated sector energies are

    2E_light = κ²(B/L² + Q/L⁴),
    2E_mass  = A + 2κB/L² + κ²Q/L⁴.

The signed cross term comes from the massive initial square alone.
At fixed κ total cost stays bounded and the light fraction tends to
zero. Equal measured release need not mean equal input work.

### What can be recovered?

Compare vacuum with `d=C[χ(d₀×X)/2]` at release, all other
primitives zero. The factor follows from `C(d₀×X)=2d₀`. Where χ
is one on a ball, compare instead with the constant solution there.
The cone estimate gives a whole open diamond with zero r, e, b and
load but energy `|d₀|²/2`. Thus even closed spacetime supports differ.
The cutoff must introduce curl somewhere: otherwise compact d would
be harmonic everywhere. This is local invisibility, not a global kernel.

For differences with zero global e, b and first two time derivatives,
`m=−e_t−Cb` and `e_M=−e_tt−Cb_t` vanish, hence `Cl=Cd=0`.
Transversality kills all nonzero Fourier frequencies and L² excludes
a remainder at zero. This works distributionally on compatible data.
For reconstruction use `C/k²` in Fourier notation (C has symbol
`iξ×`, `k=|ξ|`) on `b−Cm` and `e_M−e` respectively. The release
family already rules out uniqueness from first rates alone.

For a stability check take **only** `d=f_L` initially. The nonzero
measured electric and magnetic slice data through second order are
`e=−Cf_L`, `b_t=−C²f_L`, `e_tt=C³f_L`. Their L² norms decay as
`L⁻¹,L⁻²,L⁻³`, while `2E=A+B/L²`. Even the integrated load `∫aD`
falls as `B/L²`. Thus exact global injectivity gives no uniform
inverse bound in those unweighted slice norms.
