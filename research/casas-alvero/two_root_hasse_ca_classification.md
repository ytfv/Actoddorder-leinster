# Exact classification of two-root Frobenius quotients

**Status:** All-degree characteristic-\(p\) classification with a marked-witness refinement. It strengthens the quotient descent only when the descended Hasse–Casas–Alvero polynomial has exactly two distinct roots. An exact integer regression checks the formulas and digit criterion for 22,560 parameter triples. This is not a proof of the unrestricted characteristic-zero conjecture.

## 1. Setup and exact derivative evaluations

Let \(K\) be an algebraically closed field of characteristic \(p>0\), let \(N\ge2\), and let \(1\le s<N\). Consider the normalized two-root polynomial
\[
G(X)=X^{N-s}(X-1)^s.
\]
Its only roots are \(0\) and \(1\). For \(1\le k<N\), a common root of \(G\) and the Hasse derivative \(H_{N-k}G\) must therefore be one of these two points.

Use the Taylor-coefficient identity
\[
H_{N-k}G(x)=[T^{N-k}]\,G(x+T).
\]
At \(x=0\),
\[
G(T)=T^{N-s}(T-1)^s
 =T^{N-s}\sum_{i=0}^{s}(-1)^{s-i}\binom{s}{i}T^i.
\]
The coefficient of \(T^{N-k}\) is zero for \(k>s\), and for \(1\le k\le s\) it is
\[
\boxed{H_{N-k}G(0)=(-1)^k\binom{s}{k}.}\tag{1}
\]
At \(x=1\),
\[
G(1+T)=(1+T)^{N-s}T^s,
\]
so, with the usual convention \(\binom ab=0\) for \(b>a\),
\[
\boxed{H_{N-k}G(1)=\binom{N-s}{k}.}\tag{2}
\]

For \(k>s\), equation (1) already gives a common root at zero. For \(1\le k\le s\), the derivative has a root in \(\{0,1\}\) precisely when at least one of (1) and (2) vanishes. Consequently
\[
G\text{ is Hasse--Casas--Alvero}
\iff
\binom{s}{k}\binom{N-s}{k}=0\quad\text{in }K
\quad(1\le k\le s).
\tag{3}
\]

## 2. Lucas turns the condition into disjoint digit support

For a nonnegative integer \(a\), let
\[
\operatorname{supp}_p(a)=\{j\ge0:\text{the \(j\)-th base-\(p\) digit of \(a\) is nonzero}\}.
\]
Lucas's theorem says \(\binom ak\not\equiv0\pmod p\) exactly when every base-\(p\) digit of \(k\) is at most the corresponding digit of \(a\).

If \(\operatorname{supp}_p(s)\) and \(\operatorname{supp}_p(N-s)\) share a position \(j\), choose \(k=p^j\). Both binomial coefficients in (3) are then nonzero modulo \(p\), so \(G\) is not Hasse--Casas--Alvero.

Conversely, if the two supports are disjoint, a positive \(k\) cannot be digitwise bounded by both \(s\) and \(N-s\): any nonzero digit of \(k\) would have to occur in a position where both summands have nonzero digits. Thus (3) holds for every \(k\). We obtain the exact classification
\[
\boxed{
G(X)=X^{N-s}(X-1)^s\text{ is Hasse--CA in characteristic }p
\iff
\operatorname{supp}_p(s)\cap\operatorname{supp}_p(N-s)=\varnothing.
}\tag{4}
\]

Since \(s+(N-s)=N\), disjoint support means the addition has no carries and, more strongly, at every digit position the digit of \(s\) is either zero or the entire corresponding digit of \(N\). Thus the allowed \(s\) are exactly the **digit-submasks** of \(N\): for every position \(j\),
\[
s_j\in\{0,N_j\}.
\tag{5}
\]
The nontrivial two-root quotients are obtained by choosing a nonempty proper subset of the nonzero digit positions of \(N\), and assigning each selected digit \(N_jp^j\) wholly to \(s\). If \(N\) has \(d_p(N)\) nonzero base-\(p\) digits, there are exactly \(2^{d_p(N)}-2\) admissible values of \(s\).

In particular, if \(N<p\), then \(N\) has only one nonzero base-\(p\) digit and there is no nontrivial two-root Hasse--CA quotient of degree \(N\). If \(N\equiv1\pmod p\), the split \(s=1\) is always allowed, recovering the deficiency-one exception in frobenius_cluster_witness_descent.md. The classification also allows larger deficiencies: for example \(p=2,N=7,s=2\), and \(p=3,N=5,s=2\).

There is a numerical consequence specific to the quotient descent, where \(p\nmid N\). Every nonempty digit-submask and its complement contains at least one whole nonzero digit block \(N_jp^j\). The smallest such block is the units digit \(N_0=N\bmod p\), because every higher block is at least \(p>N_0\). Hence
\[
\boxed{\min(s,N-s)\ge N\bmod p.}\tag{6}
\]
If the quotient has two roots, its deficiency is \(\delta_p=\min(s,N-s)\), so the original deficiency obeys \(\delta\ge q(N\bmod p)\). This strengthens the earlier \(2q\) conclusion when \(N\bmod p\ge2\), but it remains conditional on the quotient having exactly two roots.

## 3. Marked-witness localization inside the quotient

The exact evaluations (1)--(2) determine more than existence of a quotient witness.

For every \(1\le\ell<N\), choose a common root of \(G\) and \(H_{N-\ell}G\).

- If \(\binom{s}{\ell}\not\equiv0\pmod p\), then (1) says \(0\) is **not** a derivative root. The witness is forced to be \(1\), the root of multiplicity \(s\).
- If \(\binom{N-s}{\ell}\not\equiv0\pmod p\), then (2) says \(1\) is **not** a derivative root. The witness is forced to be \(0\), the root of multiplicity \(N-s\).
- Under (4), these two forced cases are disjoint. If both binomial coefficients vanish, both endpoints may be derivative roots and this index does not force a side.

Equivalently, in a two-root quotient the marked index sets
\[
L_s=\{\ell:1\le\ell<N,\ \ell\preceq_p s\},\qquad
L_{N-s}=\{\ell:1\le\ell<N,\ \ell\preceq_p N-s\}
\]
force witnesses to the light and heavy quotient roots, respectively. The symbol \(\ell\preceq_p a\) means digitwise comparison in base \(p\).

This recovers the top-index localization at \(\ell=s\) and \(\ell=N-s\), but supplies a full digit-selected set of forced indices. The quotient descent in frobenius_cluster_witness_descent.md therefore has the following additional consequence: if its quotient \(S_p\) has two roots with multiplicities \(s,N-s\), every original witness for index \(q\ell\) (where \(q=p^{v_p(n)}\)) must reduce into the \(s\)-block when \(\ell\in L_s\), and into the \((N-s)\)-block when \(\ell\in L_{N-s}\).

For two different prime-power descents \(q_p,q_r\), if a common original index \(k\le\delta\) can be written both as \(k=q_p\ell_p=q_r\ell_r\), and both quotient descents have two roots, then the **same original witness label** must lie in the intersection of the two digit-forced original blocks. An empty intersection would rule out that pair of two-root quotient patterns. A nonempty intersection is only a necessary compatibility condition; residue blocks from different primes can intersect, so this does not itself prove impossibility.

## 4. Hostile checks and scope

The deficiency-one case \(s=1\) is not the only possibility. For \(p=2,N=7,s=2\), the base-\(2\) digits are
\[
N=111_2,\quad s=010_2,\quad N-s=101_2,
\]
so the supports are disjoint and \(G=X^5(X-1)^2\) is Hasse--CA. Likewise, for \(p=3,N=5,s=2\),
\[
N=12_3,\quad s=02_3,\quad N-s=10_3,
\]
and \(G=X^3(X-1)^2\) is Hasse--CA.

A tempting weaker criterion, “the addition \(s+(N-s)\) has no carries”, is **not** sufficient. For \(p=3,N=2,s=1\), the addition \(1+1=2\) has no carry, but the digit supports overlap; at \(k=1\), both endpoint values are nonzero, so this polynomial is not Hasse--CA. The criterion is the stronger digit-submask rule (5), not merely no carries.

The accompanying two_root_hasse_ca_audit.py checks the endpoint Hasse values by direct coefficient extraction from \(G(x+T)\), checks the common-root condition for every \(k\), and compares it with both disjoint digit support and the digit-submask condition. Its exact regression covers 22,560 triples \((p,N,s)\) with \(p\in\{2,3,5,7,11,13\}\), \(2\le N<100\), \(p\nmid N\), and \(1\le s<N\). The computation is a regression test for the formula and Lucas criterion; the proof of (4) is the all-degree digit argument above.

## 5. Exact remaining obstacle

This theorem only applies when a Frobenius quotient has exactly two distinct roots. If the quotient has three or more roots, the two endpoint evaluations no longer determine the derivative's full root set, and digit support alone does not locate all possible marked witnesses. The unbounded-root-count problem is therefore not reduced to this case: a hypothetical characteristic-zero counterexample may descend to quotients with a growing number of distinct roots at every prime.

Even in the two-root case, different prime-power quotient partitions may have nonempty intersections at every common marked index, and the characteristic-zero lift equations are stronger than their residue reductions. A full proof still needs either:
1. a theorem forcing one prime quotient to have at most two roots (or otherwise uniformly bounded quotient root count); or
2. a lift-level divided-difference/Hensel relation that makes the digit-forced marked block intersections incompatible across primes.

Neither has been proved here. This is a new all-degree restriction on a special quotient stratum, not a full proof or a counterexample to Casas--Alvero.
