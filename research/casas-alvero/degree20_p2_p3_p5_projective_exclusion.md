# Degree 20: projective exclusion of the remaining high-order witness patterns

**Status:** conditional characteristic-zero exclusion of the single six-root multiplicity profile \((1,1,2,5,5,6)\), using the p=2/p=3/p=5 residue sieve and exact finite-field Gröbner certificates. This is not a proof of the whole degree-20 case and does not solve the unrestricted Casas–Alvero conjecture.

## 1. Inputs and exact scope

Fix six distinct characteristic-zero roots \(\alpha_0,\ldots,\alpha_5\) with multiplicities

\[
(m_0,m_1,m_2,m_3,m_4,m_5)=(1,1,2,5,5,6),
\]

where \(\alpha_0\) is the simple order-19 centroid root. The cross-prime reduction in degree20_p2_p3_p5_cross_prime_sieve.md shows that, under its p-adic hypotheses, the only possible residue configurations are:

- p=2: labels \((0,1,2)\) reduce to one residue and labels \((3,4,5)\) to the other;
- p=3: labels \((0,1)\) reduce together and labels \((2,3,4,5)\) reduce together;
- p=5: labels 3 and 4 reduce to the two distinct nonzero quartic roots, in either order, and labels \(0,1,2,5\) reduce to zero.

The same-label intersection of the three residue witness conditions therefore gives the following possible labels for the four high derivative orders:

\[
\begin{array}{c|c}
\text{Hasse derivative order}&\text{possible witness labels}\\ \hline
18&\{0,1\}\\
17&\{0,1,2,3,4,5\}\\
16&\{0,1,2\}\\
15&\{0,1,2,5\}.
\end{array}
\]

There are exactly \(2\cdot6\cdot3\cdot4=144\) possible labelled witness patterns \((j_{18},j_{17},j_{16},j_{15})\).

This file treats the p=2, p=3 and p=5 calculations as imported inputs. It also assumes the multiplicity profile and the simple-centroid normalization. In particular, it does **not** prove that every degree-20 counterexample has six roots, or that the seven profiles listed in Degree20P3CentroidSieve.lean exhaust the degree-20 possibilities.

## 2. Homogeneous form of the high-order Hasse equations

Translate the centroid root to zero, so

\[
\sum_{j=0}^5m_j\alpha_j=0.
\]

Write

\[
\alpha_0=0,\quad
\alpha_1=a,\quad
\alpha_2=b,\quad
\alpha_4=c,\quad
\alpha_5=d,\quad
\alpha_3=-\frac{a+2b+5c+6d}{5}.
\]

Thus the root configuration is parametrised by four homogeneous coordinates \((a,b,c,d)\). Since the six roots are distinct, this vector is nonzero.

For each root label \(j\), let \(\Delta_j\) be the multiset containing \(m_\ell\) copies of \(\alpha_j-\alpha_\ell\) for each \(\ell\ne j\). Expanding at \(\alpha_j\) gives

\[
P(\alpha_j+T)=T^{m_j}\prod_{\ell\ne j}
(T+\alpha_j-\alpha_\ell)^{m_\ell}.
\]

For \(k\ge m_j\), the coefficient of \(T^k\), hence the order-\(k\) Hasse derivative evaluated at \(\alpha_j\), is

\[
D^{[k]}P(\alpha_j)=e_{20-k}(\Delta_j).
\]

All multiplicities are at most six, so this applies to \(k=15,16,17,18\). The four witness equations are therefore

\[
e_2(\Delta_{j_{18}})=0,\quad
e_3(\Delta_{j_{17}})=0,\quad
e_4(\Delta_{j_{16}})=0,\quad
e_5(\Delta_{j_{15}})=0.
\]

After the substitution for \(\alpha_3\), these are homogeneous forms in \(a,b,c,d\), of degrees 2, 3, 4 and 5 respectively. Multiplying the degree-\(s\) form by \(5^s\) clears all denominators. The script verifies that each cleared form has integer coefficients and the expected homogeneous degree.

## 3. Exact projective finite-field certificates

A nonzero vector \((a,b,c,d)\) determines a point of \(\mathbb P^3\). The script enumerates all 144 permitted witness patterns. For each pattern it searches the fixed prime list

\[
p\in\{7,11,13,17,19,23,29\}.
\]

Every prime in this list exceeds all multiplicities and is different from 5. For a selected prime, the script covers all four standard affine charts of \(\mathbb P^3\): set in turn \(a=1\), \(b=1\), \(c=1\), and \(d=1\), and compute the exact Gröbner basis of the four resulting equations over \(\mathbb F_p\). A pattern receives a certificate only when **all four chart ideals have Gröbner basis \(\{1\}\)**. This proves that its homogeneous equations have no nonzero common zero even over \(\overline{\mathbb F}_p\).

The completed exact scan certifies all 144 patterns. The prime distribution is:

| Certificate prime | Witness patterns |
|---:|---:|
| 7 | 70 |
| 11 | 25 |
| 13 | 14 |
| 17 | 30 |
| 23 | 4 |
| 29 | 1 |
| **Total** | **144** |

For every row of this histogram, the certificate consists of four unit-ideal computations, one on each projective chart. The script can emit a per-pattern index of the chosen primes:

    python research/casas-alvero/degree20_p2_p3_p5_projective_exclusion.py --csv artifacts/degree20-high-order-projective-certificates.csv

The CSV records \((j_{18},j_{17},j_{16},j_{15})\), the selected prime, and the four charts checked. The exact Gröbner computations are reproduced by rerunning the script.

## 4. Transfer back to characteristic zero

Suppose, for contradiction, that a characteristic-zero polynomial in this fixed multiplicity and witness stratum existed. The fixed-pattern equations are defined over \(\mathbb Q\). A nonempty finite-type variety over \(\mathbb Q\) has a point over \(\overline{\mathbb Q}\), so the root coordinates and witnesses may be taken in a number field.

For the prime \(p\) attached to this witness pattern, apply the p-adic normalization of [Jandhyala's Lemma 2.1](https://hexagonmath.org/2612.04894v1): translate the centroid root to zero and scale a nonzero root difference of least p-adic valuation to one. The roots and the actual derivative witnesses are then integral, and at least one nonzero root difference is a unit. The prime is greater than five, so the centroid equation still gives the displayed expression for \(\alpha_3\) after reduction.

If all four projective coordinates \(a,b,c,d\) reduced to zero, then \(\alpha_3\) would also reduce to zero. All root differences would reduce to zero, contradicting the normalized unit root difference. Thus the reduced coordinate vector is nonzero and defines a point in one of the four projective charts.

The actual characteristic-zero witnesses for orders 15–18 have one of the 144 allowed label patterns. Their Hasse equations reduce to the four homogeneous equations for that pattern over the algebraic closure of the residue field. This contradicts the four unit-ideal chart certificates. Therefore the fixed six-root profile \((1,1,2,5,5,6)\), with the stated upstream residue constraints, is excluded in characteristic zero.

### Why the prime may depend on the witness pattern

A related six-root audit in this repository correctly warns that a prime chosen separately for each witness assignment is insufficient when the calculation checks only the single affine chart obtained by fixing one prescribed root difference to 1. The valuation-minimal root is selected only after the prime is fixed, so that one-chart computation would not necessarily cover the chart arising from the hypothetical polynomial.

The present computation avoids that quantifier gap. For each fixed witness pattern it does **not** prescribe which non-centroid root is the valuation-minimal one. Instead, it forms the homogeneous equations in all four centroid coordinates ((a,b,c,d)), and proves that the equations have no point on **any** of the four standard projective charts for its selected prime. Given a hypothetical characteristic-zero polynomial with that fixed witness pattern, apply the p-adic normalization at this pattern's prime. At least one nonzero root difference is then a unit. Because the centroid equation expresses the eliminated coordinate (alpha_3) as an integral linear combination of (a,b,c,d) (the denominator 5 is a unit), the vector ((a,b,c,d)) cannot reduce to zero. It therefore lies in one of the four checked projective charts, contradicting that chart's unit-ideal certificate. Thus the prime may depend on the witness pattern here: each pattern's certificate covers every possible valuation-minimal-root chart, rather than just one chart.

This is the reason the per-pattern prime selection in this particular projective argument is stronger than the per-assignment diagnostic warned against in the single-chart sweep. The claim relies on the projective homogeneity and the completeness of all four chart computations, both of which the script checks.

The transfer uses the external p-adic normalization lemma; that lemma is not proved by this script. The exact Gröbner calculations are over prime fields, not a direct characteristic-zero Gröbner calculation.

## 5. Reproduction

The complete cross-prime and projective checks run with:

    python -m pip install "sympy==1.14.0"
    python research/casas-alvero/degree20_p2_p3_p5_cross_prime_sieve.py
    python research/casas-alvero/degree20_p2_p3_p5_projective_exclusion.py --csv artifacts/degree20-high-order-projective-certificates.csv

The first script recomputes the p=2/p=3/p=5 residue compatibility; the second builds the homogeneous forms and recomputes all four chart Gröbner bases for every high-order witness pattern. The associated GitHub Actions workflow runs both scripts and uploads the per-pattern certificate index.


## 7. Independent characteristic-zero Gröbner route

The same multiplicity profile now has a second, independent proof route in `degree20_six_root_moment_audit.py` and `degree20_six_root_groebner_moment.py`. This route does not use prime-field projective transfer for the final four equations. It fixes the second simple root to (1) by an ordinary characteristic-zero affine scaling, eliminates the final root using the centroid relation, and expresses the Hasse equations through weighted moments and Newton identities. The audit checks all 24 moment/direct-Hasse identities exactly over (mathbb Q) and verifies the symmetry exchanging the two multiplicity-5 roots.

There are (6^4=1296) witness assignments for orders (18,17,16,15). Quotienting by the simultaneous swap of the two multiplicity-5 roots leaves 776 representatives. For each representative the moment script asks SymPy's exact F5B Gröbner implementation over (mathbb Q[u,v,w]) for the reduced basis and requires it to be exactly ({1}). If all 776 systems pass, that is a direct characteristic-zero exclusion of this profile, without any prime-per-assignment transfer in the final step. The new Actions workflow runs a moment-identity audit and divides the 776 systems into 16 deterministic shards.

**Status of this route:** the 776-system exact scan has been added to CI, but its shards have not yet all reported success. Do not treat this as a completed exclusion until all 16 shards pass. It remains conditional on the upstream reduction to this profile and on the validity of the simple-centroid/two-simple-root input. Unlike the finite-field route above, the final ideal computations are over (mathbb Q); they are still computer algebra evidence rather than Lean-checked Buchberger certificates.

## 6. What remains open

This is a genuine exclusion for one multiplicity profile, conditional on the stated inputs. It is not a degree-20 proof. The remaining global work includes:

- proving that the p=17 profile list used by the existing Lean partition sieve is exhaustive under hypotheses that cover every degree-20 counterexample;
- covering all other possible six-root multiplicity profiles and all cases with more than six distinct roots;
- independently formalising or proving the p-adic transfer hypotheses on which the reduction relies;
- the p=3 partition sieve has now been copied into `Leinster/CasasAlvero/P3CentroidSieve.lean` and imported by the aggregate Casas–Alvero module, so the existing full-library Lean CI target will compile it. The latest PR CI run must still confirm that build.

No claim is made that the unrestricted Casas–Alvero conjecture is solved.
