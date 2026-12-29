# Attack 12 — exclude the six-root multiplicity profile \(4,4,3,3,3,3)\)

**Status:** exact computer-assisted characteristic-zero exclusion of this one degree-20 multiplicity profile, using a minimum-\(19\)-adic-valuation normalization and 1,349 Gröbner-basis unit-ideal checks over \(\mathbb F_{19}\). This argument does not use the external, not-yet-independently-verified global bound \(M\leq6\). It is not a proof of degree 20.

## Proposition

A degree-20 Casas–Alvero polynomial over a characteristic-zero field cannot have exactly six distinct roots with multiplicity multiset
\[
\{4,4,3,3,3,3\}.
\]

## Centroid and Hasse-witness equations

Let the six distinct roots be \(\alpha_0,\ldots,\alpha_5\), with positive multiplicities \(m_0,\ldots,m_5\) summing to 20. The nineteenth Hasse derivative of a monic degree-20 polynomial is
\[
f^{[19]}(X)=20X-\sum_{j=0}^5m_j\alpha_j.
\]
Its unique root is the weighted centroid
\[
c=\frac1{20}\sum_{j=0}^5m_j\alpha_j.
\]
The Casas–Alvero condition at order 19 forces \(c\) to be one of the six roots. Translate this root to zero.

For each root index \(j\), let \(\Delta_j\) be the multiset containing \(m_\ell\) copies of \(\alpha_j-\alpha_\ell\) for each \(\ell\ne j\). The local expansion
\[
f(\alpha_j+T)=T^{m_j}\prod_{\ell\ne j}(\alpha_j-\alpha_\ell+T)^{m_\ell}
\]
gives
\[
f^{[k]}(\alpha_j)=e_{20-k}(\Delta_j)\qquad(k\geq m_j),
\]
where \(e_q\) is the elementary symmetric polynomial of degree \(q\). Here every multiplicity is at most 4, so the conditions at orders 18, 17, 16 and 15 apply at every root. Choosing independent witnesses \(j_{18},j_{17},j_{16},j_{15}\in\{0,\ldots,5\}\) yields the four necessary equations
\[
e_2(\Delta_{j_{18}})=e_3(\Delta_{j_{17}})=e_4(\Delta_{j_{16}})=e_5(\Delta_{j_{15}})=0.
\]
No uniqueness or coincidence assumption is made about these witnesses.

## Minimum-valuation normalization

For a fixed chart and witness assignment, the equations and the inequalities asserting that the six roots are distinct define a locally closed scheme of finite type over \(\mathbb Q\). A hypothetical complex configuration makes this scheme nonempty. It therefore has a closed point with residue field a finite extension of \(\mathbb Q\) (Zariski's lemma), so it is enough to rule out algebraic configurations.

Extend the 19-adic valuation to that number field. Among the five nonzero differences from the centroid root, choose one of minimum valuation, translate the centroid to zero, and scale this chosen difference to one. This root is selected by valuation, not by being a Hasse-derivative witness. All normalized root coordinates then have nonnegative valuation. Write them as
\[
(0,1,x,y,z,w).
\]
The weighted-centroid equation eliminates the last coordinate:
\[
w=-\frac{m_1+m_2x+m_3y+m_4z}{m_5}.
\]
In the four charts below, \(m_5\) is either 3 or 4, hence a 19-adic unit. Also 20 is a 19-adic unit. Thus the equations have integral coefficients at the chosen place and a hypothetical configuration would reduce to a common zero over the residue field (or an extension of \(\mathbb F_{19}\)). Collisions between roots after reduction cause no problem: the four polynomial equations remain necessary, and the unit-ideal certificates cover the whole affine chart.

## Complete charts and symmetry reduction

The centroid root (index 0) and the minimum-valuation root (index 1) are fixed. The remaining four root labels may be permuted only when their multiplicities agree. Enumerating every choice of centroid multiplicity and minimum-valuation multiplicity gives exactly these four charts:

| Chart | Multiplicities on \( (0,1,x,y,z,w) \) | Free equal-multiplicity symmetry | Witness orbits |
|---|---|---|---:|
| A | \( (3,3,3,3,4,4) \) | \(S_2\times S_2\) | 456 |
| B | \( (3,4,3,3,3,4) \) | \(S_3\) | 371 |
| C | \( (4,3,3,3,3,4) \) | \(S_3\) | 371 |
| D | \( (4,4,3,3,3,3) \) | \(S_4\) | 151 |
| **Total** | | | **1,349** |

For each chart, the script forms all four equations after eliminating \(w\), then takes one representative of each orbit of the \(6^4\) labelled witness assignments under the indicated equal-multiplicity permutations. The centroid and minimum-valuation labels are never moved. The regression test checks orbit coverage directly for all 1,296 raw assignments in each chart.

## Exact finite-field computation

`degree20_six_root_4_4_3_3_3_3.py` builds the elementary-symmetric Hasse equations exactly and reduces their rational coefficients into \(\mathbb F_{19}\). For every one of the 1,349 witness-orbit representatives it computes a Gröbner basis in grevlex order for the four equations in \(\mathbb F_{19}[x,y,z]\). Every ideal is the unit ideal. A unit ideal remains the unit ideal after extending the residue field, contradicting the reduction of a hypothetical characteristic-zero configuration.

The regression file `test_degree20_six_root_4_4_3_3_3_3.py` checks:

- all four centroid/minimum-valuation charts;
- complete symmetry-orbit coverage of all labelled witness assignments;
- the Hasse/root-difference identity against direct Taylor expansion in each chart;
- all 1,349 exact unit-ideal computations.

Reproduce from the repository root with:

```sh
python -m pip install "sympy==1.14.0"
python -m unittest discover -s research/casas-alvero -p "test_degree20_six_root_4_4_3_3_3_3.py" -v
python research/casas-alvero/degree20_six_root_4_4_3_3_3_3.py
```

## Scope and audit boundary

This excludes exactly one of the 90 unordered multiplicity profiles for six distinct roots in degree 20. Together with the other profile-specific work in this research track, it narrows the six-root frontier, but many six-root profiles remain, as do configurations with seven or more distinct roots. A separate implementation is now recorded in `degree20_six_root_4_4_3_3_3_3_grlex.py`. It independently inserts each repeated root difference into the elementary-symmetric recursion, enumerates the equal-multiplicity stabilizer orbits directly, checks the Hasse identity against direct Taylor expansion, and recomputes all 1,349 unit ideals in graded-lex order. This is an independent algorithmic audit in SymPy, not a second CAS. A genuinely different-CAS check and Lean-checked Buchberger certificates remain desirable. The computation is exact over a finite field and is tied to the characteristic-zero claim by the valuation argument above; it is not a Lean formalisation. It does not use Jandhyala's global \(M\leq6\) preprint claim and does not solve the degree-20 or unrestricted conjecture.
