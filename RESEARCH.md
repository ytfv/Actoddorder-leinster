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

## Variable-complement and elementary-module searches (2026-12-25)

The order-three cyclic-complement search was expanded to allow arbitrary
prime powers in the cyclic kernel parameter m (not just squarefree m).
The initial M=N=100,000,000 run reported only the two already recorded
cyclic-kernel corrections, but its code applied the denominator bound
before reducing the target fraction. That could discard valid cases.
The cyclic search code has now been corrected; the full 100-million rerun
is pending. An independent corrected search with M=50,000,000,
N=20,000,000, and 1≤t≤23 found only
(m,t,n)=(1729,3,833) and (87451,3,69725).

A separate generalized-action sweep used M=1,000,000, N=20,000,000,
odd primes r≤31, and t≤10, with all prime factors of m congruent to
1 modulo r. It found no additional corrections. This smaller r-sweep
should not be conflated with the M=N=100,000,000 order-three search.

A further search replaced the cyclic complement by E=(C_3)^k acting
through a nontrivial character E→C_3. Let
  S_k = sum_{W ≤ (C_3)^(k-1)} |W|
      = sum_{j=0}^{k-1} [k-1 choose j]_3 3^j.
A crucial correction to the first exploratory calculation is that every
complement subgroup K not contained in ker(χ) contributes |V|, not just
the whole complement E. Thus the correct predicted normal-subgroup sum is
  D(H)=sigma(m) S_k + m (S_{k+1}-S_k),
where S_{k+1} is the subgroup-order sum of E itself. The earlier apparent
k=3 hit (m,n)=(931,881) was spurious because it omitted these intermediate
subgroups; it is explicitly rejected.

With the corrected formula, the exact bounded search found no new
corrections for k≥2 in the tested ranges. This correction is important:
the spurious 22,145,697-order arithmetic match is not a valid candidate
and must not be cited as one.

A further extension allows elementary abelian Sylow modules. For
V=(C_7)^2×C_13×C_19, let C_3 act by nontrivial order-three scalars on
each prime-primary component. The subgroup-order sum of V is
  (1+7+2·7^2)(1+13)(1+19)=29,680.
Then H=V⋊C_3 has order 36,309 and predicted normal-subgroup sum
  36,309+29,680=65,989.
The initial M=N=100,000,000 elementary-module search reported this as
the only match, but it used the same unsafe pre-reduction denominator
filter. The search code has now been corrected and the full rerun is
pending. An independent corrected exact search with M=N=20,000,000,
for elementary modules and action primes r≤101 at t=1, found only this
candidate.
The cyclic correction n=103,697=11^2·857 has sigma(n)=114,114, and
  65,989·114,114=2·(36,309·103,697).
This gives a third mathematically verified odd-order nonabelian Leinster
group, of order 3,765,134,373. The complete group-theoretic argument is
written in research/module-candidate-proof.md. Its Lean formalisation is
still outstanding; the current Lean file checks the exact arithmetic only.

The search was then extended to the full elementary-module tower
V⋊C_(3^t), with the action factoring through C_3. The core sum formula is
  D(H)=D(V) sigma(3^(t-1)) + |V| 3^t.
The initial SPF/divisor-sieve search with |V|≤100,000,000,
n≤100,000,000, and t≤15 reported exactly two matches:
- (|V|,t,n)=(1729,3,833), the earlier cyclic-kernel candidate;
- (|V|,t,n)=(12103,1,103697), the elementary-module candidate above.
However, it used the unsafe pre-reduction denominator filter. The
search code has now been corrected; its full 100-million rerun is
pending. The reproducible C++ search is
research/search_module_tower.cpp.

The search was broadened again from elementary-abelian Sylow modules to
all finite abelian p-group structures in each Sylow component, under
the scalar order-three action on each component. The initial
m,n≤100,000,000, t≤15 run reported three matches:
- (m,t,n,D(V))=(1729,3,833,2240);
- (12103,1,103697,29680);
- (87451,3,69725,111216).
However, the initial code had an unsafe pre-reduction denominator
filter and an unchecked integer conversion. Both have now been fixed;
the full 100-million rerun is pending. An independent corrected Python search over all abelian p-group types
under scalar order-three action, with m,n≤1,000,000 and 1≤t≤26,
found exactly the same three parameter triples. The exponent cutoff is
exhaustive in this smaller box by the same denominator bound. This search covers the
scalar-action family, not arbitrary non-scalar representations. The
reproducible implementation is
research/search_all_abelian_module_towers.cpp.

A second sweep over all abelian p-group kernel types allowed the action
prime r to vary. With m≤1,000,000 and n≤20,000,000, it tested every
odd prime r≤31 with t≤10, and every odd prime 31<r≤101 with t≤6.
Only the same three r=3 matches appeared; no r>3 match was found in
these bounds.

Finally, the order-three action search was broadened to all fixed-point-free
C_3-module structures on abelian p-groups, not just scalar actions:
for p≡1 (mod 3), both nontrivial eigenspaces are allowed independently;
for p≡2 (mod 3), the irreducible quadratic module over F_(p^2) is allowed
(with arbitrary module partition type). The first run reported the same
three parameter triples for m≤1,000,000, n≤20,000,000, and t≤15, but its
Dv cutoff (Dv>N) and pre-reduction denominator test were unsound. The
search has been corrected to use the necessary bound Dv≤6mN, reduce the
fraction before checking the denominator, and range-check before integer
conversion. A corrected Python rerun with m≤1,000,000, n≤20,000,000, and t≤15
found 24 module-structure hits collapsing to the same three distinct
parameter triples. The corrected C++ implementation is
research/search_all_fixedpointfree_C3_modules.cpp; its independent rerun
is still pending.

Search scope and caveat: these are exhaustive finite-box arithmetic
screens, not proofs that no other parameters work and not an infinitude
proof. They identify promising structural families and exact identities;
they do not silently promote arithmetic matches to verified groups.


## Strategy decision (2026-12-25): theta lifting shelved

Theta lifting is **not** an active or approved attack line. Do not allocate further mathematical or Lean-development time to theta lifts, theta-style prime recovery, or formalising that approach unless the project owner explicitly reopens it. Any historical calculations or branches containing theta-related experiments are archival records only; they are not current proof obligations, milestones, or recommended next steps. Do not describe theta lifting as promising, pending, or something to continue. The infinitude problem remains unresolved; future work must use an independent route and must still prove the exact normal-subgroup classification and an actual infinite family.


## New exploratory note: odd Frobenius-factor reduction

See [research/odd-frobenius-factor-review.md](research/odd-frobenius-factor-review.md)
for the corrected Leinster equation, the cyclic-prime test case, and the
resulting parity/square necessary conditions. The Goursat parametrisation
still requires a complete proof; this note does not establish an infinite
family.
