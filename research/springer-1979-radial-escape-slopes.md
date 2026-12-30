# Almost-sure radial escape for a discrete commensurated core

This is a further necessary dynamical restriction, not a proof of nonidentity-unipotent existence. Work with projective rational groups. Let (A\le H\le\mathrm{PSL}_2(\mathbb Q)), with (A) naturally Zariski dense, commensurated by (H), discrete at a prime (p), and (H) locally dense at (p) and at the real place. The previous transience result (quotient commit f2c2108154ab340a68ca7ff62535ee4822502d88) gives
[
\sum_{a\in A} p^{-d(o,ao)}<\infty
]
on the Bruhat--Tits tree. This statement applies in particular to each prime in the minimal support of the finite-adelically discrete hypothetical Springer group.

## Escape along visual geodesics, not merely the random-walk sampling times

Write (D_\xi(n)=d(v_n(\xi),Ao)) for the distance to the orbit of the vertex at depth (n) on the ray from (o) to a visual boundary point (\xi). For any fixed nonnegative integer (R), the probability under normalized visual measure that a ray meets the closed ball of radius (R) about a vertex (w) of depth (m\ge R) is at most (C_p p^{R-m}): it must contain the ancestor of (w) at depth (m-R). The finitely many vertices with (m<R) cause no problem. Thus
[
\sum_{w\in Ao} \Pr_\nu( [o,\xi)\cap B(w,R)\ne\varnothing)<\infty.
]
Borel--Cantelli implies that for almost every endpoint the ray meets only finitely many such balls. Each finite union of balls is finite, and the ray leaves it permanently. Intersecting the full-measure sets for all integral (R) proves (D_\xi(n)\to\infty) almost surely. In particular the radial (conical) orbit boundary set has visual measure zero. This controls actual geodesic rays even if a first-return random walk is unavailable.

## Commensuration makes the normalized escape slopes deterministic

For (h\in H), (A\cap hAh^{-1}) has finite index in both groups. If (B\le A) has finite index then its orbit (Bo) has finite Hausdorff distance from (Ao): write (A=\bigcup_i B a_i) and bound (d(ba_io,bo)\le\max_i d(a_io,o)). Applying this to both groups and also translating the base vertex gives (d_{\rm Haus}(Ao,hAo)<\infty). The rays from (o) and (ho) to the same endpoint coalesce in a tree and their depth parameters differ by at most (d(o,ho)). Thus for each fixed (h), there is a finite constant (C_h), independent of (n,\xi), such that
[
|D_{h\xi}(n)-D_\xi(n)|\le C_h.
]
Both normalized lower and upper escape slopes, (\liminf_n D_\xi(n)/n) and (\limsup_n D_\xi(n)/n), are therefore invariant measurable functions of (\xi) under (H). The visual measure class is ergodic for this action: the intersection of (H) with the compact open vertex stabilizer is dense in that stabilizer, which preserves visual measure and acts transitively on the projective boundary. An invariant measurable function is constant almost everywhere by continuity of the compact action on (L^2) (apply this to indicator functions of its level sets). Hence both slopes are constants almost surely, not necessarily equal.

## Quantitative lower slope if the core has strictly submaximal critical exponent

Put (\delta=\limsup_{m\to\infty}\log_p |Ao\cap B(o,m)|/m\). For any (\delta'>\delta) the number of orbit vertices at depth (m) is (\ll p^{\delta' m}). If (D_\xi(n)\le r), some orbit vertex (w) has depth (m\in[n-r,n+r]) and the two vertex paths share an ancestor at depth at least (\lceil(m+n-r)/2\rceil), by the tree distance formula. Therefore
[
\Pr(D_\xi(n)\le r)\ll \sum_{m=n-r}^{n+r}p^{\delta' m-(m+n-r)/2}.
]
For (r=\lfloor c n\rfloor) with (c<1), the exponent at the worst endpoint of this range is at most (- (1-\delta')(1-c)n) if (\delta'\le1/2), and ((\delta'(1+c)-1)n) if (\delta'\ge1/2). Whenever the corresponding exponent is strictly negative, the probabilities are summable. Borel--Cantelli and a countable limit in (c,\delta') imply
[
\liminf_n D_\xi(n)/n \ge \min(1,(1-\delta)/\delta)
]
almost surely for (\delta<1), with the right side interpreted as (1) when (\delta=0). The trivial upper bound is (D_\xi(n)\le n). In particular for (\delta\le1/2) the slope is exactly (1) almost surely.

## Limitation

Neither local density nor abstract representation uniqueness has so far been shown to force zero radial escape slopes or divergence of the orbital series. At maximal critical exponent (\delta=1), convergence still gives unbounded radial escape, but not a positive linear lower rate. Bounded normal generation by finite-index residual subgroups does not preclude cancellation of arbitrarily long tree displacements, since its conjugators have no controlled local heights. This note supplies exact radial and commensuration-invariance consequences of the new transience theorem, not a solution of the Springer unipotent-existence gap.
