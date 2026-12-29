# Centered degree-20 support of size five

**Result:** Candidate proof, independently audited by the algebra and independent research tracks and exact computations reexecuted by the coordinator: no nontrivial degree-20 CA polynomial has at most five nonleading nonzero coefficients. Thus any such polynomial has at least six nonleading coefficients, hence at least seven total terms. Not a solution of degree 20. Publication priority not certified.

## Initial exact filters
Use [sparse_four_support.md](sparse_four_support.md) for supports of size at most four. For support size five, [size5_filter.js](size5_filter.js) applies the stronger universal binomial pruning and exact finite-field pair gcd filter. For a prime p, if q is the largest power of p dividing 20, the mod-p polynomial descends via \(X^q\) to degree \(20/q\). The nonzero coefficient support of the descended polynomial is contained in the indices surviving Lucas pruning. Each Hasse condition descends, since for indices divisible by q Lucas gives the Hasse derivative of the lower degree in \(X^q\). A singleton must pass the binomial equality. For an actual pair \(a<b\) in reduced degree \(d\), normalize the first witness to 1; write \(A=-\binom da\), \(c=\binom db\), \(e=\binom{d-a}{b-a}\). The second coefficient is \(-1-A\), so actual pair support requires \(A\ne0,1+A\ne0\). The nonzero second witness is a common root of
\[
1+A-cY^b-AeY^{b-a},\qquad (1-c)Y^a+A(1-e).
\]
Thus the gcd must be nonconstant. The checker conservatively allows all reduced supports with at least three possible indices and accepts singleton subcases. It yields 54 of 8568 original supports.

Normalize at \(p=19\) with all roots integral and one unit. The universal binomial pruning forces the reduced polynomial to be \(X^{20}+\bar a_{19}X\) with \(\bar a_{19}\ne0\), so 19 is in support. Its zero root is simple. Because the centered polynomial already has root zero and splits into integral roots, *every other root* is a unit (multiplicities of reduced roots count exactly the original roots in that residue class). The other 19 roots reduce to a single unit. In particular the nonzero witness for the first derivative is a unit; rescale by it so it equals 1. Thus reduction is \(X(X-1)^{19}\), and every nonzero derivative witness reduces to 1.

Write normalized coefficients \(c_m=a_m/\binom{20}{m}\). The triangular normalized recurrence shows all \(c_m\) integral under this scaling. In support indices \(m<19\), all \(\binom{20}{m}\) have valuation one at 19. Define \(b_m=a_m/19\) mod19 and set absent coefficients zero. Since every present witness reduces to 1, the recurrence gives
\[
b_m=-\binom{20}{m}/19-\sum_{j<m,\ j\in S}\binom{20-j}{m-j}b_j\bmod19.
\]
Subtracting \(f(1)=0\) from \(f'(1)=0\) gives \(19+\sum_{m\in S,m<19}(19-m)a_m=0\), and hence \(\sum m b_m\equiv1\pmod{19}\). This exact filter leaves five supports:
\[
(3,4,10,18,19), (3,10,16,17,19), (4,5,10,17,19),
(4,10,12,17,19), (8,10,16,17,19).
\]
The last two reduce mod13 to nonempty subsets of \((4,17,19)\) and \((16,17,19)\), already excluded by the prior four-support checker.

The independent alternative verifier [size5_taylor.py](size5_taylor.py) proves the same five-candidate result using a slightly weaker initial sieve (58 candidates) and this first-order filter. Its exact polynomial-gcd computation also excludes all assignments using only one or two nonzero witnesses in every remaining support: set the first-derivative witness to 1 and each other present witness to 1 or \(1+t\); the exact recurrence gives the univariate integer equations \(f(1)=f(1+t)=0\). All 75 nonempty assignments (15 for each of the five supports) retain the degrees of both polynomials and have coprime reductions: 74 certificates are modulo 1009, while the one exceptional mask that is not coprime modulo 1009 is certified modulo 101. The all-1 assignments give nonzero \(f(1)\). Thus every remaining case needs at least two other distinct nonzero witnesses besides 1. This local exclusion is independently reproducible and does not require relying on the general literature's type bound.

## Taylor data and common notation

Let \(U_m=w_m-1\) for the four support indices below 19. Use normalized coefficients recursively \(c_m=-\sum_{j<m}\binom mj c_j w_m^{m-j}\), with \(c_0=1\). The witness \(w_{19}=1\) fixes \(c_{19}=-1-\sum_{j<19,j\in S}\binom{19}{j}c_j\). Consequently the polynomial equation \(G=f(1)/19=0\) is
\[
G=-1+\sum_{m\in S,m<19}\frac{\binom{20}{m}-20\binom{19}{m}}{19}c_m.
\]
This is a polynomial with integer coefficients in the witness variables. Write \(H_k=f^{[k]}(1)\). For \(2\le k\le18\), \(H_k/19\) is an integral-coefficient polynomial of the same variables. All Taylor coefficients, congruences and finite-field gcd computations below are checked in size5_taylor.py; the coordinator independently ran it successfully.

### A. S=(3,10,16,17,19) and B. S=(4,5,10,17,19)

In cases A and B, the constant terms of \(H_2/19\) at all witnesses 1 are respectively 14 and 16 modulo19, hence are units. All \(H_2,\dots,H_{18}\) have positive valuation, while \(H_{19},H_{20}\) are units, so the Newton polygon of \(f(1+T)\) has a segment from (2,1) to (19,0). The 17 roots of positive valuation other than the double root at 1 have valuation \(1/17\). After scaling by any one of those differences, their leading residues are precisely a common scalar times the 17th roots of unity, with distinct residues because \(T^{17}-1\) is separable over \(\mathbb F_{19}\). Equal scaled residues of actual roots therefore imply equal roots.

The gradients of \(G\) modulo19 in the four variables are, respectively, \((15,9,4,0)\) and \((8,0,13,11)\). For the three nonzero coefficients in each gradient, no three nonzero scaled residues can sum to zero with these weights. Indeed, for \((\alpha,\beta,\gamma)=(15,9,4)\) or \((8,13,11)\),
\[
\gcd(Z^{17}-1,(\alpha+\beta Z)^{17}+\gamma^{17})=1
\quad\text{in }\mathbb F_{19}[Z].
\]
Two nonzero residues can give cancellation only with equal residues and opposite weights, because the ratios in question belong to \(\mathbb F_{19}^\times\cap\mu_{17}=\{1\}\). A single nonzero term is impossible. As the witnesses need at least two distinct non-1 nonzero roots, the patterns are forced to be \((u,1,u,v)\) and \((u,v,1,u)\) respectively, with distinct bulk roots \(u,v\ne1\).

Write \(U=u-1,V=v-1\). For these patterns the constant and linear terms of \(G\) vanish modulo19; its quadratic terms modulo19 are respectively
\[
12U^2+14UV+12V^2,\qquad 2U^2.
\]
Both must vanish at the scaled residues because all lower Taylor terms have valuation at least 1, whereas \(2/17<1\), and higher terms have greater valuation. The second is impossible. For the first, \(V/U\) reduces to a nontrivial 17th root of unity, of degree 8 over \(\mathbb F_{19}\) (since \(\mathrm{ord}_{17}(19)=8\)). It cannot satisfy a nonzero quadratic. Both cases excluded.

### C. S=(3,4,10,18,19)

The gradient of \(G\) modulo19 is \((4,0,17,17)\). The constant term of \(H_2/19\) at the all-1 variables is exactly zero; its gradient mod19 is \((0,0,0,2)\), and its quadratic coefficient of \(U_4^2\) is zero. The constant of \(H_3/19\) is 12 modulo19. Put \(s\) equal to the minimum positive valuation among shifted roots near 1 other than the root 1 itself. All nonzero witnesses differ from 1 either by zero or by valuation at least s. Then \(v(H_2)\ge1+s\), \(v(H_3)=1\). If \(s<1/16\), at a root of valuation s the \(H_{19}T^{19}\) term has strictly lower valuation than any other, impossible. The lower Newton polygon has slope \\( -1/16 \\) from the coefficient of \\(T^3\\) to that of \\(T^{19}\\), so \\(s=1/16\\). More precisely, when \\(d\\ne0\\), the linear term of \\(H_2/19\\) is a unit times a root difference of valuation \\(s\\), so the point \\((2,1+s)\\) lies on the same edge and there are 17 shifted roots of valuation \\(s\\). When \\(d=0\\), that point lies strictly above the edge (or \\(H_2=0\\)); there are 16 shifted roots of valuation \\(s\\) and at most one additional nonzero shifted root of greater valuation. This split is the one used in the subsequent \\(d\\ne0\\) and \\(d=0\\) arguments.

Choose \(\pi^{16}=19\), and let \(a,b,c,d\) be residues of \(U_3,U_4,U_{10},U_{18}\) divided by \(\pi\). The linear equation \(G=0\) implies \(c=2a-d\). Each nonzero residue \(e\) satisfies
\[
e^{17}+12e+2d=0
\]
from the initial form of \(f(1+\pi e)\), after removing the common factor \(e^2\).

If \(d\ne0\), the root equation at d gives \(d^{16}=5\). If either a or c were zero, the other would have ratio \(-1\) or \(1/2\) to d, contradicting the root equation. Put \(Z=a/d\), so \(c/d=2Z-1\). The exact gcd over \(\mathbb F_{19}\) satisfies
\[
\gcd(5Z^{17}+12Z+2,\ 5(2Z-1)^{17}+12(2Z-1)+2)=Z-1.
\]
Thus \(a=c=d\), and the root is simple in the scaled polynomial (derivative 2 after the ratio normalization), so the actual witnesses \(w_3=w_{10}=w_{18}=u\) coincide. Let \(w_4=v\). The quadratic part of \(G\) after substitution is \(7U^2+9UV+5V^2\) modulo19, where \(U=u-1,V=v-1\). If \(V=0\) or has larger valuation than U, the first term uniquely dominates. If valuations agree, nonzero reduced \(V/U\) must satisfy both \(5Z^{17}+12Z+2\) and \(7+9Z+5Z^2\), whose computed gcd is 1. Contradiction.

If \(d=0\), every nonzero bulk residue has 16th power 7. The relation \(c=2a\) implies \(a=c=0\) since \(2^{16}\not\equiv1\pmod{19}\). Thus witnesses \(w_3,w_{10},w_{18}\) are each 1 or a single possible exceptional root \(u\) whose nonzero \(U=u-1\) has valuation \(t>s\). The scaled initial polynomial \(T(T^{16}+12)\) is separable, consistent with the Newton count of at most one exceptional root. The local two-witness exclusion above forces \(w_4=v\) to be a bulk root, and at least one of \(w_3,w_{10},w_{18}\) to be u. Put \(V=v-1\), \(v(V)=s\).

The linear coefficient L of \(G\) in U is a subset sum of \((4,17,17)\) modulo19. If the subset is all three (or empty), L=0; then \(5V^2\) uniquely dominates all other terms and contradicts \(G=0\). Otherwise L is nonzero, and balancing \(LU\) and \(5V^2\) forces \(t=2s=1/8\). The constant of \(H_2/19\) is exactly zero, its only linear term mod19 is \(2U_{18}\), and no bulk squared term occurs. Dividing it by U thus gives residue 2 if \(w_{18}=u\), else 0. Evaluating \(f(1+U)=0\) and dividing by \(19U^3\) now gives residue
\[
H_2/(19U)+H_3/19 \equiv 2\mathbf1_{\{w_{18}=u\}}+12\not=0\bmod19.
\]
All terms from orders 4 through 18 vanish in this reduction by their integral \(H_k/19\) and the positive valuation of U. Orders 19 and 20 vanish since \((19-3)t-1>0\). This contradiction excludes the last support.

Thus all size-five supports are excluded. The arithmetic assertions and Taylor coefficients can be reproduced with the two included scripts; the earlier triple exclusions at p13 use sparse_four_support.js. A full Lean formalization of valuation, root-lifting and these finite certificates is still outstanding.
