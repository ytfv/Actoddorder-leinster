# Independent modular cross-check of the five-root degree-20 exclusion

**Status:** exact finite-field cross-check of Attack 05. It does not introduce a second mathematical conclusion: it independently checks the same order-18/17/16 witness systems by reductions modulo 19, 23 and 17. The conclusion remains conditional on the degree-20 multiplicity bound \(M\leq 6\).

## Normalisation and equations

Let the five distinct roots have multiplicities \(m_0,\ldots,m_4\), each at most six and summing to twenty. The order-19 Hasse derivative is linear, with root equal to the weighted centroid. Translate that root to zero. Choose another root and scale it to one; write the remaining roots as \(x,y,z\). The centroid equation becomes
\[
m_1+m_2x+m_3y+m_4z=0,\qquad
z=-\frac{m_1+m_2x+m_3y}{m_4}.
\]

For a root \(\alpha_j\), let \(\Delta_j\) be the multiset containing \(m_\ell\) copies of \(\alpha_j-\alpha_\ell\) for each \(\ell\ne j\). Expanding at \(\alpha_j\) gives the Hasse-derivative identity
\[
H_k f(\alpha_j)=e_{20-k}(\Delta_j).
\]
Thus the conditions at orders 18, 17 and 16 require, for some independently chosen witness indices \(j_{18},j_{17},j_{16}\in\{0,\ldots,4\}\),
\[
P_2(x,y):=e_2(\Delta_{j_{18}})=0,\quad
P_3(x,y):=e_3(\Delta_{j_{17}})=0,\quad
P_4(x,y):=e_4(\Delta_{j_{16}})=0.
\]
The witness indices are allowed to coincide; all \(5^3=125\) assignments are included.

## Canonical enumeration

There are exactly 18 nonincreasing five-part partitions of 20 with largest part at most six. Choose the multiplicity \(m_0\) of the centroid root and the multiplicity \(m_1\) of the root scaled to one. The other three roots are interchangeable: sorting their multiplicities gives 160 canonical configurations. Since the witness indices range independently over all five roots, this quotient by relabelling loses no witness assignment. The complete screen therefore comprises
\[
160\cdot 5^3=20,000
\]
normalised systems.

For each prime \(p\in\{19,23,17\}\), all multiplicities \(m_i\) and \(m_4\) are invertible modulo \(p\), since \(1\le m_i\le6\). The centroid equation can therefore be used to eliminate \(z\) over \(\mathbb F_p\).

## Resultant certificate

For a fixed multiplicity configuration, form the 15 polynomials \(e_s(\Delta_j)\), with \(s=2,3,4\) and \(0\le j\le4\). For each witness triple, form
\[
R_{23}=\operatorname{Res}_y(P_2,P_3),\quad
R_{24}=\operatorname{Res}_y(P_2,P_4),\quad
R_{34}=\operatorname{Res}_y(P_3,P_4)
\]
in \(\mathbb F_p[x]\).

A common solution \((x_0,y_0)\) forces all three resultants to vanish at \(x_0\). Consequently, if any one of
\[
\gcd(R_{23},R_{24}),\quad
\gcd(R_{23},R_{34}),\quad
\gcd(R_{24},R_{34})
\]
is \(1\), the witness system has no solution over \(\overline{\mathbb F}_p\). The programs record one coprime pair for every excluded system.

The sequential counts are:

| Reduction field | Systems entering | Excluded by a coprime resultant pair | Remaining |
|---|---:|---:|---:|
| \(\mathbb F_{19}\) | 20,000 | 17,950 | 2,050 |
| \(\mathbb F_{23}\) | 2,050 | 1,961 | 89 |
| \(\mathbb F_{17}\) | 89 | 89 | 0 |
| **Total** | **20,000** | **20,000** | **0** |

## Independent implementations

- degree20_five_root_modular_screen.py uses sparse bivariate coefficient dictionaries, a hand-coded Sylvester matrix, and fraction-free Bareiss determinants over \(\mathbb F_p[x]\).
- degree20_five_root_modular_screen_sympy.py separately builds the equations with SymPy Poly objects and uses SymPy's resultant and polynomial-gcd routines.

test_degree20_five_root_modular_screen.py checks the complete counts and compares the selected prime, coprime resultant pair, and resultant degrees for **each of the 20,000 systems** between the two implementations. This is stronger than merely comparing aggregate survivor counts.

Run the cross-check with:
\`\`\`sh
python -m unittest discover -s research/casas-alvero -p "test_degree20_five_root_modular_screen.py" -v
\`\`\`
To write the complete per-system certificate index:
\`\`\`sh
python research/casas-alvero/degree20_five_root_modular_screen.py --json five_root_modular_certificates.json
\`\`\`

## Logical scope

This modular calculation is an independent computational check of the five-root equations in Attack 05. Turning a hypothetical characteristic-zero solution into an integral model and reducing it modulo each prime uses the p-adic normalisation principle stated in Jandhyala's Lemma 2.1. Accordingly, this cross-check is conditional on that reduction principle as well as on the paper's claimed bound \(M\le6\). The paper is an unreviewed December 2026 submission whose own provenance statement says it is primarily AI-generated and not human-verified; neither external input is silently promoted to a proved Lean theorem.

The primary Attack 05 calculation is different: it tests the same 46,625 ordered rational systems directly over \(\mathbb Q\), without this modular transfer step. The modular result here should be treated as a separately implemented consistency check, not as a replacement for the rational Gröbner certificates.

Even if both computations are accepted, they exclude exactly five distinct roots only. They leave degree-20 multiplicity profiles with six or more distinct roots, and do not solve degree 20 or the unrestricted Casas–Alvero conjecture.
