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
If two cores have disjoint prime supports, their full orders are coprime.
Any common Goursat quotient has order dividing both core orders, so it is
trivial. The same order argument splits a cyclic correction C_n whose order
is coprime to both full core orders. Therefore all normal subgroups of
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

The correct splitting argument uses the derived subgroup, not just the
center of quotients. For
\[
H_i=V_i\rtimes C_{p_i^{t_i}},
\]
the scalar action is fixed-point-free, so \([V_i,C_{p_i^{t_i}}]=V_i\) and
\[
H_i'=V_i,\qquad H_i/H_i'\cong C_{p_i^{t_i}}.
\]
If \(Q\) is a common quotient of \(H_1\) and \(H_2\), then \(Q'\)
is an image of either abelian kernel and is therefore abelian. Moreover,
\(Q/Q'\) is a quotient of both \(C_{p_1^{t_1}}\) and
\(C_{p_2^{t_2}}\). For distinct action primes this quotient is trivial.
Thus \(Q=Q'\) is abelian, forcing \(Q'=1\) and \(Q=1\). Goursat
therefore gives splitting even when the kernels share primes.

A common quotient of \(H_i\) and a cyclic group \(C_n\) is abelian,
hence a quotient of \(H_i/H_i'\cong C_{p_i^{t_i}}\). It is trivial
whenever \(p_i\nmid n\). Thus the correction may share kernel primes;
it only needs to avoid the action primes.

The exact target remains
\[
\frac{\sigma(n)}n=
\frac{2|H_1||H_2|}{D(H_1)D(H_2)},
\]
with distinct action primes and \(\gcd(n,p_1p_2)=1\).

The reproducible program is
**research/search_two_abelian_scalar_cores_distinct_actions.cpp**. It
generates 479,193 eligible abelian-kernel configurations and 686,759
core records, then checks 471,585 pairs with distinct action primes and
the admissible cyclic corrections. It tested 65 exact correction multiples
and found **zero** hits.

This allows shared kernel primes between the two cores and between the
correction and the kernels. It still excludes equal action primes,
non-scalar actions, nonabelian kernels, and products with three or more
nonabelian factors. It is a bounded result, not an infinitude proof.

## Family VII: three arbitrary abelian-module cores with distinct action primes

The derived-subgroup argument also proves splitting for three cores with
pairwise distinct action primes. Let
\[
H_i=V_i\rtimes C_{p_i^{t_i}},\qquad p_1,p_2,p_3\text{ distinct}.
\]
For \(B=H_2\times H_3\), one has
\[
B'=V_2\times V_3
\]
which is abelian, while
\[
B/B'\cong C_{p_2^{t_2}}\times C_{p_3^{t_3}}.
\]
If \(Q\) is a common quotient of \(H_1\) and \(B\), then \(Q'\)
is abelian, and \(Q/Q'\) is a quotient both of the
\(p_1\)-group \(H_1/H_1'\) and of the product of the
\(p_2\)- and \(p_3\)-groups \(B/B'\). Since the action primes are
pairwise distinct, \(Q/Q'=1\). Hence \(Q=Q'\) is abelian and therefore
trivial. This splits \(H_1\) from \(H_2\times H_3\); the same
two-factor argument splits \(H_2\) and \(H_3\). A cyclic correction
\(C_n\) splits if none of \(p_1,p_2,p_3\) divides \(n\), since a
common quotient would be abelian and simultaneously a quotient of
incompatible action-prime cyclic groups. Kernel primes may be shared
between the cores and with \(n\).

The exact search program is **research/search_three_abelian_scalar_cores.cpp**.
It checks every triple of arbitrary abelian scalar cores with pairwise
distinct odd action primes and every possible odd cyclic correction,
subject to total order at most 38,886,939. The corrected run reports:
- eligible abelian-kernel configurations: 4,167;
- core records: 5,979;
- distinct-action-prime core pairs that can extend to a third core:
  18,363;
- admissible triples: 6,187;
- triples whose reduced correction denominator exceeds the maximum
  possible correction order: **6,187**;
- correction multiples tested: 0;
- exact hits: **zero**.

For each triple, if the reduced target is \(a/b\), then \(b\mid n\).
In all 6,187 cases, the denominator exceeds the maximum possible correction
order under the total-order bound, so no correction can work. This is a
bounded denominator obstruction for the stated scalar-action family,
not a universal lower bound or an infinitude proof.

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


## Audit correction: common-quotient argument for distinct action primes

An earlier audit correctly noticed that the statement “the center of every
quotient is a \(p_i\)-group” does not by itself imply that a common quotient
is a \(p_i\)-group: a centerless nonabelian quotient is not ruled out by
that observation alone. The earlier Family VI/VII explanation was therefore
incomplete.

For the scalar fixed-point-free cores used here, the conclusion is rescued
by the stronger fact \(H_i'=V_i\), with \(V_i\) abelian and
\(H_i/H_i'\cong C_{p_i^{t_i}}\). The derived-subgroup argument now
written in Families VI and VII proves that any common quotient for distinct
action primes is trivial. Accordingly, the search conditions of pairwise
distinct action primes and correction coprime only to those action primes
are valid; full core-order coprimality is sufficient but unnecessarily
restrictive. The three-core search has been restored to these broader,
correct filters and rerun.

## Corrected three-arbitrary-abelian-core rerun

The three-core program was rerun using the derived-subgroup splitting
criterion. It allows shared kernel primes across cores and between the
correction and kernels, while requiring pairwise distinct action primes
and requiring the correction to avoid those action primes. The compiled
g++ -O3 run reports:
- abelian-kernel configurations: 4,167;
- retained core records: 5,979;
- pairs with distinct action primes inside the pair bound: 18,363;
- triples with pairwise distinct action primes and product at most
  38,886,939: 6,187;
- triples whose reduced correction denominator exceeds the maximum
  possible correction order: **6,187**;
- correction multiples tested: 0;
- exact hits: **zero**.

For every triple, the reduced target \(a/b\) forces \(b\mid n\).
All 6,187 denominators exceed the available correction bound, so the
entire enumerated three-factor scalar-action family is excluded within
the stated total-order range. This result depends on the derived-subgroup
common-quotient lemma above; it does not assert anything about equal action
primes, non-scalar actions, nonabelian kernels, or constructions outside
this family.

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
