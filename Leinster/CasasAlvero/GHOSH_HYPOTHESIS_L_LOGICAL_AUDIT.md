# Logical audit of Ghosh's Hypothesis L

Date: 2026-12-29

## Main conclusion

Theorem 5.2 of Ghosh's arXiv:2501.09272v3 is an exact equivalence, not by itself a simplification of the Casas–Alvero conjecture. Its homogeneous condition is the original Casas–Alvero witness system, restricted to a fixed witness assignment and an unused copy of the order-one witness root. Taking all assignments recovers the full conjecture.

This matters for the research strategy: the saturation ideal from Lemma 7.6 gives an exact algebraic *certificate format*, but proving its required nonvanishing for all assignments is still the central conjectural content. It must not be presented as a reduction that has already made the problem easier.

Source: https://arxiv.org/html/2501.09272v3

## 1. Identify the homogeneous equations with Hasse-derivative witnesses

Ghosh defines
```
f_i = e_{n-i}(z_1-z_{j_i}, ..., z_n-z_{j_i}),
    1 <= i <= n-1,
```
with the coordinates chosen so that z_{j_1}=0. For a fixed unused label u, Theorem 5.2 restricts to z_u=0 and asks whether
```
f_2|_{z_u=0} = ... = f_{n-1}|_{z_u=0} = 0
```
has only the zero solution.

Let
```
P(T) = product_{k=1}^n (T-z_k).
```
The coefficient of T^i in P(z_{j_i}+T) is
```
(-1)^(n-i) e_{n-i}(z_1-z_{j_i}, ..., z_n-z_{j_i})
  = (-1)^(n-i) f_i.
```
By the defining Taylor property of Hasse derivatives, this coefficient is
`(hasseDeriv i P).eval z_{j_i}`. Thus f_i=0 is precisely the condition that the i-th Hasse derivative of P vanishes at the selected root z_{j_i}.

On z_{j_1}=z_u=0, the polynomial has a root at zero of multiplicity at least two. Consequently zero is a common root of P and its first Hasse derivative. The equations f_2=...=f_{n-1}=0 provide the remaining derivative witnesses.

If the vector of remaining coordinates is nonzero, at least one z_k is nonzero. Hence P has both zero and a nonzero root and is not a power of a linear polynomial. A nonzero common zero of the restricted homogeneous forms therefore gives a genuine Casas–Alvero counterexample with the prescribed witness word.

## 2. Why the unused index does not lose counterexamples

Conversely, start with any Casas–Alvero counterexample and choose a common root of P and P' as the order-one witness. Translate it to zero. It is a multiple root, so at least two root indices have coordinate zero.

For every derivative order, choose an index representing one of its common-root values. Whenever that value is zero, choose the same representative j_1. This is legitimate because the word records root values, not distinct copies of a repeated root. Since there are n-1 derivative orders but n root indices, at least one of the other zero-coordinate indices is unused by the word. Call it u.

The resulting word j and unused index u satisfy z_{j_1}=z_u=0, and the remaining coordinates give a nonzero common zero of the restricted forms. Therefore, as j and u range over all permitted choices, these homogeneous systems cover every Casas–Alvero counterexample.

So the universal statement
```
for every word j and every unused u,
V(f_2|_{z_u=0}, ..., f_{n-1}|_{z_u=0}) = {0}
```
is equivalent to the Casas–Alvero conjecture itself.

## 3. Consequence for Hypothesis L

Theorem 5.2 proves that, for each fixed (j,u), the following are equivalent:

- the restricted homogeneous forms have only the origin as a common zero;
- the specified uniform local lower bound for Q_{u,c} holds;
- the corresponding uniform local isolation statement holds near the finite coefficient grid.

Thus the unrestricted family of these local estimates is a quantitative reformulation of the conjecture. The conditional induction in Section 6 invokes Hypothesis L only after higher-degree regularity has supplied the isolated-zero premise (Lemma 6.1); that dependency must be tracked exactly. One cannot simply infer that Hypothesis L is an independent analytic theorem.

The later Zariski-open results do not remove this issue. The paper explicitly notes that nonemptiness of the generic open set does not imply that it contains a prescribed grid centre. More importantly, even a successful pointwise saturation calculation is certifying the absence of the corresponding CA witness configuration.

## 4. How to use the saturation criterion without circularity

Lemma 7.6's ideal
```
b^0_{j,u} = ev_{y=0}( I_{j,u} : (y_1,...,y_q)^((n-1)!) )
```
is still valuable: it gives a finite, exact algebraic language for the local estimate. But the following distinctions are mandatory.

1. A Gröbner computation for one fixed (n,j,u,c) is a finite-degree certificate, not an all-degree proof.
2. A nonempty generic coefficient open set is insufficient; every required special centre must be handled.
3. A proof that all required saturation evaluations are nonzero would, through Theorem 5.2 and the conditional induction, prove the conjecture. It is not a preliminary lemma of obviously lower difficulty.
4. To obtain a genuine advance, the computations must reveal a uniform structural reason (for example, a theorem forcing the relevant Lefschetz determinants or saturation evaluations to be nonzero), or a new inductive mechanism that proves those nonvanishing statements without assuming the target witness exclusion.

## 5. Revised research priority

The immediate task is therefore not merely to enumerate the finite grids. It is to understand the structure of the homogeneous forms and their quotient rings:

- use the Koszul-homology description in Sections 4–5 to isolate the exact annihilator/Lefschetz obstruction;
- exploit the symmetry under permutations of unused labels;
- determine whether the Artinian complete-intersection middle multiplication determinant has a sign, positivity, representation-theoretic, or factorisation structure forcing nonvanishing;
- compare that determinant with the existing centred-resultant ideal, but do not treat either computational encoding as an independent proof;
- formalise the coefficient/Hasse-derivative identity and the exact equivalence in Lean, while keeping the conjectural nonvanishing theorem explicitly unproved.

## Status

- [x] Derive the Hasse-derivative interpretation of Ghosh's homogeneous forms.
- [x] Check that the universal family of restricted systems captures all witness assignments after choosing the order-one root and an unused repeated copy.
- [x] Identify Hypothesis L as a quantitative reformulation of the same homogeneous obstruction.
- [ ] Find and prove a structural nonvanishing theorem for the relevant homogeneous systems.
- [ ] Derive the unconditional Casas–Alvero conjecture without assuming Hypothesis L.

No solution is claimed.
