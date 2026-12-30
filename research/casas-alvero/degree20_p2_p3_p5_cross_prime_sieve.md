# Degree 20: joint p=2, p=3 and p=5 centroid/witness sieve

**Status:** exact finite combinatorial reduction for one six-root multiplicity profile. It does not prove the degree-20 case. Residue eligibility is only a necessary condition for a characteristic-zero derivative witness.

## 1. Target and dependency boundary

This calculation studies the labelled multiplicity profile

\[
(m_0,m_1,m_2,m_3,m_4,m_5)=(1,1,2,5,5,6),
\qquad \sum_jm_j=20,
\]

where label 0 is the simple root supplied by the order-19 centroid argument. This is the last profile in the list p17SixRootProfiles in research/casas-alvero/Degree20P3CentroidSieve.lean.

The result below is conditional on this profile being a valid case to study and on the upstream p-adic reductions being applicable. The cited Lean file records the seven-profile p=17 input and formalises the p=3 finite partition sieve, but this note does not independently establish that the seven-profile list exhausts every degree-20 counterexample. Nor does it establish that every degree-20 counterexample has exactly six distinct roots. Those are separate global coverage obligations.

The p-adic normalisation used here is Lemma 2.1 of Vamshi Jandhyala, *Root multiplicities of hypothetical Casas-Alvero counterexamples: degree twenty and the degrees 8p^a*, version 1 (December 2026): after choosing a root, translating it to zero and scaling a nonzero root difference of least p-adic valuation to one, all roots and witnesses are integral and the chosen difference remains a unit. The same characteristic-zero root labels can therefore be followed through the separate p=2, p=3 and p=5 reductions. The p=5 quartic transfer is the degree 20=4·5 case of that paper's Lemma 2.2.

This note combines:
- the p=3 partition and witness calculation in research/casas-alvero/Degree20P3CentroidSieve.lean;
- the p=5 quartic classification in Leinster/CasasAlvero/P5Quartic.lean and research/casas-alvero/degree20_p5_low_multiplicity.py;
- a new p=2 cluster-mass restriction;
- a new exact cross-prime compatibility enumeration in degree20_p2_p3_p5_cross_prime_sieve.py.

## 2. A coefficient-vanishing lemma for residue multiplicities

Let \(F\in\overline{\mathbb F}_p[X]\) be monic of degree \(n\), with \(F(0)=0\), and suppose every positive-order Hasse derivative \(H_mF\), \(1\le m<n\), has a root. If

\[
\binom{n}{m}=0\quad\text{in }\mathbb F_p,
\]

then the coefficient of \(X^m\) in \(F\) is zero.

One proof is descending induction on the coefficient index. The coefficient of \(X^r\), \(r>0\), in \(H_mF\) is

\[
\binom{m+r}{m} [X^{m+r}]F.
\]

The identity

\[
\binom{n}{m+r}\binom{m+r}{m}
=\binom{n}{m}\binom{n-m}{r}
\]

shows that this coefficient vanishes: if the second binomial factor on the left is nonzero, the first is zero and the induction hypothesis applies to \([X^{m+r}]F\). Thus \(H_mF\) is the constant \([X^m]F\). Since \(H_mF\) has a root, that constant is zero.

Consequently, if a root of the reduced polynomial has multiplicity \(s\), then

\[
\binom{n}{s}\ne0\pmod p.
\]

Apply this to each residue root: the total characteristic-zero multiplicities in any one residue cluster must be an allowed value of \(s\).

## 3. The p=2 partition is forced

Since \(20=(10100)_2\), Lucas' theorem gives

\[
\binom{20}{s}\not\equiv0\pmod2
\quad\Longleftrightarrow\quad
s\in\{0,4,16,20\}.
\]

For positive cluster masses, the allowed values are therefore \(4,16,20\). There are at least two residue classes: the centroid root reduces to zero, while the least-valuation nonzero root difference is scaled to one. An exhaustive enumeration of the 203 set partitions of the six labels shows that the only partition into at least two allowed-mass blocks is

\[
\{0,1,2\}\quad(1+1+2=4),
\qquad
\{3,4,5\}\quad(5+5+6=16).
\]

After naming the two residues 0 and 1, the p=2 reduction is

\[
\bar f_2(X)=X^4(X-1)^{16}=X^{20}+X^4.
\]

Direct Hasse-derivative evaluation gives:
- order 4 can only be witnessed at residue 1;
- order 16 can only be witnessed at residue 0;
- every other order 1 through 19 has both residues available.

Thus the p=2 residue assignment of the labelled roots is forced to be

\[
(0,0,0,1,1,1).
\]

## 4. The p=3 and p=5 inputs

### p=3

The existing Lean sieve lists three p=3 block patterns for this multiplicity profile:

| Pattern | Block masses | Label assignment (residues in \(\mathbb F_3\)) |
|---|---:|---|
| two blocks | \(2,18\) | \((0,0,1,1,1,1)\) |
| three blocks | \(9,1,10\) | \((0,1,0,2,2,0)\) |
| three blocks | \(9,10,1\) | \((0,2,0,1,1,0)\) |

The other listed p=3 pattern, with block masses \(9,11\), is excluded by the order-11 Hasse derivative: \(X^{11}(X-1)^9\) has no root of its eleventh Hasse derivative among its two roots. These are precisely the profile-specific patterns retained by the existing Lean partition calculation.

For the two-block reduction \(X^2(X-1)^{18}\), the p=3 witness residue sets have the following useful special cases:
- orders 2 and 11: residue 1 only;
- orders 18 and 19: residue 0 only;
- all other positive orders: both residues.

### p=5

The p=5 transfer gives one of the three quartics

\[
\begin{aligned}
U_1(T)&=T(T-1)^2(T-2),\\
U_2(T)&=T(T-1)(T-3)^2,\\
U_3(T)&=T^2(T-1)(T-4).
\end{aligned}
\]

After substituting \(X^5\), their residue-cluster masses are respectively \((5,10,5)\), \((5,5,10)\), and \((10,5,5)\). For U1 and U2 the residue-zero cluster would have mass 5. But no subset of the labelled multiplicities (1,1,2,5,5,6) that contains the centroid label 0 of weight 1 sums to 5: the remaining labels of weights 1 and 2 contribute at most 3 below 5, while adding any weight-5 or weight-6 label exceeds 5. Thus neither U1 nor U2 is compatible. For U3 the residue-zero cluster has mass 10, and the only subset containing label 0 with that mass is {0,1,2,5}. The compatible quartic is U3, with labelled root-residue assignments

\[
(0,0,0,1,4,0)
\quad\text{or}\quad
(0,0,0,4,1,0).
\]

For U3, the order-1 quartic Hasse derivative has witness residue 0, the order-2 derivative has residues 1 and 4, and the order-3 derivative has residue 0. These correspond to original derivative orders 5, 10 and 15. For original orders not divisible by 5, the corresponding Hasse derivative of \(U_3(X^5)\) is identically zero in characteristic 5, so all three residue roots are permitted.

## 5. Matching the same six roots across primes

A characteristic-zero witness for derivative order \(i\) is one of the six characteristic-zero roots. Reducing that same root at p=2, p=3 and p=5, its label must lie in the intersection of the three residue-witness conditions. It is not valid to choose unrelated witnesses at the different primes; the label intersection is the key compatibility constraint.

The p=5 order-10 condition requires label 3 or 4. In either p=3 three-block assignment, labels 3 and 4 lie in the same non-centroid block whose residue is not a p=3 order-10 witness. Thus both three-block p=3 patterns are incompatible with p=5. Only the p=3 two-block pattern remains.

The resulting cross-prime residue-compatible data are exactly two configurations, differing only by swapping the p=5 residues 1 and 4 on labels 3 and 4:

| Label | Multiplicity | p=2 residue | p=3 residue | p=5 residue (configuration A) |
|---:|---:|---:|---:|---:|
| 0 | 1 | 0 | 0 | 0 |
| 1 | 1 | 0 | 0 | 0 |
| 2 | 2 | 0 | 1 | 0 |
| 3 | 5 | 1 | 1 | 1 |
| 4 | 5 | 1 | 1 | 4 |
| 5 | 6 | 1 | 1 | 0 |

Configuration B swaps the last column entries for labels 3 and 4.

The script computes all 19 intersections. The constraining orders are:

| Original order | Eligible root labels |
|---:|---|
| 2 | \(2,3,4,5\) |
| 4 | \(3,4,5\) |
| 5 | \(0,1,2,5\) |
| 10 | \(3,4\) |
| 11 | \(2,3,4,5\) |
| 15 | \(0,1,2,5\) |
| 16 | \(0,1,2\) |
| 18, 19 | \(0,1\) |

For the other orders, all six labels pass these three residue tests. The exact calculation checks all six p=5/p=3 labelled-assignment combinations and retains exactly the two configurations in the table.

## 6. A caution about recycling sets

For each derivative order \(i\), let \(E_i\) be the set of labels that survive the p=2, p=3 and p=5 residue tests. The script finds that the smallest subsets of labels meeting every \(E_i\) are

\[
\{0,3\},\quad \{0,4\},\quad \{1,3\},\quad \{1,4\}.
\]

These are **candidate residue-eligibility hitting sets only**. They are not proved recycling sets in characteristic zero. The implication is one-way: if a root is an actual characteristic-zero witness, its label must belong to \(E_i\); the fact that a label belongs to \(E_i\) does not imply that the derivative actually vanishes at that root in characteristic zero. Therefore this hitting-set calculation cannot be used to contradict any lower bound on the number of recycled roots.

This distinction is essential. A finite-characteristic necessary condition cannot be silently reversed into a characteristic-zero witness statement.

## 7. Reproduction and next obstruction

Run the following from the repository root:

    python -m py_compile research/casas-alvero/degree20_p2_p3_p5_cross_prime_sieve.py
    python research/casas-alvero/degree20_p2_p3_p5_cross_prime_sieve.py

The script uses only the Python standard library, enumerates all 203 set partitions of six labels, calculates Hasse-derivative values exactly modulo 2, 3 and 5, checks all six joint assignments, and asserts the two surviving configurations and their eligibility sets.

The next step has now been carried out for the four high derivative orders. The companion note degree20_p2_p3_p5_projective_exclusion.md and script degree20_p2_p3_p5_projective_exclusion.py build the four homogeneous equations for orders 15, 16, 17 and 18, enumerate all 144 witness-label patterns allowed by the cross-prime sieve, and certify each system has no nonzero projective solution over an algebraic closure of a suitable prime field. Every certificate checks all four standard projective charts; the selected-prime histogram is recorded in that note. By the p-adic normalization transfer described there, this conditionally excludes the fixed multiplicity profile (1,1,2,5,5,6) under the upstream residue and normalization hypotheses.

The lower-order witness equations still need to be used to close other multiplicity profiles and any remaining degree-20 cases. In particular, this result does not prove that the seven-profile list in the existing p=3 Lean sieve covers all degree-20 counterexamples, nor does it establish that every counterexample has exactly six distinct roots. The two residue-level hitting sets above remain diagnostics, not actual characteristic-zero recycling sets.

This is a genuine conditional exclusion for one six-root profile. It neither proves the full degree-20 case nor resolves the unrestricted Casas-Alvero conjecture.
