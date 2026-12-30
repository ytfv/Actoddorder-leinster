# Degree 20: exclusion of the three-term centred support stratum

**Status:** exact finite-field computation plus a characteristic-zero descent argument. This is a partial result candidate, not a solution of the Casas–Alvero conjecture. The repository now contains a tracked Buchberger generator for explicit Bézout identities and a separate standard-library-only verifier. The dedicated Actions workflow is configured to generate and verify all 4,896 identities and upload the JSONL certificate file; the latest run is still queued. This is not yet a Lean proof or an independent specialist review.

## Target statement

Write the centred monic degree-20 polynomial as
\[
f(X)=X^{20}+\sum_{m\in S}a_mX^{20-m},
\qquad S\subseteq\{2,\ldots,19\}.
\]
The three-term case means \(|S|=3\), with all three displayed coefficients nonzero. There are \(\binom{18}{3}=816\) possible supports.

Here \(m=20-j\) is the deficiency index, where \(j\) is the exponent of a nonzero lower coefficient. This reverses the indexing used by support_stratum.py.

## Why there are six witness assignments

For \(r=1,\ldots,19\), the constant term of the Hasse derivative \(D^{[r]}f\) is the coefficient of \(X^r\) in \(f\). Thus \(0\) witnesses every order except the three active orders \(r_k=20-m_k\). At an active order, \(D^{[r_k]}f(0)=a_{m_k}\ne0\), so any witness for that order is nonzero.

We use the recycling-set definition: the type is one less than the minimum cardinality of a set of roots of \(f\) meeting every Hasse derivative. In characteristic zero the type is at least two, and Massri's degree-20 theorem excludes type two. Hence any degree-20 Casas–Alvero polynomial has type at least three, so every recycling set has at least four elements.

Choose one common root \(\theta_k\) of \(f\) and the \(k\)-th active Hasse derivative. The set
\[
R=\{0,\theta_1,\theta_2,\theta_3\}
\]
meets every Hasse derivative: zero handles all inactive orders, and \(\theta_k\) handles active order \(r_k\). Thus \(|R|\le4\). The lower bound on recycling-set size forces \(|R|=4\). Consequently the three active-order witnesses are pairwise distinct and nonzero. Assigning them to the three active orders therefore gives exactly the six bijections.

This is the precise use of the type-one obstruction and Massri's type-two exclusion. Those results are inputs; they are not reproved by the computation.

## Triangular equations

Fix \(S=\{m_1<m_2<m_3\}\) and a bijection \(\sigma\) assigning the active order \(20-m_k\) to the witness \(\theta_{\sigma(k)}\). Set
\[
\theta_1=1,\quad\theta_2=u,\quad\theta_3=v,\quad
m_0=0,\quad a_{m_0}=1.
\]
The equation \(D^{[20-m_k]}f(\theta_{\sigma(k)})=0\) gives the unit-lower-triangular recurrence
\[
a_{m_k}=-\sum_{i=0}^{k-1}
\binom{20-m_i}{m_k-m_i}
a_{m_i}\theta_{\sigma(k)}^{m_k-m_i}.
\]
This is Marashdeh, Theorem 4.1. In particular, each coefficient is an integer polynomial in the witness coordinates.

Each selected witness is also a root of \(f\), giving
\[
F_j(u,v)=\theta_j^{20}+
\sum_{k=1}^3 a_{m_k}\theta_j^{20-m_k}=0,
\qquad j=1,2,3.
\]
For each support and bijection this is a system of three explicit integer polynomials in \(u,v\).

## Finite-field sweep

For each support the script searches \(p\in\{5,2,3,11,13\}\), in that order, for a prime such that all six witness-assignment ideals are the unit ideal in \(\mathbb F_p[u,v]\). The first successful prime for each support is recorded below.

| Prime | Supports |
|---:|---:|
| 5 | 665 |
| 2 | 118 |
| 3 | 2 |
| 11 | 25 |
| 13 | 6 |
| **Total** | **816** |

There are \(816\cdot6=4,896\) systems per Gröbner method (9,792 tests total across f5b and buchberger). Both exact algorithms in SymPy 1.14.0 found the same prime table and eliminated every support. These are two algorithmic cross-checks in one computer algebra system, not independent software implementations. A unit ideal over \(\mathbb F_p\) has no zero over any extension of \(\mathbb F_p\).

## Characteristic-zero descent

Suppose a characteristic-zero solution exists in one of these support/bijection cases. Its three witnesses are distinct and nonzero. After scaling, set one equal to 1. The root equations then have a complex solution with
\[
\Delta=uv(u-1)(v-1)(u-v)\ne0.
\]
Adjoining a variable \(z\) and the equation \(z\Delta-1=0\) gives a proper ideal over \(\mathbb Q\), hence (by the weak Nullstellensatz) a solution over \(\overline{\mathbb Q}\) which still has three distinct nonzero witnesses. Take a number field containing these coordinates.

Fix the prime selected for this support and choose a place above it. Among the three witnesses choose one of minimum valuation, divide all three by it, and relabel so that the minimum-valuation witness is \(\theta_1=1\). The other two ratios are in the valuation ring. This scaling preserves the equations: scaling witnesses by \(\lambda^{-1}\) scales \(a_m\) by \(\lambda^{-m}\) and replaces \(f(X)\) by \(\lambda^{-20}f(\lambda X)\). Relabelling only permutes the six assignments already checked.

The recurrence and the three root equations have integer coefficients, so reducing the normalized solution gives a common zero of one of the six systems over a residue-field extension of \(\mathbb F_p\). This contradicts the unit-ideal computation. The reduced witnesses may collide or become zero; the computation tests the entire affine plane, so no distinctness condition is needed after reduction.

**Conditional conclusion:** after independent certification of the computation and verification of the cited hypotheses, the degree-20 support-size-three stratum is empty. Together with the published exclusion of supports of size one and two, this would force any degree-20 counterexample to have at least four lower supported terms, i.e. at least five nonzero terms including the leading term.

## Reproduction and limits

From this directory:

    python -m pip install sympy==1.14.0
    python support_three_witness_sweep.py --method both --csv /tmp/support-three-primes.csv
    cmp support_three_witness_prime_table.csv /tmp/support-three-primes.csv

The CSV is an index of first successful primes, not itself a certificate. The new `support_three_witness_bezout.py` tracks polynomial representations during Buchberger reduction and emits, for each system, multipliers \(q_1,q_2,q_3\) satisfying \(q_1F_1+q_2F_2+q_3F_3=1\) in the selected finite field. `verify_support_three_witness_bezout.py` independently reconstructs the equations using only the Python standard library and checks each identity coefficient-by-coefficient. Regression tests also corrupt a certificate deliberately and require the verifier to reject it. The workflow runs both the original 9,792 Groebner recomputations and the new certificate generation/verification, then retains the JSONL proof data as an Actions artifact. The current run is queued, so the complete result must not be called CI-verified until GitHub reports a pass. Further steps are to formalise the finite-field identities and the valuation/Nullstellensatz descent in Lean, and to obtain an independent mathematical audit of the cited recycling-set inputs.

## References

- M. F. Marashdeh, [A descent-set obstruction for the Casas–Alvero conjecture](https://arxiv.org/abs/2608.14726) (2026), centred support reduction and Theorem 4.1.
- C. Massri, [The Casas-Alvero conjecture for three recycled roots in degree 20](https://arxiv.org/abs/1806.09561) (2018), Theorem 7.10.
- D. Niedbala Giraudin, [Recycled roots under reduction and descent in the Casas-Alvero problem](https://hexagonmath.org/pdf/2611.00040v1) (2 November 2026).

This note does not claim that the unrestricted conjecture, or the full degree-20 case, is solved.
