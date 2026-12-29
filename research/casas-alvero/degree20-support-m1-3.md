# Degree 20: support triples with minimum exponent 3

**Status:** exact computational exclusion of the complete support/scenario slice with support \(S=\{3,m_2,m_3\}\). It is independent of the unverified multiplicity bound \(M\leq6\). The three-distinct-nonzero-witness scenario is forced by the characteristic-zero exclusion of recycling sets of size at most two together with Massri's degree-20 exclusion of size three; support size at least four remains outside this note.

## The precise slice

Write a centered monic degree-20 polynomial as
\[
f(X)=X^{20}+\sum_{m\in S}a_mX^{20-m},\qquad
S=\{m_1<m_2<m_3\}\subseteq\{2,\ldots,19\}.
\]
For fixed support, the conditions that are not automatically witnessed by the root 0 are exactly the three Hasse-derivative orders (20-m_1,20-m_2,20-m_3). Their witnesses must be nonzero, since
\[
H_{20-m_k}f(0)=a_{m_k}\ne0.
\]

Marashdeh's triangularity theorem gives the exact coefficient recurrence once one chooses a witness \(\theta_k\) for each active derivative condition:
\[
a_{m_k}=-\sum_{i<k}\binom{20-m_i}{m_k-m_i}
a_{m_i}\theta_k^{m_k-m_i}.
\]
The remaining root constraints are \(f(\theta_l)=0\). This is an equivalence, not merely a necessary approximation (Marashdeh, Theorem 4.1). <https://arxiv.org/abs/2608.14726>

For the scenario with three distinct nonzero witnesses, scale \(\theta_1=1\) and write \((\theta_1,\theta_2,\theta_3)=(1,x,y)\). The recurrence determines every coefficient as an exact integer polynomial in (x,y); multiplying each root equation by \(\theta_l^{m_3}\) gives three polynomials \(F_1,F_2,F_3\in\mathbb Z[x,y]\).

Any polynomial in this scenario must give a common zero of all three. Therefore, with
\[
R_{12}(x)=\operatorname{Res}_y(F_1,F_2),\qquad
R_{13}(x)=\operatorname{Res}_y(F_1,F_3),
\]
a common zero forces a common root of \(R_{12},R_{13}\). Exact coprimality in \(\mathbb Q[x]\) is therefore a certificate that this support/scenario has no solution. We do not need to impose (x,y\ne0), (x,y\ne1), or (x\ne y): proving no solution in the larger affine plane is stronger.

## Complete minimum-exponent-three run

There are
\[
\binom{16}{2}=120
\]
supports (S=\{3,m_2,m_3\}), (4\leq m_2<m_3\leq19). The exact SymPy computation constructed all three (F_l) over (mathbb Z), computed both resultants over the integers, and took their gcd over (mathbb Q[x]). In all 120 cases:
- neither resultant was zero;
- the gcd had degree zero.

The largest resultant degrees were 361 and 360. The calculation is reproducible with:

\`\`\`sh
python -m pip install sympy==1.14.0
python research/casas-alvero/degree20_support_scenario_m1_3.py --json degree20_support_m1_3_results.json
python -m unittest discover -s research/casas-alvero -p 'test_degree20_support_scenario_m1_3.py' -v
\`\`\`

The full case table can be exported with `--json`; the script fails if any case has a zero resultant or nonconstant gcd.

## Logical scope

This does **not** exclude all degree-20 counterexamples. It excludes support triples with smallest exponent 3. In this support stratum, the three-distinct-nonzero-witness scenario is in fact forced: the origin witnesses every inactive derivative order, while each of the three active orders has a nonzero witness. Choosing one witness for each active order gives a recycling set with at most four roots including 0. In characteristic zero, Marashdeh rules out recycling sets of size at most two; Massri rules out size three in degree 20. Therefore the three chosen nonzero witnesses must be pairwise distinct. There cannot be a larger minimal witness set, because this choice uses at most three nonzero roots. Thus the calculation covers the only possible minimal recycling-set scenario for this support stratum. <https://arxiv.org/abs/1806.09561>

For clarity, the existing (m_1=2) script covers the analogous 136 supports with minimum exponent 2, but the (m_1=3) run is a separate exact computation. The next support-size-three slices have (m_1=4,5,\ldots); after all such slices, supports of size at least four remain.

This is a finite exact computation, not yet promoted to a published theorem or a novelty claim. The underlying mathematical reduction is Marashdeh's; the scope of the calculation and all witness assumptions must remain explicit.
