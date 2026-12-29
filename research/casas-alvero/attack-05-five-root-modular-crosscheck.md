# Independent modular cross-check of the unrestricted five-root degree-20 exclusion

**Status:** exact, exhaustive finite-field cross-check of the five-root witness equations. It does not use the unverified global multiplicity bound M <= 6. The primary characteristic-zero calculation remains the rational Gröbner-basis computation in Attack 05B.

## Equations and normalisation

Suppose a monic degree-20 Casas–Alvero polynomial has exactly five distinct roots alpha_0,...,alpha_4, with positive multiplicities m_0,...,m_4 summing to 20. For each j, let Delta_j be the multiset containing m_l copies of alpha_j-alpha_l for every l != j.

Expansion at a root gives
\[
f(\alpha_j+T)=T^{m_j}\prod_{\ell\ne j}
(\alpha_j-\alpha_\ell+T)^{m_\ell},
\qquad
H_k f(\alpha_j)=e_{20-k}(\Delta_j)\quad(k\ge m_j).
\]
Because five positive multiplicities sum to 20, every m_j <= 16. Hence the order-19 Hasse derivative is linear and the order-16, 17 and 18 identities are valid at every root. The order-19 CA condition says its unique root, the weighted centroid, is one of the five roots. Translate this root to 0.

Choose a second root and scale its difference from the centroid to 1. The other roots are x,y,z, and the centroid equation is
\[
m_1+m_2x+m_3y+m_4z=0,\qquad
z=-\frac{m_1+m_2x+m_3y}{m_4}.
\]
For each choice of witnesses j_18,j_17,j_16 in {0,...,4}, the order-18, 17 and 16 CA conditions give
\[
P_2=e_2(\Delta_{j_{18}})=0,\quad
P_3=e_3(\Delta_{j_{17}})=0,\quad
P_4=e_4(\Delta_{j_{16}})=0.
\]
The modular screen deliberately includes all 5^3=125 witness assignments, including assignments in which some or all witnesses are the centroid.

## Exhaustive multiplicity and witness enumeration

There are 84 nonincreasing five-part partitions of 20. Choosing which multiplicity belongs to the centroid root and which belongs to the root normalized to 1, then sorting the multiplicities of the remaining three interchangeable roots, gives 885 canonical configurations. This quotient is safe: all 125 labelled witness triples are still enumerated on every canonical configuration, so relabelling the final three roots cannot discard a case.

The complete screen therefore contains
\[
885\cdot125=110,625
\]
systems. This calculation is independent of Jandhyala's proposed multiplicity-six bound: five positive parts summing to 20 are automatically at most 16.

## Exact resultant certificates

For each prime p in {19,23,17,29,31}, all multiplicities are nonzero modulo p, so the centroid equation can be used to eliminate z over F_p. For each witness triple, the scripts form the three resultants
\[
R_{23}=\operatorname{Res}_y(P_2,P_3),\quad
R_{24}=\operatorname{Res}_y(P_2,P_4),\quad
R_{34}=\operatorname{Res}_y(P_3,P_4)
\]
in F_p[x].

If P_2,P_3,P_4 had a common zero (x_0,y_0) over any extension of F_p, all three resultants would vanish at x_0. The scripts find, for each system, at least one coprime pair among
\[
(R_{23},R_{24}),\quad(R_{23},R_{34}),\quad(R_{24},R_{34}).
\]
A gcd of 1 gives a Bézout identity in F_p[x], so that pair cannot have a common zero in any extension field. Thus the chosen system has no solution even over the algebraic closure of F_p.

The sequential counts are:

| Field | Systems entering | Excluded | Remaining |
|---|---:|---:|---:|
| F_19 | 110,625 | 88,690 | 21,935 |
| F_23 | 21,935 | 20,959 | 976 |
| F_17 | 976 | 808 | 168 |
| F_29 | 168 | 162 | 6 |
| F_31 | 6 | 6 | 0 |
| **Total** | **110,625** | **110,625** | **0** |

## Why the modular obstruction applies in characteristic zero

The reduction step does not assume the five roots remain distinct modulo p. It only uses integrality of normalized root differences.

Suppose a characteristic-zero solution to one of the five-root witness systems existed. Let F=Q(x,y), where the coordinates are taken after translating the centroid to zero. Extend the p-adic valuation of Q to F; the valuation-extension theorem guarantees such an extension to any field extension. Consider the four nonzero differences from the centroid to the other roots. Choose one with minimal valuation and use that root as the root normalized to 1. Then all three remaining normalized root coordinates have nonnegative valuation, so they lie in the valuation ring of F.

All equations have integral rational coefficients after using the centroid relation. They therefore reduce to equations over the residue field, which has characteristic p. Since p>16, the multiplicity m_4 remains invertible and the reduced centroid relation still eliminates z. A common solution of the three reduced witness equations would force the selected pair of resultants to have a common root. But their gcd is 1 in F_p[x], so a Bézout identity remains valid in the residue field and rules this out. This contradicts the existence of the characteristic-zero solution.

The modular calculation is therefore itself a characteristic-zero obstruction for all five-root systems, subject only to the standard valuation-extension theorem. It is not merely a search over finite-field points.

## Independent implementations and reproducibility

- degree20_five_root_modular_screen.py uses sparse bivariate coefficient dictionaries, a hand-built Sylvester matrix, and fraction-free Bareiss determinants over F_p[x].
- degree20_five_root_modular_screen_sympy.py independently constructs the equations using SymPy polynomial objects over F_p, then computes resultants and gcds using SymPy's polynomial-ring routines.
- test_degree20_five_root_modular_screen.py compares the selected prime, coprime resultant pair and resultant degrees for each of the 110,625 individual systems between the two implementations. The independent calculations agreed on every case.

Run the test:
~~~sh
python -m unittest discover -s research/casas-alvero -p "test_degree20_five_root_modular_screen.py" -v
~~~

To write a machine-readable index of the per-system prime and resultant-pair certificates:
~~~sh
python research/casas-alvero/degree20_five_root_modular_screen.py --json five_root_modular_certificates.json
~~~

## Scope

This is an independent computational cross-check of Attack 05B. The main Attack 05B computation is a direct exact Gröbner-basis calculation over Q for 28,320 symmetry-normalised ideals. The modular calculation checks all 110,625 raw labelled witness systems by a different elimination route. Both exclude exactly five distinct roots in degree 20 without using M <= 6.

This does not exclude six or more distinct roots. In particular, it is not a proof of the degree-20 case or of the unrestricted Casas–Alvero conjecture, and it is not yet a Lean formalisation.
