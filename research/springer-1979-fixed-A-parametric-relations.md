# Fixed-A-count specialization and complete parametric relation decision

Dec 30 2026. Subsidiary candidate only. These are all-exponent theorems, not a proof of one rational specialization at all A-counts, nor a counterexample to Springer.

Write the faithful generic projective representation of
Γ = <A,B,d | A²=B²=(Bd)²=(Ad³)³=1>
as in 19b54c44:
 a=s³/(s⁶−1), A=[[a,−1],[1+a²,−a]], B=[[0,1],[−1,0]], d=diag(s⁻¹,s).
An arbitrary word can, after projective sign and rewriting d=BC, be expressed with m occurrences of A, alternating D factors d^n B^ε, plus exterior D factors if needed. Cyclic conjugation gives W=∏_{i=1}^m A d^{n_i}B^{ε_i} whenever m>0; the all-D case is faithful at s=6.

## 1. Uniform specialization height obstruction independent of diagonal exponents

Let P(s)=(s⁶−1)². Then PA is polynomial with entries
 [s⁹−s³, −s¹²+2s⁶−1;
  s¹²−s⁶+1, −s⁹+s³].
The matrix of coefficient ℓ1 norms is [[2,4],[3,2]], max row sum 6. Define for a Laurent polynomial integer matrix its norm to be max row sum of coefficient ℓ1 norms of entries. This norm is submultiplicative by triangle inequality and convolution. B and d^n (for arbitrary n∈Z) have norm 1. Consequently P^m W has norm≤6^m: each offdiagonal entry has norm≤6^m, and the difference of the diagonal entries has norm≤2·6^m.

Suppose W is abstractly nonidentity. By generic faithfulness at the characteristic-zero Φ3 valuation, at least one of (P^m W)_{12}, (P^m W)_{21}, or (P^m W)_{11}−(P^m W)_{22} is a nonzero Laurent polynomial with integer coefficients. Let s=u/v in lowest terms, uv≠0 and s⁶≠1. If W specializes to scalar, that Laurent polynomial vanishes at u/v. Multiply by a suitable power of s to make its constant term nonzero and remove any negative powers. By the elementary rational-root theorem, |u| divides the absolute constant coefficient and |v| divides the absolute leading coefficient. Both coefficients are bounded by the coefficient ℓ1 norm. Therefore

              max(|u|,|v|) ≤ 2·6^m.

Thus every rational parameter of height exceeding 2·6^m is faithful on all projective scalar relations with ≤m A letters, even when the intervening diagonal exponents are individually arbitrarily large. This is strictly not just a bounded ordinary word-length constraint. No one fixed rational parameter can satisfy the height inequality for arbitrary m, so it is not the desired all-word specialization.

## 2. At s=6, the actual relations of any fixed A-pattern are computable affine lattice families

Fix m and ε_i∈{0,1}. Regard n=(n_1,...,n_m)∈Z^m as free integer variables. Expand the two offdiagonal entries and the diagonal difference of W(n) after multiplying by the fixed nonzero integer P(6)^m. Each is of the form

                 f(n)=Σ_{j=1}^r c_j 6^{L_j(n)},

where the coefficients c_j are integers independent of n and L_j are integer linear forms (each exponent is a signed sum of the n_i). In the diagonal difference one takes the union of the two expansions with opposite signs. Remove zero coefficients. It suffices to describe the exact integer zero set of each f; an identically empty sum imposes no condition.

Put M=Σ_j |c_j| and choose B≥0 with 6^(B+1)>M. For any actual zero n, order the exponents e_j=L_j(n), repeating ties. Cut the ordered list at every consecutive gap >B. At any such cut with larger-side first exponent h and smaller-side largest exponent k, multiply the equation by 6^{-e_min}, where e_min is the minimum exponent. The larger-side terms are integers divisible by 6^(h−e_min). The smaller-side sum has absolute value ≤ M 6^(k−e_min) < 6^(h−e_min), yet it is divisible by that number. Thus both sums are zero. Apply this argument at successive cuts (or to the resulting shorter sums) to show every consecutive cluster has sum zero.

A cluster with r' terms has spread ≤(r'−1)B, since no consecutive gap exceeds B. Hence for each partition of {1,...,r} into nonempty subsets, choose an anchor index in each subset and enumerate offsets δ_j∈[−(r−1)B,(r−1)B] for every member, with anchor offset 0. Keep just the offset patterns with Σ_cluster c_j6^{δ_j}=0 for each cluster, tested by exact rational arithmetic. The linear conditions associated with a retained pattern are

                  (L_j−L_anchor)(n)=δ_j.

Every actual zero satisfies one such system by the sorted-cluster argument. Conversely, satisfying a retained system makes each cluster sum equal to 6^{L_anchor(n)} times its tested zero constant, so f(n)=0; no inequality or ordering constraints are needed for sufficiency. There are finitely many partitions and offsets. Therefore f^{-1}(0) is an effectively computable finite union of affine integer solution lattices (some empty, some of positive rank). Intersect the three scalar-entry zero sets by distributing these finite unions. This is an exact decision of scalar relations at fixed m and ε, with ALL integer d-exponents allowed and no search bound on them. The argument works for arbitrary integer s with |s|>1 using the same spacing estimate; for negative s one may branch on exponent parity to fix coefficient signs.

## 3. Distinguish genuine extra relations in each lattice family

One can decide whether a lattice family of actual relations contains an abstractly nonidentity word in Γ by finite Presburger branching, using Γ's amalgam D∞*_{<d³>=<Ar>}(C2*C3). Use explicit A-shortening:
- Merge consecutive D factors with affine exponents via multiplication d^n B^ε d^k B^η=d^{n+(−1)^ε k}B^{ε+η mod2}.
- In each potential internal unflipped gap, branch on n=0 or n=±3 or none of those. For 0 use A²=1; for ±3 use A d^{±3} A=d^{∓3} A d^{∓3}, reducing A-count. All new exponents remain affine forms in the original n.
- Group consecutive A letters joined by unflipped multiples-three gaps into E=<A,t=d³> factors. Membership of a D block in <t> is determined by ε=0, n≡0 mod3. For an E factor after the shortening, the internal t exponents all have absolute value≥2. It lies outside <t> whenever it still has an A: this follows from the generic inward-edge test of 19b54c44, where the continuant K is nonzero in characteristic zero (the generic test also excludes any such expression being abstractly an edge element). Exterior t powers do not affect that test.
- Continue standard amalgam reduction at the ends (or cyclically for a cyclic word). Each reduction merges factors or reduces the number of A letters, and each required membership decision uses the preceding finite cases. A remaining reduced mixed word is abstractly nonidentity. If the word reduces to D, its identity condition is ε=0 and affine exponent=0. If it reduces to E with A letters remaining, it is nonidentity by the same continuant test. An E word with no A reduces to a t-power and identity is tested by exponent=0.

For fixed m this branching has finite depth: A-shortening decreases m, and between shortcuts amalgam reductions decrease the finite number of alternating factors. Every branch has linear equalities, inequalities excluding finitely many values, and fixed congruences in the integer exponents. Thus intersecting the nonidentity-branch conditions with the affine lattices in §2 is a decidable Presburger feasibility problem. In particular for each fixed A-count m there is an exact effective test for whether ANY extra rational relation exists, with unbounded d exponents. This is not a finite-word enumeration or numerical search. The number of branches/partitions can be huge but termination for fixed m is unconditional. No bound reducing all m to a finite test has been established.

## 4. Gap

The uniform height bound of §1 and exact lattice decomposition of §2–3 constrain rational specializations much more tightly than ordinary bounded-length verification. They give a clean arithmetic route to detecting extra relations with bounded A-count and unbounded d-exponents, and show that height-going-to-infinity candidate parameters have no such relations for any fixed m eventually. This does not produce a single faithful rational specialization, nor even a proof that some rational specialization has no unipotents. The actual extra-relation problem for s=6 at unbounded m, and the full representation-rigidity/perfectness tower requirements, remain unresolved.
