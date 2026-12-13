# Can arbitrarily little energy leak past the support deadline?

## Freeze AT276

Replace compact support in [AT275](AMT-CONE-WIDTH.md)
by finite slice energy and slab-integrable pressure
as in [AT136](AMT-CONE-RESIDENCE.md). For every
duration strictly above the diameter deadline seek
an explicit positive lower bound on integrated
outside energy versus interior energy. Test bounded
spacetime weights, unbounded pressure, exterior
cutoffs and all sublight straight speeds. Analytic only.

## Result · a positive leakage fraction at every strict excess duration

On a bath window `−H<t<H` take the flat PP
double divergence with `ρ+p` integrable over
the whole window and all space. The detector is
`|x−c₀−Vt|≤R`, `v=|V|<1`, light speed one.
Suppose `H>R/(1−v)` and put

    g=1−(R/H+v)²,   d=√(g/8),   l=g/16,
    B=60+90π²/l².

Then the integrated outside energy obeys

    B ∫_window,outside ρ ≥ (g²/8) ∫_{|t|≤dH,inside} ρ.        (1)

In particular for constant positive total slice
energy E, the fraction outside averaged over the
full window is at least

    d g²/(8B+g²).

This explicit bound is conservative. It excludes
an arbitrarily small escaping fraction at fixed
strict slack, not a small retained core. No
assumption of compact support, a measured initial
momentum, or a bound on pressure relative to energy
is needed. Constancy of E in the fraction statement
must be supplied, for instance by vanishing total
boundary flux. Equation (1) needs no such condition.

### 1. Keep the pressure sign even at arbitrarily large radius

Translate c₀ to zero and scale all coordinates by
H, so the time window is `|t|<1`. The detector
is contained throughout in `r=|x|≤√(1−g)`. Use
the bounded radial function

    Φ(r)=r²                  for r≤1,
         5−4/√r             for r≥1.

It is C¹ with bounded weak Hessian. Outside one
the radial and two tangential eigenvalues are
`(−3,2,2) r^(−5/2)`, with positive trace. Put

    a=1−g/4,       f=Φ+g/4−a t².

Inside radius one the [AT275 contraction](AMT-CONE-WIDTH.md#2-a-convexity-inequality-between-two-sections)
gives `S:∂²f=2[(1−a)ρ+3p−e]≥gρ/2`.
Outside one, `S_sp=p Id+K`, `K≥0`,
`tr K=ρ−e≤ρ`. The pressure term is nonnegative,
so `S:∂²f≥−5ρ`. This is why simply cutting off
the spatial quadratic at large radius could give
the wrong cost.

### 2. The time cutoff costs only energy outside

Use χ equal to one through `|t|≤1−2l`, then
`cos²(π(|t|−1+2l)/(2l))` up to `1−l`, then
zero. It has bounded weak second derivative,
`|χ″|≤π²/(2l²)` and `χ′²≤(π²/l²)χ`.
On the detector during the transition,

    f≤1−g+g/4−(1−g/4)(1−g/8)²<0.

On the central interval `|t|≤d` we have `χ=1`
and `f≥g/8` everywhere. Use the scalar test
`χ f₊²`. Where f is positive its contraction is

    2χ f S:∂²f + 2χ S(df,df)
       +4χ′ f S(dt,df)+χ″ f²ρ.

The middle pair is at least `−2(χ′²/χ) f²ρ`
where χ is positive, by completing the square
in the positive semidefinite S. At χ zero the
terms vanish almost everywhere. This step avoids
any dominant-energy assumption on the mixed
slots. With `f₊≤6`, the contraction is bounded
below by `−Bρ` outside the detector, is nonnegative
inside, and is at least `g²ρ/8` inside during the
central interval.

The test and its first two weak derivatives are
bounded. Multiply first by a smooth spatial cutoff
at radius N and smooth the compact test. Local
dominated convergence against S permits the weak
Hessian limit; then slab integrability of `ρ+p`
removes the spatial cutoff with uniformly bounded
derivatives. As always the skew cancels before
removing cutoffs. The zero integral proves (1).
For constant E, central inside energy is at least
`2dHE` minus the entire outside integral, giving
the fraction stated above.

The bound degenerates at the diameter threshold.
A lightlike line through the detector center at
midtime, parallel to its motion, stays inside up
to that threshold. This is only the null geometric
control from AT275, not a PP solution. The entire
apparatus transforms together; the dilation here
only selects units for the integral test. Analytic
deduction after `0232e9b`.
