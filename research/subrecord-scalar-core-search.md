# Sub-record search: scalar semidirect cores

Date: 2026-12-25

## Question

Can the current smallest repository example, of order
\[
N_0=38,886,939,
\]
be beaten by the standard cyclic-kernel scalar semidirect construction, allowing
any odd prime action order rather than fixing the action order to 3?

The search below also checks the simplest noncyclic module variant
\((C_q)^2\).

## Family I: cyclic kernel and prime-order action image

Let \(p\) be an odd prime, \(m>1\) an integer all of whose prime
divisors \(q\) satisfy \(q\equiv1\pmod p\), and \(t\ge1\).
Choose a scalar automorphism of \(C_m\) of exact order \(p\), and let
\[
H=C_m\rtimes C_{p^t},
\]
where the action of \(C_{p^t}\) has image of order \(p\) and kernel
\(C_{p^{t-1}}\).

Such a scalar exists: for each prime power \(q^e\Vert m\), a primitive
\(p\)-th root of unity modulo \(q\) lifts to one modulo \(q^e\), and
the Chinese remainder theorem combines these choices. The scalar minus one
is a unit modulo every \(q^e\), so the action is fixed-point-free on
\(C_m\).

The normal subgroups of \(H\) are all subgroups of
\[
A=C_m\times C_{p^{t-1}},
\]
together with \(H\) itself. Indeed, every subgroup of \(A\) is invariant
under the scalar action. A normal subgroup whose projection to \(C_{p^t}\)
is not contained in the kernel projects onto all of \(C_{p^t}\); its
commutators with \(C_m\) then generate \(C_m\), forcing it to be \(H\).

Consequently
\[
D(H)=\sigma(m)\sigma(p^{t-1})+p^tm
=\sigma(m)\frac{p^t-1}{p-1}+p^tm.
\]

### Why the cyclic correction still splits when it shares primes with m

Let \(N\triangleleft H\). The center of every quotient \(H/N\) is a
\(p\)-group. For proper \(N\), the preceding classification gives
\(N=W\times D\) with \(W\le C_m\) and
\(D\le C_{p^{t-1}}\). The quotient is again a fixed-point-free scalar
semidirect product, so its center lies in the kernel of the action, which
is a \(p\)-group. The quotient for \(N=H\) is trivial.

Now let \(n\) be odd with \(p\nmid n\). For a normal subgroup of
\(H\times C_n\), Goursat's common quotient is central in some \(H/N\),
hence a \(p\)-group, and is also a quotient of a subgroup of \(C_n\).
It must be trivial. Thus every normal subgroup splits, even if
\(\gcd(m,n)>1\), and
\[
D(H\times C_n)=D(H)\sigma(n).
\]

The exact correction equation is therefore
\[
\frac{\sigma(n)}n
=\frac{2p^tm}
{\sigma(m)(p^t-1)/(p-1)+p^tm}.
\tag{1}
\]

### Exhaustive bounded search

The C++ program **research/search_scalar_cyclic_cores.cpp** uses a linear
sieve to compute \(\sigma(x)\) exactly and checks every possibility
satisfying \(p^tmn\le N_0\). It does not restrict the action prime to a
preselected finite list:

- every \(m\) from 2 through \(\lfloor N_0/3\rfloor\) is considered;
- for each \(m\), every possible odd prime \(p\) is generated from the
  prime divisors of \(q_0-1\), where \(q_0\) is the smallest prime
  divisor of \(m\), and is retained exactly when every prime divisor
  \(q\mid m\) satisfies \(q\equiv1\pmod p\);
- every exponent \(t\ge1\) compatible with the order bound is checked;
- after reducing the target in (1) to \(a/b\), every possible correction
  \(n=bk\le N_0/(p^tm)\) is checked by the exact equality
  \(\sigma(bk)=ak\), with \(n\) odd and \(p\nmid n\).

The loop bound \(t\le32\) is safely above the maximum possible exponent:
\(p^t m\le N_0\), with \(p\ge3\) and \(m\ge2\), forces
\(t<16\).

**Output: exactly one hit, at the boundary**
\[
(p,m,t,n)=(3,1729,3,833),
\qquad p^tmn=38,886,939.
\]
Thus this entire cyclic-kernel/prime-action-image family produces no group
of order strictly below the current repository record.

For the hit,
\[
m=1729=7\cdot13\cdot19,\quad
\sigma(m)=2240,\quad \sigma(3^2)=13,
\]
so
\[
D(H)=2240\cdot13+27\cdot1729=75,803.
\]
Also
\[
n=833=7^2\cdot17,\quad \sigma(n)=57\cdot18=1,026,
\]
and
\[
75,803\cdot1,026=77,773,878=2\cdot38,886,939.
\]
This recovers the existing first example. Notice \(7\mid m,n\); the
center-of-quotients argument above, not coprime-order multiplicativity,
is what justifies the direct-product normal-subgroup sum.

## Family II: rank-two elementary-abelian kernel

Take
\[
H=(C_q\times C_q)\rtimes C_{p^t},
\]
where \(p\) is an odd prime dividing \(q-1\), and the complement acts
by a scalar of exact order \(p\). Every subspace of \(\mathbb F_q^2\)
is invariant. The sum of the orders of its subspaces is
\[
S_q(2)=1+(q+1)q+q^2=1+q+2q^2.
\]
The same normal-subgroup and quotient-center argument gives
\[
D(H)=S_q(2)\frac{p^t-1}{p-1}+p^tq^2,
\]
and a cyclic correction \(C_n\), with \(n\) odd and \(p\nmid n\),
would require
\[
\frac{\sigma(n)}n
=\frac{2p^tq^2}
{(1+q+2q^2)(p^t-1)/(p-1)+p^tq^2}.
\]

The exact search in **research/search_rank_two_module_cores.cpp** checks
every prime \(q\ge7\), every odd prime \(p\mid q-1\), every \(t\ge1\),
and every admissible correction \(n\), subject to
\(p^tq^2n\le N_0\). It found **no exact hits**.

## A tempting but false 18,603 lead

A MathOverflow answer once proposed
\[
(C_{13}\rtimes C_3)\times C_{477}
\]
as an odd-order example of order 18,603. The answer was explicitly
withdrawn after a normal-subgroup count found extra diagonal normal
subgroups. The corrected comment reports
\[
D(G)=54,054\ne37,206=2|G|.
\]
See https://mathoverflow.net/questions/54851/is-there-an-odd-order-group-whose-order-is-the-sum-of-the-orders-of-the-proper-normal-n/54910
(lines 201–243 in the page).

## Conclusion and limits

- No smaller example was found in Family I, despite allowing every odd
  prime action order and shared primes between \(m\) and \(n\).
- No example was found in the rank-two elementary-abelian family.
- These are exact bounded searches, not a proof that no smaller odd-order
  Leinster group exists outside these constructions.
- The current smallest repository example remains order 38,886,939.
- The searches do not advance the infinitude proof; they identify a
  substantial construction family that cannot improve the present record
  below this bound.

The C++ programs are discovery/checking tools, not Lean proofs. Any future
candidate still needs its group-theoretic normal-subgroup classification
formalised independently.


## Family III: arbitrary finite abelian kernel, all odd action primes

The previous two searches are subsumed by a broader search. Let V be any
finite abelian group of order m, with every prime divisor q of m satisfying
q ≡ 1 (mod p). Choose on each Sylow component a scalar automorphism of
exact order p, and let C_(p^t) act through that order-p image. Every subgroup
of V is invariant under scalar multiplication, and the action is
fixed-point-free.

Write D(V) for the sum of the orders of all subgroups of V. The same
normal-subgroup classification and quotient-center argument give
[
D(V\rtimes C_{p^t})=D(V)\frac{p^t-1}{p-1}+p^tm.
]
A cyclic correction C_n, with n odd and p not dividing n, therefore requires
[
\frac{\sigma(n)}n=
\frac{2p^tm(p-1)}
{D(V)(p^t-1)+p^tm(p-1)}.
]

The new program **research/search_all_abelian_scalar_modules.cpp** enumerates:

- every odd prime p with p(p+1) ≤ N0 (all larger p are impossible because
  the kernel must contain a prime q ≥ p+1);
- every m from 2 through floor(N0/p) whose prime factors all satisfy
  q ≡ 1 (mod p);
- every abelian q-group isomorphism type for each q-primary exponent,
  by enumerating all partitions of that exponent and evaluating the
  Birkhoff subgroup-count formula with subgroup orders;
- every complement exponent t allowed by p^t m ≤ N0;
- every possible odd correction n ≤ N0/(p^t m), with p not dividing n.

For D(V)>p m, the core abundancy is strictly greater than 2, so no
cyclic correction can work. The boundary D(V)=p m must be retained:
when t=1 and n=1, the core itself is Leinster. The first implementation
used the stricter cutoff and therefore omitted this possible boundary
case. The C++ search has now been corrected to retain equality; the
full rerun is pending.

The run totals below are from the earlier, stricter search and are
provisional until the corrected rerun:
- eligible (p,m) pairs: 1,335,427;
- abelian-kernel configurations after partition choices and pruning:
  1,377,424;
- reduced target cases with denominator within the correction bound: 132,861;
- correction multiples actually tested: 49,058;
- exact hits: **one**.

The earlier sole hit was
[
(p,m,t,n)=(3,1729,3,833),
qquad |G|=38,886,939.
]
The corrected search may additionally find an uncorrected Leinster core
at the boundary. Until rerun, no exhaustive no-smaller-group conclusion
should be drawn from these totals.

This is still a finite computational result. It does not exclude
non-scalar actions, nonabelian kernels, multiple nonabelian factors, or
constructions outside this family, and it is not a Lean proof.


## Family IV: two coprime nonabelian Frobenius cores

I also searched products of two simple cores
\[
H_i=C_{q_i}\rtimes C_{p_i^{t_i}},
\]
where each \(p_i\) is an odd prime, \(q_i\) is prime with
\(p_i\mid q_i-1\), and the action has exact image order \(p_i\).
The two core orders are required to be coprime, and a final cyclic
correction \(C_n\) is required to be coprime to both cores.

For one core, writing \(z=p^t\),
\[
|H|=zq,\qquad
D(H)=(q+1)\frac{z-1}{p-1}+zq.
\]
The two-core target is
\[
\frac{\sigma(n)}n=
\frac{2|H_1||H_2|}{D(H_1)D(H_2)}.
\]
Any core with \(D(H)\ge2|H|\) is safely discarded, since the other
factors have abundancy greater than one.

The exact program **research/search_two_cyclic_cores.cpp** generated
60,967 eligible individual cores, checked 291,425 pairs with coprime
orders, and found **zero** exact cyclic corrections with total order at
most 38,886,939.

This covers products of two such prime-kernel Frobenius cores; it does not
cover arbitrary nonabelian cores or products of three or more nonabelian
factors.


## Family V: products of two arbitrary abelian-module scalar cores

The next search broadens Family IV from cyclic prime kernels to **arbitrary
finite abelian kernels**. Each core has the form
\[
H_i=V_i\rtimes C_{p_i^{t_i}},
\]
where every prime divisor q of |V_i| satisfies q ≡ 1 (mod p_i), and the
complement acts by a scalar automorphism of exact order p_i on every Sylow
component. Thus the action is fixed-point-free and preserves every subgroup
of V_i.

For m=|V|, d=D(V), and z=p^t, the normal-subgroup classification gives
\[
D(V\rtimes C_{p^t})=d\frac{z-1}{p-1}+zm.
\]
The center of every quotient of H is a p-group. Consequently, if two cores
have disjoint prime supports, Goursat's common quotient is trivial; the same
holds between either core and a cyclic correction C_n whose order is
coprime to both supports. Therefore all normal subgroups of
H_1 × H_2 × C_n split, and the exact target is
\[
\frac{\sigma(n)}n=
\frac{2|H_1||H_2|}{D(H_1)D(H_2)}.
\]

The reproducible program is **research/search_two_abelian_scalar_cores.cpp**.
It enumerates every eligible abelian kernel type and every complement
exponent subject to the total order bound, retaining only cores with
D(H)<2|H| (a necessary condition because all other factors have
abundancy greater than one). It then checks every pair of cores with
disjoint prime supports and every possible odd cyclic correction coprime
to both supports.

The run produced:
- eligible abelian-kernel configurations: 479,193;
- core records with D(H)<2|H|: 686,759;
- pairs with disjoint prime supports and product order within the bound:
  442,787;
- correction multiples tested exactly: 39;
- exact hits: **zero**.

The code uses Birkhoff's formula for subgroup counts of each abelian
primary component, exact integer arithmetic for the rational target, and
a divisor sieve for sigma. The bound is 38,886,939 throughout.

This search includes arbitrary finite abelian kernels in each of two
nonabelian factors, but it requires disjoint prime supports between the
factors and a cyclic correction coprime to both. It does not cover
non-scalar actions, nonabelian kernels, shared-support products, or
three or more nonabelian factors. It is a bounded negative result for this
construction family, not a universal lower bound and not an infinitude proof.


## Family VI: two arbitrary abelian-module cores with distinct action primes

The disjoint-support restriction in Family V can be removed when the two
cores have **different action primes**. Let
\[
H_i=V_i\rtimes C_{p_i^{t_i}},\qquad p_1\ne p_2,
\]
with the same scalar fixed-point-free hypotheses on each abelian kernel.
For every normal quotient H_i/N_i, its center is a p_i-group. A Goursat
common quotient between H_1 and H_2 is therefore both a p_1-group and a
p_2-group, hence trivial. The same argument shows that a cyclic correction
C_n splits from both cores whenever p_1 and p_2 do not divide n. No
coprimality is required between the kernel orders |V_1|, |V_2|, or between
n and those kernel orders. Thus this search includes overlapping kernel
prime supports and corrections sharing kernel primes.

The exact target remains
\[
\frac{\sigma(n)}n=
\frac{2|H_1||H_2|}{D(H_1)D(H_2)},
\]
but now only the distinct-action-prime condition and
gcd(n,p_1p_2)=1 are imposed.

The reproducible program is
**research/search_two_abelian_scalar_cores_distinct_actions.cpp**. It
generates the same 479,193 eligible abelian-kernel configurations and
686,759 core records as Family V, then checks all pairs with distinct
action primes and all admissible cyclic corrections. It checked:
- pairs with distinct action primes and product order within the bound:
  471,585;
- exact correction multiples tested: 65;
- exact hits: **zero**.

This strictly broadens Family V: it allows the two kernels to share any
prime factors, and allows the correction to share kernel primes as well.
It still excludes pairs with the same action prime, non-scalar actions,
nonabelian kernels, and products with three or more nonabelian factors.
It is a bounded result, not a universal lower bound or an infinitude proof.


## Family VII: three arbitrary abelian-module cores with distinct action primes

The same center-of-quotients argument extends to three cores with pairwise
distinct action primes. If H_i has action prime p_i, every normal quotient
H_i/N has p_i-group center. First the pairwise Goursat argument splits
H_2 × H_3. Any p_1-group quotient of that product must then be trivial:
its restrictions to H_2 and H_3 would be p_1-group quotients, but a
nontrivial p_1-group quotient of H_j would be its own center, contradicting
that its quotient center is a p_j-group. Thus H_1 also splits from the
product, and the normal-subgroup sum factors across all three cores.
A cyclic correction C_n splits if none of p_1,p_2,p_3 divides n.
The kernels may share prime factors with one another and with n.

The exact search program is **research/search_three_abelian_scalar_cores.cpp**.
It checks every triple of arbitrary abelian scalar cores with pairwise
distinct odd action primes and every possible odd cyclic correction, subject
to total order at most 38,886,939. It found:
- eligible abelian-kernel configurations: 4,167;
- core records: 5,979;
- distinct-action-prime core pairs that can extend to a third core:
  18,363;
- admissible triples: 6,187;
- triples whose reduced correction denominator fits the order bound:
  **zero** (all 6,187 have denominator larger than the maximum possible n);
- correction multiples tested: zero;
- exact hits: **zero**.

This is a denominator obstruction within the stated finite search, not a
universal lower bound. The search excludes equal action primes, non-scalar
actions, nonabelian kernels, and four-or-more nonabelian factors.


## Family VII: three pairwise-coprime cyclic prime-kernel Frobenius cores

I also checked products of three cores
\[
H_i=C_{q_i}\rtimes C_{p_i^{t_i}},
\]
where each \(p_i,q_i\) is an odd prime, \(p_i\mid q_i-1\), and the
action has exact image order \(p_i\). The three supports
\(\{p_i,q_i\}\) are required to be pairwise disjoint, and the final
cyclic correction must be coprime to all six support primes. For one core,
\[
|H_i|=p_i^{t_i}q_i,\qquad
D(H_i)=(q_i+1)\frac{p_i^{t_i}-1}{p_i-1}+p_i^{t_i}q_i.
\]
Disjoint supports make all three direct-product normal-subgroup sums
multiplicative. The required correction is therefore
\[
\frac{\sigma(n)}n=
\frac{2|H_1||H_2||H_3|}{D(H_1)D(H_2)D(H_3)}.
\]

Every core has order at least 21, so each individual core in a triple
has order at most \(N_0/21^2=88,179\), and the correction satisfies
\(n\le N_0/21^3=4,199\). The exact program
**research/search_three_cyclic_cores.cpp** enumerates all such cores,
retaining the necessary condition \(D(H_i)<2|H_i|\), and then every
triple with pairwise disjoint supports and product order at most \(N_0\).
It found:
- eligible individual cores: 3,899;
- disjoint-support pairs within the pair bound: 12,643;
- admissible triples within the total-order bound: 3,454;
- triples whose reduced correction denominator exceeds the maximum
  possible correction order: **3,454**;
- correction multiples tested: 0;
- exact hits: **zero**.

Thus every triple in this bounded family is excluded immediately by the
reduced-denominator divisibility condition: if the reduced target is \(a/b\),
then \(b\mid n\), but \(b>N_0/(|H_1||H_2||H_3|)\). The pairwise-disjoint
supports guarantee pairwise coprime full core orders, and the correction is
also checked against every support prime; hence the normal-sum factorisation
used in the target equation is valid. This is a finite exclusion for three
cyclic prime-kernel factors only. It does not cover arbitrary abelian kernels,
shared-support triples, non-scalar actions, or four or more nonabelian factors,
and it is not a universal lower bound.


## Audit correction: three-core support coprimality

An audit of `research/search_three_abelian_scalar_cores.cpp` found that the earlier version checked only that the complement/action primes were distinct. That did **not** ensure pairwise coprimality of the full core orders: distinct action primes can still have a shared kernel prime, or a kernel prime in one core can equal the complement prime in another. It also checked the cyclic correction against the action primes only, rather than against the full core product. Consequently the earlier three-core zero-hit result and its denominator-filter conclusion are withdrawn as a valid exclusion.

The search has now been corrected to require \(\gcd(|H_i|,|H_j|)=1\) for every pair of cores and \(\gcd(n,|H_1H_2H_3|)=1\) for the cyclic correction. These are the full coprimality hypotheses needed for the Goursat splitting and normal-sum multiplicativity used by the target equation. The corrected run has not yet been completed; no replacement count or conclusion is claimed here.


## Independent exact check: three cyclic prime-kernel cores

To cross-check the three-core arithmetic with a separate implementation, I searched all triples
\[
H_i=C_{q_i}\rtimes C_{p_i},\qquad p_i<q_i\text{ prime},\quad p_i\mid(q_i-1),
\]
with pairwise coprime full core orders, together with an odd cyclic correction \(C_n\) coprime to all three cores. For each core,
\[
|H_i|=p_iq_i,\qquad D(H_i)=1+q_i+p_iq_i.
\]
The exact target is
\[
\frac{\sigma(n)}n=\frac{2|H_1||H_2||H_3|}{D(H_1)D(H_2)D(H_3)}.
\]

The complete individual-core cutoff is \(p_iq_i\le 38,886,939/(21\cdot55)=33,668\): any pair of distinct-support cores has product order at least \(21\cdot55\). The enumeration gives 1,141 eligible cores. Among their pairwise-coprime triples, the minimum core-product order is 435,435, attained by \((p,q)=(3,13),(5,11),(7,29)\). Hence the correction satisfies \(n\le89\). The meet-in-the-middle search checked 17,718,345 exact rational-ratio pair lookups, requiring full pairwise coprimality of core orders and \(\gcd(n,|H_1H_2H_3|)=1\). It found **zero exact hits**.

Reproducible source: research/search_three_cyclic_prime_cores.cpp. This is an independent exclusion only for three prime-kernel, exponent-one Frobenius cores within the stated total-order bound. It does not settle the corrected broader search over arbitrary abelian kernels or higher complement exponents.


## Corrected three-arbitrary-abelian-core rerun

The corrected `research/search_three_abelian_scalar_cores.cpp` was compiled with g++ -O3 and rerun after adding the full-order coprimality filters described above. The run reports:
- abelian-kernel configurations: 4,167;
- retained core records: 5,979;
- pairs with coprime full core orders inside the pair bound: 17,043;
- triples with pairwise coprime full core orders and product at most 38,886,939: 3,814;
- triples whose reduced correction denominator exceeds the maximum possible correction order: **3,814**;
- correction multiples tested: 0;
- exact hits: **zero**.

For every admissible triple, if the reduced target is \(a/b\), then \(b\mid n\). In all 3,814 cases, \(b\) exceeds \(\min(38,886,939/(|H_1H_2H_3|),4,200)\), so no cyclic correction can fit the total-order bound. Unlike the withdrawn run, this rerun enforces pairwise coprimality of the full core orders and coprimality of the correction with the full core product. This is a valid bounded exclusion for the enumerated three-factor scalar-action family, subject to the stated normal-subgroup classification and exact arithmetic implementation; it is not an infinitude proof or a universal lower bound.


## Family VIII: ratio-key search for three coprime prime-kernel cores

A second, ratio-indexed search checks the smaller subfamily
\[
H_i=C_{q_i}\rtimes C_{p_i},\qquad p_i,q_i\text{ odd primes},\quad
p_i\mid q_i-1,
\]
with pairwise coprime full core orders and a cyclic correction coprime to
their product. Here
\[
|H_i|=p_iq_i,\qquad D(H_i)=1+q_i+p_iq_i.
\]
For a correction \(n\), the exact target is
\[
\frac{D(H_1)}{|H_1|}\frac{D(H_2)}{|H_2|}\frac{D(H_3)}{|H_3|}
=\frac{2n}{\sigma(n)}.
\]
The program indexes reduced core abundancy ratios and looks up the exact
third ratio required by each pair and each possible correction. It does not
pre-exclude any correction prime: coprimality is checked against the selected
full core product. This matters because, for example, the pairwise-coprime
cores \((p,q)=(5,11),(7,19),(17,103)\) admit \(n=3\) under the total-order
bound, even though that triple does not satisfy the Leinster identity.

A pair of pairwise-coprime cores has order product at least \(21\cdot55\),
so each core is at most \(N_0/(21\cdot55)=33,668\). A third core has order
at least 21, giving \(n\le N_0/(21\cdot55\cdot21)=1,603\). The exact run
of **research/search_three_cyclic_prime_cores.cpp** produced:
- eligible cores: 1,141;
- pair checks after order and coprimality pruning: 13,305;
- exact ratio lookups: 13,305;
- matching third-core ratios: **zero**;
- admissible triples: zero;
- exact hits: **zero**.

This is a finite exclusion for three Frobenius cores with complement order
exactly \(p_i\) and pairwise coprime full orders. It is independent of, and
narrower than, the earlier search allowing prime-power complements.
