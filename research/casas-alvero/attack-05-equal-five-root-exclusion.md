# Attack 05A — exclude the equal five-root degree-20 profile

**Status:** unconditional exact algebraic exclusion of the single degree-20
multiplicity profile \((4,4,4,4,4)\). This argument does not use the claimed
global multiplicity bound \(M\leq6\); it uses only the stated profile and
the corresponding Casas–Alvero conditions. It does not exclude all
five-root profiles or prove the degree-20 case.

## Reduction

For a root \(\alpha_j\) of multiplicity \(m_j\), let
\(\Delta_j\) contain \(m_\ell\) copies of
\(\alpha_j-\alpha_\ell\) for each \(\ell\ne j\). The Hasse derivative
identity gives
\[
H_k f(\alpha_j)=e_{20-k}(\Delta_j),\qquad k\geq m_j.
\]
For the profile \((4,4,4,4,4)\), the order-19 witness forces the centroid
to be a root. Translate that root to 0, scale another root to 1, and write
the five roots as
\[
0,\ 1,\ x,\ y,\ z,\qquad 1+x+y+z=0.
\]
Thus \(z=-1-x-y\).

For \(s=2,3,4\), put
\[
P_s(x,y)=\prod_{j=1}^5 e_s(\Delta_j).
\]
The CA conditions at orders 18, 17 and 16 force
\(P_2=P_3=P_4=0\). If this system had a complex solution, then
\(y\) would be a common root of
\[
R_{23}(y)=\operatorname{Res}_x(P_2,P_3),\qquad
R_{24}(y)=\operatorname{Res}_x(P_2,P_4).
\]
The exact computations over \(\mathbb Q\) give:
- total degrees of \((P_2,P_3,P_4)\): \((10,15,20)\);
- degrees of \((R_{23},R_{24})\): \((150,192)\);
- \(\gcd_{\mathbb Q[y]}(R_{23},R_{24})=1\).

Therefore no common zero exists. A second exact calculation computes the
Groebner basis of \((P_2,P_3,P_4)\) over \(\mathbb Q\) and obtains the
unit ideal.

## Reproduction

From the repository root:

    python -m pip install sympy==1.14.0
    python research/casas-alvero/degree20_five_root_equal_profile.py
    python -m unittest discover -s research/casas-alvero -p 'test_degree20_five_root_equal_profile.py' -v

The implementation uses exact rational polynomial arithmetic throughout.
The resultant gcd and Groebner calculations are separate elimination checks.

## Scope

This removes exactly one of the 18 five-root multiplicity profiles left
after the four-root exclusion under the claimed \(M\leq6\) bound:
\((4,4,4,4,4)\). The exclusion of this one profile is unconditional and
does not depend on that bound. The other 17 profiles in the \(M\leq6\)
list, and all larger root counts, remain open in this attack. The global
multiplicity-six bound is an unverified AI-generated preprint claim, not a
formal Lean theorem in this repository.
