# Casas–Alvero research
Status: OPEN. No claimed general proof.

## Primary target
Ghosh, arXiv:2501.09272v3 (November 2026), conditional on Hypothesis L. Audit the precise hypothesis before attempting uniform estimates, particularly near exceptional parameter strata. https://arxiv.org/abs/2501.09272

## Independent exact reduction
For degree n >= 2 translate the root of the (n-1)st derivative to zero and make the polynomial monic. Then f=x^n+sum_{j=1}^{n-2} a_j x^j. Put R_k=Res_x(f,D^[k]f), 1<=k<=n-2, where D^[k] is the Hasse derivative.
The conjecture in degree n is equivalent to sqrt((R_1,...,R_{n-2}))=(a_1,...,a_{n-2}) over Q. Proof: resultant vanishing is equivalent to a shared root over an algebraic closure, and the Nullstellensatz identifies the radical with the ideal of the common zero set. Extension from algebraic numbers to C preserves the existence of solutions. The omitted derivative conditions are automatic by normalization.
Each R_k is weighted homogeneous of weight n(n-k), assigning a_j weight n-j: scale all roots by t, and evaluate the Hasse derivative at each scaled root in the resultant product formula.
Certificate target: for every j find N_j>0 and polynomial multipliers H_jk over Q with a_j^N_j=sum_k H_jk R_k. A fixed-degree certificate does not prove the general theorem.

## Work priorities
1. Audit Hypothesis L at exceptional parameters; generic estimates alone are insufficient.
2. Seek uniform-in-n weighted ideal certificates or a structural obstruction to nonzero common zeros.
3. Use prime-power and twice-prime-power cases as regression tests (arXiv:math/0605090).
4. Use exact arithmetic and Lean verification; never count sorry or uncompiled code as a proof.

No computation or Lean compilation has yet been performed in this project.
