# AT224 independent audit: can the directional cost be a fourth derivative?

## Freeze

Audit [AT224](AMT-NULL-HESSIAN-QUADRATIC.md) assuming the
[AT223 necessary Schur equality](AMT-NULL-HESSIAN-COST.md#1-a-directional-price-at-every-zero-field-jet).
At fixed timelike clock gradient and zero field, check the unit-normal
and Taylor factors independently, test both orientations on the real
null cone, and compare exchanged rank-one arguments on explicit nearby
timelike cuts. Reject the obstruction if the basis omits a permitted
vector, a nonzero combination escapes either test, or the exchange
requires symmetry beyond that of a smooth scalar. Analytic only.

## Verdict · pass (AT224 source blob `2aea9d496313`)

The two trace candidates pass the null test but both fail exchange.
The contradiction needs Maxwell normalization on nearby cuts, not
just the electric block measured in the clock frame.

### Normalization

Write `K=k⊗k`, `A=t²−|u|²>0`, `N=k/√A`. At background `λS`
let `H=D C₂(S)[K]` with slots `e,b`. The acceleration varies S
along `K/A`; the electric test contracts with another unit normal.
Thus the coefficient of λ in the mixed row, represented as a spatial
covector orthogonal to N, is up to overall sign

    i_(k♯) H / A^(3/2) = (u·e, t e + u×b) / A^(3/2)

in the displayed component convention of AT224. The boundary row
vanishes, so only the identity term of the inverse electric block
enters its squared cost at order λ². The scalar side at that order is
`D²L₄(S)[K,K]/A²`. Multiplying by `A³` gives (1), including the
negative temporal square. At `k=(1,0)` the cost reduces to `|e|²`.
The Taylor terms include their factorials: differentiating the
quadratic leaves no extra two on a product of distinct linear slots.

### Null controls

Under proper rotations S contains two scalars, one vector and one
traceless spin two. The symmetric squares of the latter two contain
only even spins; the vector times spin two contains spin one once.
Together with the two scalar-vector products this gives three vectors
per slot, without a parity restriction.

Continue the cleared polynomial from the timelike cone. At `k=(1,n)`
with unit n, the increments of `(τ,tr R,w,R)` are `(1,1,n,nnᵀ)`.
Take a unit `m⊥n`. With `w=m,R=0` the transverse square is
`(α_E+β_E)²+(α_b+β_b)²`; with `w=0,R=mnᵀ+nmᵀ` it is
`γ_E²+γ_b²`. The two tested components point along m and `±n×m`.
Both sums must vanish. Conversely `D[(τ−tr R)w][K]` is longitudinal
on this cone, so neither surviving coefficient is excluded here.

### Direct exchange check

Use `k=(1,x,0,0)`, `l=(1,0,y,0)`, `P=l⊗l`, `A=1−x²`, `B=1−y²`.
For the remaining slots `a T w,b₀ T w`, the common derivative at P
along K is `(Bx,Ay,0)`, also the derivative at K along P.
In the k cut the longitudinal electric component contributes its
ordinary square; transverse electric and magnetic contributions are
orthogonal. In the l cut the longitudinal axis changes. This gives

    D²L₄(P)[K,K] = a² B² x² + (a² + b₀² x²) A y²
    D²L₄(K)[P,P] = a² A² y² + (a² + b₀² y²) B x².

For `y=2x`, `0<x<1/2`, the first minus the second is exactly
`12(a²+b₀²)x⁶`. Yet each left side equals
`D⁴L(0)[P,P,K,K]/2` in the S variables by smoothness. This exchanges
whole Hessian arguments, not individual spacetime indices. Arbitrarily
small x suffices; the backgrounds enter only as Taylor directions.
Hence no real nonzero quadratic source admits the required scalar
quartic. This necessary test gives no verdict on higher leading jets
or on sufficiency of degeneracy.
