# Finite-prime control of the coset action of H under full rational commensuration

This adds a representation-free structural consequence using the kernel theorem b0887e6c. Work projectively as in that note. Suppose \(H\le G=PSL_2(\mathbb Q)\) is a hypothetical NIU Springer image, and \(\Lambda=H\cap\Gamma\), \(\Gamma=PSL_2(\mathbb Z)\), is infinite and commensurated by all G. Congruence density will follow from these hypotheses. Use
\[
 C=G//\Lambda,\quad U=\overline\Lambda,\quad q:C\to A=\prod_p'G_p,\quad N=\ker q,\quad K=\prod_pK_p
\]
with \(G_p=PSL_2(\mathbb Q_p)\), \(K_p=PSL_2(\mathbb Z_p)\). The previous note proves N compactly generated. Set
\[
 D=\overline H^C,\qquad P=N\cap U.
\]

## 1. An open almost-adelic subgroup

Since \(\Lambda\subset H\), D contains U and is open. Since \(q^{-1}(K)\) is open and \(H\cap q^{-1}(K)=\Lambda\), one has
\[
 D\cap q^{-1}(K)=U,\qquad D\cap N=P.
\]
Here the equalities follow from density of H in D and intersection with an open subgroup. In particular P is compact open in N and normal in D.

In fact \(q(D)\) contains \(K'=q(U)\), compact open of finite index in K. For every p, \(q(D)\cap G_p\) contains a small principal congruence group \(K_{p,r}\), and all its conjugates by the unbounded p-images of H (conjugation in the ambient product preserves pure local support). This subgroup equals \(G_p\): take an unbounded sequence of p-images \(h_n=k_n\operatorname{diag}(p^{m_n},p^{-m_n})l_n\) with \(m_n\to\infty\), \(k_n,l_n\in K_p\), and pass to a subsequence with \(k_n\to k\). The principal congruence group is normal in \(K_p\), and \(h_nK_{p,r}h_n^{-1}\) contains \(k_n F(p^{r-2m_n}\mathbb Z_p) k_n^{-1}\) (with \(F\) the lower root subgroup). The local intersection is open and hence closed; taking limits it contains \(k F(\mathbb Q_p)k^{-1}\). It also contains \(K_{p,r}\); conjugating by \(k^{-1}\) reduces to a subgroup containing all F and a small upper root. Elementary Weyl and root conjugation then generate all \(G_p\). Since q(D) contains K' and every local factor, it is A: K' contains the full compact product over all but finitely many places.

This surjectivity together with \(D\cap q^{-1}(K)=U\) implies \(q(U)=K\). Thus congruence density of \(\Lambda\) is automatic in the full-commensurator case.

Consequently \(C=ND\) and \(D/P\cong A\) topologically. The map \(q|_D\) is proper (quotient by a compact kernel). Also \(G\cap D=H\): for \(g\in G\cap D\), density of H and openness of U give an \(h\in H\cap gU\), hence \(g^{-1}h\in G\cap U=\Lambda\), so g belongs to H. Thus
\[
 G/H\cong C/D\cong N/P
\]
as discrete homogeneous spaces. The first bijection uses dense G and open D; the second uses C=ND.

## 2. Finite-prime action theorem

**Proposition.** There is a finite set S of rational primes such that the conjugation action of \(D/P=A\) on the permutation group of \(N/P\), taken modulo the image of P, factors through \(\prod_{p\in S}G_p\).

**Proof.** Fix a compact symmetric generating set of N and enlarge it to a compact bi-P-invariant generating set T containing P. Since P is open, T is a finite union of double cosets. Form the connected locally finite Cayley–Abels graph X with vertices N/P, joining \(nP\) to \(ntP\) for \(t\in T\). Let d be a finite upper bound on degrees.

D acts continuously on X **as a set** by conjugation on N and fixes the basepoint P. Write \(\rho:D\to\operatorname{Sym}(X)\) for this action; under the identification with C/D it is just the left action of D. Let \(D_0\) be the subgroup stabilizing the finite neighbor set at P. It is open in D and contains P (because T is bi-P-invariant). Any element of \(D_0\) preserves the adjacency relation everywhere, by the automorphism action on N, so
\[
 \rho(D_0)\le\operatorname{Aut}(X)_P.
\]
The latter is profinite: its action on finite-radius balls embeds it in the inverse limit of the finite rooted-ball automorphism groups. Those finite groups have orders with prime divisors at most d (use the level filtration by permutations of at most d adjacent vertices). Call such a profinite group pro-\(\pi\), where \(\pi\) is the finite set of primes \(\le d\).

The image \(\rho(P)\) is compact and is normal in \(\rho(D)\) because P is normal in D. It is contained in \(\rho(D_0)\) and stays normal in the profinite closure of that group. Therefore the quotient of that closure by \(\rho(P)\) is still pro-\(\pi\).

The open subgroup \(D_0/P\) of A contains \(K_p\) for all but finitely many p. For every such p with \(p>\max(d,5)\), the continuous homomorphism of \(K_p\) into this pro-\(\pi\) quotient is trivial: its first congruence kernel is pro-p, so has trivial image, and its remaining finite simple quotient \(PSL_2(\mathbb F_p)\) cannot inject into a pro-\(\pi\) group (its order is divisible by p). Thus \(K_p\) acts trivially modulo \(\rho(P)\).

Formally, the map
\[
 A=D/P\longrightarrow
 N_{\operatorname{Sym}(X)}(\rho(P))/\rho(P)
\]
is defined because \(\rho(D)\) normalizes \(\rho(P)\). Its kernel is closed normal: its preimage in D is \(\rho^{-1}(\rho(P))\), closed by compactness of \(\rho(P)\). The kernel contains \(K_p\) for all but finitely many p, hence contains the whole \(G_p\) there by abstract simplicity. Their finite-support product is dense in the restricted product over those places, so closedness of the kernel gives the claimed factorization. \(\square\)

The use of a *single compactly generated* N and bounded-degree graph is essential. This does not assert a compact D-invariant generating set of N, which would be much stronger.

## 3. The finite-prime truncation of H is commensurated by all rational matrices

Define
\[
 H_S=\{h\in H: h_p\in K_p\text{ for all }p\in S\}.
\]
Its action on X has relatively compact image. Indeed for any such h, the vector of its S-coordinates lies in the compact subgroup \(K_S^0=(\prod_{p\in S}K_p)\times\{1\}_{p\notin S}\) of A. Properness of \(q|_D\) makes \(q^{-1}(K_S^0)\cap D\) compact. By the factorization, the permutation \(\rho(h)\) differs from the permutation of a lift in that compact group by an element of the compact group \(\rho(P)\). Hence its entire image is contained in a compact set of permutations. In particular every \(H_S\)-orbit on X (and thus on \(G/H\)) is finite.

For each \(g\in G\), finiteness of the orbit of \(gH\) gives
\[
 [H_S:H_S\cap gHg^{-1}]<\infty .
\]
Intersect the subgroup on the right further with the condition \(h_p\in gK_pg^{-1}\) for p in S. This condition has finite index in \(H_S\), since the intersections of the compact open groups \(K_p,gK_pg^{-1}\) have finite index in \(K_p\). The resulting subgroup is exactly \(H_S\cap gH_Sg^{-1}\). It has finite index in \(H_S\), and applying the same result to \(g^{-1}\) proves finite index on the other side. Thus
\[
 \boxed{\operatorname{Comm}_G(H_S)=G.}
\]

S cannot be empty. Otherwise H itself would be commensurated in G, so every finite-index intersection with its conjugate would equal H (no nontrivial finite quotients); H would be normal in the simple group G, contradicting properness/NIU.

Since H is dense in D and the subgroup preimage of \(\prod_{p\in S}K_p\times\prod_{p\notin S}'G_p\) is open, its intersection with H is dense in that preimage. Consequently H_S has dense local projections at every prime outside S, and compact projections inside S. This is a full-rational-commensuration condition on a larger subgroup than the original integral \(\Lambda\).

**Limitation.** No theorem located excludes such H_S when S is nonempty. In particular this argument does not assert that H_S is integral or discrete in the real group; it may have denominators at all complementary primes. Nor does it bound the size of S uniformly as H varies. It reduces the possible failure of global rational commensuration of H to a finite set of primes, under the stated full-commensurator and local unboundedness assumptions. No solution to NIU is claimed.
