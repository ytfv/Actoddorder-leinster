# Mathematical audit of the proposed classification manuscript

## Status

The manuscript is a research draft, not a proved classification. Its
elementary core can be repaired, but the general-group and almost-simple
classification sections contain structural gaps. The tables should not be
presented as established theorems until those gaps and the family-by-family
centralizer calculations have been resolved.

## Definite repairs required

### A. Theorem 1: replace the Frattini argument

The proposed proof chooses \(E\cong C_2^3\) and asserts
\(H=O(G)N_H(E)\) for the inverse image \(H\) of a quotient centralizer.
This is not justified: \(E\) need not be a Sylow 2-subgroup of \(H\), which
is the hypothesis needed for that Frattini argument.

The theorem's statement is correct. Replace its proof with the direct
argument in CorrectedCore.md: if an order-three element \(x\) centralizes
\(E\), either \(x\in O(G)\), contradicting the local \(3'\)-condition,
or \(xO(G)\) has order 3 and centralizes \(EO(G)/O(G)\cong C_2^3\),
contradicting the quotient condition.

### B. Generalized Fitting subgroup

The assertion that \(O_2(G)=1\) gives
\(F^*(G)=L_1\times\cdots\times L_k\) with each \(L_i\) simple is false.
Components are quasisimple; their product can be a central product.
The simple direct-product description is valid only after passing to the
appropriate central quotient. This invalidates any subsequent step that
uses a direct-product decomposition without tracking component centres.

### C. The two-component reduction is not established

Theorem 3 assumes a direct product \(F^*(\bar G)=L_1\times L_2\), then
uses coordinatewise centralizers and outer automorphism classes. The
quasisimple/central-product issue above has not been handled. In addition,
the permutation action on components and the lifts of outer automorphisms
must be included in the proof, not silently discarded.

### D. The key lemma in the almost-simple extension section is false as stated

The lemma says that a rank-three elementary abelian subgroup \(E\) in an
almost-simple extension must have \(E\cap L\) of rank exactly 2. The
hypothesis \(L\) satisfies \((\ast)\) gives only an upper bound of 2.
It gives no lower bound: the image of \(E\) in
\(G/L\leq\operatorname{Out}(L)\) may itself have rank 2 or 3.
Thus the asserted “if and only if” criterion does not cover all possible
rank-three subgroups. It can only be used after separately proving a
suitable bound on the 2-rank of the relevant outer quotient and analysing
the possible intersection ranks.

### E. The three-component central-cover example has a gap

In the proposed proof for
(SL_2(5)^3/\langle(z,z,z)\rangle), the argument only controls the
coordinate in which the chosen order-three element is noncentral. The
other coordinates may be unrestricted copies of (SL_2(5)), and their
elements of order 4 square to (z=-I). Thus the step from a square lying
in the diagonal centre to the assertion that every coordinate is
\(\pm1\) is not justified. The example may still satisfy the condition,
but the submitted proof does not establish it. A replacement must analyse
the full preimage of an elementary abelian subgroup, including lifts whose
squares equal the diagonal central involution.

## Claims that remain unsupported rather than disproved here

1. The complete simple-group list in Theorem A. It requires a verified
   centralizer-class analysis for every family and every sporadic class.
2. The detailed parameter conditions for \(L_4^\epsilon(q)\),
   \(PSp_4(q)\), \(PSp_6(3^n)\), and the exceptional groups.
3. The sporadic centralizer tables. A centralizer order alone gives only
   the order of its Sylow 2-subgroup, not its elementary abelian rank.
4. The outer-automorphism extension tables, especially the
   graph/field/diagonal combinations and the orthogonal similitude/spinor
   norm analysis in the \(L_4^\epsilon(q)\) case.
5. The claimed completeness of the two-component and Suzuki-component
   classifications in the presence of quasisimple components and central
   products.

These items are not labelled “open problems” in the mathematical
literature by this audit. They are proof obligations not discharged by the
submitted manuscript.

## Lean project policy

- Do not use sorry, axiom, or an opaque placeholder to certify an
  unproved group-theoretic statement.
- Keep definitions and elementary lemmas separate from CFSG-dependent
  classification theorems.
- A theorem is marked formalized only after the pinned Lean build succeeds.
- Keep a theorem-by-theorem status table with explicit dependencies and
  references for every finite-group centralizer calculation.
