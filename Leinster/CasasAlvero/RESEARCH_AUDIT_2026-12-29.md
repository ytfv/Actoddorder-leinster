# Research audit and formalisation checkpoint — 2026-12-29

## Repository state inspected

Target: ytfv/Actoddorder-leinster, branch casas-alvero-degree20-attack, head
3bf6ba2751918159831dc9c60b0d5768d2ed6ae3.

The Casas–Alvero material is isolated in Leinster/CasasAlvero/; the existing
odd-order Leinster development is separate. The current directory contains
normalisation/resultant notes, automatic-factor reductions, a support-stratum
script, and exploratory computations. It contains no Casas–Alvero Lean
formalisation yet.

## Mathematical facts and their status

1. In characteristic zero, translate the common root of P and P^(n-1) to
   zero and make P monic. Then P = x^n + sum_{j=1}^{n-2} a_j x^j. The
   desired conclusion is that all a_j vanish.

2. Let S={j : a_j != 0}. For i not in S, the Hasse derivative D^[i]P
   vanishes at zero, so that derivative condition is automatic. Only i in S
   impose nontrivial witness conditions. The witness may depend on i; no
   common-witness assumption is allowed.

3. The committed automatic-factor argument gives a_i | R_i for i>=2,
   and a_1^2 | R_1, where R_i=Res(P,D^[i]P). On a fixed support stratum,
   the reduced equations are obtained by dividing out these factors and
   imposing that every supported coefficient is nonzero.

4. The support-size reduction in the cited 2026 work rules out supports of
   size one and two. Thus |S|>=3. This is a literature-derived input in
   this repository, not yet reproved here.

5. Jandhyala's December 2026 preprint claims that every root of a hypothetical
   degree-20 counterexample has multiplicity at most 6. Its README describes
   a finite case analysis using reductions at 2, 5, 17 and 19, two independent
   implementations, and mutation tests; it explicitly says the result is not
   formalised in a proof assistant and the preprint is not peer reviewed.
   Treat the bound as a conditional external input until its complete
   verification package is independently reproduced/audited.

6. In the centred normal form, the multiplicity of the root zero is min(S).
   Conditional on the degree-20 multiplicity bound, min(S)<=6. For support
   triples this leaves choose(18,3)-choose(12,3)=596 candidates, rather than
   816. Any degree-20 counterexample would also have at least four distinct
   roots, since each root multiplicity is at most 6.

## What the current computations do — and do not — establish

- The existing script tests a fixed support by forming the reduced resultants
  and adding z*product(a_j)-1=0. A unit Groebner basis over Q is a valid
  certificate that this torus stratum has no points over C.
- Three sample support triples are recorded as empty; one sample timed out.
  This is not an exhaustive computation.
- A square system of |S| equations in |S| variables is not automatically
  inconsistent. Nor does checking only support size three settle supports
  of size four or more.
- Weighted homogeneity implies that any nonzero torus solution generates a
  one-dimensional scaling orbit. Thus proving the corresponding projective
  zero locus empty (or proving the saturated ideal is the unit ideal) is a
  valid route; merely observing that the equations are square is not.

## Research priority

The current support-resultant route is exact but may be computationally
unfavourable for degree 20. The stronger immediate route is to audit and
reproduce the published multiplicity-six reduction, then exploit its
characteristic-2/5/17/19 structure and witness-assignment constraints. The
paper's archived verification manifest is unusually detailed and should be
used as an audit checklist, not treated as a black box.

The formalisation track should proceed in layers:

1. formalise the normal form and Hasse-derivative coefficient identities;
2. formalise the automatic resultant factors and support-stratum equivalence;
3. formalise finite combinatorial reductions and exact arithmetic certificates;
4. only then formalise the degree-20 modular/lifting checks.

The new Lean file SupportCount.lean formalises only the elementary 596-count.
It does not formalise the multiplicity theorem or prove any unresolved
 degree-20 case. This is an intentionally honest first compilation target,
not a claim that the conjecture has been proved.

## External verification sources

- Jandhyala, Root multiplicities of hypothetical Casas-Alvero counterexamples:
  degree twenty and the degrees 8p^a, v1 (December 2026):
  https://hexagonmath.org/2612.04894v1
- Archived code and verification manifest:
  https://github.com/jvvk/mathematics/tree/casas-alvero-degree-twenty-v1/casas-alvero-degree-twenty
- Marashdeh, A descent-set obstruction for the Casas-Alvero conjecture:
  https://arxiv.org/abs/2608.14726
