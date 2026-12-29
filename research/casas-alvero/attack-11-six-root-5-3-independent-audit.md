# Independent direct-Taylor audit of Attack 11

**Status:** The finite-field Gröbner calculation for the degree-20 multiplicity profile
\((5,3,3,3,3,3)\) has been independently reconstructed by a second equation-building
implementation. This does not independently prove the \(19\)-adic normalization
and reduction bridge in [Attack 11](attack-11-six-root-5-3-profile.md).

## Independent construction

The primary checker constructs
\[
E_{j,s}=e_s\bigl(\Delta_j\bigr)
\]
from the multiset of root differences. The independent checker instead expands the
local factorization directly:
\[
f(\alpha_j+T)
 =T^{m_j}\prod_{i\ne j}
   \bigl(\alpha_j-\alpha_i+T\bigr)^{m_i}.
\]
It computes the coefficient of \(T^k\) by truncated polynomial convolution in
\(\mathbb F_{19}[x,y,z,T]\). This coefficient is the Hasse evaluation
\(f^{[k]}(\alpha_j)\) by definition. The three charts use the same centroid
elimination and equal-multiplicity symmetry as Attack 11, but the polynomial
equations are built by this separate local Taylor calculation rather than by
the primary elementary-symmetric recurrence.

The script checks that the symmetry orbits cover all \(6^4=1296\) labelled
assignments in each chart, then computes the corresponding ideals over
\(\mathbb F_{19}\). It obtains:

| Chart | Multiplicities on roots \(0,1,x,y,z,w\) | Orbit representatives | Unit ideals |
|---|---|---:|---:|
| A | \((3,3,5,3,3,3)\) | 371 | 371 |
| B | \((3,5,3,3,3,3)\) | 151 | 151 |
| C | \((5,3,3,3,3,3)\) | 151 | 151 |
| **Total** | | **673** | **673** |

Thus the independently constructed finite-field systems have no common zero,
including over algebraic extensions of \(\mathbb F_{19}\).

## Reproduction

From the repository root:

~~~sh
python -m pip install "sympy==1.14.0"
python research/casas-alvero/degree20_six_root_5_3_profile_independent.py
python -m unittest discover -s research/casas-alvero -p "test_degree20_six_root_5_3_profile_independent.py" -v
~~~

This is an independent equation-construction and regression check, but it still
uses SymPy's Gröbner-basis implementation. It is not an independent CAS backend,
a Lean-checked Bézout certificate, or a proof of the characteristic-zero-to-
\(19\)-adic valuation argument. The overall exclusion in Attack 11 remains
conditional on that separate normalization/reduction argument.
