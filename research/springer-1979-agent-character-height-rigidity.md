# NIU height sparsity versus all-dimensional character uniqueness

The global quadratic height-sparsity theorem in counterexample agent's §24 provides a useful quantitative restriction on a prospective unipotent-free H≤SL₂(Q). It has no currently proved converse from representation rigidity.

## 1. Exact symmetric-power height scaling

Write g=A/d with d>0 its least common denominator and A integral primitive (as in the height theorem). Use the standard monomial basis of Sym^n(Q²), n≥1. The entries of Sym^n(g) are integer homogeneous polynomials of degree n in A, divided by d^n. In particular among the matrix entries are the nth powers of all four entries of A, obtained as the corner coefficients of the images of the two pure-power basis vectors.

For every prime p|d, at least one entry of A is a p-adic unit, by minimality of d. Its corner nth power is also a unit. Thus the least common denominator of the whole symmetric-power matrix is exactly d^n: the upper bound comes from polynomial homogeneity, and a corner forces the full p^n exponent at every prime dividing d.

If M=max|A_ij|, the maximum numerator entry of Sym^n(g) lies between M^n and C_n M^n, for a constant C_n (sum of absolute coefficients of the finitely many entry polynomials). Therefore the standard rational matrix heights satisfy
[
 H(g)^n \le H(\operatorname{Sym}^n g) \le C'_n H(g)^n.
]
The map may identify ±g in even degree, but this only reduces counts. The NIU O_H(T²) bound consequently gives
[
 \#\{\operatorname{Sym}^n(g):g∈H,\ H(\operatorname{Sym}^n(g))\le R\}
 =O_{H,n}(R^{2/n}).
]

Under Springer's all-dimensional uniqueness, every irreducible has one of these standard rational realizations. The apparent arbitrarily small exponent as n grows is not a contradiction to Zariski density or rigidity: it arises solely from the degree-n change of coordinates. Taking the canonical nth-root normalized height restores exponent 2. Arbitrary complex conjugations of representations are not even equipped with this rational matrix height.

Similarly if t=tr(g) is rational nonintegral at p, the character of Sym^n is the monic degree-n polynomial U_n(t/2) with integer coefficients (Chebyshev recurrence). At p its leading term has uniquely smallest valuation, so v_p(tr Sym^n(g))=n v_p(t). Amplification of denominator poles is useful in the bounded integral-lifting obstruction, but by itself supplies no new subgroup element.

## 2. Precise coverage gap

The NIU height-sparsity theorem and finite-adelic density give an escape constraint: among denominator≤T finite-adelic right cosets of the standard compact, only O_H(R²) have H-representatives of height≤R, whereas there are ≍T³ such cosets. A positive fraction of cosets with representatives of height o(T^{3/2}) would contradict NIU.

Finite-stage character contraction, by contrast, pins the restrictions of bounded-degree representations of increasingly large finitely generated subgroups to a prescribed finite core. It contains no bound on:
* the heights of actual representatives of prescribed finite-adelic cosets;
* the word lengths needed for those representatives in any sequence of generators;
* the sizes/degrees of finite relation systems needed to pin them.

Thus one cannot substitute character-variety dimension, trace rigidity, or algebraic compactness for the missing quantitative coverage statement.

The quadratic height bound alone is compatible with rational Schottky free groups, whose character varieties are flexible. It is even compatible with groups unbounded at any prescribed finite set of primes while retaining a fixed Schottky core (adjoin a sufficiently large diagonalizable rational element with spare real ping-pong endpoints and eigenvalue divisible by all those primes). Conversely arithmetic representation-superrigid rational subgroups with unipotents do not supply a height-escape bound for a hypothesized NIU subgroup.

A new uniform estimate controlling actual adelic coset-representative heights, or an independent argument forcing coset coverage on the above scale, is still required. No implication of that kind has been deduced from the all-dimensional uniqueness hypothesis.
