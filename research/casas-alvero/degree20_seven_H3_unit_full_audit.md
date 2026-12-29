# Degree 20, seven nonleading terms: independent audit of 13 H3-unit masks

At 04:23 UTC an independent reconstruction completely excluded all 13 H2-degenerate, H3-unit, index-18-present masks in the fixed 68-mask census. Combined with the separate corrected 43 H2-unit exclusions, exactly 12 masks remain in this census (other purported exclusions not yet independently established). The degree-20 and unrestricted conjectures remain open.

**Terminal-zero branch:** normalized first-nonzero-one linear tuple counts in lex support order:
17,49,18,19,9,29,17,40,300,15,15,17,300. Four second-order survivors reproduced and eliminated by third-order residuals 4,3,8,10 (see degree20_seven_support_checkpoint.md for patterns). The root polynomial after solving the normalizer by \(f(1+t)=0\) is
\[
P_t=A_3(1-Z^{16})+tA_4(Z-Z^{16})+t^2A_5(Z^2-Z^{16})-tA_3Z^{16}(Z-1)+t^2(A_3-A_4)Z^{16}(Z-1)+O(t^3).
\]
The unknown second variation of \(A_3\) multiplies \(1-Z^{16}\), vanishing at simple residues. Implicit corrections \(v,w\) are well-defined, and the third \(G\) coefficient includes the complete \(E\cdot w+\nabla Q\cdot v+G_3\) term.

**Terminal-bulk branch:** independently reproduced GF(19^10) meet-in-middle counts (linear tuples, signed survivors) in lex support order:
(287,253),(285,285),(103,79),(99,75),(99,75),(362,278),(94,80),(375,327),(4905,4905),(285,285),(285,285),(287,253),(4905,4905).
No \(P_1(2)=0\) anomalies.

Repeated-root bridge: \(P_t=P_0+tP_1+t^{3/2}U+\cdots\); the unknown half-order variation from other double witnesses need not vanish. At repeated residue \(\rho\), write
\(P_0(\rho+y)=Ay^2+By^3+\cdots,\ P_1(\rho+y)=C+Dy+\cdots\).
Then \(y=\pm u\sqrt t+v_\pm t+\cdots,\ u^2=-C/A\), and the order \(t^{3/2}\) equation is
\(2A(\pm u)v_\pm+B(\pm u)^3+D(\pm u)+U(\rho)=0\).
Adding the resulting correction coefficients gives \(v_++v_-=BC/A^2-D/A\), independent of \(U\). The signed weight balancing ensures equal total linear weight for the two actual root groups, so this sum is the correct contribution. The half-order variations are not incorrectly discarded.

Exactly five surviving patterns at quadratic order; half-order nonzero coefficients:
- [2,3,8,10,16,18,19], [1,2,1,1,1,1]: 1.
- [2,4,6,10,15,18,19], [1,1,2,1,2,1]: 6.
- [3,10,11,15,16,18,19], [2,1,0,2,2,1]: 2,2; [0,1,2,0,0,1]: 3; [2,1,2,2,2,1]: 5,18,5,18.
All excluded. The surviving patterns only use 0,1,2. Signed balance and total E2 sum zero make the linear contribution vanish on actual root-group coincidences; the next coefficient is the quadratic gradient against the signed half-order correction. There is no omitted linear Hensel term at this order.

The auditor also checked all 63 one-/two-nonzero witness masks per support (819 masks): 817 pass mod1009 and two mod1013, all degree-preserving and gcd1; one-value constants nonzero. This closes the low-witness exceptions.

The initial sieve was independently reconstructed: 70 masks after prime 2,5,17,19 and G19 pruning; the p3 singleton19 exclusions remove [3,4,5,7,14,15,19] and [5,7,12,15,16,17,19]. Remaining 68 partition into 43 H2-unit, 25 degenerate, including the 13 audited above. The 43-unit verifier now enforces integer exponents and correct indexing; 599 compatible patterns, 85,760 assignments, zero survivors.

The remaining 12 H2-degenerate masks are listed in degree20_seven_support_checkpoint.md. S1 and S4 provisional specialist arguments must be independently audited before reducing that count.
