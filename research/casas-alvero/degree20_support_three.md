# Excluding every support-three stratum in degree 20

**Result:** assuming the cited characteristic-zero and p-adic reductions, a degree-20 Casas–Alvero counterexample cannot have exactly three nonzero lower coefficients. The 17 finite resultant systems below each generate the unit ideal over \(\mathbb Q\), as checked by an exact SymPy Gröbner computation. This is a computer-assisted partial result, not a proof of the full degree-20 case or the full conjecture.

## 1. Coefficient normal form

Move the common root for the Hasse derivative of order 19 to \(X=0\). Since the polynomial is monic of degree 20, the order-19 Hasse derivative is a linear polynomial; the common-root condition makes its constant coefficient zero. The polynomial therefore has the form
\[
f(X)=X^{20}+\sum_{j=1}^{18}a_jX^j.
\]
The degree-20 p=19 argument recorded in [degree20_p19_simple_root.md](degree20_p19_simple_root.md) shows that the centroid is a simple root, so \(a_1\ne0\).

The support is
\[
S=\{j\in\{1,\ldots,18\}:a_j\ne0\}.
\]
The support reduction cited from Marashdeh gives \(|S|\ge3\). We study the first unresolved case \(|S|=3\).

## 2. p=5 witness constraints reduce 816 supports to 17

The exact p=5 quartic classification and Hasse-witness gcds are recorded in [degree20_p5_low_multiplicity.md](degree20_p5_low_multiplicity.md).

- For \(U_1=T(T-1)^2(T-2)\) and \(U_2=T(T-1)(T-3)^2\), the witnesses for derivative orders 5 and 15 reduce to a nonzero residue class. The centroid belongs to residue class 0. Thus neither order can have the centroid as its characteristic-zero witness. Evaluating the corresponding Hasse derivatives at \(X=0\) forces \(a_5\ne0\) and \(a_{15}\ne0\). Since \(a_1\ne0\) and the support has size three, \(S=\{1,5,15\}\).
- For \(U_3=T^2(T-1)(T+1)\), the order-10 witness reduces to residue 1 or 4, again not the centroid's residue 0. Thus \(a_{10}\ne0\). A support-three set must therefore be \(S=\{1,10,k\}\), where
  \[
  k\in\{2,\ldots,9,11,\ldots,18\}.
  \]

There are exactly \(1+16=17\) candidate supports, rather than all
\(\binom{18}{3}=816\) supports.

## 3. Normalize the linear coefficient

For any candidate support \(S=\{1,j,k\}\), write
\[
f(X)=X^{20}+a_1X+a_jX^j+a_kX^k,\qquad a_1a_ja_k\ne0.
\]
Over an algebraically closed characteristic-zero field choose \(t\) with \(t^{19}=a_1\), and replace \(f(X)\) by \(t^{-20}f(tX)\). The polynomial remains monic and Casas–Alvero, and its linear coefficient becomes 1. Hence it has the form
\[
f_{j,k}(X)=X^{20}+X+BX^j+CX^k.
\]
This normalization is valid for every point of the support stratum; \(B\) and \(C\) are nonzero for a point in that stratum.

Let \(D^{[i]}f=f^{(i)}/i!\) be the \(i\)-th Hasse derivative in characteristic zero, and define the three necessary resultant equations
\[
Q_1=\operatorname{Res}_X(f_{j,k},D^{[1]}f_{j,k}),\quad
Q_j=\frac{\operatorname{Res}_X(f_{j,k},D^{[j]}f_{j,k})}{B},\quad
Q_k=\frac{\operatorname{Res}_X(f_{j,k},D^{[k]}f_{j,k})}{C}.
\]
The divisions by \(B\) and \(C\) are exact polynomial divisions; the verifier checks exact reconstruction. For the linear coefficient the forced factor is \(a_1^2=1\), so no extra division appears in \(Q_1\).

If a Casas–Alvero polynomial existed in this stratum, each indicated common-root condition would make its corresponding resultant zero. Since \(B,C\ne0\), it would therefore give a common zero of \(Q_1,Q_j,Q_k\).

## 4. Exact rational Gröbner calculation

The verifier [degree20_support_three_groebner.py](degree20_support_three_groebner.py) uses SymPy 1.14.0 with coefficient domain \(\mathbb Q\), grevlex order, and the F5B Gröbner algorithm. For each of the 17 candidate supports it:

1. constructs \(f_{j,k}\) and its three Hasse derivatives;
2. computes the three polynomial resultants exactly;
3. divides out the forced coefficient factors and checks the quotient by exact reconstruction; and
4. computes a Gröbner basis of \((Q_1,Q_j,Q_k)\subset\mathbb Q[B,C]\).

For every support, the resulting basis is exactly \([1]\). Thus the ideal contains 1 over \(\mathbb Q\), so it has no common zero over any characteristic-zero extension field, including the algebraic closure. No saturation is needed: the unit-ideal result holds on the entire \((B,C)\)-plane, and hence also on the open set \(BC\ne0\).

The 17 supports are:
\[
\{1,5,15\},\qquad
\{1,10,k\}\quad
(k=2,\ldots,9,11,\ldots,18).
\]
The research-branch CI runs the script after installing the pinned SymPy version. This is an exact, reproducible computer-algebra exclusion; the calculation has not yet been formalized in Lean or accompanied by compact hand-readable Bézout multipliers.

## 5. Consequence and scope

Combining the support lower bound \(|S|\ge3\), the p=5 witness restrictions, and the 17 exact unit-ideal computations shows:
\[
\boxed{\text{A degree-20 Casas–Alvero counterexample, if one exists, has }|S|\ge4.}
\]
The remaining support sizes are \(4,\ldots,18\). The support-three exclusion does not rule them out, and it does not solve degree 20.

## References

- M. F. Marashdeh, [A descent-set obstruction for the Casas–Alvero conjecture](https://arxiv.org/abs/2608.14726), 2026; cited for the coefficient-support reduction.
- V. Jandhyala, [Root multiplicities of hypothetical Casas–Alvero counterexamples: degree twenty and the degrees \(8p^a\)](https://hexagonmath.org/2612.04894v1), 20 December 2026; cited for the degree-20 p-adic reductions.
- A. Massri, [The Casas–Alvero conjecture for three recycled roots in degree 20](https://arxiv.org/abs/1806.09561); cited for the four-recycled-root lower bound.
