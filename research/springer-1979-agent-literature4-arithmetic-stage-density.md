# Large arithmetic stages are dense, not merely cocompact

Conditional full rational commensurator branch, same notation as
`springer-1979-agent-literature4-relative-congruence-kernels.md`:
G=PSL₂(Q), L=H_S, B=G//L, V=closure(L) compact open, S finite nonempty.
The finite-prime condition and CSP argument in that note prove that
D_T=closure_B(Γ_T), Γ_T=PSL₂(Z[1/T]), has no nontrivial continuous finite
quotient whenever T contains π(V)∪{2,3}. If T also contains S, B=D_T V.
Here π(V) is the finite set of primes occurring in finite quotients of V.

**New strengthening: D_T=B for every such T.** In fact Γ_T is commensurated
by G: each rational conjugation preserves a finite-index congruence
subgroup's S-integrality. Explicitly at the finitely many primes q∉T
where g or its inverse is nonintegral, choose sufficiently deep
principal congruence subgroups, so conjugating them by g stays integral.
The same applies to g⁻¹, giving both finite indices. For every g∈G the
closed subgroup closure_B(Γ_T ∩ g Γ_T g⁻¹) has finite index in D_T and
g D_T g⁻¹ (closure of a finite coset cover remains a finite coset cover).
A finite-index closed subgroup is open, and its normal core gives a
continuous finite quotient. Since BOTH D_T and its conjugate have no
nontrivial such quotient, their intersection closure equals both.
Thus G normalizes D_T; density and closedness give D_T⊳B.
The quotient B/D_T is compact because B=D_T V, totally disconnected
because it is a quotient of a tdlc group by a closed normal subgroup
(and in fact is the continuous image of V). If nontrivial, it has a
nontrivial finite quotient, impossible because the simple rational
G has dense image and no nontrivial finite quotient. Hence D_T=B.

Consequences:

1. B is a completion of a SINGLE finitely generated arithmetic group
   Γ_T, not just an increasing union of arithmetic closures. Every
   finite-index subgroup of Γ_T is dense, as the closure is finite-index
   closed in B. More generally any proper closed normal subgroup of B
   intersects Γ_T trivially, using the Margulis normal subgroup theorem
   for this irreducible S-arithmetic lattice: a nontrivial normal
   subgroup is finite (trivial in the projective centerless lattice,
   since its centralizer has finite index and is Zariski dense) or
   finite index. In particular B has no nontrivial continuous discrete
   quotient, for an open kernel intersects Γ_T densely in the kernel.
2. For every compact open W≤B, Γ_T∩W is dense in W. The completion
   B=Γ_T//(Γ_T∩W) is faithful if W has trivial B-normal core (e.g. the
   original V); the coset action of Γ_T is already transitive.
3. Stronger than needed for cocompactness, all Γ_T with sufficiently
   large finite T give the SAME topology's completion. This does not
   identify that topology as the S-congruence topology: all finite-index
   subgroups of Γ_T are dense and therefore the global profinite
   quotient detects no nonidentity point at all. The selected finite
   quotients of V (or Γ_T∩V) remain uncontrolled.
4. Caprace–Le Boudec, *Bounding the covolume of lattices in products*,
   Proposition 2.3 ([primary PDF](https://adrienleboudec.perso.math.cnrs.fr/covol-prod.pdf)),
   already implies that a compact normal subgroup of a closed cocompact
   D_T lies in a compact normal subgroup of B. Alternatively the compact
   conjugacy orbit of such a compact subgroup is a compact URS, and
   Caprace–Goffer–Lederle–Tsankov, Corollary 1.3
   ([arXiv:2210.16297](https://arxiv.org/abs/2210.16297)) gives the same
   containment. After the tame reduction there are no such nontrivial
   compact normal subgroups. This rules out a compact-kernel modification
   of a putative local quotient, but does not create a linear quotient.
5. Bader–Duchesne–Lécureux ([arXiv:1409.4745](https://arxiv.org/abs/1409.4745))
   amenable IRS radical theorem cannot force B's amenable radical to be
   trivial; nor is a finite covolume subgroup a discrete lattice here.
   The above density strengthens that distinction: Γ_T is nondiscrete
   and dense, so lattice envelope theorems for Γ_T embedded as a lattice
   in B do not apply. The Bader–Furman algebraic-target theorem
   ([arXiv:1802.09931](https://arxiv.org/abs/1802.09931)) requires an actual
   algebraic representation, not a general tdlc target. Creutz
   stationary stabilizer rigidity ([arXiv:2010.13987](https://arxiv.org/abs/2010.13987))
   assumes a higher-rank connected factor, absent here.

No new proof of the tame Shalom–Willis 7.7 conjecture or the NIU gap.
The new exact reduction is that any counterexample B must already
be a nondiscrete faithful tdlc completion of a fixed Γ_T under a topology
whose finite-index subgroups are all dense, and whose rational root
subgroups remain closed discrete. A theorem excluding this topology
would suffice for the full-commensurator branch.
