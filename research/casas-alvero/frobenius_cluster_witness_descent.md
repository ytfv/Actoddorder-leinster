# Frobenius cluster quotient and marked-witness descent

**Status (29 December 2026): synthesis and strategy audit, not a novelty claim.** The Frobenius quotient descent is already recorded in [unbounded_root_count_quotient_and_load_bounds.md](unbounded_root_count_quotient_and_load_bounds.md), and the stronger all-index normalized Appell-witness sequence is already recorded in [frobenius_contraction_marked_witnesses.md](frobenius_contraction_marked_witnesses.md). The exact characteristic-zero lift then closes the entire range \(q\le\delta<2q\) in [critical_witness_coefficient_lift.md](critical_witness_coefficient_lift.md), including the exceptional quotient congruence \(N\equiv1\pmod p\). The genuinely additional combinatorial calculation in this note is the exact valuation of every binary descent word in the endpoint model \(\delta=q\); since that endpoint is already excluded by the lift theorem, this calculation is a limitation of the binary-only strategy, not progress on the remaining \(\delta\ge2q\) range.

## 1. The quotient theorem

Let \(f\in\mathbb C[X]\) be a hypothetical nontrivial monic Casas–Alvero polynomial of degree \(n\), with distinct roots \(a_i\) and multiplicities \(m_i\). Put
\[
M=\max_i m_i,\qquad \delta=n-M.
\]
Equivalently, choose one root witness for each high derivative \(f^{[n-k]}\), \(1\le k\le\delta\); this is exactly the zero-cover condition \(Y_k=0\).

Fix any prime power
\[
q=p^a\parallel n,\qquad N=n/q,
\]
so \(p\nmid N\). Then the following statements hold.

**Frobenius quotient theorem.** After algebraizing the finite root/witness incidence system and choosing any place above \(p\), there is an affine normalization with all roots integral and at least two distinct root residues. In that normalization:

1. The reduced polynomial has the form
   \[
   \bar f(X)=S_p(X)^q
   \]
   for a monic polynomial \(S_p\in\overline{\mathbb F}_p[X]\) of degree \(N\) with at least two distinct roots.

2. If \(c\) is a residue class of original roots and
   \[
   W_c=\sum_{\bar a_i=c}m_i,
   \]
   then \(q\mid W_c\), and the multiplicity of \(c\) as a root of \(S_p\) is \(W_c/q\).

3. The quotient \(S_p\) is itself a nontrivial Hasse–Casas–Alvero polynomial in characteristic \(p\). Writing
   \[
   M_p=\max_c(W_c/q),\qquad \delta_p=N-M_p,
   \]
   one has
   \[
   \boxed{\delta\ge q\delta_p.}\tag{1}
   \]

4. This is a marked-witness descent, not just a statement about root multiplicities. For every \(1\le\ell\le N-1\), every original root label \(a_i\) which witnesses \(f^{[n-q\ell]}\) reduces to a root of
   \[
   S_p^{[N-\ell]}.
   \tag{2}
   \]
   Such an original witness always exists: it comes from the zero-cover if \(q\ell\le\delta\), and is automatic at a maximum-multiplicity root if \(q\ell>\delta\). In particular, all possible original witnesses for derivative order \(n-q\) lie in the single residue class of the centroid of \(S_p\).

The first consequence of (1) is the familiar lower bound \(\delta\ge q\), since \(S_p\) has at least two roots. The additional content is the induced characteristic-\(p\) Casas–Alvero system and the location of every marked witness at every divisible index.

## 2. Proof of the Frobenius reduction

### Algebraization and normalization

Fix the multiplicity list and choose a witness \(w_j\) for each Hasse derivative order \(j=1,\ldots,n-1\). For \(j=n-k\) with \(k\le\delta\), use the zero-cover witness. For \(j<M\), the maximum-multiplicity root is an automatic witness. Thus the full finite incidence system can be written using polynomial equations over \(\mathbb Q\), with one auxiliary inverse enforcing that the distinct root labels remain distinct.

Because the given complex configuration is a point of this system, its ideal is proper. The weak Nullstellensatz supplies an algebraic point, so we may assume all roots and witnesses lie in a number field \(L\). Embed \(L\) into \(\overline{\mathbb Q}_p\).

Choose a root \(a_1\) and a root difference \(D=a_s-a_t\) of maximal \(p\)-adic absolute value. Set
\[
\widetilde a_i=(a_i-a_1)/D,\qquad
\widetilde w_j=(w_j-a_1)/D,\qquad
\widetilde f(X)=D^{-n}f(a_1+DX).
\]
All roots and witnesses are integral, \(\widetilde a_1=0\), and at least two root labels have distinct residues: one root difference has absolute value \(1\). The normalization is affine, so it preserves all root/witness incidences.

### Integral binomial-normalized coefficients

Write
\[
\widetilde f(X)=\sum_{j=0}^{n}\binom nj b_jX^{n-j},\qquad b_0=1.
\]
For each \(1\le j<n\), the witness equation for Hasse order \(n-j\) is
\[
0=\widetilde f^{[n-j]}(\widetilde w_j)
 =\binom nj\sum_{i=0}^{j}\binom ji b_i\widetilde w_j^{\,j-i}.
\]
The scalar \(\binom nj\) is nonzero in characteristic zero. Therefore
\[
b_j=-\sum_{i=0}^{j-1}\binom ji b_i\widetilde w_j^{\,j-i}.
\tag{3}
\]
Induction gives \(b_j\) integral for \(0\le j<n\), since the witnesses are integral. Also \(b_n=\widetilde f(0)=0\), because the anchor is a root.

Now \(q\mid n\). Lucas's theorem gives
\[
p\mid\binom nj\qquad\text{whenever }q\nmid j.
\]
Consequently every coefficient of \(\widetilde f\) whose exponent is not divisible by \(q\) vanishes modulo the maximal ideal. Hence
\[
\overline{\widetilde f}(X)=R(X^q)
\]
for some monic \(R\) of degree \(N\). The residue field is algebraically closed, so every coefficient of \(R\) has a \(q\)-th root. Thus
\[
\overline{\widetilde f}(X)=S_p(X)^q
\]
for a monic \(S_p\) of degree \(N\).

The reduction of \(\widetilde f\) is also
\[
\overline{\widetilde f}(X)
 =\prod_i(X-\overline{\widetilde a_i})^{m_i}.
\]
Its distinct root set has at least two elements by the maximal-diameter normalization. Comparing root multiplicities in this factorization and in \(S_p^q\) proves that every residue-class weight \(W_c\) is divisible by \(q\), and that its quotient \(W_c/q\) is the multiplicity of \(c\) in \(S_p\). In particular \(S_p\) has at least two distinct roots.

### Transfer of the derivative witnesses

For every \(1\le\ell\le N-1\), choose a root witness \(w_{q\ell}\) of both \(f\) and \(f^{[n-q\ell]}\). Such a witness exists from the zero-cover when \(q\ell\le\delta\); when \(q\ell>\delta\), the derivative order \(n-q\ell\) is below \(M\), so a maximum-multiplicity root is an automatic witness. Its normalized residue \(\bar w_{q\ell}\) is a root of \(S_p\), since
\[
0=\overline{\widetilde f(\widetilde w_{q\ell})}
  =S_p(\bar w_{q\ell})^q.
\]
Since \(n-q\ell=q(N-\ell)\), reducing the Hasse derivative equation gives
\[
0=\overline{\widetilde f^{[q(N-\ell)]}(\widetilde w_{q\ell})}
  =(S_p^{[N-\ell]}(\bar w_{q\ell}))^q.
\]
Here we used the exact Frobenius identity
\[
(S^q)^{[qj]}=(S^{[j]})^q,
\]
which follows by writing \(S(X+T)=\sum_j S^{[j]}(X)T^j\) and using
\[
S(X+T)^q=\sum_j (S^{[j]}(X))^qT^{qj}
\]
in characteristic \(p\). Thus every possible original witness for this order reduces to a common root of \(S_p\) and \(S_p^{[N-\ell]}\). This proves that \(S_p\) is a Hasse–Casas–Alvero polynomial for every proper derivative order.

For \(1\le\ell\le\delta_p=N-M_p\), the index \(q\ell\) is also in the high-order range because
\[
q\delta_p=n-qM_p\le n-M=\delta;
\]
the inequality \(qM_p\ge M\) holds because the residue class containing a maximum-multiplicity original root has total weight at least \(M\). This gives (1).

Finally, \(p\nmid N\), so \(S_p^{[N-1]}\) is a nonzero linear polynomial. Its unique root is the weighted centroid of the roots of \(S_p\). The \(\ell=1\) case of the witness transfer shows that every original witness for \(f^{[n-q]}\) reduces to this one quotient root. This proves the marked statement.

## 3. A sharpened split and the exceptional branch

The quotient theorem gives a stronger lower bound in most congruence classes.

**Corollary.** If
\[
N=n/p^{v_p(n)}\not\equiv1\pmod p,
\]
then
\[
\boxed{\delta\ge2p^{v_p(n)}.}\tag{4}
\]

Indeed, if \(\delta_p=1\), then \(S_p\) has exactly two roots \(u\ne v\), with multiplicities \(N-1\) and \(1\). Its unique derivative-\((N-1)\) root is
\[
c=\frac{(N-1)u+v}{N}.
\]
Because \(S_p\) is Hasse–Casas–Alvero, this centroid must equal one of its roots. It cannot equal \(u\), since \(c-u=(v-u)/N\ne0\). Equality \(c=v\) forces \(N\equiv1\pmod p\). Thus, when \(N\not\equiv1\pmod p\), one has \(\delta_p\ge2\), and (4) follows from (1).

There is a useful converse description of the only way the estimate can remain below \(2q\):

**Rigid two-cluster alternative.** If \(\delta<2q\), then \(\delta_p=1\), necessarily \(N\equiv1\pmod p\), and, after an affine change of residue coordinate,
\[
\overline{\widetilde f}(X)=X^q(X-1)^{q(N-1)}
\]
(up to interchanging the two displayed roots). The quotient root of multiplicity \(1\) is the centroid of \(S_p\), and every original witness for derivative order \(n-q\) lies in its residue class.

This is a restriction on the residue partition, not yet a contradiction in characteristic zero.

### Exact obstruction to an unconditional \(\delta_p\ge2\) claim

The exceptional case is genuine. If \(N\equiv1\pmod p\), then
\[
S(X)=X(X-1)^{N-1}\in\overline{\mathbb F}_p[X]
\]
is a nontrivial Hasse–Casas–Alvero polynomial of deficiency \(1\). For orders \(1,\ldots,N-2\), the root \(1\) persists because its multiplicity is \(N-1\). The order-\((N-1)\) Hasse derivative is \(NX-(N-1)\), whose unique root is \(0\) when \(N\equiv1\pmod p\). Thus all proper Hasse derivatives have a common root with \(S\).

The smallest instance is \(p=2,N=3\):
\[
S(X)=X(X+1)^2=X^3+X,\quad
S^{[1]}(X)=X^2+1,\quad S^{[2]}(X)=X.
\]
This exact example defeats the tempting but false step “every nontrivial characteristic-\(p\) quotient has deficiency at least \(2\).” The correct argument must retain the exceptional \(N\equiv1\pmod p\), deficiency-one branch.

### Exact obstruction to a residue-only two-point witness argument

The rigid two-cluster alternative still does not by itself contradict the original witness equations. In fact, its first-residue Appell data can satisfy every required marked-root condition through the entire interval \(1\le k<2q\).

Assume \(N\equiv1\pmod p\), and use the residue model
\[
\bar f(X)=X^{q(N-1)}(X-1)^q
        =X^n-X^{n-q}.
\]
In the binomial-normalized expansion
\[
f(X)=\sum_{i=0}^n\binom ni b_iX^{n-i},
\]
the residue conditions are consistent with
\[
\bar b_0=1,\qquad \bar b_q=-1,\qquad
\bar b_i=0\quad(i\ne0,q).
\]
Indeed, Lucas gives \(\binom nq\equiv N\equiv1\pmod p\). Define the normalized derivative polynomials
\[
\Phi_k(X)=\sum_{i=0}^k\binom ki\bar b_iX^{k-i}.
\]
For this exact coefficient model,
\[
\Phi_k(X)=
\begin{cases}
X^k,&1\le k<q,\\[2mm]
X^q-1,&k=q,\\[2mm]
X^{k-q}\bigl(X^q-\binom{k}{q}\bigr),&q<k<2q.
\end{cases}
\]
Thus every \(\Phi_k\), \(1\le k<2q\), has a root in the two residue classes \(\{0,1\}\): use \(0\) for \(k\ne q\) and \(1\) for \(k=q\). These are exactly the residue classes of the roots of \(\bar f\). Hence the two-cluster partition plus the full list of first-residue normalized derivative-root conditions does not force a contradiction.

This is not a characteristic-zero CA example. Its natural characteristic-zero lift is the two-term polynomial
\[
f_0(X)=X^n-\binom nq X^{n-q}.
\]
At the critical index \(k=q\), its normalized derivative is \(X^q-1\), whereas its nonzero roots satisfy
\[
X^q=\binom nq.
\]
A common nonzero root would force \(\binom nq=1\), impossible for \(1\le q<n\); zero is not a root of that normalized derivative. So \(f_0\) misses exactly the critical derivative condition, even though its reduction and all the residue-level endpoint conditions above fit the rigid two-cluster pattern.

This exact near-miss is the residue-level form of the descent-word obstruction in [two_cluster_marked_descent_obstruction.md](two_cluster_marked_descent_obstruction.md): for \(T=\{q\}\), \(\beta_n(T)=\binom nq-1\), which need only be divisible by \(p\), not by \(p^a\). It forces the next step to use more than the residue field: it must detect the higher \(p\)-adic precision of the critical coefficient \(\binom nq\), or couple it to another prime/another lift equation. A proof based only on the two residue classes and the reduced Appell root cover cannot close the exceptional case.

**Characteristic-zero lift resolution of this first layer.** The stronger [critical-witness coefficient-lift theorem](critical_witness_coefficient_lift.md) performs exactly the needed higher-precision comparison: when \(q\le\delta<2q\), it compares the root equation and the order-\((n-q)\) Hasse equation at the *same* marked witness. The resulting valuation contradiction proves \(\delta\ge2q\) for the original characteristic-zero configuration. Thus the residue model above is a genuine obstruction to residue-only arguments, but it does not lift to a characteristic-zero CA configuration in this deficiency range.

### Exact valuation of every binary word when \(\delta=q\)

The obstruction is not confined to \(T=\{q\}\). Suppose
\[
q=p^a,\qquad n=qN,\qquad p\nmid N,\qquad N\equiv1\pmod p,
\]
and let \(T\subseteq\{1,\ldots,q\}\) be **any** set containing \(q\). Then
\[
\boxed{v_p(\beta_{qN}(T))=v_p(N-1).}\tag{7}
\]
In particular, for \(N=1+p\), the valuation is exactly \(1\), independently of \(a\) and independently of every other binary witness choice in \(T\). This is the full binary-word obstruction in the endpoint case \(\delta=q\), not just the one-marker example.

Here is an exact proof. Put \(U=T\setminus\{q\}\subseteq\{1,\ldots,q-1\}\). For a permutation \(\sigma\in S_q\) with descent set exactly \(U\), write \(r=\sigma(q)\) for its last value. Choose the set of \(q\) values \(A=\{a_1<\cdots<a_q\}\) appearing in the first \(q\) positions of a permutation of \(\{1,\ldots,qN\}\), and arrange them in the relative order \(\sigma\). The remaining values have to appear in increasing order, since there are no descents after position \(q\). The required descent at position \(q\) occurs exactly when \(a_r\) exceeds the smallest value outside \(A\). Among the \(\binom{qN}{q}\) choices of \(A\), the ones for which \(a_r=r\) are precisely those containing \(1,\ldots,r\), of which there are \(\binom{qN-r}{q-r}\). Consequently
\[
\beta_{qN}(T)
=\sum_{\substack{\sigma\in S_q\\ \operatorname{Des}(\sigma)=U}}
\left(\binom{qN}{q}-\binom{qN-r}{q-r}\right),
\qquad r=\sigma(q).
\tag{8}
\]

Set \(s=v_p(N-1)\). For \(1\le r\le q\), put
\[
C=\binom{qN}{q},\qquad
P_r=\prod_{j=0}^{r-1}\frac{qN-j}{q-j}.
\]
The factorial identity
\[
\binom{qN-r}{q-r}=\frac{C}{P_r}
\]
is exact. The \(j=0\) factor of \(P_r\) is \(N\). For \(1\le j<q=p^a\),
\[
\frac{qN-j}{q-j}
=1+\frac{q(N-1)}{q-j},
\qquad
v_p(q-j)=v_p(j)\le a-1.
\]
Thus every correction term has valuation at least \(a+s-v_p(j)\ge s+1\). The same product calculation for \(C=P_q\) gives
\[
P_r\equiv C\equiv N\pmod{p^{s+1}}
\]
in \(\mathbb Z_p\). Since \(N\) is a unit,
\[
\binom{qN}{q}-\binom{qN-r}{q-r}
=C(1-P_r^{-1})
\equiv N(1-N^{-1})
=N-1
\pmod{p^{s+1}},
\]
uniformly for every \(1\le r\le q\).

Substituting this into (8) yields
\[
\beta_{qN}(T)\equiv (N-1)\beta_q(U)\pmod{p^{s+1}}.
\]
Finally, inclusion–exclusion for the exact descent set gives
\[
\beta_q(U)=
\sum_{V\subseteq U}(-1)^{|U|-|V|}
\frac{q!}{\alpha_1(V)!\cdots\alpha_{|V|+1}(V)!},
\]
where the \(\alpha_i(V)\) are the positive run lengths cut out by \(V\). If \(V\ne\varnothing\), there are at least two positive parts, each strictly less than \(q=p^a\); Kummer's digit-sum formula therefore makes this multinomial coefficient divisible by \(p\). Only \(V=\varnothing\) survives modulo \(p\), so
\[
\beta_q(U)\equiv(-1)^{|U|}\not\equiv0\pmod p.
\]
It follows that \(\beta_{qN}(T)\) is congruent to a \(p\)-adic unit times \(N-1\) modulo \(p^{s+1}\), proving (7).

**Interpretation.** In the extremal deficiency case \(\delta=q\), even the entire binary witness word only records the single valuation \(v_p(N-1)\). If \(N=1+p\), it can never force \(p^a\mid\beta_n(T)\) for \(a>1\). The next invariant must therefore retain nonbinary information: actual witness deviations within the two \(p\)-adic clusters, the suffix factors in the one-witness influence identity of [witness_multinomial_perturbation.md](witness_multinomial_perturbation.md), or higher-order lift equations. This exact result is a limitation of the proposed binary strategy, not a counterexample to the Casas–Alvero conjecture.

## 4. A cross-prime marked-witness condition

The quotient descent can be run separately for every prime power \(q_p=p^{v_p(n)}\parallel n\), using one fixed algebraic root/witness realization and then choosing a place above each prime.

For each \(p\), let \(\mathcal P_p\) be the partition of the original root labels by their residues, let \(S_p\) be the quotient polynomial above, and for \(1\le\ell\le N_p-1\) let
\[
\mathcal A_{p,\ell}
=\{i:\ S_p^{[N_p-\ell]}(\bar a_i)=0\},
\qquad N_p=n/q_p,
\]
where \(\bar a_i\) means the residue of label \(i\) in its \(p\)-adic normalization. The marked-witness theorem says that the exact original witness set
\[
\mathcal W_k=\{i:\ f^{[n-k]}(a_i)=0\}
\]
satisfies
\[
\mathcal W_{q_p\ell}\subseteq\mathcal A_{p,\ell}
\qquad(1\le\ell\le N_p-1).
\tag{5}
\]
The set \(\mathcal W_k\) is nonempty for every \(1\le k\le n-1\): use the zero-cover for \(k\le\delta\), and the maximum-multiplicity root for \(k>\delta\).

If \(1\le k\le n-1\) is divisible by two distinct prime powers \(q_p,q_s\), then
\[
\varnothing\ne\mathcal W_k
 \subseteq
 \mathcal A_{p,k/q_p}\cap\mathcal A_{s,k/q_s}.
\tag{6}
\]
In particular, the quotient-centroid residue classes for two primes must intersect the same actual witness set whenever the corresponding indices coincide. This is a genuine cross-prime restriction on marked labels, rather than an unmarked multiplicity-profile test.

### Exact vacuity of cross-prime intersections in the deficiency-one quotient

In the exceptional quotient branch \(N\equiv1\pmod p\), the condition (6) is actually vacuous at every common index coming from a *different* prime power.

The quotient is
\[
S_p(X)=X^{N-1}(X-1)=X^N-X^{N-1}.
\]
For \(1\le\ell\le N-1\),
\[
S_p^{[N-\ell]}(X)
=\binom N\ell X^\ell-\binom{N-1}{\ell-1}X^{\ell-1}.
\tag{6a}
\]
Write \(N=1+pA\). If \(p\nmid\ell\) and \(\ell\not\equiv1\pmod p\), Lucas's theorem makes both binomial coefficients in (6a) zero modulo \(p\), so the derivative is identically zero. If \(\ell=1+pB\), Lucas gives
\[
\binom N\ell\equiv\binom AB
\equiv\binom{N-1}{\ell-1}\pmod p.
\]
Thus in this case the derivative is either zero or a scalar multiple of
\[
X^{\ell-1}(X-1).
\]
For \(\ell\ge2\), both quotient roots \(0\) and \(1\) are roots of this polynomial.

Now let \(q_s=s^{v_s(n)}\) be a different exact prime-power divisor of \(n\). Then \(p\nmid q_s\) and \(q_s\ge2\). At a common index \(k=q_pq_s\le\delta\), the quotient order is \(\ell=q_s\), so the derivative root condition accepts **both** residue classes \(0,1\), or is identically zero. Consequently
\[
\mathcal A_{p,q_s}=\{\text{all original root labels}\}.
\]
The same is true with \(p,s\) interchanged whenever the corresponding quotient is also deficiency one. Hence the cross-prime intersection (6) supplies no restriction at all in the simultaneous deficiency-one branch. This is an exact obstruction to trying to close that branch by intersecting only the first-level quotient derivative root sets; higher lift information or a quotient of deficiency at least two is necessary.

The condition is not automatically contradictory: if \(q_pq_s>n-1\), there is no common divisible index, and even when there is one, the quotient derivative root sets may intersect. The most useful portion for the original zero-cover gap is the subrange \(k\le\delta\). A complete proof would need to show that the intersections in (6), across enough common indices, are incompatible with the characteristic-zero witness equations.

## 5. How this interacts with the existing tensor and Pascal bounds

- The tensor recurrence remains an upper bound on \(\delta\) in terms of the number of interior root labels. It does not become uniform after this quotient: \(S_p\) has at most the original number of residue classes, and the generic observability rank lower bound \(2^{t-2}\) in the existing audit rules out a generic polynomial-in-\(t\) rank-compression shortcut.
- The all-root Pascal inequality
  \[
  m_i+m_j+\kappa_i+\kappa_j\le n
  \]
  applies to actual original labels. Equation (5) tells us which residue classes may contain witnesses, but one quotient class may contain several original labels. It is therefore invalid to insert the entire cluster weight \(q_p\,\mathrm{mult}_{S_p}(c)\) as though it were the multiplicity of one original label in the Pascal inequality. A new cluster-level interpolation inequality would be needed.
- The deeper radius thresholds in padic_cluster_depths.md can be used to refine the residue partitions into nested disks. The present theorem uses only the first residue partition; it does not claim that the marked witnesses coincide exactly or that positive finite cluster depths imply equality.

The arithmetic Lucas step is covered by the existing kernel-checked divisibility lemma dvd_choose_of_not_dvd_pow in ModularSupport.lean. The existing expand_contract_of_hasse_roots theorem formalizes the corresponding Frobenius-support statement for characteristic-\(p\) Hasse–Casas–Alvero polynomials. The number-field specialization, the quotient witness transfer, and the cross-prime intersection statement have not been formalized in Lean here; no CI run or new Lean theorem is claimed.

## 6. Exact remaining gap

This descent adds a uniform, all-degree object to the research program: for every \(p^{v_p(n)}\parallel n\), a smaller nontrivial characteristic-\(p\) Casas–Alvero quotient equipped with the images of the original marked witnesses. It improves the deficiency lower bound to \(2q_p\) unless the complementary factor \(n/q_p\) is \(1\) modulo \(p\), and identifies the precise rigid residue pattern whenever \(\delta<2q_p\).

It does **not** prove \(\delta<q_{\max}\), nor does it force one \(Y_k\ne0\). In combination with [critical_witness_coefficient_lift.md](critical_witness_coefficient_lift.md), it rules out the entire first layer \(q_p\le\delta<2q_p\) for every exact prime-power divisor \(q_p\parallel n\), including the exceptional congruence \(N_p\equiv1\pmod p\). The remaining p-adic cases have \(\delta\ge2q_p\) for every such prime power. The next target is to combine (5)–(6), for several primes and several divisible indices, with lift-level equations and all-root witness budgets, without replacing residue-class weights by individual root multiplicities. No unrestricted proof or characteristic-zero counterexample is claimed.
