# Fixed S-integral triangular chains: sharp arithmetic restrictions

## 1. Setup and stabilized Chebyshev coefficients

Fix a finite set S of rational primes and R=Z[1/S]. Consider ascending rank-two matrix groups K_i in SL2(R), each Zariski-dense and NIU. Suppose each inclusion is, after Nielsen changes, of the triangular form

    u=a^m, v=a^r b^n a^s,

with m,n>0 (negative exponents can be handled by inversion). Assume all primitive generators being rooted have infinite order and are semisimple. This holds for torsion-free NIU groups. Torsion factors do not obstruct the conclusions about genuinely new root elements: a noncentral finite-order rational matrix has order 3,4,6; any rational root commutes with it and lies in the corresponding quadratic norm-one torus. Its finite torsion is respectively C6 or C4. A root of an order-4 or order-6 target already belongs to its cyclic subgroup; a root of an order-3 target can at most adjoin −I. A central target cannot occur in a Zariski-dense generating pair. Thus the only strict torsion-root enlargement in such chains can happen at most once (adjoining −I). The stated infinite-order exponent/trace classification is for genuinely new infinite-order roots; torsion exponents can be reduced modulo their bounded orders and discarded if they do not enlarge.

For a pair (a,b), put Delta=tr[a,b]−2. It is nonzero by Zariski density and invariant under Nielsen changes. The Cayley-Hamilton additive commutator identities give

    Delta_old=U_{m−1}(tr a)^2 U_{n−1}(tr b)^2 Delta_new,

where U_0=1, U_1=t, U_{j+1}=tU_j−U_{j−1}. All terms are S-integral; the two U factors are nonzero. At every q outside S their valuations are nonnegative, so

    N_i = sum_{q not in S} v_q(Delta_i)

is a nonnegative nonincreasing integer, and eventually constant. After that stage **every rooted-generator Chebyshev coefficient U_{m−1}(t) is an S-unit** (and analogously for n). This applies to any Nielsen choices and arbitrarily many steps. If the initial Delta is already an S-unit, it applies immediately.

A related elementary Noetherian fact: the rings R[K_i] are ascending R-submodules of M2(R), hence eventually equal. This alone is not a group-chain stabilization theorem; many distinct matrix subgroups can span the same ring. For root steps with U a unit the root matrix already belongs to the old R-span by Cayley-Hamilton.

## 2. Uniform exponent bound and finite trace alphabet

Write t=a/b in lowest terms, b>0. Then b is supported on S. Let alpha,beta be the algebraic integer roots of X²−aX+b². They form a nondegenerate Lucas pair because a,b² are coprime and the root matrix has infinite semisimple order. Put

    L_j=(alpha^j−beta^j)/(alpha−beta).
    U_{m−1}(t)=L_m/b^(m−1).

If U is an S-unit, the integer L_m is supported on S. By the Bilu–Hanrot–Voutier primitive divisor theorem for Lucas sequences (J. Reine Angew. Math. 539 (2001), 75–122), for m>30 there is a primitive prime divisor q of L_m. It cannot divide b (L_m≡a^(m−1) mod primes dividing b) or the discriminant, and the root ratio modulo q has exact order m dividing q−1 or q+1. Hence m≤q+1. We conclude:

    m ≤ max(30,1+max S)

with the obvious convention for empty S. This is independent of the stage, basis, and primitive slope.

For each fixed m≥3 the polynomial U_{m−1}(t) has at least two distinct roots. Over its fixed finite splitting field, enlarge the finite set of places so that all roots and t are integral. If U is a unit then every linear factor t−root is a unit. Two factors differ by a fixed nonzero constant, giving an S-unit equation and only finitely many t. Thus **after stabilization, all root traces for exponents m≥3 lie in a fixed finite rational set**.

The sole polynomial-degree exception is m=2, U_1(t)=t, so the allowed root traces are S-units. If both t and T_2(t)=t²−2 are required to be S-units, the S-unit equation also yields finite t. No universal such extra requirement follows from the group hypotheses.

## 3. Singleton S: exact classification of infinite-order roots

Suppose S={p}. Once the outside-S invariant stabilizes, a nontrivial root with m>1 must satisfy exactly one of the following arithmetic possibilities:

* m=2 and t=±p^j for a nonzero integer j, excluding p=2,j=1 (trace ±2);
* m=3, p=2, and t=±3.

There are no other m≥2 and t corresponding to infinite-order semisimple matrices. In particular for odd p all late root exponents are 2.

**Proof.** Write t=a/b reduced as before; L_m is a p-power up to sign and coprime to b.

If b>1 (a p-power), necessarily L_m=±1. For odd m=2k+1≥3 use the Lucas factorization

    L_{2k+1}=L_{k+1}²−b² L_k²
            =(L_{k+1}−bL_k)(L_{k+1}+bL_k).

Both integer factors would have to be ±1, so bL_k∈{0,±1}, impossible since b>1 and nondegeneracy gives L_k!=0. For any m divisible by an odd prime the corresponding odd-index Lucas term divides L_m, yielding the same contradiction. If 4 divides m, L_4=a(a²−2b²) divides L_m; equality ±1 would force a=±1 and 1−2b²=±1, impossible. Thus m=2, and L_2=a=±1, giving t=±p^(−j), j>0.

If b=1 then t is integral and non-torsion semisimplicity implies |t|≥3. We may take t≥3 by changing sign. The positive Lucas terms strictly grow, satisfy gcd(L_k,L_{k+1})=1, and L_{k+1}−L_k>2 for k≥2. For odd m=2k+1≥5 the same factorization with b=1 gives two positive factors >2 whose gcd divides 2. They cannot both be p-powers: for odd p their gcd would force one to equal 1; for p=2 both would have to be at least 4, contradicting gcd≤2. For m=3, (t−1)(t+1) is a p-power only when t=3,p=2 (the two powers differ by exactly 2). For m=4, t(t²−2) is not a p-power: gcd(t,t²−2) divides 2 and both factors exceed 2. Therefore all m divisible by 4 or by an odd prime ≥5 fail by Lucas divisibility. The remaining even multiple of 3 not covered is m=6, whose L_3 forces t=3,p=2 but whose V_3=t³−3t=18 contains the prime 3; L_6=L_3 V_3 fails. Multiples of 6 then also fail. The sole remaining m=2 gives t=±p^j, j>0.

All listed numerical possibilities do satisfy the U-unit condition; this is not a claim that they are roots of prescribed primitive group elements.

### Actual termination subcase for odd singleton prime

For p odd, every late proper-root trace ±p^j reduces to 1 mod 2. In SL2(F2), a matrix of trace 1 has order 3. Its square has the same cyclic subgroup. Consequently each late square-root step preserves the image subgroup modulo 2: a-bar is generated by old u-bar=a-bar²; then the adjusted old second generator is b-bar², and b-bar is generated by that. Nielsen changes preserve subgroup image.

If the stabilized stage has reduction modulo 2 of order not divisible by 3, no subsequent proper root step can occur at all, since the old target would already contain an order-3 element. In particular any such chain contained in the level-2 principal congruence subgroup terminates, and if initial Delta is an S-unit and its reduction mod 2 is a 2-group, it has no proper triangular root enlargement inside SL2(Z[1/p]). This holds even without a discrete real or p-adic place, subject to the infinite-order-root hypotheses.

It does not cover mod-2 image C3 or S3. At p=2 the extra cubic-root case exists, and the level-2 reduction is unavailable.

## 4. Simultaneous roots with both exponents ≥3: finite marked character alphabet

In the split inversion case write Delta_i=delta_i² with delta_i rational nonzero. After stabilization, delta_i is a fixed rational factor times an S-unit (choose either sign). Enlarge S by fixed finite primes if convenient for unit equations.

Suppose both generators are properly rooted with m,n≥3 at each step under consideration. Their new traces x=tr a,y=tr b range over finite sets by Section 2. For each such fixed x,y (neither ±2), Fricke gives

    (2z−xy)^2−4 delta²=(x²−4)(y²−4)=C!=0,
    z=tr ab.

The S-integral factors f=(2z−xy)+2delta, g=(2z−xy)−2delta satisfy fg=C and f−g=4delta. Outside S their valuation vectors are bounded by those of C. Thus each is one of finitely many rational multipliers times an S-unit. Divide by 4delta and apply the S-unit equation to f/(4delta)−g/(4delta)=1, allowing fixed extra primes containing these multipliers. Only finitely many pairs of ratios occur; their product gives delta²=C/(16 ratio_f ratio_g), and hence finitely many z. Thus the new marked trace triples in simultaneous ≥3 root steps form a finite set.

If every sufficiently late strict step is of this kind and all its root generators are real-hyperbolic, then |U_{m−1}(t)|>1 at the real place and |delta| strictly decreases, contradicting the finite triple alphabet. This yields termination with these added assumptions. In the dense elliptic case a numerical cycle of delta is not excluded: U_2(5/3)=16/9 and U_2(5/4)=9/16 are reciprocal units of Z[1/6]. Repetition of a marked character gives a conjugate pair, not automatically equality of nested rational subgroups. In particular one must not silently assume co-Hopfian behavior of an arbitrary rational representation.

## 5. General Takahasi/coherence context and limitations

The full S-arithmetic ambient group is not Takahasi for nonempty S: for p in S the rank-one unipotent chain <U(1)> < <U(p^-1)> < ... lies in SL2(R). NIU excludes this countermodel, so it is not a counterexample to the restricted question.

Coherence (finite generation implies finite presentability of a subgroup) is not a bounded-rank ascending chain condition. The Greenberg–Shalom paper proves coherence of these PGL2/SL2 S-arithmetic groups **conditional** on its commensurator hypothesis: https://mathweb.tifr.res.in/~mahan/gscomm.pdf . One cannot use this as an unconditional Takahasi theorem. Even a group such as the coherent Baumslag–Solitar group BS(1,p) has the rank-one ascending chain inside its additive Z[1/p] subgroup; finite presentations of the stages do not fix the issue.

For comparison M. Shusterman, *Ascending chains of finitely generated subgroups*, J. Algebra 471 (2017), proves the bounded-rank ascending chain condition for limit groups. That does not establish it for arbitrary NIU subgroups of these arithmetic lattices. All-free rank-two triangular chains are already excluded as Springer candidates by their persistent rational abelianization, but as abstract structural objects their termination in an arbitrary common S-integral arithmetic ambient is not proved here.

Any whole Springer candidate H with no nontrivial finite quotients cannot be contained in a fixed SL2(R) at all: reduction over a prime outside S and its congruence powers would separate every nonidentity rational matrix. Thus this note deals with restricted stages/chains and no claim it completes the original problem.

The unconditional contribution is the stabilized U-unit invariant, uniform exponent and finite-trace alphabet, sharp singleton classification, and the resulting specific termination classes. The general NIU Takahasi question and arbitrary split-chain case remain open in this research.
