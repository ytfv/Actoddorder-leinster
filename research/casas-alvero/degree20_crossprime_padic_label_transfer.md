# The labelled-root bridge for the degree-20 cross-prime sieve

**Purpose.** Isolate the exact algebraic statement needed to pass from one hypothetical characteristic-zero CA polynomial to the five residue models used by the cross-prime witness sieve. This note is a proof audit and a formalisation target; it is not a claim that the \(p\)-adic transfer has already been proved in Lean.

## 1. The characteristic-zero incidence point

Fix the multiplicity profile
\[
(m_C,m_A,m_B,m_D,m_E,m_F)=(1,1,2,5,5,6).
\]
Write the six distinct roots of a hypothetical monic degree-20 counterexample as
\[
\alpha_C,\alpha_A,\alpha_B,\alpha_D,\alpha_E,\alpha_F.
\]
The Hasse derivative of order 19 is the nonconstant linear polynomial
\[
f^{[19]}(X)=20X+a_{19},
\]
so its unique root is the weighted centroid. The fact that this centroid root is simple uses the \(p=19\) input in the three-prime profile reduction; it does not follow merely from the existence of two simple parts in the multiplicity profile. In the \(p=19\) integral model, after moving a maximum-multiplicity root to zero, the reduction is
\[
\overline f(X)=X^{19}(X-\bar c),\qquad \bar c\ne0,
\]
where \(c\) is the characteristic-zero centroid. The residue block containing the labelled centroid therefore has total multiplicity exactly one, so the original centroid root itself has multiplicity one. Label it \(C\), and label the other simple root \(A\). In particular, fix \(i_{19}=C\). For each \(1\le k\le18\), choose one original root label \(i_k\) for which
\[
f^{[k]}(\alpha_{i_k})=0.
\]
Here \(f^{[k]}(X)=[T^k]f(X+T)\) is the \(k\)-th Hasse derivative. Every label \(i_k\), including the distinguished \(i_{19}=C\), is selected once in characteristic zero and is not reselected when the polynomial is reduced at a prime.

The existence of an algebraic incidence point is justified as follows. For a fixed witness-label tuple \((i_1,\ldots,i_{19})\), form the equations
\[
f(X)=\prod_{i\in\{C,A,B,D,E,F\}}(X-\alpha_i)^{m_i},
\qquad f^{[k]}(\alpha_{i_k})=0\quad(1\le k\le19),
\]
together with an inverse-variable equation
\[
z\prod_{i<j}(\alpha_i-\alpha_j)-1=0.
\]
All equations have rational coefficients. A complex counterexample supplies a complex solution, so the ideal they generate in the polynomial ring over \(\mathbb Q\) is proper. Extension of scalars to \(\overline{\mathbb Q}\) remains proper; the weak Nullstellensatz then supplies a solution with all \(\alpha_i,z\) algebraic over \(\mathbb Q\). Thus the coordinates lie in a number field \(L\).

This step is why it is important to fix the witness labels before choosing a prime. There are finitely many possible tuples, but for the actual hypothetical counterexample one such tuple works simultaneously at every prime.

## 2. A separate integral model at each prime

Let \(p\) be one of \(2,3,5,17,19\). Choose a field embedding
\[
\iota_p:L\hookrightarrow\overline{\mathbb Q}_p
\]
and a finite extension \(K_p/\mathbb Q_p\) containing all image coordinates. Let \(|\cdot|_p\) be its non-archimedean absolute value. Since the six roots are distinct, the finite set
\[
\{|\iota_p(\alpha_i)-\iota_p(\alpha_j)|_p:i\ne j\}
\]
has a positive maximum. Choose a pair of labels \(a_p,b_p\) attaining it and put
\[
\lambda_p=\iota_p(\alpha_{b_p})-\iota_p(\alpha_{a_p}),\qquad
x_{i,p}=\frac{\iota_p(\alpha_i)-\iota_p(\alpha_{a_p})}{\lambda_p}.
\]
Then \(x_{a_p,p}=0\), \(x_{b_p,p}=1\), and
\[
|x_{i,p}|_p\le1
\]
for every label \(i\). Thus all six normalized roots are integral and at least two of their residues are distinct. The maximizing pair may depend on \(p\); this does not change any of the six original labels.

For comparison with residue tables that place the centroid label \(C\) at zero, make one further integral affine normalisation. Translate by \(-x_{C,p}\), so that \(C\) is at zero; all coordinates remain integral. Since at least two residue blocks occur, choose a label \(j_p\) whose translated residue is nonzero. The element \(x_{j_p,p}-x_{C,p}\) is then a unit. Divide every translated coordinate by this unit. The resulting coordinates are still integral, have \(C\) at zero, and have the chosen label \(j_p\) at one. The label \(j_p\) can depend on \(p\); no fixed characteristic-zero root is being silently assumed to be the normalising root at every prime. Any residue-profile enumeration using this normalisation must cover every possible choice of the block containing \(j_p\).

There is a second completeness point: the residue field of \(K_p\) can be a finite extension of \(\mathbb F_p\), not necessarily \(\mathbb F_p\) itself. The transfer lemma in the source TeX of Jandhyala's paper is stated over \(\overline{\mathbb F}_p\), so it does not impose a prime-field restriction. What must be checked is that the finite profile enumerations are exhaustive over this algebraic closure, not merely over \(\mathbb F_p\).

For the present labelled profile, the p=17 block-mass restriction can be justified directly from Lemma 2.1 and the binomial normal form; it is not an assumption about the residue field.

**Block-mass lemma.** Fix a prime \(p\) and one of the p-adic embeddings above. The residue blocks are the equivalence classes for
\[
\alpha_i\sim\alpha_j
\quad\Longleftrightarrow\quad
v_p(\alpha_i-\alpha_j)> \rho,
\qquad
\rho=\min_{i\ne j}v_p(\alpha_i-\alpha_j).
\]
Equivalently, after dividing all differences by a difference of least valuation, two roots are in the same block exactly when their normalized residues agree. This is an equivalence relation by the ultrametric inequality. Its classes are unchanged if we choose a different root as the origin and divide by a difference of the same least valuation.

Now fix any block \(B\), choose \(\alpha\in B\), translate \(\alpha\) to zero, and scale by a root difference of least valuation. Every root remains integral; the roots in \(B\) reduce to zero and roots outside \(B\) reduce to nonzero elements. Lemma 2.1 gives integral binomial-normal-form coefficients
\[
g(X)=\sum_{i=0}^{20}\binom{20}{i}b_iX^i,
\qquad b_i\in\mathcal O_{K_p}.
\]
If \(w_B=\sum_{i\in B}m_i\), then \(X^{w_B}\) is the exact power of \(X\) dividing the reduction \(\bar g\): the zero residue has multiplicity precisely \(w_B\). Thus the coefficient of \(X^{w_B}\) in \(\bar g\) is nonzero. But the coefficient of \(X^i\) is \(\binom{20}{i}\bar b_i\), so it vanishes whenever \(p\mid\binom{20}{i}\). Necessarily
\[
\binom{20}{w_B}\not\equiv0\pmod p.
\]
This argument is applied separately to each block; the p-adic affine normalisation may change, but the block itself and its original root labels do not.

For \(p=17\), Lucas' theorem therefore restricts every positive block mass to
\[
w_B\in\{1,2,3,17,18,19,20\}.
\]
An exact enumeration of all 203 set partitions of the six labelled multiplicities gives nine nontrivial partitions whose block masses all lie in this set. In every one of these nine, at most two non-centroid block masses are nonzero modulo 17. If there is one nonzero coefficient, the centroid equation is impossible because its block residue is nonzero. If the two coefficients are \(a,b\), distinct nonzero block residues \(x,y\) solve \(ax+by=0\) if and only if \(a+b\ne0\pmod{17}\): when this holds, normalize \(x=1\) and take \(y=-a/b\); when it fails, the equation forces \(x=y\). The zero-coefficient case imposes no further equation. Exactly three labelled partitions survive:
- \(\{C,B\}\) at residue 0 and \(\{A,D,E,F\}\) at residue 1, with block masses \(3,17\);
- \(\{C,D,E,F\}\) at residue 0, \(A\) at residue 15 and \(B\) at residue 1, with block masses \(17,1,2\);
- \(C\) at residue 0, \(A\) at residue 1 and \(\{B,D,E,F\}\) at residue 16, with block masses \(1,1,18\).

Thus all three p=17 configurations, including the rejected one, are forced to have coordinates in \(\mathbb F_{17}\); no additional extension-field configurations occur for this profile. The first two are the retained models, and the third is the centroid-compatible pattern excluded at Hasse order 18. The exact enumeration is independently reproduced by [degree20_p17_partition_audit.py](degree20_p17_partition_audit.py): it enumerates all 203 labelled partitions, checks the nine Lucas-admissible nontrivial partitions, classifies the centroid equation over an algebraic closure, and verifies the Hasse-witness sets in all three remaining models. The argument does not use a finite-field point search to rule out extension-field coordinates. This standard-library audit is run in the independent-audit workflow.

### Five-prime residue-partition census for this six-root profile

The same labelled partition audit now covers all five primes \(2,3,5,17,19\), not just \(17\). It enumerates all 203 set partitions of \((1,1,2,5,5,6)\). The following are conditional finite-field deductions from the transfer and integrality lemmas above; they are not a replacement for proving those lemmas in the present Lean development.

- **\(p=2\).** Here \(20=5\cdot4\), so Lemma 2.2 gives \(\bar f=U(X^4)\), with \(U\) Hasse-CA of degree \(5\). The block masses are multiples of \(4\). Exactly seven labelled partitions have this property: six give the two-root multiplicity profile \((2,3)\) for \(U\), while one gives \((1,4)\). For \(U=(X-a)^2(X-b)^3\), \(H^{[3]}U(a)=H^{[3]}U(b)=(a-b)^2\ne0\) in characteristic \(2\); reversing the multiplicities gives the same obstruction. Thus only the partition \(C,A,B\) in the zero block (mass \(4\)) and \(D,E,F\) in the other block (mass \(16\)) survives.
- **\(p=5\).** Here \(20=4\cdot5\), so \(U\) is Hasse-CA of degree \(4\), and block masses are multiples of \(5\). There are four labelled partitions: one quotient profile \((2,1,1)\), one \((2,2)\), and two \((1,3)\). The \((2,2)\) profile fails at Hasse order \(2\); each \((1,3)\) profile fails at order \(3\). In the remaining profile write \(U=X^2(X-a)(X-b)\), \(a,b\ne0\). Its order-\(2\) Hasse values at \(a,b\) are \(3a(a+b)\) and \(3b(a+b)\), so the CA condition forces \(a+b=0\). Frobenius \(x\mapsto x^5\) is bijective on the algebraic closure; after normalizing one simple-root residue to \(1\), the other is \(-1=4\). This gives the \(p=5\) model with \(C,A,B,F\) in the zero block and \(D,E\) at residues \(1,4\), up to swapping \(D,E\).
- **\(p=3\).** The binomial support restriction leaves 12 labelled partitions. Imposing the centroid equation over \(\overline{\mathbb F}_3\) leaves exactly three: the \((2,18)\) model, the \((9,1,10)\) model, and the \((11,9)\) model. The first two are Hasse-CA; the last has no order-\(11\) witness.
- **\(p=17\).** As above, nine Lucas-admissible nontrivial partitions remain; the centroid equation leaves exactly three models, of block masses \((3,17)\), \((1,2,17)\), and \((1,1,18)\). The last fails at order \(18\).
- **\(p=19\).** Lucas leaves two nontrivial partitions with block masses \((1,19)\). The centroid equation rules out the partition with \(C\) in the mass-\(19\) block; the only remaining model has \(C\) alone in the zero block and the other five labels in the mass-\(19\) block.

For \(p=3,17,19\), the centroid equation has at most two nonzero block-mass coefficients in every admissible partition. A single nonzero coefficient is impossible; with two, distinct nonzero residues force a ratio in \(\mathbb F_p\); with no nonzero coefficients there is exactly one non-centroid block, which is normalized to \(1\). For \(p=2,5\), the quotient arguments above likewise force the displayed residue coordinates into the prime field. Thus these classifications do not rely on enumerating points only over \(\mathbb F_p\) and overlooking extension-field solutions.

The standard-library checker [degree20_six_root_prime_partition_audit.py](degree20_six_root_prime_partition_audit.py) reproduces the 203-partition census, the five prime-specific classifications, and the Hasse-CA / missing-order tests. It runs in the independent-audit workflow.

Set
\[
g_p(X)=\prod_i(X-x_{i,p})^{m_i}\in\mathcal O_{K_p}[X].
\]
This polynomial is monic of degree 20. Let \(\overline g_p\) be its reduction over the residue field \(k_p\). If \(\beta\) runs over the distinct residues of the \(x_{i,p}\), then
\[
\overline g_p(X)=\prod_\beta (X-\beta)^{w_\beta},
\qquad
w_\beta=\sum_{i:\,\overline{x}_{i,p}=\beta}m_i.
\]
The blocks \(B_\beta=\{i:\overline{x}_{i,p}=\beta\}\) partition the six original labels, and there are at least two blocks.

## 3. Hasse incidences survive reduction

For an affine change \(g(X)=c\,f(aX+b)\), with \(a,c\ne0\), coefficient extraction from
\[
g(X+T)=c\,f(aX+b+aT)
\]
gives
\[
g^{[k]}(X)=c\,a^k f^{[k]}(aX+b).
\]
Hence the property \(f^{[k]}(\alpha_{i_k})=0\) is preserved by the \(p\)-dependent translation and scaling above.

The computational tables may record an affine-equivalent representative rather than the \(C=0\), non-centroid-root \(=1\) representative used in the preceding construction. For example, the p=19 checker records \(C\) at 1 and the other five labels at 0; applying \(X\mapsto1-X\) gives \(C\) at 0 and the other block at 1. The displayed affine-invariance identity shows that these changes do not alter the original witness labels or their Hasse-incidence conditions.

The Hasse derivative is defined by coefficient extraction in \(f(X+T)\), so it commutes with the ring homomorphism
\(\mathcal O_{K_p}\to k_p\). Consequently
\[
\overline g_p^{[k]}(\overline{x}_{i_k,p})=0
\qquad(1\le k\le19).
\]
If label \(i_k\) lies in block \(B_\beta\), then \(\beta\) is a root of \(\overline g_p^{[k]}\). Therefore the **same original label** \(i_k\) belongs to the witness-label set computed from the residue model at every prime.

This is the required cross-prime intersection principle:
\[
i_k\in\bigcap_{p\in\{2,3,5,17,19\}} W_{p,k}.
\]
The residue coordinates and even the maximizing pair can vary with \(p\); only the original label \(i_k\) is held fixed.

## 4. What the finite certificates do and do not prove

The Lean module \`Degree20CrossPrimeWitnessSieve.lean\` checks the Hasse evaluations and the resulting label intersections for the residue models specified in the research branch. The independent SymPy program `degree20_six_root_crossprime_direct_exact_audit.py` then checks the 24 characteristic-zero witness systems left by those intersections, directly constructing the polynomial in the affine chart \\(C=0,A=1\\) and including all four Hasse incidences at orders 18, 17, 16 and 15 in each ideal. In a local exact run with grevlex order, all 24 reduced Gröbner bases are \\(\\{1\\}\\); this PR's Actions job is the reproducible CI check.

The finite computations do **not** prove the preceding existence/transfer argument. The precise formal theorem still needed is:

> **Labelled p-adic reduction lemma.** Given a monic degree-\(n\) polynomial over an algebraic closure of \(\mathbb Q\), a labelled factorisation into distinct roots with positive multiplicities, and a fixed choice of a labelled root witnessing every proper Hasse derivative, then for every prime \(p\) there is a finite extension of \(\mathbb Q_p\), an integral affine normalisation with two distinct residue roots, and a partition of the original labels into residue blocks such that every chosen Hasse incidence survives at the block containing its original label.

The proof above gives a route to this lemma. A formalisation should make explicit: (i) the Nullstellensatz/algebraic-point step, (ii) the embedding into a finite \(p\)-adic extension, (iii) the maximal-distance normalisation, (iv) commutation of Hasse derivatives with reduction, and (v) preservation of the original label map. In particular, it must not silently assume that one normalising pair works for all five primes.

## 5. Scope

Even after this bridge is fully verified, the current six-root exclusion also depends on the degree-20 multiplicity cap \(M\le6\) and on the upstream p=2,3,5,17,19 residue-profile classifications. The cap is supplied by a recent computer-assisted preprint, not by this PR. No claim is made here that the unrestricted Casas–Alvero conjecture is solved.
