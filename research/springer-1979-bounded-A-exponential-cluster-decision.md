# Exact bounded-A decision with unbounded dihedral exponents

For the explicit s=6 candidate K=<A,B,C> of 409c9b4a, let d=46655, a=216/d, r=36, and let F=BC. Projectively choose
[
 A_0=\begin{pmatrix}216d&-d^2\\d^2+216^2&-216d\end{pmatrix},
 \quad B_0=\begin{pmatrix}0&1\\-1&0\end{pmatrix},
 \quad F_0=\operatorname{diag}(1,r).
]
These differ from the literal SL₂ matrices only by nonzero rational scalars. Dihedral elements are F^n B^ε for n∈Z and ε∈{0,1}, since BFB⁻¹=F⁻¹ projectively. Every word with m occurrences of A has form
[
 W=F^{n_0} B^{\epsilon_0} A F^{n_1}B^{\epsilon_1}\cdots A F^{n_m}B^{\epsilon_m}.
]
The n_i may have arbitrary sign and size. We give an exact decision procedure for existence of a word with at most m occurrences of A representing a prescribed rational target projectively, and separately for existence of a nonidentity projective unipotent with that same bounded A-count. This is a genuinely different complexity regime from total word-length enumeration.

## Sparse exponential equations, exact cluster lemma

Consider one equation
[
 f(n)=\sum_{j=1}^N c_j r^{L_j(n)}=0,
]
where c_j are nonzero integers, r≥2 is an integer and L_j are affine integer linear forms in n∈Z^k. Put C=Σ|c_j|, and take G to be any nonnegative integer with r^G>C (computable with integer arithmetic by repeated multiplication). For each n, sort the finitely many exponents L_j(n), allowing ties. Cut the sorted list at every consecutive gap larger than G. Then f(n)=0 if and only if the sum over each resulting cluster is zero.

Indeed suppose f(n)=0 and consider the first cluster, with largest exponent M, and the next exponent m'>M+G. Multiply the whole equation by r^(−L_min(n)) to make each exponent nonnegative. The later terms are divisible by r^(m'−L_min(n)); the first cluster has absolute value at most C r^(M−L_min(n)), strictly smaller than that modulus. Since the first cluster is divisible by it, the first cluster vanishes. Induction on the remaining clusters proves necessity. Sufficiency is immediate. Ties and negative exponents cause no issue.

Each cluster has at most N terms and consecutive gaps at most G, hence span at most (N−1)G. Enumerate the finitely many ordered partitions of {1,…,N} and assign each cluster's relative exponents b_j in {0,…,(N−1)G}, with minimum 0 and consecutive gaps≤G. Discard assignments unless Σ_{j∈cluster}c_j r^{b_j}=0 for each cluster (literal integer computation). For any surviving assignment choose an index i in each cluster with b_i=0. Impose the integer linear equations L_j(n)−L_i(n)=b_j within that cluster and the gap inequalities between adjacent clusters
[
 L_{i_{next}}(n)-L_i(n) \ge \max b_j+G+1.
]
Consequently the original exponential equation is exactly equivalent to a finite disjunction of conjunctions of integer linear equations and inequalities. The empty equation is interpreted as true. Every simultaneous collection of such equations and disequations is therefore decidable by ordinary Presburger arithmetic / integer linear feasibility (negation introduces only finite disjunctions of integer linear alternatives). No transcendence hypothesis or estimate on actual group words is used.

## Application to exact E(11) membership

Fix m and enumerate all ε∈{0,1}^{m+1}. Form the product of the projective matrices A₀, B₀ and F₀ as above symbolically. Each entry is an explicitly computable finite sum of terms c_j r^{L_j(n)}: multiplication by diagonal F₀^n either adds n to a term's exponent or leaves it unchanged, and all other factors add/multiply integer coefficients. Coefficients and the number of terms are bounded in terms of m alone, independently of the dihedral exponents. A product is projectively E(11) precisely when the following three homogeneous equations hold:
[
 W_{21}=0,\qquad W_{11}-W_{22}=0,\qquad W_{12}-11W_{11}=0.
]
Invertibility of the product ensures W₁₁≠0 if these equations hold. Each is an exponential equation of the cluster form, with r=36. The finite union of linear systems is decided exactly. Repeating for m'=0,…,m gives at most m A occurrences. This procedure is exhaustive over *arbitrary* exponents n_i, not an exponent cutoff.

More generally, for any rational invertible target T, projective equality amounts to vanishing all coordinate 2×2 minors of the two 4-component matrix vectors W,T. Clearing T's fixed denominators leaves the same finite exponential form.

## Application to bounded-A nonidentity unipotent exclusion

For projective rational determinant-positive matrices, a nonidentity projective unipotent is equivalent to
[
 (\operatorname{tr}W)^2-4\det W=0
]
and at least one of W₁₂,W₂₁,W₁₁−W₂₂ nonzero. Products of finite exponential sums are again finite exponential sums (the exponents add). Alternatively determinant of W is d^(4m) r^(Σ n_i), since det A₀=d⁴ and det B₀=1. Thus the trace equation and the negated scalar conditions are decidable by the same exact cluster procedure. This does not rely on Wang's theorem or restricting the fixed line of the unipotent.

## Scope and unresolved point

The algorithm is finite for each fixed m, even when no bound whatever is imposed on the F exponents. It may be exponentially expensive in the number of formal expansion terms; the result here is an exact reduction, not an implemented run for a new m. The known first-layer projective orbit argument covers at most three A occurrences for coordinate-line stabilizers; this approach handles arbitrary fixed m and arbitrary target/unipotent fixed line. Total unipotent absence would require an all-m theorem or a uniform reduction in A-count, neither established. No full candidate NIU result or Springer conclusion follows.


## Explicit exclusion through two A occurrences, all dihedral exponents and all fixed lines

We can obtain a small actual run without invoking the general decision algorithm. Write D_n=diag(6^{-n},6^n) (the projective representative of F^n), z=6^n, w=6^m and b=1+a². We work up to cyclic conjugacy and overall projective sign. A word with j occurrences of A is cyclically conjugate to an alternating product of j factors A D_n B^ε; for j=0 it lies in the dihedral group and has no nonidentity unipotent. For j=1:
- ε=0: |tr(A D_n)|=a |6^n−6^{-n}|; it equals 1 at |n|=3, is smaller below, and >6 at |n|=4 and above. Thus never 2.
- ε=1: tr(A D_n B)=z+b/z≥2√b>2.
For j=2, there are three cases up to rotation.

**Both B signs zero.** Put u=n+m, v=n−m, R_t=6^t+6^{-t}. The trace is
[
 a²(R_u−R_v)−R_v.
]
If v=0, trace −2 implies u=0 and the word is identity. Trace +2 demands a²(R_u−2)=4. If u≠0, valuation at 2 forces |u|=4 and valuation at 3 forces |u|=6 (since a=6³/(6⁶−1)), impossible; u=0 also fails. If v≠0, trace ±2 demands a²(R_u−R_v)=R_v±2>0, so |u|>|v|. Both p=2,3 give v_p(a²(R_u−R_v))=6−|u| and v_p(R_v±2)=−|v|. Hence |u|−|v|=6, which for |n+m|>|n−m| means n,m have the same sign and min(|n|,|m|)=3. By cyclic rotation one may assume n=±3. The relation (A D_{±3})³=1 projectively yields A D_{±3} A=D_{∓3} A D_{∓3}. Thus the word shortens to one A occurrence and is already excluded.

**Exactly one B sign nonzero.** Rotate so the first factor has B, second does not. Direct multiplication gives trace
[
 a(w^{-1}−w)(z+b/z).
]
If m=0 it vanishes. Otherwise, if n≠0, at both p=2,3 its valuation is 3−|m|−|n|, whereas ±2 have respective valuations 1 and 0, impossible. If n=0 then z+b/z=2+a² has valuations 1 at 2 and 0 at 3. Equality to ±2 forces |m|=3. At this exponent its absolute real trace is a(6³−6^{-3})(2+a²)=2+a²>2. Hence no solution.

**Both B signs nonzero.** Both determinant-one matrices A D_n B and A D_m B have all entries strictly positive. Their product also has strictly positive entries; its diagonal product is 1 plus the positive offdiagonal product, hence trace>2 by AM–GM.

This exhausts all words with at most two A occurrences, independent of dihedral exponents and with arbitrary possible fixed rational line. Unlike the earlier coordinate-line stabilizer orbit calculation (which covered up to three A steps), this excludes every projective unipotent at the stated count, not only E(11) or those fixing 0/∞. No extension to arbitrarily many A occurrences is proved.
