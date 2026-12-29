# Run-length invariant and an exact coarse obstruction to its p-adic use

**Status (29 Dec 2026).** The derivative-chain lemma below is unconditional. The subsequent construction is an exact *coarse constraint model*, not a Casas--Alvero polynomial: it satisfies the centroid, convex-hull witness restriction, a two-block \(q\)-divisible p-adic mass profile, the corresponding all-anchor diameter condition, and every all-label Pascal witness-budget inequality, but its assigned witness word has no repeated adjacent label. It disproves a proposed pigeonhole/run-length bridge. It does not refute the conjecture.

## 1. The derivative-chain formulation

Let \(f\in\mathbb C[X]\) be monic of degree \(n\), with distinct roots \(a_i\) of multiplicities \(m_i\), and let
\[
P_k=f^{[n-k]}\qquad(0\le k\le n),
\]
where \(f^{[s]}\) is the Hasse derivative. Then \(\deg P_k=k\), its leading coefficient is \(\binom nk\), \(P_0=1\), and
\[
P_{k+1}'=(n-k)P_k. \tag{1}
\]
For \(1\le k\le\delta=n-\max m_i\), the zero-cover condition \(Y_k=0\) is exactly the existence of a label \(i_k\) such that
\[
P_k(a_{i_k})=0. \tag{2}
\]
The first label is not a choice: \(P_1(X)=n(X-c)\), where \(c=n^{-1}\sum_i m_i a_i\), so \(i_1\) is the unique root label at the weighted centroid.

## 2. Exact run-length lemma

Suppose a fixed label \(i\) is assigned to every index in an interval
\[
u,u+1,\ldots,v,\qquad 1\le u\le v\le\delta.
\]
Put \(L=v-u+1\). Iterating (1) gives, for \(0\le j<L\),
\[
P_v^{(j)}(a_i)
 =\left(\prod_{h=1}^{j}(n-v+h)\right)P_{v-j}(a_i)=0.
\]
All factors are nonzero in characteristic zero. Hence
\[
\boxed{(X-a_i)^L\mid P_v(X).} \tag{3}
\]
In particular \(L\le v\). This is an exact multiplicity statement, not a valuation estimate.

For an initial run \(i_1=\cdots=i_s\), the common label must be the centroid \(c\). Equation (3), together with \(\deg P_s=s\) and its leading coefficient, gives the stronger identity
\[
\boxed{P_s(X)=\binom ns(X-c)^s.} \tag{4}
\]
Differentiating (4) repeatedly gives \(P_j(X)=\binom nj(X-c)^j\) for \(0\le j\le s\). Equivalently, the coefficients of \((X-c)^{n-1},\ldots,(X-c)^{n-s}\) in \(f\) vanish. Newton's identities then give vanishing of the first \(s\) centered power sums. Thus the first-switch/moment regime is precisely the long *initial* run case of this invariant.

The lemma applies to every run, not just the initial one. It says what a long run would buy: a high-multiplicity root of one of the intermediate derivative polynomials. It does not say that a long run exists.

## 3. A sharp coarse model with no long run

Fix a prime \(p\), an exponent \(e\ge1\) with \(q=p^e\ge5\), and an integer \(\ell\ge2\) with \(p\nmid\ell\). Let \(n=\ell q\), so \(q\) is the exact \(p\)-power dividing \(n\), and assume also that \(q\) is the largest prime-power divisor of \(n\). This last condition is compatible with the setup: take \(\ell=2\) for odd \(p\), or \(\ell=3\) for \(p=2\) (then \(q\ge8\)). Put
\[
M=(\ell-1)q,\qquad \delta=q.
\]
Consider the following root/multiplicity data:
- \(a_0=0\), with multiplicity \(M\);
- \(q\) further simple roots \(b_1,\ldots,b_q\), with \(\sum_j b_j=0\).

For the complex geometry, choose \(b_1,b_2,b_3\) as the vertices of a large triangle centred at zero, and choose \(b_4,\ldots,b_q\) as the vertices of a sufficiently small regular \((q-3)\)-gon centred at zero (for \(q-3=2\), use an antipodal pair). All the latter points and \(a_0\) are strictly inside the triangle. Thus there are exactly three displayed boundary labels, all assigned witness labels below are interior, and the weighted centroid is \(a_0=0\).

At a place above \(p\), use the following *abstract residue-block profile*:
\[
C_0=\{a_0\},\quad \mathrm{mass}(C_0)=M;
\qquad
C_1=\{b_1,\ldots,b_q\},\quad \mathrm{mass}(C_1)=q.
\]
Both block masses are divisible by \(q\). Give the two blocks distinct residues, so their mutual distance is the root diameter. This is the extremal two-block mass pattern left open by the p-adic lower bound when \(\delta=q\). This residue partition is stipulated as abstract data; no claim is made here that the chosen archimedean point configuration has been realized by algebraic numbers with this p-adic reduction.

Now assign the \(\delta=q\) high-derivative indices as follows:
\[
i_1=0,\qquad
(i_2,\ldots,i_q)=(b_4,b_5,\ldots,b_q,b_4,b_5).
\tag{5}
\]
There are \(q-1=(q-3)+2\) entries after \(i_1\). Every run in this word has length one. The witness set meets both p-adic blocks, so it has the full two-block diameter and satisfies the all-anchor diameter condition at this coarse level. No boundary root is assigned.

The witness counts are
\[
\kappa_0=1,\quad
\kappa_{b_4}=\kappa_{b_5}=2,\quad
\kappa_{b_j}=1\ (j\ge6),\quad
\kappa_{b_1}=\kappa_{b_2}=\kappa_{b_3}=0.
\]
They sum to \(\delta=q\). They also satisfy every all-label Pascal budget
\[
m_i+m_j+\kappa_i+\kappa_j\le n\qquad(i\ne j):
\]
for the pair \((a_0,b_j)\), the left side is at most \(M+1+1+2=M+4\le M+q=n\); for two simple labels it is at most \(1+1+2+2=6\le n\).

Therefore the following data coexist exactly:
1. the maximum multiplicity is \(M=n-q\), and the centroid is that maximum-multiplicity root;
2. there are three boundary labels and all assigned high-order witnesses are interior;
3. the largest-prime-power cluster profile has two blocks of masses \(M\) and \(q\);
4. the selected witness set meets both blocks and has the full p-adic diameter;
5. the all-root Pascal allocation inequalities hold for every pair;
6. the length-\(q\) witness word has maximum run length one.

This is only an allocation/geometry/cluster model. It does **not** assert (2), i.e. it does not impose the exact equations \(P_k(a_{i_k})=0\), and it is not a CA counterexample. The construction proves that the listed coarse constraints cannot force a repeated-label run, even in the boundary case \(\delta=q\). The residue block of mass \(q\) can consist of \(q\) distinct original labels; its characteristic-\(p\) coalescence is not a characteristic-zero multiple root at any one label.

## 4. Consequence for the proposed synthesis

The tensor recurrence controls the zero sequence \(Y_k\), but its state dimension and generic observability rank grow rapidly with \(r\); the branch's generic-rank audit rules out a uniform polynomial-in-\(r\) compression based only on the unrestricted tensor system. The all-label Pascal theorem controls the counts \(\kappa_i\), but the model above shows that these counts do not force long consecutive runs. The p-adic cluster theorem controls *total block masses*, and the all-anchor recurrence makes the witness set meet the root diameter, but neither identifies one exact label that witnesses a long interval. The marked local-factor lemma also needs actual witness incidence in the relevant factor; block mass alone does not supply that incidence.

So the following tempting inference is invalid:
\[
\text{\(q\)-divisible residue block}
+\text{all-label Pascal budgets}
+\text{full witness diameter}
\quad\Longrightarrow\quad
\text{one label witnesses \(q\) consecutive indices}.
\]
The construction in §3 is an exact countermodel to that inference.

A viable next step must retain the exact lift-level equations when witness labels move *within* one p-adic block. In particular, it must compare \(P_k(a_i)=0\) at different labels \(a_i\) in the same block, rather than replacing the block by a single root of total multiplicity \(q\). A cluster-level divided-difference/Hensel invariant that couples the actual labels across consecutive \(k\) would address the gap; another count-only allocation inequality will not.

**Scope:** no unrestricted proof, degree-\(n\) exclusion, or characteristic-zero counterexample is claimed.