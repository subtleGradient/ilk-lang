# Does a spatial connection component measure the velocity gradient?

## Premises and the reading under test

Binyamin [splits the symmetric load along a unit timelike direction and its Minkowski-orthogonal complement](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L177). In the [shear-free Minkowski example](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L449), motion lowers the reserve to the inverse squared Lorentz factor. Boosting both terms then gives mixed strain cubic at low speed. For nondegenerate lower strain, [the Levi-Civita formula](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1774-L1788) uses its **matrix inverse**, not the background-raised strain in the momentum calculation. It gives the symmetric affine part when symmetric contortion vanishes.

[Condensed, material transport and shear](../../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L4103-L4116) contracts the derivative along $(c,\mathbf v)$ so advection and connection action both enter vector transport. The separate spatial line writes $\Gamma^k_{ij}\equiv\partial_j v_i/c$ with no $k$ on the right. [The following compatibility argument](../../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L4120-L4129) instead differentiates symmetric displacement strain in a linearized Euclidean metric to obtain curvature. Neither contracting the transport slot nor differentiating displacement is the operation tested here.

Our hypothesis: in one fixed Cartesian chart, take a spatial output component (or the same bounded linear projection of the output for each lower pair) of the preprint's Levi-Civita connection. Can it give even the symmetric velocity gradient? See [CS 38](wiki/CS.md#L44) and [tensor reading guide](wiki/tensor.md).

## From neighboring lower samples to a contrast

Take $x^0=ct$, $\eta=\mathrm{diag}(-1,1,1,1)$ and $S=(\hat U+\hat U^T)/2$ at each spacetime sample. On the projector family write $q=\alpha_s^2$, $W=v/c$, $n=(1,W)^T$, $m=\eta n$ and $B=(q^{-1}-q)/(1-|W|^2)$. Then

$$
S=q^{-1}\eta+Bmm^T,\qquad S^{-1}=q\eta-Bnn^T.
$$

Indeed $SS^{-1}-I=B[q-q^{-1}+B(1-|W|^2)]mn^T=0$. For $0<q<1$, the timelike eigenline of $\eta S$ has eigenvalue $q$ (spatial eigenvalue $q^{-1}$); normalize its time component to one to recover $n$. Thus neighbors supply both derivatives of lower entries and an independent gradient comparison from decoded $W$. At $q=1$ this eigenline is unresolved.

Select a mathematical first jet with $W=g e_z$, $0<|g|<1$, $q=1-g^2$, $\nabla q=0$, and only $\partial_x W_x=p\ne0$ nonzero among spatial velocity derivatives. This is consistent to spatial first order with the boost relation. Allow arbitrary $\partial_0 q,\partial_0 W$ in the projector family; imposing the boost relation through time would restrict them to $\partial_0 q=-2g\partial_0 W_z$. No time law is needed.

Here $B=q^{-2}-1$. Since $S_{xx}-S_{yy}=B(W_x^2-W_y^2)$, **every** first derivative of this difference vanishes, including the time derivative. The first-kind difference is therefore

$$
D_\sigma=\partial_x S_{x\sigma}-\partial_y S_{y\sigma}
 -\tfrac12\partial_\sigma(S_{xx}-S_{yy})
 =Bp\,m_\sigma=Bp(-1,0,0,g)_\sigma .
$$

In particular the lower mixed derivative is **negative** for positive $p$. Raising with the full inverse gives

$$
\tilde\Gamma^\lambda_{xx}-\tilde\Gamma^\lambda_{yy}
=(S^{-1}D)^\lambda
=Bp(q+Bq)n^\lambda
=\frac{Bp}{q}(1,0,0,g)^\lambda .
$$

For the intrinsic constant-$x^0$ slice, invert $H=(S_{ij})$ instead. Its longitudinal entry is $H_{zz}=q^{-1}+Bg^2$; the spatial first-kind difference is $Bpg e_z$. Hence

$$
{}^{(3)}\Gamma^k_{xx}-{}^{(3)}\Gamma^k_{yy}
=\frac{Bpg}{q^{-1}+Bg^2}e_z^k .
$$

## Comparison and signed check

The $xx-yy$ contrast of $\mathrm{sym}\,\partial W$ is $p$, already unchanged by symmetrization. Both spatial answers point along the drift axis, with signed ratios to $p$ of $2g^3+O(g^5)$. Even retaining the time output gives only $O(g^2)$ relative magnitude. No uniformly bounded output projection can recover the contrast as $g\to0$ through nonzero drifts. For example, the full spatial result would require longitudinal weight $q/(Bg)$, singular and odd in $g$.

For $g=1/2$, $p=-3/5$ in inverse chart-length units, $q=3/4$, $B=7/9$. The lower $(0,z)$ block and inverse are

$$
\frac1{36}\begin{pmatrix}-20&-14\\-14&55\end{pmatrix},
\qquad
\frac1{36}\begin{pmatrix}-55&-14\\-14&20\end{pmatrix}.
$$

Multiplying the lower block by $(-28/45,-14/45)^T$ returns $(7/15,-7/30)^T=(D_0,D_z)^T$. The slice gives $-14/55$ along $z$. Reversing $g$ alone reverses both spatial answers, while the time answer and target $-3/5$ stay fixed. This rules out the literal reading tested here, not a material contraction, a different frame construction or the source argument. The jet is an algebraic control, not an evolution or a physical prediction.
