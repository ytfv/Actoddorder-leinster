# Degree-20 multiplicity-six lifting attack: checkpoint

**Status:** Specialist-reported exact computations; not independently reproduced in the coordinating research pass yet. Resume and verify the following deterministic procedure before using output as a theorem. These are necessary-mask exclusions only, not a degree-20 or general CA proof.

In the degree-20 normalization of the December 2026 Jandhyala preprint [2612.04894](https://hexagonmath.org/pdf/2612.04894v1), m=6 is the next multiplicity case. Use indexed normalized coefficients \(b_i\) at exponent i, with \(A_i=\binom{20}{i}/19\) for \(6\le i\le18\). See source for normalizations, assumptions on witnesses, residue labels, and full derivation. Recurrence:
\[
b_i=-\sum_{j>i}\binom{20-i}{j-i}b_j y_i^{j-i}.
\]

## Exact finite algorithm
1. Label generator mod 5: enumerate \(c\in\{0,1\}\), \(s_i\in\{0,\pm1\}\) for i=18 down to 6, with \(s_{15}=0,s_{10}=\pm1\). Set \(b_{20}=1,b_{19}=-c\); use recurrence with \(y_i=s_i\). Require \(b_{10}=-1,b_{15}=0\), some \(s_6,\ldots,s_9\ne0\), and
\[
1+3b_{16}+s_{10}b_{17}+b_{18}-3cs_{10}
-\sum_{i=6}^9(\binom{20}{i}/5)b_i s_{10}^{10-i}=0\bmod5.
\]
Reported count: 135254 labels.
2. For each subset J of {6,...,18}, compute mod19 \(B_{20}=1,B_{19}=-1\); descending \(B_i=0\) outside J, recurrence with \(y_i=1\) inside. Keep \(E_0=-1+\sum A_i B_i=0\) mod19 (494 masks). Require some p5 label with \(s_i=c\) for every i in J (340). By first unit index r: 6:175, 7:80, 8:49, 9:16, 10:11, 11:4, 12:3, 13:1, 14:1.
3. For r=6 the 13 other nonzero roots have valuation 1/13 and pairwise distinct scaled residues \(\mu_{13}\). Define \(w_i=A_i-\sum_{j<i,j\in J}w_j\binom{20-j}{i-j}\) ascending and \(L_i=0\) inside J, otherwise \(-(20-i)w_i B_{i+1}\), mod19. Require both weighted sums for labels +1 and -1 zero; reported survivors 101.
4. Compute formal \(b_i(Y)\) with \(y_i=1\) on J and independent \(Y_i\) outside J. Set \(E(Y)=-1+\sum A_i b_i(Y)\); extract quadratic and cubic homogeneous parts Q,R. Put
\[
K=(A_6B_6+20 A_7B_7)/(20\cdot13 A_6B_6),\quad
C_3=R+K\sum_{ab}Q_{ab}(Y_a^2Y_b+Y_aY_b^2).
\]
For each assignment of free slots to 0 or \(\zeta^e\), primitive 13th root of unity in \(\mathbb F_{19^{12}}\), require compatibility with at least one p5 label (actual zero implies label zero; same exponent implies same p5 label). Choose first used exponent 0 and first distinct exponent 1 by scaling and Frobenius. Require aggregated L coefficients zero at all 13 exponents; Q and C3 aggregated cyclic coefficient vectors constant. Projecting to variables appearing in L,Q or L,Q,C3 is conservative and leaves 45 then 27 masks respectively.
5. Full Hensel recurrence for surviving complete assignments: discard those using <2 distinct nonzero residues by Massri's three-recycled-root theorem for degree 20 ([arXiv:1806.09561](https://arxiv.org/abs/1806.09561)); verify exact terminology. Initialize \(z_e(0)=\zeta^e\). Work in the field of residues and truncated series modulo \(q^{13}\), where \(v(q)=1/13\); \(y_i(q)=qz_e(q)\), 0, or 1 according to assignment. At order k compute the recurrence using current z through order k−1 and demand all coefficients of E through k vanish. For k≥1 set \(A(z)=\sum A_i b_i q^{i-6} z^{i-6}\) and \(G(z)=(20-q)A(z)-(20-qz)z^{13}A(1)\). Correct
\[
[z_e]_{q^k}=[G(z_e)]_{q^k}/(20\cdot13 A_6 B_6(\zeta^e)^{12}).
\]
The diagonal root derivative is a unit, and unknown \(z_e[k]\) affects \(b_i\) only at order k+1. In the cyclic group algebra represent field elements by 13-vectors; a vector represents zero if all entries are equal, as \(\Phi_{13}\) is irreducible over \(\mathbb F_{19}\). Check and audit precision and possible ramification before treating as a certificate.

## Reported results and outstanding work
With bit i−6 encoding J, eight masks with ≤6 free slots excluded: 3551,439,5151,6463,5243,7417,5235,6489 (last two using Massri). Nine further masks excluded: 417,1029,1039,1137,1729,2103,2433,2753,3155. Thus ≤10 of the previous 27 lifted masks survive, including two truncated searches at masks 3585,4225. Full exact verifier source must be reconstructed and independently run. For r=7 with 6 not in J, two further exclusions were reported: J={7,8,9,11,16,17} and J={7,9,10,11,13,17,18}; details need separate reproduction. Other r≥7 cases and m≤5 remain open.

Do not confuse an admissible residue assignment with a characteristic-zero witness system. Every elimination must be supported by conservative conditions, complete enumeration, and independent exact recurrence checking.


## New exact subcase exclusion: case C with d=0 and e≠0

The branch (d=0,e\ne0) in case (S_C=(2,4,10,17,18,19)) is now excluded by [degree20_caseC_d0e1_audit.py](degree20_caseC_d0e1_audit.py). After normalizing (e=1), the initial-form equation becomes
[
R(z)=6z^{17}+5z^2+8=0
]
for each nonzero scaled witness residue, while the first-order centroid equation is (4a+17b+18c=0). Exact enumeration in (mathbb F_{19^{20}}) shows that the only assignment ((a,b,c)\in(\{0\}\cup\operatorname{Roots}(R))^3) satisfying the centroid equation is ((0,0,0)). Together with (d=0,e=1), this leaves only one distinct nonzero scaled deviation, contradicting the size-six two-value exclusion in [size6_two_value.py](size6_two_value.py).

This closes only the (d=0,e\ne0) branch. The (d\ne0,e\ne0), (e=0,d\ne0), and (d=e=0) branches of case C, as well as case D, remain open. The initial-form reduction itself also remains a separate proof obligation.
