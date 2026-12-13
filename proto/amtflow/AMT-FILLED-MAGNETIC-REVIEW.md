# Independent audit of the filled magnetic branch

## Freeze · AT291

Audit [AT291](AMT-FILLED-MAGNETIC.md) (draft blob `cac3bcf`,
freeze `c94d571`) from the [AT287 action](AMT-FILLED-OVERLAP.md).
Use exact algebra on the homogeneous bath with arbitrary signed B.
Reject the ordering if an earlier Hessian or constrained symbol failure
appears, if any direction reaches the reciprocal cone at positive
subcritical load, if the endpoint defect disappears on imposing both
Gauss laws and gradient compatibility, or if the corrected dilation
trace changes sign by that endpoint. Check cold equality and the
unstable side through the trace zero. Analytic OURS test only;
[physical admission](../../.tasks/task-shatter-relativity.md) stays open.

## Verdict · pass for this branch

The first loss of a positive Hamiltonian Hessian coincides with a
physical Jordan block at `z=B²=1/24`. Speeds there are still real;
nonreal speeds occur immediately above. The corrected bath trace is
then already too late to help: it first returns to zero at `1/20`.

### Reconstruct the costs

Use [AT287 §1](AMT-FILLED-OVERLAP.md#1-a-common-scalar-load-and-a-reciprocal-action)
with `κ=1/4`, `m=8z`, `a=1+m`. Along a straight variation of size t
write the scalar increments as `(ρ,g),(σ,l)` and the lab fields as
`t e,b+t h`. The measured electric vector starts at `t(e+C)`,
`C=g×b`, since the observer velocity starts at `−t g`. Subtract
the lab electric square from the lab magnetic square and add twice
the measured electric square to get the field contribution to Q.
Thus `Q=z+2t b·h+t²R+O(t³)` with

    R=ρ²+σ²+|l|²+|h|²−|e|²+2|e+C|²+2κ(e+C)·l.

The addition to the free Hessian is `mR+16(b·h)²`. For rate vector
U and spatial vector X write the resulting form as
`a|U|²+2U·KX−X·SX`. In conjugate rate increments P the Hamiltonian
form is `|P−KX|²/a+X·SX`. The scalar part of S is exactly

    (1−m)|l−mκC/(1−m)|² + |g|² − [2m+(mκ)²/(1−m)]|C|².

Through `z=1/20` the bracket is at most `49/60`, and
`|C|²≤z|g|²`. The magnetic part is `(1−m)|h|²−16(b·h)²`,
first singular along b at `1−3m=0`. Below that point the positive
form symmetrizes the gradient and curl evolution. The zero cost
direction survives the constraints for a perpendicular normal.

### Solve the constrained symbol before comparing cones

Take unit normal n, write `g=G n`, `l=L n`, and put `u=|n×b|²`.
Magnetic Gauss requires transverse h. Electric Gauss gives
`0=n·δD=a e_L+mκL` since `C=G n×b`. Completing the longitudinal
electric square therefore leaves relative stiffness
`1−m+(mκ)²/a`. Choose transverse potential axes along `n×b` and
orthogonal to it (arbitrary if parallel propagation). Only the
first couples to G; only its curl has a component along b.
For nonzero spatial frequency these two potentials span all allowed
h, including static modes. With `λ=v²` the eight first-order slots
give two simple wave pairs and one coupled sector:

    aλ = 1−m+(mκ)²/a,                 aλ = 1−m,
    f(λ)=(aλ−c)(aλ−d)−4m²uλ=0,
    c=1−2m·u,                         d=1−m−16u.

The mixed term in the Hessian
is `4m e·C`, giving off-diagonal magnitude `2m√u |v|`.
At zero load all four pairs saturate unit speed. For `0<z≤1/24`,
`0≤u≤z`, both simple right sides are below one, `c≤1`, `0≤d≤1−m`.
The coupled roots are real and nonnegative by their sum, product
and discriminant `a²(c−d)²+8am²u(c+d)+16m⁴u²`.

At `q=1−2z`, `aq²−1=m(1/2−7z/2+4z²)≥17m/48`.
Hence for **every** `λ≥q²`, the first factor in f is at least
`17m/48` and the second is at least `mλ` (since `λ≥q²≥1−m`).
Thus `f(λ)≥m²λ(17/48−1/6)>0`. This excludes equality as well
as faster fronts. Below threshold the symmetric system's normal
flux bounds give the same support bound: nonzero-speed modes
automatically obey the constraints by their propagation, and
stationary constraint modes cannot enlarge the cone.

### Exhibit the endpoint defect and check the stress

For `n=e₁`, `b=B e₃`, choose the y potential with `e_y=−A_t`,
`h_z=−A_x`. Put `k=2mB`. In slots `W=(ψ_t,A_t,ψ_x,A_x)` the
equations `W_t=M W_x` read

    M W = ((c ψ_x−k A_t)/a, (d A_x−k ψ_t)/a, ψ_t, A_t).

At `d=0`, `M(0,1,k/c,0)=(0,0,0,1)` and M kills the latter
vector. Both satisfy both Gauss laws and curl-free scalar gradients;
the image changes magnetic field, so gauge removal cannot help.
Fourier evolution on this chain grows linearly in frequency times
time. For `1/24<z≤1/20`, `cd<0` gives one negative squared speed.

In the [corrected trace](AMT-NULL-TWO-VIRIAL.md#2-restore-the-acoustic-trace)
both scalar disturbance gradients and rates vanish. With
`ℓ=−z/2+2z²`, `H=−∂bℓ=(1−m)b`, the transverse stresses are
`ℓ+b·H` each and the parallel stress is `ℓ`. Their sum is
`z(1−20z)/2`, still `1/288` at breakdown. This tests the local
dilation sign, not each principal stress, a weighted residence
current, or reachability from compact data.
