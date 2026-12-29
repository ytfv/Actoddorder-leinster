# Attack 04B — support/scenario elimination in degree 20

**Status:** exact finite-slice exclusion; not a proof of the degree-20 case or of the full conjecture.  
**Status date:** 2026-12-29.  
**Reproducible code:** `support_scenario_degree20_m1_2.py`.

This is a complementary parametrisation to [Attack 03: residual degree-20 witness equations](attack-03-residual-degree20.md). Attack 03 works with all root multiplicities and elementary symmetric functions of root differences. Here we instead use the support of the centred polynomial and eliminate its coefficients by fixing the witnesses for the active Hasse-derivative conditions.

## 1. Why this slice is worth testing

The degree-20 case is the first open degree in the current literature. Marashdeh's 2026 support reduction puts a hypothetical counterexample in centred normal form
[
 f(X)=X^{20}+sum_{min S}a_mX^{20-m},
 qquad Ssubseteq{2,ldots,19},
]
and proves that (|S|geq3). The same paper proves a triangular coefficient-elimination formula once one specifies which nonzero root witnesses each surviving derivative condition (Theorem 4.1).

Massri's degree-20 result rules out counterexamples of type 2, i.e. with a recycling set of three roots. The present calculation does not use the origin as an assumed member of that minimal recycling set: it uses only that the active support conditions have three distinct nonzero witnesses. If a polynomial satisfies the systems below, it is a CA polynomial; its minimal recycling set must therefore have at least four roots by Massri's result. Thus the first witness count not already excluded is three nonzero witnesses for the active conditions.

There are
[
inom{17}{2}=136
]
support triples whose smallest exponent is (2):
[
S={2,m_2,m_3},qquad 3leq m_2<m_3leq19.
]
When (|S|=3) and there are exactly three distinct nonzero witness roots, each active derivative condition is assigned to a different witness. The names of the witnesses are interchangeable, so this scenario has a canonical labelling.

## 2. Exact equations

Write (m_0=0), (a_{m_0}=1), and let (	heta_1,	heta_2,	heta_3) be the three nonzero witness roots, assigned respectively to the conditions of orders (20-m_1,20-m_2,20-m_3). Theorem 4.1 of Marashdeh gives
[
a_{m_k}
=-sum_{i<k}inom{20-m_i}{m_k-m_i}
       a_{m_i}	heta_k^{m_k-m_i},
qquad k=1,2,3.
]
These equations are triangular: they determine all three non-leading coefficients as integer polynomials in the witness roots.

The weighted scaling symmetry allows (	heta_1=1). Put (	heta_2=x), (	heta_3=y). For (ell=1,2,3), the condition that (	heta_ell) is a root of (f) is
[
sum_{i=0}^{3}a_{m_i}	heta_ell^{-m_i}=0.
]
Since each witness root is nonzero, multiply by (	heta_ell^{m_3}) and define the polynomial
[
F_ell(x,y)=
sum_{i=0}^{3}a_{m_i}	heta_ell^{m_3-m_i}inmathbb Z[x,y].
]
Consequently, every polynomial in this support/scenario slice would give a common zero of (F_1,F_2,F_3) in (mathbb C^2). This is a necessary system; the actual witness constraints additionally require (x,y) to be nonzero and pairwise distinct.

## 3. Elimination certificate

Set
[
R_{12}(x)=operatorname{Res}_y(F_1,F_2),qquad
R_{13}(x)=operatorname{Res}_y(F_1,F_3).
]
A common zero ((x_0,y_0)) of all three (F_ell) forces
(R_{12}(x_0)=R_{13}(x_0)=0). Therefore, if both resultants are nonzero and
[
gcd_{mathbb Q[x]}(R_{12},R_{13})=1,
]
there is no common zero, even before imposing the nonzero/distinct conditions on (x,y).

The exact SymPy calculation in `support_scenario_degree20_m1_2.py` checked all 136 supports (S={2,m_2,m_3}). For every support:

- both resultants were nonzero;
- their gcd had degree zero over (mathbb Q[x]).

Thus **none of these 136 support/scenario cases exists over characteristic zero**. The calculation uses exact integer polynomial resultants and gcds; there is no floating-point step. The support (S={2,3,4}) was also checked independently by a direct Gröbner-basis calculation, which returned the unit ideal.

## 4. Exact scope and limitations

This excludes only the following slice:

- degree (20);
- exactly three nonzero support exponents;
- the smallest support exponent is (2);
- exactly three distinct nonzero witness roots, one assigned to each active derivative condition.

It does **not** cover support triples with smallest exponent (m_1geq3), supports of size at least four, or scenarios with at least four nonzero witness roots. It therefore does not settle degree (20), and it makes no claim about the unrestricted conjecture. No novelty claim is made pending a separate literature audit of this precise finite slice.

## 5. Next exact target

Complete the same support-size-three / three-nonzero-witness calculation for the remaining support triples with (m_1geq3). If the same elimination succeeds, the entire minimal-support, minimal-witness slice will be removed. After that, the next cases are larger support or larger witness sets; these should be compared with the multiplicity-profile equations in Attack 03 rather than treated as unrelated searches.

## References

1. M. F. Marashdeh, [A descent-set obstruction for the Casas-Alvero conjecture](https://arxiv.org/abs/2608.14726), 12 August 2026; support reduction and triangularity, especially Theorems 3.1, 3.3, 4.1 and 5.9.
2. C. Massri, [The Casas-Alvero conjecture for three recycled roots in degree 20](https://arxiv.org/abs/1806.09561), 2018.
3. V. Jandhyala, [Root multiplicities of hypothetical Casas-Alvero counterexamples: degree twenty and the degrees 8p^a](https://arxiv.org/abs/2612.04894), v1, December 2026. Its degree-20 multiplicity bound is relevant background but is not used in this calculation.
