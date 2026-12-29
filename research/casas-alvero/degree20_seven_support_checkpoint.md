# Degree-20 seven-index support attack

**Provisional specialist results:** not independently reproduced yet. No seven-index support theorem or full degree-20 proof claimed.

After the modular support and first-order mod19 filters, 68 candidates reportedly survive. A triple sieve did not reduce these. For all 43 supports with H2(1)/19 a unit, Newton polygon ensures nonzero bulk residues are scalar times \(\mu_{17}\); specialist checked every 6-column selection (12,376 total) independent over GF19 (primitive 17th root degree8). Enumerate zero-sum positive witness groups with at least two distinct nonzero witnesses; specialize G Taylor through degree6 according to group assignments, normalize first nonzero residue to1 and evaluate the first nonzero homogeneous term across distinct \(\mu_{17}\) powers. Reportedly all 43 eliminated; 25 with H2 all-ones constant zero remain.

Of these 25, thirteen have index18 present and H3/19 unit. Exact derivative relation
\[
H_2/19=-3(H_3/19)X_{18}-6(H_4/19)X_{18}^2+\cdots
\]
implies scaled root polynomial universal P=2X^17+X−3 on nonzero terminal-bulk branch e≠0. Branch e=0 forces w18=1 and simple \(\mu_{16}\) residues. Meet-in-middle linear tuple enumeration and implicit correction through G quadratic reportedly exclude ten of thirteen branches separately and seven complete supports. For repeated residual root, a local double-root Hensel argument gives the sum of the two nearby relative corrections, to first order, as \(t(BC/A^2-D/A)\) when \(P_0=A y^2+B y^3+\cdots,\ P_1=C+D y\) about the repeated root; use only after reproducing the exact local expansion. Leading signs require matching sums of G-linear weights.

Six surviving supports within these thirteen:
- [2,4,6,10,15,18,19], e≠0: one tuple.
- [2,3,8,10,16,18,19], e≠0: one.
- [2,5,8,10,16,18,19], e=0: one.
- [2,8,10,12,16,18,19], e=0: two.
- [2,5,10,14,16,18,19], e=0: one.
- [3,10,11,15,16,18,19], e≠0: three.

Therefore 18 size-seven support masks provisionally remain (six above plus twelve other H2-zero masks). To continue, reconstruct exact coefficient gradients and higher homogeneous terms from normalized recurrence already in size5_taylor.py, independently execute all filters and group enumerations, and eliminate the higher-order conditions without accepting a finite-field assignment for an actual CA polynomial. Keep hypotheses and exact outputs separate from unresolved proof steps.
