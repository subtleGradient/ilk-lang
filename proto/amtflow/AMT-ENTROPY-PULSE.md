# Can an isolated late skew pulse survive the limiting momentum identity?

## Freeze AT43

At [AT42's entire limit](AMT-ENTROPY-AVERAGE.md), impose symmetric
total stress-energy and the rest energy flux of the canonical pair
without other stationary-medium energy transport. Compare the two
instantaneous momentum laws. Test unit and subunit baseline speed
separately, including slopes of opposite sign and zero speed slope.
Require finite-energy controls and avoid finite-first-moment assumptions.

## Result · only a luminal, zero-slope exception remains in this limit

With the extra flux identification, a nonzero limiting free wave
requires **both** unit cold speed and zero derivative of speed
with respect to entropy density. No sign assumption on either
coefficient slope is needed. If either condition fails, the skew
amplitude itself tends uniformly to zero in the original class of
AT42, without a tracking-speed restriction.

### 1. Instantaneous stress that must have zero divergence

Take a translated entire limit from [AT42](AMT-ENTROPY-AVERAGE.md).
The material is at rest with `n=1`, elastic shape identity, and
the solenoidal skew pair solves constant free curls. As before
write `D=√(a(1)) d`, `H=√(c(1)) b`, `v=√(a(1)c(1))>0`. Then

    D_t=−v curl H,   H_t=v curl D,
    W=(|D|²+|H|²)/2,    R=W I−D⊗D−H⊗H,
    G=W_n=[(a′/a)|D|²+(c′/c)|H|²]/2

with slopes at one. Keep light speed one in the η bath. The
canonical momentum is `F=−d×b` and satisfies `F_t+div R=0`.
Require a symmetric total stress-energy with the full rest
energy flux `−E×H_field=−a(1)c(1)d×b=v² F`, where the original
constitutive fields are `E=a d`, `H_field=c b`. This requirement
goes beyond conservation of energy alone: an additional solenoidal
energy flux cannot be dismissed by its divergence. Symmetry now
sets total momentum to `v² F`, and [AT41's stress](AMT-ENTROPY-SKEW.md)
requires

    div[(1−v²) R+G I]=0

at each time, by subtraction. In particular this is not a choice
to equate the two momenta when the wave is slow.

### 2. A shell test blind to the scalar pressure

For any finite-energy free curl wave with total energy ℰ, as
`t→+∞` its energy concentrates at `|x|/t=v`, and its stress
is radial there in the following integral sense, with `l=x/|x|`:

    ∫_{||x|/t−v|>δ} W → 0      for every δ>0,
    ∫ (|l·D|²+|l·H|²) → 0,     ∫ | |D|²−|H|² | → 0.

Here is a justification not assuming a radiation tail or spatial
moment. First take smooth compact solenoidal data. Each component
obeys the wave equation, so the solution is supported on
`||x|−vt|≤R₀` at late times. In the sphere formula the common
operator `S_t=sin(vt|∇|)/(v|∇|)` has

    S_t f((vt+s)l) = [1/(4π v² t)] ∫_{l·y=s} f(y) dA + O(t⁻²)

uniformly for bounded s. Indeed resolve the sphere as the graph
`l·y=s+vt−√((vt)²−|y_⊥|²)` over the bounded support disk;
the other cap misses it. The graph and area factor expand smoothly
in `1/t`, so the same error order holds after bounded s or angular
derivatives and after the fixed-x time derivative (leading operator
`−v∂s` on the profile). Spatial derivatives act to leading order
as `l ∂s`. The plane integrals of the initial normal components
vanish by solenoidality and compact support. Thus for
`D=∂t S_t D₀−v curl S_t H₀`, `H=∂t S_t H₀+v curl S_t D₀`,
the leading terms are transverse and `H=−l×D+O(t⁻²)`.
Squaring and integrating over the shell gives the assertions.

Smooth compact solenoidal fields are L² dense in the solenoidal
subspace: truncate frequencies away from zero and infinity,
approximate there by smooth functions projected transverse, and
cut off their Schwartz curl potentials before taking curl. Free
energy is conserved by the unitary curl evolution. Cauchy–Schwarz
therefore transfers all three quadratic estimates uniformly in
time under this approximation.

Now test the divergence identity at each positive time against
`x f(|x|/t)` with f smooth compactly supported away from zero,
`f(v)=1`, `v f′(v)=−3`. The gradient is
`f I+(|x|/t) f′ l⊗l`. Its trace vanishes at the limiting shell,
so the G term tends to zero by `|G|≤C W`. But
`tr R=W`, `l·R l=W−|l·D|²−|l·H|²`. The other term tends to

    (1−v²)(1−3) ℰ.

It must vanish. This excludes any nonzero entire free limit with
subunit speed, even if a scalar pressure could cancel the trace
in an ordinary virial. The test uses bounded gradients at every
scale, not a finite first moment.

### 3. Luminal case and sharp control

For v one, `grad G=0` and spatial integrability gives `G=0`.
The last free-wave estimate yields

    0=lim ∫ G = [(a′/a+c′/c)/2] ℰ = (v′/v) ℰ

where `v(n)=√(a(n)c(n))`. Thus nonzero speed slope also excludes
the pulse, even for opposite coefficient slopes. As in AT40, a
sequence of late events with nonzero amplitude would yield precisely
a nonzero entire limit at the translated origin. This proves the
stated uniform consequence.

At v one and zero speed slope the rest equations really allow a
countercontrol. Start a nonzero smooth compact axisymmetric free
wave with D azimuthal off the axis and H zero. Under the curl
pair D stays azimuthal and H meridional by the cylindrical curl
formulas and uniqueness, so `D·H=0` everywhere. Apply the constant
duality rotation `(D,H)→((D+H)/√2,(H−D)/√2)`. It preserves the
equations and makes the two squared lengths equal pointwise.
Now opposite logarithmic slopes give G zero identically and
both momenta balance. In particular setting both coefficients
constant one works. This is a freely propagating packet, not a
bound state or a construction of repeated arrivals. It tests
the limiting identities only.

The derivative here concerns entropy density n, not the PP load
q. A physical inference requires a bridge and the [AT42 hypotheses](AMT-ENTROPY-AVERAGE.md#1-conditional-class)
for a specified moving completion. The bath defines the observation
shell and is transformed with the wave under a joint boost.
Analytic deduction after `a0b7829`.
