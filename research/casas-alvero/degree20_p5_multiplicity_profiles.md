# Degree 20: centred-root multiplicity profiles over the three p=5 residue roots

**Status:** exact finite combinatorial reduction of a hypothetical counterexample. This is not an exclusion of the remaining cases and is not a proof of the degree-20 case.

## 1. Inputs

Assume a characteristic-zero Casas–Alvero counterexample of degree 20. Let \(c\) be the common root of the polynomial and its derivative of order 19. This root is unique because the nineteenth derivative of a monic degree-20 polynomial is linear. Translate \(c\) to \(0\). Then the constant coefficient and the coefficient of \(X^{19}\) both vanish.

We first use the characteristic-19 reduction at this **same centre**. After the p-adic rescaling in Jandhyala's transfer setup, the polynomial remains monic and centred, all roots and derivative witnesses are integral, and at least one root reduces to a nonzero residue. The exact characteristic-19 coefficient argument, formalised in [ModularSupport.lean](../../Leinster/CasasAlvero/ModularSupport.lean), gives
\[
\bar f(X)=X^{20}+\bar a_1X
\quad\text{with}\quad \bar a_1\ne0.
\]
Thus the first Hasse derivative is nonzero at the centred root in the residue field. Equivalently, the corresponding characteristic-zero linear coefficient is a p-adic unit. Therefore \(c\) is a **simple root** of the original polynomial.

Now apply the p=5 transfer lemma using this same root \(c\) as the origin. The transfer lemma permits any chosen root as the origin; the p-adic scaling is performed using a nonzero root of least valuation relative to it. The chosen root's characteristic-zero multiplicity is therefore exactly
\[
M=1.
\]
For \(p=5\), the transfer lemma gives

\[
\bar f(X)=U(X^5),
\]

where \(U\in\mathbb F_5[T]\) is monic of degree four, Hasse–Casas–Alvero, and has roots \(0\) and \(1\).

The exact resultant/Gröbner calculation in [degree20_p5_low_multiplicity.md](degree20_p5_low_multiplicity.md) gives exactly three possibilities:

\[
\begin{aligned}
U_1(T)&=T(T-1)^2(T-2),\\
U_2(T)&=T(T-1)(T-3)^2,\\
U_3(T)&=T^2(T-1)(T+1).
\end{aligned}
\]

The roots of these three polynomials all lie in \(\mathbb F_5\). Their root multiplicities, in increasing order of residue, are

| Reduction | Residue roots | Multiplicities in \(U\) | Multiplicities in \(\bar f=U(X^5)\) |
|---|---|---|---|
| \(U_1\) | \(0,1,2\) | \(1,2,1\) | \(5,10,5\) |
| \(U_2\) | \(0,1,3\) | \(1,1,2\) | \(5,5,10\) |
| \(U_3\) | \(0,1,4\) | \(2,1,1\) | \(10,5,5\) |

The last column follows from \(X^5-r=(X-r)^5\) for \(r\in\mathbb F_5\). Thus the characteristic-zero roots, grouped by their reductions modulo the chosen prime above \(5\), must split into three residue classes whose total multiplicities are the three numbers in that column.

We also use Jandhyala's degree-20 result that every root of a hypothetical counterexample has multiplicity at most \(6\). This is a computer-assisted external input, not a theorem formalised in this repository.

## 2. Exact centred-root partition problem

For each residue class of total mass \(s\in\{5,10\}\), list the nondecreasing integer partitions of \(s\) whose parts lie in \(\{1,2,3,4,5,6\}\). Each part is the multiplicity of one distinct characteristic-zero root reducing to that residue.

The allowed partitions are finite:
- mass \(5\): \(7\) partitions;
- mass \(10\): \(35\) partitions.

For each candidate \(U_j\), form every triple of class partitions with the required masses. Retain a triple only if it has at least \(5\) parts in total. In the residue-zero class, mark one part \(M=1\), representing the centred order-19 witness root. It is automatically a global minimum. Equal parts are marked only once, since selecting between equal-multiplicity roots gives the same unordered marked profile.

The resulting number of unordered marked profiles is:

| Reduction | \(M=1\) | \(M=2\) | \(M=3\) | \(M=4\) | Total |
|---|---:|---:|---:|---:|---:|
| \(U_1\) | **1,225** | 0 | 0 | 0 | **1,225** |
| \(U_2\) | **1,225** | 0 | 0 | 0 | **1,225** |
| \(U_3\) | **1,274** | 0 | 0 | 0 | **1,274** |

So the three p=5 reductions leave **3,724** unordered marked multiplicity-profile types after the characteristic-19 simple-centre constraint, together with:
- the p=5 cluster masses;
- the individual multiplicity bound \(m_i\le6\);
- at least five distinct roots;
- selection of the simple order-19 centre, with multiplicity exactly \(M=1\).

These profiles are only necessary combinatorial possibilities. They are not claimed to be realisable by a Casas–Alvero polynomial.

## 3. Witness residues retained by the p=5 reduction

The gcd table in the preceding p=5 classification records the possible residue classes for the witnesses to original derivative orders \(5,10,15\). In characteristic five,

\[
D^{[5k]}(U(X^5))=(D^{[k]}U)(X^5),
\]

so the reduced witnesses are common roots of \(U\) and its first three Hasse derivatives.

| Reduction | Order \(5\) witness residue | Order \(10\) witness residue(s) | Order \(15\) witness residue |
|---|---|---|---|
| \(U_1\) | \(1\) | \(0\) or \(2\) | \(1\) |
| \(U_2\) | \(3\) | \(0\) or \(1\) | \(3\) |
| \(U_3\) | \(0\) | \(1\) or \(4\) | \(0\) |

Thus each candidate leaves two residue choices for the order-10 witness, while the order-5 and order-15 witnesses are forced into the same residue class. This is a statement about reductions of witnesses; it does **not** say that the corresponding characteristic-zero witnesses are equal.

## 4. Reproducibility

Run:

\`\`\`sh
python research/casas-alvero/degree20_p5_multiplicity_profiles.py
\`\`\`

The script uses only the Python standard library. Its internal checks verify the partition counts, all cluster sums, the multiplicity cap, the simple-centre condition, and the five-root lower bound. It also checks that the recorded witness residues lie among the roots of the corresponding quartic.

## 5. Exact scope and next gap

This reduction does not yet use the complete order-by-order witness assignment or the higher p=17 and p=19 local equations from Jandhyala's degree-20 argument. It does not produce a characteristic-zero lift, and it does not exclude any of the 3,724 surviving marked profile types.

The next substantive step is to couple each surviving marked profile to the exact p=17 and p=19 witness constraints, retaining the witness labels for all derivative orders. In particular, roots with the same residue need not be equal in characteristic zero, and an argument must not identify their witnesses merely from residue equality.

## References

- V. Jandhyala, [*Root multiplicities of hypothetical Casas–Alvero counterexamples: degree twenty and the degrees \(8p^a\)*](https://arxiv.org/abs/2612.04894), December 2026, especially Lemmas 2.1–2.2 and Sections 5–9.
- M. F. Marashdeh, [*A descent-set obstruction for the Casas–Alvero conjecture*](https://arxiv.org/abs/2608.14726), August 2026.
