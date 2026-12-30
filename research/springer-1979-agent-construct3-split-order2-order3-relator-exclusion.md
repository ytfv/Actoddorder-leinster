# Split primitive-order2 and power order3 relation: full perfect-NIU exclusion

**Theorem.** Let H=<A,B>≤SL₂(Q), with A of projective order two, and suppose tr([A,B])-2 is a nonzero rational square. If AB^n has projective order three for some positive integer n, then H cannot be both perfect and NIU. This is a restricted family theorem, not the Springer quotient theorem.

## Trace and local reduction

Write y=tr B,z=tr AB,d²=tr([A,B])-2. The Fricke relation for tr A=0 is

 d²=y²+z²-4.

Let P_n(y)=tr(B^n), and u_n(y) be the monic polynomial of degree n-1 obtained from u_0=0,u_1=1,u_{n+1}=y u_n-u_{n-1}. Then tr(AB^n)=z u_n=±1 by order three. In addition P_n²-4=(y²-4)u_n². Therefore

 (d u_n)²=P_n²-3.

Write y=a/b in lowest terms, b>0. The monic polynomial P_n has denominator exactly b^n, so P_n=A0/b^n with gcd(A0,b)=1. It follows that d u_n=E/b^n for an integer E, since E²=A0²-3b^{2n} is integral and E is rational. Also gcd(E,b)=1. The same equations show E≠0.

Suppose q is an odd prime dividing E. Then y is q-integral, P_n²≡3 mod q, and u_n is a q-unit: if u_n≡0, the Chebyshev discriminant identity would give P_n²≡4 instead. Hence z,d are q-integral with d≡0. All three generator traces tr A,tr B,tr AB integral imply a common invariant Z_q-lattice by the length-two boundedness lemma; conjugate into SL₂(Z_q). Reducing modulo q, A has distinct eigenvalues over the algebraic closure since tr A=0, det A=1 and q odd. Also (AB-BA)²=d²I and its determinant is zero modulo q. In a basis diagonalizing A, AB-BA is off-diagonal with entries nonzero multiples of B's corresponding off-diagonal entries, so determinant zero means one such entry vanishes. Thus A and B share an eigenline over the algebraic closure, and the finite reduction group is solvable. It is nontrivial (A has trace zero and is noncentral mod q). A perfect group cannot have this image.

So perfectness requires E=±2^k. If b even then gcd(E,b)=1 forces k=0; if b odd and k≥1 then A0²=E²+3b^{2n}≡3 mod4, impossible. Hence E=±1.

## Hyperbolic case immediately excluded

If |y|>2 then |P_n(y)|>2, but the relation above gives P_n(y)²=3+b^-2n≤4. Contradiction. Thus no perfect split pair in this family has B real hyperbolic, whether or not NIU.

## Infinite elliptic case: primitive divisors reduce to n≤5

If B is noncentral with trace ±2 then a sign or square already gives a nonidentity unipotent, excluding NIU. If B has finite order, A,B are two finite-order rational generators, excluded for perfectness by the two-torsion free-product/virtually-free theorem in springer-1979-agent-construct3-perfect-stage-obstructions.md. We may therefore assume B is infinite-order elliptic, y rational noninteger, b>1.

Let α,β be the roots of X²-aX+b². These are algebraic integers with coprime nonzero sum a and product b²; α/β is not a root of unity, as otherwise the determinant-one B has finite order. They constitute a Lucas pair. Set A_k=α^k+β^k, V_k=(α^k-β^k)/(α-β). The numerator A0 above is A_n. Because E²=1,

 A_{3n}=A_n(A_n²-3b^{2n})=A_n.

Thus V_{6n}=V_{3n} A_{3n}=V_{3n} A_n, and A_n divides V_{2n}. Both indexes 3n and 2n are smaller than 6n, so every prime divisor of V_{6n} divides an earlier Lucas term. In particular V_{6n} has NO primitive prime divisor.

By Bilu–Hanrot–Voutier, Theorem 1.4, every Lucas term of index greater than 30 has a primitive prime divisor. Hence n≤5. Reference: Y. Bilu, G. Hanrot, P. M. Voutier, Existence of primitive divisors of Lucas and Lehmer numbers, J. reine angew. Math. 539 (2001), 75–122, https://doi.org/10.1515/CRLL.2001.080 ; open author report https://hal.inria.fr/inria-00072867 (Theorem C and Table 1 classify the smaller Lucas defects).

* n=1: A and AB are finite-order and generate H, so the two-torsion theorem excludes perfectness.
* n=3 or5: index 18 or30. BHV Theorem C/Table 1 lists only the Lucas pair with (sum,discriminant)=(1,-7), up to simultaneous negation. Its product is 2, not the square b². Hence impossible. The later Abouzaid corrections concern the small omitted/corrected Lehmer cases, not these Lucas indices; see https://www.numdam.org/item/JTNB_2006__18_2_299_0/ .
* n=2 or4: from E²=1, A_n²-3(b^(n/2))⁴=1. Ljunggren's theorem gives at most two positive integer solutions of x²-D t⁴=1 for nonsquare positive D. At D=3 both (x,t)=(2,1),(7,2) are explicit, exhausting them (also stated as a lemma by Kagawa–Terai, https://www.ritsumei.ac.jp/~kagawa/Kagawa-Terai.pdf ). Since b>1, we must have n=2,b=2, |A_n|=7. Then A_n=a²-8, so a²=15 or1; only a=±1 works. Thus y=±1/2 and z=±1/u_2=±2. AB cannot be scalar since then B=±A^-1 has trace zero. Hence AB or its square is a nonidentity unipotent, contradicting NIU.

This proves the restricted family theorem in all cases.

## Concrete nonfree split example (not perfect; NIU unknown)

Without perfectness, rational solutions exist. Take n=2,y=15/4,z=4/15,d=191/60: P_2=193/16 and d u_2=191/16, whose squares differ by 3. Explicitly

 A=[[0,-1],[1,0]], B=[[52/15,2/15],[-2/15,17/60]].

Determinant one and tr(AB²)=1 prove an actual mixed relation (AB²)^3=1 projectively. The group is non-elementary and split-inverted. B hyperbolic real, AB infinite elliptic real (rational trace 4/15), hence real nondiscrete. At every prime except 2 the trace of B is integral, while at 2 that of AB is integral; their infinite cyclic subgroups are compact-contained locally by Cayley–Hamilton. Thus the group is individually nondiscrete everywhere. It is not perfect: q=191 dividing d numerator yields commuting nontrivial reductions of the displayed A,B. NIU is not established. An all-word NIU certificate would refute GS by the prior conditional minimal-product obstruction.

## Independent short-word restriction in the hyperbolic family

Even without perfectness, imposing AB^n of order three sharply limits two-A-factor torsion relations. Change lift of B so y>2 and let λ>1, λ+λ^-1=y. Write u_k=(λ^k-λ^-k)/(λ-λ^-1) for signed integers k and P_l=λ^l+λ^-l. Then

 tr(A B^m A B^k)=u_m u_k/u_n²-P_{m-k}.

Opposite signs of nonzero m,k give trace less than -2. Simultaneous inversion permits assuming m≥k>0 for same signs. When m=k, the trace is (u_m/u_n)²-2; among finite-order traces or ±2, the rational ratio must have absolute value 1 or2 (zero impossible). Ratio one gives m=n; ratio two cannot occur: if y noninteger, use any negative trace valuation v_p(y), and v_p(u_m/u_n)=(m-n)v_p(y) is negative for m>n, incompatible with 2; if y integer≥3, the ratio for m>n exceeds λ>2. For m<n the ratio is less than one.

When m>k and y noninteger, a place with v_p(y)<0 has valuation of u_m u_k/u_n² equal to (m+k-2n)v_p(y), while P_{m-k} has valuation (m-k)v_p(y)<0. Unless k=n the valuations differ and their smaller is negative, excluding integral trace. If y integer≥3, λ≥(3+√5)/2. For k<n, the first term divided by P_{m-k} is at most λ^-2/(1-λ^-2)<0.18, and P_{m-k}≥3, giving trace <-2. For k>n, the first term exceeds λ^{m-k} λ² while P_{m-k}≤2λ^{m-k}, giving trace >2. This also forces k=n.

In that case u_m/u_n-P_{m-n}=-u_{2n-m}/u_n by the Chebyshev identity. Integral torsion/parabolic traces can occur only at m=n,2n,3n (same ratio bounds). The respective words are already conjugate to (AB^n)²,A,AB^n in the abstract projective presentation <A,B | A²=(AB^n)³=1>, as is seen by substituting T=AB^n and B^n=AT. Thus they supply no independent relator. This restriction is not needed for the perfect-NIU exclusion above, but clarifies short-word behavior without finite word testing.

The Lean file Springer/SplitTorsionArithmetic.lean separately checks the elementary parity/Pell and rational trace identities, pending workflow result at the time of this note. It does not formalize the local reduction or primitive divisor theorem.


## Lean verification record

The corrected certificate is frozen at commit 29c34a06d63381556861223568fe48ddfc718aa1. GitHub Actions workflow run 52737555579, job 163222369165, completed successfully. Job logs at 11:11:50 UTC report exactly [propext, Classical.choice, Quot.sound] for all three public declarations: power_two_pell_obstruction, split_order_three_identity, hyperbolic_pell_impossible. No sorryAx. The initial run failed on two redundant tactics after closed goals and was corrected; only the successful run is asserted as verification. These Lean checks concern the stated elementary arithmetic pivot, not the whole group-theoretic theorem.
