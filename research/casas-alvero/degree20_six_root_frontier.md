# Degree 20: exact setup for exactly six distinct roots

**Status:** the six-root equations and exhaustive indexing are formalised in Python and regression-tested. No six-root case has yet been eliminated.

## 1. Why six roots are the next target

The five-distinct-root attack in this research track leaves exactly six distinct roots as the next degree-20 stratum. This note does not use the proposed global multiplicity-six bound. If a degree-20 polynomial has exactly six distinct roots with positive multiplicities summing to 20, every multiplicity is at most 15.

Let the six distinct roots be alpha_0,...,alpha_5, with multiplicities m_0,...,m_5. The nineteenth Hasse derivative of a monic degree-20 polynomial is linear. Its unique root is the weighted centroid, and the order-19 Casas-Alvero condition makes that centroid a root. Translate it to zero and choose a non-centroid root to scale to one. The choice of this root depends on the elimination route: for direct characteristic-zero calculations it may be chosen to have maximal multiplicity; for the p-adic transfer it must have minimal valuation. Write the roots as

    (alpha_0,...,alpha_5) = (0,1,x,y,z,w).

The centroid identity becomes

    m_1 + m_2 x + m_3 y + m_4 z + m_5 w = 0,

so, in any characteristic not dividing m_5,

    w = -(m_1 + m_2 x + m_3 y + m_4 z) / m_5.

There are exactly three free variables.

## 2. Four uniform Hasse equations

For a root alpha_j define Delta_j to be the multiset containing m_l copies of alpha_j-alpha_l for each l != j. Expanding at that root gives

    f(alpha_j + T)
      = T^m_j * product_{l != j} (alpha_j - alpha_l + T)^m_l.

Because m_j <= 15, the Hasse derivatives of orders 15, 16, 17 and 18 are all at or above the multiplicity at every root. Their values are therefore

    H^[k] f(alpha_j) = e_(20-k)(Delta_j),  k in {15,16,17,18},

where e_r denotes the r-th elementary symmetric function of the displayed multiset. In particular, the four equations have elementary-symmetric degrees 5, 4, 3 and 2, respectively.

For each ordered witness choice

    (j_18, j_17, j_16, j_15) in {0,1,2,3,4,5}^4,

a hypothetical six-root CA polynomial must satisfy

    e_2(Delta_(j_18)) = 0,
    e_3(Delta_(j_17)) = 0,
    e_4(Delta_(j_16)) = 0,
    e_5(Delta_(j_15)) = 0,

after substituting the centroid equation for w. Thus every fixed multiplicity/witness pattern gives four explicit polynomials in F_p[x,y,z] for any prime p > 15.


### Resultant encoding of the existential witnesses

There is also a witness-free way to write these four conditions. Let
\[
S(T)=\prod_{j=0}^5(T-\alpha_j)
\]
be the monic polynomial of the six distinct roots. For every k,
\[
\operatorname{Res}_T\bigl(S(T),D^{[k]}f(T)\bigr)
 =\prod_{j=0}^5D^{[k]}f(\alpha_j)
 =\prod_{j=0}^5e_{20-k}(\Delta_j).
\]
The first equality is the product formula for the resultant with a monic split polynomial. Consequently the resultant vanishes exactly when at least one of the six roots is a witness for that derivative order. The four resultant equations, one for each k=15,16,17,18, are therefore equivalent to the four existential Casas--Alvero witness conditions; they encode all \(6^4\) witness assignments without listing them separately.

The function union_witness_equations constructs these product polynomials directly from the six root-specific equations, and the regression test checks that identity. This is a compact algebraic formulation, not yet a computational shortcut: on a sample profile the expanded product ideal was substantially harder for SymPy to Gröbner-eliminate than the individual fixed-witness ideals.

## 3. Normalize the order-18 witness

The order-18 Hasse derivative is quadratic. The moment identity below gives, at any root t,

    2 H^[18]f(t) = 380 t^2 - mu_2.

Thus the order-18 witness has two exhaustive cases.

- If its witness is the centroid root 0, then mu_2=0. Normalize a maximal-multiplicity root among the other five to one; this uses the 324 maximal-multiplicity charts.
- If its witness is not the centroid, scale that witness itself to one. Then mu_2=380. The multiplicity of this normalized root may be arbitrary, so this uses all 1,038 root charts.

In either case the order-18 witness label is now fixed (0 or 1), and only the witnesses for orders 17, 16 and 15 remain to be assigned. After quotienting by the equal-multiplicity permutations of roots 2,...,5, the non-centroid case has 134,814 systems and the centroid case has 34,937 systems, for 169,751 in total. There are 294,192 raw assignments before the symmetry quotient.

This gives a useful direct characteristic-zero elimination interface: the first equation is the quadratic moment constraint mu_2=0 or mu_2=380, leaving three further Hasse equations. The normalization does not by itself show that any of these systems is empty.

## 4. Moment compression of the four equations

The elementary-symmetric equations admit a substantially smaller representation. Put

    mu_r = sum_j m_j * alpha_j^r,   mu_0 = 20,   mu_1 = 0.

For a proposed witness root t = alpha_j, the power sums of its root-difference multiset are

    p_r(t) = sum_l m_l * (t-alpha_l)^r
           = sum_{s=0}^r (-1)^s * binom(r,s) * t^(r-s) * mu_s.

Newton's identities recover the elementary symmetric functions:

    q * e_q = sum_{r=1}^q (-1)^(r-1) * e_(q-r) * p_r,
    e_0 = 1.

Consequently the four witness equations can be written using only the first five weighted moments. Explicitly, the equations for derivative orders 18, 17, 16 and 15 are respectively

    2 e_2 = 380 t^2 - mu_2 = 0,

    3 e_3 = 3420 t^3 - 27 mu_2 t - mu_3 = 0,

    24 e_4 = 3 mu_2^2 - 1836 mu_2 t^2 - 136 mu_3 t
             - 6 mu_4 + 116280 t^4 = 0,

    30 e_5 = 60 mu_2^2 t + 5 mu_2 mu_3 - 12240 mu_2 t^3
             - 1360 mu_3 t^2 - 120 mu_4 t - 6 mu_5
             + 465120 t^5 = 0.

The factors 2, 3, 24 and 30 are invertible in each proposed screening characteristic p > 15. The order-18 condition is especially simple: its witness root must satisfy 380 t^2 = mu_2. This may help classify witness assignments before any three-variable Gröbner computation.

The implementation now contains two equation builders: a repeated-factor elementary-symmetric recurrence and a weighted-moment / Newton-identity recurrence. The regression test compares both builders and a direct shifted-polynomial coefficient expansion for every one of the six possible witness roots and all four derivative orders in a sample six-root configuration. The moment form is an algebraic compression, not an exclusion by itself. The order-18 relation is particularly simple: if its witness is the normalized root 1, then mu_2=380; if it is the centroid 0, then mu_2=0.

## 5. Exhaustive index counts

The script degree20_six_root_setup.py keeps two different chart families, because the best normalization for a characteristic-zero computation is not necessarily the one needed for reduction modulo a prime.

**Direct characteristic-zero charts.** Over Q, choose the centroid-root multiplicity and normalize a root of maximal multiplicity among the other five to one. Then sort the remaining four multiplicities. This gives:

- 90 nonincreasing six-part multiplicity profiles of 20;
- 324 maximal-multiplicity charts;
- 419,904 raw witness systems in those charts;
- 186,759 inequivalent systems after quotienting by permutations of the four remaining roots that preserve their multiplicities.

Every complex six-root configuration is represented in this family: after choosing its centroid root, at least one of the other five roots has maximal multiplicity and is nonzero, so it can be scaled to one.

**Valuation-normalized charts.** For the simple p-adic transfer argument below, the normalized root must instead be chosen to have minimal p-adic valuation among the five nonzero root differences from the centroid. Its multiplicity need not be maximal. Therefore all choices of centroid-root and normalized-root multiplicities must be retained:

- 90 multiplicity profiles;
- 1,038 valuation-normalized charts;
- 1,345,248 raw witness systems;
- 745,578 inequivalent systems after the same equal-multiplicity symmetry quotient.

For either chart family, a permutation of roots 2,...,5 preserving their multiplicities merely relabels the remaining roots. It induces an invertible affine change of the three free coordinates after the centroid equation eliminates w: the four coordinates lie in the affine hyperplane
[
m_2x+m_3y+m_4z+m_5w=-m_1,
]
and projection omitting any one coordinate is an isomorphism because every m_j is nonzero in characteristic p>15 (and over Q). The witness equations are carried to those for the relabelled assignment. The implementation retains the lexicographically least assignment in each orbit and tests coverage of all 6^4 raw assignments in a representative orbit.

The 324-chart family is sufficient for direct Gröbner calculations over Q. It must **not** be substituted for the 1,038-chart family in the valuation-transfer route: the root of minimal p-adic valuation need not be the root of maximal multiplicity.

**Fixing the order-18 witness.** For direct characteristic-zero elimination, one can instead split according to whether the order-18 witness is the centroid. If it is non-centroid, normalize that witness to 1 and use the 1,038 charts; if it is the centroid, use the 324 maximal-multiplicity charts. This fixes the first witness label and leaves only three witness labels. The corresponding counts are 224,208 raw / 134,814 symmetry-reduced systems in the non-centroid case, and 69,984 raw / 34,937 reduced systems in the centroid case, totaling 294,192 raw / 169,751 reduced systems. The resulting first equation is the moment condition mu_2=380 or mu_2=0.

## 6. Characteristic-zero transfer route

A possible exact modular strategy is to find one fixed prime p>15 for which every one of the 745,578 inequivalent systems in the valuation-normalized charts has its four equations generating the unit ideal over the algebraic closure of that same prime field. A different prime for each system is not enough for the valuation-transfer argument. Such a certificate would exclude the corresponding characteristic-zero system:

1. A nonempty fixed witness stratum is a locally closed set defined over Q. If it has a complex point, it has an algebraic point by the existence of closed points on nonempty finite-type Q-schemes.
2. Extend a p-adic valuation to the number field generated by the normalized root coordinates.
3. Among the five nonzero differences from the centroid, choose one of minimal valuation and scale it to one. All other normalized root differences are then integral. This is why the full 1,038-chart family, not just the maximal-multiplicity charts, is needed.
4. Since p>15, all multiplicities remain invertible in the residue field, so the centroid equation still eliminates w after reduction.
5. A common zero in characteristic zero would reduce to a common zero of the four equations over the algebraic closure of the residue field, contradicting a unit-ideal certificate.

Alternatively, one could avoid chart selection by proving the corresponding projective homogeneous ideal has empty projective zero locus via saturation by the irrelevant ideal. That would require its own exact certificate.

This is a proof strategy, not a completed certificate. The fixed-prime transfer lemma in Section 7 makes the quantifier order explicit. The unresolved task is to find an efficient exact three-variable elimination method and run it exhaustively at one common prime. A finite-field point search is not enough: the certificate must exclude solutions over the algebraic closure, for example by a verified Gröbner basis equal to {1} or another exact elimination identity.

## 7. Exact fixed-characteristic transfer lemma

The modular strategy in Section 6 must use **one fixed prime** (p>15) for the entire valuation-normalized chart family. It is not sufficient to find a possibly different prime for each witness system. The reason is that a single modular unit-ideal calculation at an arbitrary prime can be a bad reduction of a proper characteristic-zero ideal; for example, ((pX-1)\subset\mathbb Q[X]) is proper over (mathbb Q), while its reduction modulo (p) is the unit ideal.

Here is the precise transfer statement needed by this attack.

**Fixed-prime six-root transfer lemma.** Fix a prime (p>15). Suppose that for every valuation-normalized multiplicity chart and every symmetry-reduced assignment of witnesses for orders (18,17,16,15), the four corresponding equations generate the unit ideal in
[
\overline{\mathbb F}_p[x,y,z].
]
Then no degree-20 Casas--Alvero polynomial over a characteristic-zero field can have exactly six distinct roots.

**Proof.** Suppose such a polynomial exists. The order-19 Hasse equation places the weighted centroid among its roots. Translate that root to zero. The four selected Hasse witnesses determine one of the finitely many witness assignments. The resulting root-coordinate equations and witness equations are defined over \(\mathbb Q\). Since this fixed stratum is nonempty over a characteristic-zero field, it has a closed point over a finite extension \(K/\mathbb Q\) (equivalently, a solution with algebraic coordinates).

Choose an extension to \(K\) of a (p)-adic valuation. Among the five nonzero root differences from the centroid, choose one of minimal valuation and divide all five differences by it. The selected difference becomes (1), and every other normalized coordinate is integral. Permuting the five non-centroid roots puts this point in one of the 1,038 valuation-normalized charts. This is exactly why the maximal-multiplicity-only charts are not enough for this transfer.

All multiplicities are at most 15, so they are nonzero modulo (p). The weighted-centroid equation can therefore still be used to eliminate the final coordinate. The Hasse witness equations have integral coefficients in this chart: they are the elementary-symmetric polynomials in the integral normalized root differences. Reducing the coordinates modulo the maximal ideal gives a common zero of the four chart equations over the residue field, hence over \(\overline{\mathbb F}_p\). This contradicts the assumed unit-ideal certificate for that chart and witness assignment. The reduction may merge distinct roots; that causes no problem, because it still supplies a common zero of the necessary witness equations, which the unit-ideal certificate forbids. \(\square\)

A Gröbner basis equal to \(\{1\}\) over \(\mathbb F_p\) is a sufficient certificate for the required unit ideal over the algebraic closure. The computational target is therefore a single prime (p>15) for which all 745,578 inequivalent valuation-normalized systems have exact unit-ideal certificates. A finite-field point search is not a substitute.

**Important distinction.** The 324 maximal-multiplicity charts cover all complex configurations for direct characteristic-zero calculations, but they do not support the fixed-prime valuation argument above: the maximal-multiplicity root need not have minimal (p)-adic valuation. The 1,038-chart family is the required family for this lemma.

## Finite-field pilot: the profile (1,1,2,5,5,6)

A direct exact finite-field pilot was run on the valuation-normalized chart
\[
(m_0,\ldots,m_5)=(1,1,2,5,5,6),\qquad
(\alpha_0,\ldots,\alpha_5)=(0,1,x,y,z,w),
\quad
w=-\frac{1+2x+5y+5z}{6}.
\]
It checks all 776 witness orbits for the four orders \(18,17,16,15\), using
exact Gröbner bases over the indicated prime fields.

| prime | unit ideals | proper ideals | outcome |
|---|---:|---:|---|
| 17 | 620 | 156 | this chart fails to give a complete unit-ideal screen |
| 19 | 0 | 776 | this chart gives no unit-ideal certificates |

A third prime also fails on this chart: at (p=23), witness assignment
((j_{18},j_{17},j_{16},j_{15})=(0,0,1,1)) has the explicit common zero
((x,y,z)=(13,21,21)\in\mathbb F_{23}^3). The corresponding reduced
Gröbner basis is
[
z^2+4z+4,\qquad x+10,\qquad y+z+4,
]
which vanishes at that point.

The reproducible script is \`degree20_six_root_modular_pilot.py\`. Run it from
the research directory with:
\`\`\`sh
python degree20_six_root_modular_pilot.py
\`\`\`

These proper ideals are not counterexamples to the characteristic-zero
conjecture: they are positive-dimensional or nonempty algebraic witness
systems in a single positive-characteristic chart. The result only says that
\(p=17\) and \(p=19\) cannot be used as the common prime in the fixed-prime
transfer lemma for this chart. It does not rule out other primes, nor does it
check the other 1,037 valuation-normalized charts. It is a screening result,
not a six-root exclusion.

## 8. Reproducibility and scope

The module constructs each Hasse equation using the elementary-symmetric recurrence. The regression test independently computes the relevant coefficient in the shifted polynomial product and checks agreement for all six possible witness roots and all four derivative orders in a sample multiplicity configuration. It also checks the centroid identity, both chart counts, the order-18 witness split, and symmetry-orbit coverage.

Run:

    python -m unittest discover -s research/casas-alvero -p "test_degree20_six_root_setup.py" -v

This work establishes the finite system to be attacked. It does not prove that the systems have no solutions, does not exclude six distinct roots, does not prove degree 20, and does not solve the unrestricted Casas-Alvero conjecture.
