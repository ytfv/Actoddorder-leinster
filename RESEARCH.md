# Research notes: odd-order Leinster groups

## Objective

Find infinitely many pairwise non-isomorphic finite nonabelian groups of odd order satisfying

    D(G) := sum_{N normal in G} |N| = 2|G|.

A proof must establish the exact normal-subgroup classification used to compute D and a genuinely infinite family (for example, unbounded orders or infinitely many distinct prime supports).

## Known small odd-order example from our earlier search

The project must use this as its baseline; it was supplied in an earlier conversation and was overlooked in the first version of these notes.

Let
    A = C_7 × C_13 × C_19 × C_49 × C_17
and let C_27 act with image of order 3 on C_7, C_13, C_19, and trivially on C_49, C_17. Equivalently, write
    G = ((C_7 × C_13 × C_19) ⋊ C_27) × C_833.

The recorded order is
    |G| = 7 · 13 · 19 · 49 · 17 · 27 = 38,886,939.

The earlier normal-subgroup classification gave the sum as
    D(G) = 13·8·14·20·57·18 + 27·7·13·19·57·18
         = 29,877,120 + 47,896,758
         = 77,773,878
         = 2|G|.

This is a concrete odd-order Leinster example, not merely a numerical ratio candidate. The action is now specified explicitly by the scalars 2 mod 7, 3 mod 13, and 7 mod 19; Lean checks their nontriviality and cube-one identities in Leinster/Scalars.lean. The arithmetic is also checked in Leinster/Candidate.lean. The normal-subgroup classification remains to be formalised and independently verified.

## Literature checked

1. **Joris Nieuwveld, A note on Leinster groups (2020 course note).** The note records two odd-order examples:
   - Brunault's example (C_127 semidirect C_7) × C_(3^4 11^2 19^2 113), order 355433039577;
   - (C_7 semidirect C_(3^2)) × (C_(19^2) semidirect C_5) × C_(11^2·197), order 2710624455.
   The note uses δ(G)=D(G)/|G|, and states multiplicativity when factors have disjoint Jordan–Hölder decompositions. It describes a cyclic-extension method and a recursion for numerical solutions. The displayed ZM-family has an even parameter 2t; that construction cannot simply be quoted as an odd-order family.

2. **S. J. Baishya, On Leinster groups of order pqrs, arXiv:1911.04829.** It proves nonexistence at order pqrs and classifies the p²qr case as Q20 × C19 or Q28 × C13. It records useful structural input: if D(G) ≤ 2|G|, every abelian quotient of G is cyclic; for coprime-order factors, D is multiplicative; and for odd-order Leinster groups, the number of normal subgroups is even.

3. **Tom De Medts and Attila Maróti, Perfect numbers and finite groups (2013).** This is the source cited by Nieuwveld for multiplicativity and the cyclic-extension method. The exact hypotheses (disjoint composition-factor sets, not merely coprime order in arbitrary contexts) must be preserved in formal statements.

4. **Google DeepMind FormalConjectures, Wikipedia/LeinsterGroup.lean.** This contains an open Lean statement of infinitude of Leinster groups, but it is not a proof and is not specific to odd order. It is useful as a comparison for statement design only.

## Structural route for the shared-prime direct product

The factors H and C_833 share the prime 7, so the ordinary coprime-order product theorem cannot be invoked. The needed splitting statement should instead be proved directly using Goursat.

Let X be normal in H×C_833. Write P and Q for its two projections, and let T be the common quotient supplied by Goursat. Since Q is a subgroup of a cyclic group, T is cyclic. Its order divides both |P| (hence |H|=3^3·7·13·19) and |Q| (hence 7^2·17). Therefore the only possible prime divisor of |T| is 7.

Normality of X under conjugation by H forces H to act trivially on T: conjugation changes the first coordinate but leaves the central C_833 coordinate fixed. The 7-primary part of P lies in the C_7-coordinate of V, because H/V≅C_27 has order coprime to 7. On that coordinate the chosen complement generator acts by multiplication by 2 mod 7. Since the induced action on T is trivial, every element coming from that C_7-coordinate is killed by 2−1; this scalar is nonzero mod 7, so the 7-part of T is trivial. Thus T=1, and Goursat forces X=P×Q.

This is the key correction to the earlier warning: it is not enough to note H_ab≅C_27, because Goursat uses quotients of normal projections P≤H. The argument above uses the H-conjugation action on the Goursat quotient itself. It still needs a fully detailed proof that the 7-primary part of P is contained in the module coordinate and that triviality of the induced action kills the common quotient. Once formalised, all normal subgroups of H×C_833 split, and D(H×C_833)=D(H)D(C_833).

The normal-subgroup classification of H itself is as follows. For N⊴H, let W=N∩V and let K be its projection to C_27. If K≤C_9, then the induced subgroup N/W is a graph of a homomorphism K→V/W. Normality under the complement forces the graph image to be fixed by the scalar action. Each scalar is nontrivial, so the fixed-point subgroup of V/W is trivial; hence N=W×K. If K is not contained in C_9, then K=C_27 and [V,K]=V, forcing W=V and N=H. The eight possible W are the coordinate subproducts. This gives

    D(H) = (1+3+9)(1+7)(1+13)(1+19) + |H|
         = 13·2240 + 46683 = 75803.

For C_833, D(C_833)=σ(833)=1026. Therefore, conditional on the two structural classifications above,

    D(H×C_833)=75803·1026=77773878=2·38886939.

The candidate has order 38,886,939, but it is not to be labelled formally verified until both structural arguments are proved.



### Preferred Goursat argument (recorded in `research/candidate-proof.md`)

There is a cleaner route than the direct 7-primary argument above. The dossier
proves that for every normal subgroup K₀ of H, the center of H/K₀ is a
3-group: if K₀=W×D with W<V, any central element must have complement
coordinate in L/D and module coordinate fixed by the order-three action, hence
zero; if W=V, the quotient itself is a 3-group. For N normal in H×C₈₃₃,
Goursat's common quotient P/K_H ≅ Q/K_A is central in H/K_H by normality,
so it is a 3-group. It is also a quotient of a subgroup of C₈₃₃, so its
order divides 833. It must therefore be trivial. This proves every normal
subgroup splits. This center-of-normal-quotients argument is the preferred
formalisation target because it is shorter and does not rely on the special
7-coordinate argument.

## Infinitude remains a separate problem

One finite example does not imply infinitely many. The next construction search must find a parameterised extension preserving the exact normal-subgroup sum, or a second factor with the same required ratio and a rigorous splitting theorem. Taking powers of the candidate is not justified: the factors share primes and their normal-subgroup lattices need not split.

## Formalisation priorities

1. Encode the 38,886,939-order example explicitly as a semidirect product and prove the action laws.
2. Formalise its normal subgroups and verify the exact sum D(G)=2|G| in Lean.
3. Make the definition of D unambiguous and prove elementary lower bounds from the trivial and whole subgroups.
4. Formalise the parity obstruction: for odd-order G, a Leinster equality forces an even number of normal subgroups.
5. Formalise the exact coprime/direct-product theorem with its precise hypotheses.
6. Formalise the normal-subgroup lattice of relevant metacyclic groups C_m semidirect C_n, with explicit action data and all divisibility conditions.
7. Only then formalise a cyclic-extension/recursion equation and search for an odd-order recursion preserving disjoint prime support.

## Research discipline

Finite searches and numerical ratio identities are discovery tools, not infinitude proofs. A proposed family is accepted only after its normal subgroups are classified and the exact sum is verified symbolically. All work in this project is confined to this repository.


## Second odd-order example found by exact search

A bounded exact search over ZM cores with complement order 27 and cyclic corrections found a second candidate:

[
B = operatorname{ZM}(87451,27,69631),qquad
G = B\times C_{25}\times C_{2789}.
]

The ZM parameters are certified arithmetically:
- (87451=7\cdot13\cdot31^2), and \(\gcd(87451,27)=\gcd(87451,69630)=1\).
- (69631^3\equiv1\pmod{87451}\), with (69631\not\equiv1\pmod{87451}); hence the action has image of order 3 and kernel of order 9 in (C_{27}).
- The ZM normal-subgroup formula gives
  \[
  D(B)=\sigma(87451)\sigma(9)+27\cdot87451
      =111216\cdot13+2361177
      =3806985.
  \]
- (2789) is prime, so
  \[
  D(C_{25}\times C_{2789})=\sigma(25)\sigma(2789)
      =31\cdot2790=86490.
  \]
- The two factor orders (2361177) and (69725) are coprime, and
  \[
  3806985\cdot86490
   =329266132650
   =2\cdot(2361177\cdot69725).
  \]

Thus the standard ZM normal-subgroup formula and coprime-order multiplicativity give an odd-order Leinster group of order
\[
|G|=164633066325.
\]

The new Lean arithmetic certificates are in `Leinster/ZMArithmetic.lean` (theorems prefixed `second_zm_`). They check the ZM congruences, divisor sums, coprimality, and final integer identity. **They do not yet formalise the general ZM normal-subgroup classification theorem itself**; that remains a group-theoretic dependency to prove or cite explicitly. This is a second example, not an infinitude argument.

Source for the ZM formula and multiplicativity: De Medts–Maróti, *Perfect numbers and finite groups*, especially the ZM-group normal-subgroup formula and the coprime-composition-factor multiplicativity discussion: https://cage.ugent.be/~tdemedts/preprints/leinster.pdf

## Variable-complement and module searches (2026-12-25)

### Completed scalar order-three search over all abelian kernels

Consider
\[
H=V\rtimes C_{3^t},
\]
where the action factors through a quotient of order three and acts by a
nontrivial scalar of order three on every primary component of the finite
abelian kernel V. Every subgroup of V is then invariant. If
\(m=|V|\), \(d=D(V)\), and \(q=3^t\), the predicted normal-subgroup sum is
\[
D(H)=m q+d\,\sigma(3^{t-1})
    =m q+d(q-1)/2.
\]
For a cyclic correction C_n, the exact target is
\[
\frac{\sigma(n)}n
 =\frac{4mq}{2mq+d(q-1)}.
\]

The reproducible search is research/search_all_abelian_module_towers.cpp.
It enumerates every abelian p-group type in every eligible primary
component with \(m\le10^8\), using Birkhoff's subgroup-count formula,
and tests odd corrections \(n\le10^8\) coprime to 3. The action is
restricted to the scalar order-three family; arbitrary non-scalar
representations are not covered by this search.

An earlier version rejected cases using the unreduced denominator, which
was unsound. The corrected code first reduces the rational target and uses
only safe bounds. In particular, if
\[
g=\gcd(4mq,(2m+d)q-d),
\]
then \(g\mid4md\), so the reduced denominator b satisfies
\[
b>\frac{q-1}{4m}.
\]
Thus \(m,n\le10^8\) forces \(q=3^t\le4\cdot10^{16}\), hence
\(t\le34\). The search was run in disjoint exponent intervals covering
all \(1\le t\le34\).

It examined 6,992,352 eligible kernel orders and 7,310,147 abelian-kernel
configurations, with 3,962,479 active target cases and 47,791,189 correction
multiples. It found exactly these three arithmetic hits:
- \((m,t,n,D(V))=(1729,3,833,2240)\);
- \((m,t,n,D(V))=(12103,1,103697,29680)\);
- \((m,t,n,D(V))=(87451,3,69725,111216)\).

The corresponding groups have orders 38,886,939, 3,765,134,373, and
164,633,066,325, respectively. The first and second constructions are
formalised in Lean. The third has a complete group-theoretic proof in
research/module-candidate-proof.md and certified arithmetic in
Leinster/ModuleKernelArithmetic.lean; its semidirect-product classification
is not yet formalised in Lean. These three examples are pairwise
non-isomorphic, but this finite search does not prove infinitude.

### Other bounded searches

A separate generalized-action sweep used \(m\le1,000,000\),
\(n\le20,000,000\), odd primes \(r\le31\), and \(t\le10\), with all
prime factors of m congruent to 1 modulo r. A further sweep tested
\(31<r\le101\) with \(t\le6\). Only the same three r=3 matches appeared
in these bounds; no r>3 match was found.

For a complement \(E=(C_3)^k\) acting through a nontrivial character
\(E\to C_3\), the correct normal-subgroup sum is
\[
D(H)=\sigma(m)S_k+m(S_{k+1}-S_k),
\]
where \(S_k\) is the subgroup-order sum of \((C_3)^{k-1}\). Every
complement subgroup outside the character kernel contributes |V|. The
earlier apparent k=3 hit (m,n)=(931,881) omitted these intermediate
subgroups and is spurious; it must not be cited as a candidate.

A broader fixed-point-free C3-module search also allows non-scalar
modules:
for p congruent to 1 modulo 3 it permits both nontrivial eigenspaces, and
for p congruent to 2 modulo 3 it permits irreducible quadratic modules over
\(\mathbb F_{p^2}\), with arbitrary module partition type. The corrected
search handles the trivial module explicitly, uses the necessary bound
\(D(V)\le6mN\), reduces before testing denominators, and range-checks
conversions. With \(m\le1,000,000\), \(n\le20,000,000\), and the proven
cutoff \(t\le29\), it examined 86,530 eligible kernel orders, 326,390
module configurations, 981,178 active target cases, and 34,180,146
correction multiples. It found exactly the same three parameter triples
as the scalar-action search and no additional hits. This broader search is
still bounded and does not prove infinitude.

These are finite, construction-specific arithmetic screens. They do not
exclude other kernels, actions, complements, or correction groups, and they
do not establish an infinite family.

## Strategy decision (2026-12-25): theta lifting shelved

Theta lifting is **not** an active or approved attack line. Do not allocate further mathematical or Lean-development time to theta lifts, theta-style prime recovery, or formalising that approach unless the project owner explicitly reopens it. Any historical calculations or branches containing theta-related experiments are archival records only; they are not current proof obligations, milestones, or recommended next steps. Do not describe theta lifting as promising, pending, or something to continue. The infinitude problem remains unresolved; future work must use an independent route and must still prove the exact normal-subgroup classification and an actual infinite family.


## New exploratory note: odd Frobenius-factor reduction

See [research/odd-frobenius-factor-review.md](research/odd-frobenius-factor-review.md)
for the corrected Leinster equation, the cyclic-prime test case, and the
resulting parity/square necessary conditions. The Goursat parametrisation
still requires a complete proof; this note does not establish an infinite
family.


## Sub-record search: scalar semidirect cores

A new exact bounded search is recorded in
[research/subrecord-scalar-core-search.md](research/subrecord-scalar-core-search.md).
It checks all cyclic-kernel cores C_m ⋊ C_(p^t) with fixed-point-free
scalar action of any odd prime image order p, together with odd cyclic
corrections C_n, up to total order 38,886,939. The only hit is the
existing 38,886,939 example; no smaller group occurs in this entire family.
A separate exact search of (C_q)^2 ⋊ C_(p^t) with scalar action
found no hits below the same bound. The programs are
research/search_scalar_cyclic_cores.cpp and
research/search_rank_two_module_cores.cpp; these are computational
search records, not Lean proofs or a universal nonexistence theorem.

The tempting order-18,603 example (C_13 ⋊ C_3) × C_477 is false:
its original proposer withdrew it after extra diagonal normal
subgroups were found. The correction is documented in the search note.


## Nonabelian kernel probes

Two small nonabelian-kernel families were screened as a separate avenue.
For extraspecial kernels P of order p^(1+2d), p≡1 (mod 3), with the
fixed-point-free scalar order-three action, the invariant normal-subgroup
sum is 1+p·S_(2d,p), where S_(k,q) is the sum of the orders of all
subspaces of F_q^k. The exact search p≤4,999, d≤5, t≤15, and correction
n≤20,000,000 found no correction solutions.

For the Heisenberg group of order p^3 with p≡2 (mod 3), using an
irreducible order-three action on P/Z(P) and the fixed center, the
invariant normal-subgroup sum is 1+p+p^3. The corresponding search
p≤10,000, t≤15, and n≤20,000,000 also found no solutions. These are
bounded negative results, not exclusions of general nonabelian kernels.


The scalar-core sub-record search has been widened to **all finite
abelian kernels** with scalar fixed-point-free action of any odd prime order,
not just cyclic or rank-two kernels. The first run considered 1,335,427
eligible (action-prime, kernel-order) pairs and 1,377,424 abelian-kernel
configurations, but its strict D(V)>p|V| pruning had inadvertently excluded
the equality case D(V)=p|V|, which can give an uncorrected Leinster core
when t=1 and n=1. The code now retains equality; the full rerun is pending,
so the earlier one-hit count is provisional. Reproducible program:
research/search_all_abelian_scalar_modules.cpp. Full scope and limitations
are in research/subrecord-scalar-core-search.md.


A further exact search considered products of two coprime prime-kernel
Frobenius cores C_q ⋊ C_(p^t), followed by a coprime odd cyclic correction.
It checked 291,425 coprime core pairs and found no hit below 38,886,939.
See research/search_two_cyclic_cores.cpp and the expanded sub-record note.


## Two arbitrary abelian-module cores (2026-12-25)

A new bounded search broadens the two-core search from cyclic prime kernels
to arbitrary finite abelian scalar kernels. Each factor is
\[
H_i=V_i\rtimes C_{p_i^{t_i}},
\]
with all q|V_i satisfying q ≡ 1 (mod p_i), and a fixed-point-free scalar
action of exact order p_i. For m=|V| and d=D(V),
\[
D(H)=d\frac{p^t-1}{p-1}+p^tm.
\]
The center of every quotient H/N is a p-group. Hence disjoint prime supports
force Goursat common quotients between the two cores, and between a core and
a coprime cyclic correction, to be trivial. The product normal-subgroup sum
therefore factors exactly.

The program research/search_two_abelian_scalar_cores.cpp enumerates all
abelian primary group types by Birkhoff's formula, all admissible complement
exponents, all pairs with disjoint prime supports, and every possible odd
cyclic correction coprime to both. Up to total order 38,886,939 it examined
479,193 abelian-kernel configurations, generated 686,759 cores satisfying
D(H)<2|H|, checked 442,787 disjoint-support pairs, and tested 39 correction
multiples. It found no exact hit.

This is a family-specific bounded search. It does not cover non-scalar
actions, nonabelian kernels, shared-support products, or three-plus
nonabelian factors, and it does not prove a universal lower bound.
See research/subrecord-scalar-core-search.md for the exact hypotheses and
search limits.


## Broader two-core search: distinct action primes (2026-12-25)

A further exact search removes the disjoint-kernel-support restriction.
For two arbitrary abelian scalar cores H_i=V_i ⋊ C_(p_i^t_i)
with distinct odd action primes, the fixed-point-free scalar action gives
H_i'=V_i and H_i/H_i'≅C_(p_i^t_i). If Q is a Goursat common quotient,
then Q' is an image of V_i and hence abelian, while Q/Q' is a quotient of
both distinct-prime cyclic abelianizations. Thus Q/Q'=1, so Q=Q' is
abelian and therefore Q=1. A common quotient with a cyclic correction is
itself abelian and is a quotient of C_(p_i^t_i), hence is trivial whenever
p_i does not divide n. Kernel primes may be shared between the cores and
with n.

The program research/search_two_abelian_scalar_cores_distinct_actions.cpp
checked all 471,585 admissible core pairs from 686,759 core records and
tested 65 exact correction multiples up to total order 38,886,939. It found
no hit. This broadens the previous disjoint-support search but still excludes
equal action primes, non-scalar actions, nonabelian kernels, and three-plus
nonabelian factors. See the sub-record search note for details.


## Three arbitrary abelian-module cores: derived-subgroup audit (2026-12-25)

The initial center-of-quotients explanation was incomplete: a centerless
nonabelian quotient is not excluded merely by knowing the centers of
individual normal quotients. The correct argument uses the derived subgroup.
For each scalar core H_i=V_i⋊C_(p_i^t_i), one has H_i'=V_i, which is
abelian, and H_i/H_i'≅C_(p_i^t_i). For a common quotient Q, Q' is an
image of the abelian derived subgroup and is therefore abelian. The
abelianization Q/Q' is a quotient of the distinct-action-prime cyclic
abelianizations, so it is trivial. Then Q=Q' is abelian, forcing Q=1.
For three cores, apply the same argument to H_1 and H_2×H_3, whose
derived subgroup is V_2×V_3 and whose abelianization has only p_2- and
p_3-primary parts. A cyclic correction splits whenever it avoids all
action primes; it may share kernel primes.

The corrected program research/search_three_abelian_scalar_cores.cpp
therefore retains the distinct-action-prime condition and allows shared
kernel primes and correction/kernel overlap. The exact run reports:
- eligible abelian-kernel configurations: 4,167;
- core records: 5,979;
- distinct-action-prime pairs within the pair bound: 18,363;
- triples within the total-order bound: 6,187;
- triples whose reduced correction denominator exceeds the maximum
  possible correction order: **6,187**;
- correction multiples tested: 0;
- exact hits: **zero**.

For every triple, the reduced target a/b forces b|n. In all 6,187
cases, b exceeds the maximum possible correction order. This is a bounded
exclusion for the stated three-factor scalar-action family, not a universal
lower bound or an infinitude proof.

## Three coprime prime-kernel Frobenius cores (2026-12-25)

The ratio-indexed program research/search_three_cyclic_prime_cores.cpp
checks products of three groups C_q ⋊ C_p with p,q odd primes and p|q−1,
requiring pairwise coprime full core orders and a cyclic correction coprime
to their product. It enumerates 1,141 cores and computes the exact minimum
pairwise-coprime triple order, 435,435, attained by (p,q)=(3,13),(5,11),
(7,29). Thus n≤89. The ratio-indexed run performs 17,718,345 exact
pair lookups, finds zero matching third-core ratios, and has zero admissible
triples or exact hits. It checks every odd correction through 89 and applies
the full correction/core gcd test; it does not pre-exclude 3 or 7.
This is a bounded result for complement order p, not for arbitrary
prime-power complements. See the sub-record search note for details.
