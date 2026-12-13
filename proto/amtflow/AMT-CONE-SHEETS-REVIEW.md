# Independent audit of moving pressure sheets

## Freeze · AT264

Review the [AT264 draft](AMT-CONE-SHEETS.md) after `7d21831`.
Reconstruct the normalized current at loss of stiffness, including
the time slot. Test its kernel against null and timelike normals.
Check the order of cap, cover, bend and power choices, especially
at intersections, exceptional accumulations and the launch face.
Require the weak launch identity to give the claimed slice conclusion.
Separate a failed bend from a counterexample to protection. Analytic
only; no physical admission.

## Verdict · passes for the stated closed-piece cover

Reviewed draft blob `46fbecf7da9c148bef88aed882b699276b9d2aeb`.
The decisive fact is that the limiting matrix measures departure
from a **timelike line**, even when the sheet normal is null.

### Limiting matrix

On loaded states set `μ=ρ+p=(e+p)/(1−|w|²)`. Then
`S/μ=(1,w)⊗(1,w)+η(1−|w|²)/(1+q)` in signature `−+++`.
For `df=h(−1,v)`, `D=1−|v|²`, `d=w−v`, expansion gives

    N = S(df,df)/μ = h²[(v·d)²+D|d|²+D q(1−|w|²)/(1+q)].

With strict margins the only zero on the parameter closure is
`w=v,q=0`, including when infinite boosts are allowed as limits.
There `B⁰⁰=1−D`, `B⁰ⁱ=vᵢ`, `B_sp=A=D Id+v⊗v`. For `a=(s,b)`,

    B[a] = (b+sv)ᵀ A (b+sv).

Indeed `Av=v`. Thus the kernel is exactly the line of df, also at
`v=0`. For `|v|≤r<1` and `|s|≤|b|` the lower bound is
`(1−r²)(1−r)²|b|²`. This pays even for `g=x₁−t`, whose sheet
can project to positive spatial volume. No uniform bound as `r→1`
is needed. For `g=t`, `v=0` the payment vanishes: this defeats
the rank-one estimate, not the cone conclusion. Timelike normals
uniformly separated from the kernel could still work.

### Cover before bending

Fix the [AT263 graph](AMT-CONE-CURVATURE.md) for the exceptional
projection alone. Keep a closed slack region `f₀≥−δ₀` away from
the sides and top, including launch. Remove a relatively open
neighborhood of the exceptional part with closure in the region
of graph curvature at least one. The singular remainder in the
slack region is compact; sheets accumulating only at the exceptional
part need no uniform control there.

Shrink each local patch to an open patch with compact closure in
the original one and take a finite subcover by these smaller patches.
Use **all** local pieces in each chosen patch. Intersect the closed
pieces with the smaller closure and the singular remainder; retain
the non-timelike normal subset, a closed condition. These compact
sets still cover. Regularity gives a positive minimum of `|dg|`
on each nonempty set, hence of `|∇ₓg|` there. Cutoffs can equal one
on the smaller closures. At launch use ambient patches or C²
extensions across the face. This step uses local finite coverage,
not just a different surface through each singular point.

For `R(g)=√(g²+δ²)` the Hessian of `χR` minus `χR″ dg⊗dg` is

    χR′ Hess g + R′(dχ⊗dg+dg⊗dχ) + R Hess χ.

This and the first derivatives are uniformly bounded for `0<δ≤1`.
Choose r above the base slope, then amplitude a small enough for
all margins and the exceptional curvature bound, using the fixed
graph Hessian. Evaluate **every** rank-one term with the new v:
each is nonnegative everywhere by the factorization, so there is
no error of order `a²/δ` to absorb. At each required point at least
one term contributes `a c_i/δ` or more. Choose δ last against the
fixed negative bound. Tangencies between sheets cause no loss.

### Weak test and scope

For this fixed cap let `L=S:∂²f/μ`, continuously extended in the
parameters. On the compact active set times the parameter closure,
`N=0,L≤0` projects to a compact set disjoint from the singularities.
It has an open neighborhood with a finite essential pressure bound
by finite covering. There `q=P_c/(P_c+p)` stays positive uniformly;
outside that open neighborhood N has positive minimum on `L≤0`
if nonempty. Hence one k suffices to make `(k−1)N+fL>0` wherever
loaded with `f>0`, almost everywhere, since L is bounded.

Read “smooth test” as C²: `Φ=(f₊)^k`, `k≥3`, has zero side and top
collars and admits C² approximation by smooth tests across launch.
In the [local launch identity](AMT-CONE-LAUNCH.md#1-boundary-condition-and-estimate)
its gradient pairs with `−⟨ρ₀,Φ_t⟩+⟨div j₀,Φ⟩=0`, using `J⁰ⁱ`.
The Hessian kills skew and leaves the positive bracket multiplied
by `k f^(k−2) μ` inside the loaded cap. Thus load vanishes almost
everywhere. Take a countable subcover; local spatial energy pairings
have integrable time derivative from `Jⁱ⁰`, so their continuous
representatives vanish on every interior slice.

The projection uses the transported launch apparatus. This is open
cone protection for an integrable flat PP current, with no front
claim, added sheet measure, general pressure theorem or continuation
through singular material states.
