# Corrected foundational statements

This note isolates the parts of the order-three-centralizer project that can be
stated without assuming the proposed CFSG classification.

Let \(G\) be a finite group. Write \(m_2(G)\) for the maximum rank of an
elementary abelian 2-subgroup, and consider
\[
(\ast)\qquad m_2(C_G(x))\leq 2
\quad\text{for every }x\in G\text{ with }|x|=3.
\]

## 1. Rank-three obstruction

For a finite group \(H\), the inequality \(m_2(H)\leq 2\) is equivalent to
the nonexistence of a subgroup isomorphic to \(C_2^3\). Consequently,
\((\ast)\) is equivalent to:

> No subgroup \(E\leq G\) isomorphic to \(C_2^3\) is centralized by an
> element of order 3.

It is also equivalent to \(C_G(E)\) being a \(3'\)-group for every
\(E\leq G\) isomorphic to \(C_2^3\). Indeed, if \(3\mid |C_G(E)|\), Cauchy's
theorem gives an element of order 3 in \(C_G(E)\); the converse is immediate.

If \(x\) is any nonidentity 3-element, some power of \(x\) has order 3 and
\(C_G(x)\) is contained in the centralizer of that power. Thus it is
equivalent to quantify over all nonidentity 3-elements.

## 2. Subgroups and odd-order quotients

The condition passes to subgroups.

It also passes to quotients by normal subgroups of odd order. Here is the
argument in rank-three form. Let \(N\lhd G\) have odd order and suppose
\(G\) satisfies \((\ast)\). Let \(\bar E\leq G/N\) be elementary abelian of
order 8 and suppose, for a contradiction, that \(\bar E\) centralizes an
element \(\bar x\) of order 3. Let \(H\) be the inverse image of
\(\bar E\langle\bar x\rangle\). A Sylow 2-subgroup \(E\) of \(H\) maps
isomorphically onto \(\bar E\). The inverse image \(X\) of
\(\langle\bar x\rangle\) has odd order. By coprime action, \(E\) normalizes
a Sylow 3-subgroup \(S\) of \(X\), and the natural map
\(C_S(E)\to C_{X/N}(E)\) is onto. The latter group is
\(\langle\bar x\rangle\), so \(C_S(E)\) contains an element of order 3.
This contradicts \((\ast)\).

In particular, \(G/O(G)\) satisfies \((\ast)\), where \(O(G)\) is the
largest normal subgroup of odd order.

## 3. Correct odd-core reduction

**Theorem.** Let \(O=O(G)\) and \(\bar G=G/O\). Then \(G\) satisfies
\((\ast)\) if and only if both of the following hold:

1. \(\bar G\) satisfies \((\ast)\);
2. for every \(E\leq G\) with \(E\cong C_2^3\), the group
   \(C_O(E)\) is a \(3'\)-group.

**Proof.** The forward implication follows from subgroup inheritance and
odd-quotient inheritance. Also \(C_O(E)\leq C_G(E)\), so it is a \(3'\)-group.

Conversely, suppose the two conditions hold. If \(G\) did not satisfy
\((\ast)\), there would be an elementary abelian \(E\leq G\) of order 8
and an element \(x\in C_G(E)\) of order 3. If \(x\in O\), then
\(x\in C_O(E)\), contradicting condition 2. If \(x\notin O\), then
\(xO\) has order 3. Since \(E\cap O=1\), the image \(EO/O\) is elementary
abelian of order 8, and it is centralized by \(xO\). This contradicts
condition 1. \(\square\)

This proof does not use a Frattini argument.

## 4. Generalized Fitting subgroup: correct structural language

The statement \(O_2(G)=1\) does **not** imply that \(F^*(G)\) is a direct
product of nonabelian simple groups. The components of \(G\) are
quasisimple groups, and their product \(E(G)\) is in general a central
product. The quotient \(E(G)/Z(E(G))\) is a direct product of nonabelian
simple groups. Any argument involving the number of components, their
centres, or their centralizers must retain these central identifications.

## 5. Formalization boundary

The Lean file Basic.lean formalizes the rank-three obstruction predicate
and its elementary logical reformulations. It does not yet formalize the
numerical 2-rank equivalence, the odd-quotient theorem, the odd-core theorem,
or any CFSG family calculation. These are separate proof obligations.

No classification statement is promoted to a theorem in this project until
its hypotheses, parameter ranges, centralizer structure, and 2-rank
calculation have been proved or supplied with precise, verifiable references.
