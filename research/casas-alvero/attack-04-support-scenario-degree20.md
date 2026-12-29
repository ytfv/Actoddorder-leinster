# Attack 04B — complete degree-20 support-triple exclusion

**Status:** exact finite-slice exclusion for every support of size three, in the three-distinct-nonzero-witness scenario. The deduction that this is the only possible scenario for a degree-20 CA polynomial is conditional on Massri's 2018 preprint result excluding three-recycled-root counterexamples in degree 20. The resultant calculations themselves are exact. This is not a proof of the degree-20 case or of the full conjecture.  
**Status date:** 2026-12-29.  
**Reproducible code:** `support_scenario_degree20_all_triples.py`; the earlier `support_scenario_degree20_m1_2.py` remains as the original (m_1=2) subcase.

## 1. Why support size three is the first slice

In centred normal form, a degree-20 counterexample would have
\[
f(X)=X^{20}+\sum_{m\in S}a_mX^{20-m},
\qquad S\subseteq\{2,\ldots,19\}.
\]
Marashdeh's support theorem gives \(|S|\geq3\): a nontrivial characteristic-zero counterexample has at least four nonzero terms including the leading term.

For every \(i\notin\{20-m:m\in S\}\), the origin is automatically a common root of \(f\) and \(H_i(f)\). In particular, \(H_{19}(f)=20X\), so the origin belongs to every minimal recycling set. Marashdeh's one-root obstruction gives a lower bound on recycling sets. More directly, if a minimal recycling set had size at most three, Massri's 2018 degree-20 result rules it out. Alternatively, Giraudin's 2026 Theorem 1.3 claims type at least three, hence a minimal recycling set has size at least four; see [Attack 09](attack-09-type-two-preprint-audit.md) for its computational basis and current evidential status. Since the origin is compulsory, either imported route forces at least three distinct nonzero witnesses.

When \(|S|=3\), there are exactly three active Hasse-derivative conditions. Each active condition has a nonzero witness. Since a minimal recycling set must contain at least three nonzero roots and there are only three active conditions, the three active conditions must be witnessed by three distinct nonzero roots, one each. Thus the scenario below covers the only possible witness pattern for a degree-20 counterexample with support size three.

## 2. Exact equations for a fixed support triple

Fix
\[
S=\{m_1,m_2,m_3\},\qquad 2\leq m_1<m_2<m_3\leq19.
\]
Write \(a_0=1\), and let \(\theta_1,\theta_2,\theta_3\) be the distinct nonzero roots witnessing the conditions of orders \(20-m_1,20-m_2,20-m_3\), respectively. Weighted scaling lets us set
\[
(\theta_1,\theta_2,\theta_3)=(1,x,y).
\]

The triangularity theorem for the Casas–Alvero support system determines the coefficients successively:
\[
a_{m_k}
=-\sum_{i<k}\binom{20-m_i}{m_k-m_i}
 a_{m_i}\theta_k^{m_k-m_i},
\qquad k=1,2,3,
\]
where the index \(i=0\) means \(m_0=0\), \(a_{m_0}=1\), and \(\theta_k\) is the witness assigned to the \(k\)-th active condition.

Each witness is also a root of \(f\). Multiplying the root equation by \(\theta_\ell^{m_3}\) gives three polynomials
\[
F_\ell(x,y)
=\theta_\ell^{m_3}
 +a_{m_1}\theta_\ell^{m_3-m_1}
 +a_{m_2}\theta_\ell^{m_3-m_2}
 +a_{m_3},
\qquad \ell=1,2,3,
\]
in \(\mathbb Z[x,y]\), with \((\theta_1,\theta_2,\theta_3)=(1,x,y)\).

A common solution of \(F_1=F_2=F_3=0\) forces
\[
R_{12}(x)=\operatorname{Res}_y(F_1,F_2)=0,
\qquad
R_{13}(x)=\operatorname{Res}_y(F_1,F_3)=0.
\]
Therefore, if both resultants are nonzero and
\[
\gcd_{\mathbb Q[x]}(R_{12},R_{13})=1,
\]
there is no common solution, even before imposing the nonzero and pairwise-distinct conditions on \(x,y\).

## 3. Exact computation: all 816 support triples

The generalized checker constructs the recurrence and resultants over exact integer polynomial rings. It checks
\[
\binom{18}{3}=816
\]
support triples. The earlier run covered the 136 triples with \(m_1=2\). The new run covered all remaining 680 triples with \(m_1\geq3\).

**Result: all 816/816 cases are excluded by the resultant-gcd criterion.** In every case:

- both resultants are nonzero;
- their gcd in \(\mathbb Q[x]\) has degree zero;
- no floating-point arithmetic is used.

Across the full family, the maximum degrees of \(R_{12}\) and \(R_{13}\) are 361 and 360, respectively. The per-support degrees can be regenerated as JSON:
```sh
python3 research/casas-alvero/support_scenario_degree20_all_triples.py \
  --min-first-exponent 2 \
  --json degree20_support_triples.json
```
To reproduce only the 680 newly added cases:
```sh
python3 research/casas-alvero/support_scenario_degree20_all_triples.py \
  --min-first-exponent 3
```

The recurrence used by the checker is the one in Marashdeh's Theorem 4.1. I also checked it directly against the Hasse-derivative formula on representative low- and high-exponent triples, including \((2,3,4)\), \((3,4,19)\), \((3,10,19)\), and \((17,18,19)\). The finite-family result is an exact computer-algebra exclusion, not a formal proof assistant certificate; the script is included so the calculation can be rerun and audited.

## 4. Consequence and exact scope

Combining the support lower bound \(|S|\geq3\) with the exclusion above shows:

**A degree-20 Casas–Alvero counterexample cannot have exactly four nonzero terms.**

Equivalently, any hypothetical degree-20 counterexample must have support size at least four in centred normal form (at least five nonzero terms including the leading term).

This excludes the whole minimum-support stratum, not merely the earlier \(m_1=2\) slice. It does **not** exclude supports of size four or larger, and it does not settle degree 20.

The multiplicity-six claim from Jandhyala's December 2026 Hexagon submission is not used anywhere in this support-triple calculation. The logical reduction from arbitrary support-three CA polynomials to the three-distinct-nonzero-witness scenario uses an imported type-at-least-three input: Massri's degree-20 result or Giraudin's 2026 preprint claim, whose finite computation is under audit.

## 5. Next target: support size four

There are
\[
\binom{18}{4}=3060
\]
supports of size four. Since there are four active conditions and at least three distinct nonzero witnesses, the first scenarios to test are:

- exactly three nonzero witnesses: six set-partition patterns of four active conditions into three nonempty witness blocks;
- exactly four nonzero witnesses: the single all-distinct pattern.

This gives seven witness patterns per support before further algebraic reductions. For the three-witness patterns, normalisation again leaves two variables and three root equations, so the same resultant strategy may be applicable. The four-witness pattern has three variables and four root equations and needs a separate elimination strategy.

## References

1. M. F. Marashdeh, [A descent-set obstruction for the Casas–Alvero conjecture](https://arxiv.org/abs/2608.14726), 12 August 2026: centred support bound, recycled-root lower bound, and triangularity theorem (Theorems 3.1, 4.1 and 5.9).
2. C. Massri, [The Casas–Alvero conjecture for three recycled roots in degree 20](https://arxiv.org/abs/1806.09561), 2018.
3. S. Ghosh, [A conditional proof of the Casas–Alvero conjecture](https://arxiv.org/abs/2501.09272), v3, Theorem 5.2 (background on the homogeneous obstruction; not used in this elimination).

## 6. Independent monomial-reduced cross-check

A second implementation, [support_scenario_degree20.py](support_scenario_degree20.py), independently reruns the full 816-support family. Before taking resultants it removes the largest common coordinate monomial \(x^a y^b\) from each witness equation. This is legitimate because the normalized witness ratios satisfy \(x,y\ne0\); on \((\mathbb C^\times)^2\), the zero set is unchanged.

The second implementation again found, for **all 816/816 supports**, two nonzero resultants with gcd of degree zero in \(\mathbb Q[x]\). Its scan was run in deterministic batches and every support was checked. As a separate elimination check on the smallest support \((2,3,4)\), a direct Gröbner-basis computation over \(\mathbb Q[x,y]\) returned the unit ideal \((1)\).

Run the independent checker with:

```sh
python3 research/casas-alvero/support_scenario_degree20.py
```

Run its fast regression tests from the research directory with:

```sh
cd research/casas-alvero && python3 -m unittest test_support_scenario_degree20.py -v
```

This is an independent arithmetic/resultant cross-check of the first scanner, not a proof-assistant formalisation. The two implementations share the same mathematically derived triangular recurrence, so the theorem-to-equations reduction remains a separate item for human review.
