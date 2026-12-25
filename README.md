# Odd-order Leinster groups — Lean formalisation

Research target: prove or disprove whether there are infinitely many pairwise
non-isomorphic nonabelian finite groups of odd order satisfying

\[
D(G)=\sum_{N\triangleleft G}|N|=2|G|.
\]

## Strategy status

**Theta lifting is shelved and is not an active research direction.** Do not
spend further time on theta lifts, theta-style prime recovery, or Lean
formalisation of that route unless this decision is explicitly reversed.
The infinitude problem remains open in this repository; pursue independent
structural constructions or obstructions instead.

See research/strategy-status.md for the standing decision.

## Lean-formalised odd-order examples

### First example: order 38,886,939

Take
\[
H=(C_7\times C_{13}\times C_{19})\rtimes C_{27},
\qquad G=H\times C_{833},
\]
where the complement acts through its quotient of order 3 by a nontrivial
scalar on each prime-order factor.

The normal-subgroup sums are
\[
D(H)=75803,\qquad D(C_{833})=\sigma(833)=1026,
\]
and
\[
75803\cdot1026=2\cdot38886939.
\]
The normal-subgroup classification and product splitting are formalised in
Leinster.CandidateProductSplit and its imported modules.

### Second example: order 164,633,066,325

Take
\[
H=C_{87451}\rtimes C_{27},\qquad G=H\times C_{69725},
\]
where the action is scalar multiplication by 69631 modulo 87451. The exact
normal-subgroup sums are
\[
D(H)=3806985,\qquad \sigma(69725)=86490,
\]
and
\[
3806985\cdot86490=2\cdot164633066325.
\]
The core normal-subgroup classification and the resulting Leinster identity
are formalised in Leinster.SecondCandidateProductSplit and its imports.
The two formalised examples have different orders, so they are non-isomorphic.

## Third example (group proof written; Lean formalisation outstanding)

Let
\[
V=(C_7)^2\times C_{13}\times C_{19},\qquad
H=V\rtimes C_3,\qquad G=H\times C_{103697},
\]
with a fixed-point-free scalar action on each Sylow component. The proposed
normal-subgroup sum is
\[
D(H)=65989,
\]
while
\[
\sigma(103697)=114114.
\]
The exact identity is
\[
65989\cdot114114=2\cdot3765134373.
\]
The arithmetic is certified in Leinster.ModuleKernelArithmetic. The
complete group-theoretic classification and product argument are written in
research/module-candidate-proof.md. Thus this is a proved third example, but
its semidirect-product classification has not yet been formalised in Lean.

## Finite search results

research/search_all_abelian_module_towers.cpp searches the following
restricted construction:

- kernel order (m\le 10^8), with every prime divisor (p\equiv1\pmod3);
- every abelian (p)-group type for each primary order (p^e), using
  Birkhoff's subgroup-count formula;
- complement C_{3^t}, 1 ≤ t ≤ 34, acting through a quotient of order 3 by
  scalar order-three automorphisms on each primary component, so every
  subgroup of the abelian kernel is invariant;
- odd cyclic correction order (n\le10^8), coprime to 3.

The corrected search reduces the target fraction before applying denominator
bounds. The exponent cutoff is exhaustive for these bounds: if
\(g=\gcd(4mq, (2m+D(V))q-D(V))\), then \(g\mid4mD(V)\), so the reduced
denominator satisfies \(b>(q-1)/(4m)\). With \(m,n\le10^8\), this forces
\(3^t\le4\cdot10^{16}\), hence \(t\le34\).

The search was run in disjoint exponent intervals covering \(1\le t\le34\).
It examined 6,992,352 eligible kernel orders and 7,310,147 abelian-kernel
configurations, with 3,962,479 active target cases and 47,791,189 correction
multiples. It found exactly the three arithmetic hits listed above.

A second fixed-point-free C3-module scan also allowed non-scalar
representations (both nontrivial eigenspaces for p ≡ 1 mod 3, and
irreducible quadratic modules for p ≡ 2 mod 3). With m ≤ 1,000,000,
n ≤ 20,000,000, and t ≤ 29, it found the same three hits and no additional
ones.

This is a finite, construction-specific search. It is not a proof that no
other examples exist, and it does not establish infinitude.

## Build

The project pins Lean and Mathlib to v4.38.0-rc2. GitHub Actions runs the
Lean checks and the full lake build Leinster target.

## Remaining goals

- [x] Define the normal-subgroup order sum and Leinster predicates.
- [x] Formalise the first nonabelian odd-order Leinster group.
- [x] Formalise a second, different-order nonabelian odd-order Leinster group.
- [ ] Formalise the third elementary-module candidate.
- [ ] Find a repeatable construction and prove infinitude.

No infinitude claim is made until a genuine unbounded construction and all
group-theoretic steps are proved.


## Sub-record search update

An exact bounded search over every odd prime action order in the cyclic-kernel
scalar family C_m ⋊ C_(p^t), with odd cyclic correction, found no group of
order below 38,886,939; the only hit up to that bound is the existing first
example itself. A separate rank-two elementary-abelian kernel search found
no hits. Details and reproducible C++ programs are indexed in
research/subrecord-scalar-core-search.md. These are family-specific finite
searches, not a proof that no smaller odd-order Leinster group exists.


The sub-record search has also been extended to every finite abelian kernel
with scalar fixed-point-free action of any odd prime order (not just cyclic
kernels). Across 1,377,424 abelian-kernel configurations, the only hit up to
the current 38,886,939 bound is the existing first example. See
research/subrecord-scalar-core-search.md and
research/search_all_abelian_scalar_modules.cpp. This remains a
construction-specific computational result, not a universal lower bound.


The search now also covers all finite abelian scalar kernels for every odd
prime action order, and products of two coprime prime-kernel Frobenius cores.
Neither search found a smaller example. Full exact search scopes, counts and
programs are in research/subrecord-scalar-core-search.md.


A further search now checks products of two arbitrary finite abelian-module
scalar semidirect cores, with disjoint prime supports and a coprime cyclic
correction. It found no examples up to the current 38,886,939 bound. The
program and exact scope are documented in
research/search_two_abelian_scalar_cores.cpp and
research/subrecord-scalar-core-search.md.


The two-core search has now been broadened further: arbitrary abelian scalar
kernels may share prime factors, provided the two action primes differ.
The cyclic correction may also share kernel primes (but not either action
prime). No examples were found below 38,886,939; see
research/search_two_abelian_scalar_cores_distinct_actions.cpp.


The three-core arbitrary-abelian search is now justified by a
derived-subgroup Goursat argument: distinct action primes suffice even when
kernel primes overlap, and the correction need only avoid the action primes.
It checked 6,187 triples; every reduced correction denominator exceeded the
available correction order, so there were no hits. The proof and exact
search scope are documented in research/subrecord-scalar-core-search.md and
research/search_three_abelian_scalar_cores.cpp.


A separate ratio-indexed search of three pairwise-coprime prime-kernel
Frobenius cores (complement order exactly prime) checked all odd corrections
up to 89. It found no matching third-core ratios in 17,718,345 pair lookups.
The exact scope and counts are in research/subrecord-scalar-core-search.md
and the program is research/search_three_cyclic_prime_cores.cpp.
