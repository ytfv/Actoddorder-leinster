# Hostile audit: phase-coverage gap in the claimed complete exclusion of M=5 mask 467

**Finding and subsequent resolution:** the original two restricted branch scripts did omit allowed leading phases. A later exact E2/resultant certificate, degree20_m5_r6_mask467_nonzero_phase_E2_resultant_20261229.md, now excludes the entire nonzero-active (c0=13) branch, including those mixed phases. The all-zero-active (c0=0) branch still has omitted nonzero phases and remains open. This is a proof-coverage audit, not a CA counterexample.

## 1. Data from the special-mask checkpoint

For \(J=467\),
\[
J_0=\{5,6,9,11,12,13\},\qquad
F=\{7,8,10,14,15,16,17,18\}.
\]
The recorded first-order equations are
\[
L=2\alpha _8+4\alpha _{10}+13\alpha _{18}=0,
\qquad
c_0=16\alpha _8+15\alpha _{10}+\alpha _{18}.
\tag{1}
\]
Thus the only variables appearing in either displayed form are
\[
A=\{8,10,18\}.
\]
The remaining free witness indices are
\[
F\setminus A=\{7,14,15,16,17\}.
\tag{2}
\]
No equation in (1) sets any of the five phases in (2) to zero.

In the nonzero-active solution recorded in the branch,
\[
(\alpha _8,\alpha _{10},\alpha _{18})=(1,1,1),
\qquad c_0=13,
\]
the outer residual polynomial is
\[
H_0(z)=z-6+5z^{14}\in\mathbb F_{19}[z].
\tag{3}
\]
The branch data explicitly allow each free witness phase to satisfy
\[
\alpha_i H_0(\alpha_i)=0.
\tag{4}
\]
But (4) does not force \(\alpha_i=0\). It allows every root of \(H_0\).

The exact factorization, with coefficients in ascending order, is
\[
H_0(z)=5(z-1)
(z^3+18z^2+8z+7)
(z^5+2z^3+7z^2+18z+17)
(z^5+2z^4+12z^3+z+1).
\tag{5}
\]
The factors have degrees \(1,3,5,5\), and the checkpoint records that \(H_0\) is squarefree. In particular it has thirteen roots other than \(1\), in addition to the distinguished phase \(1\). None is zero, since \(H_0(0)=13\).

## 2. An explicit omitted leading-phase assignment

Let \(\rho\) be any root, in an algebraic closure of \(\mathbb F_{19}\), of
\[
\rho^3+18\rho^2+8\rho+7=0.
\]
By (5), \(H_0(\rho)=0\). Consider the phase assignment
\[
\alpha_8=\alpha_{10}=\alpha_{18}=1,\qquad
\alpha_7=\rho,\qquad
\alpha_{14}=\alpha_{15}=\alpha_{16}=\alpha_{17}=0.
\tag{6}
\]
It satisfies every displayed leading equation used in the phase classifier:
\[
L=2+4+13=19=0,\qquad c_0=16+15+1=32=13,
\]
and for every free index \(i\in F\), it satisfies (4):
- \(\alpha_8,\alpha_{10},\alpha_{18}=1\) are roots of \(H_0\);
- \(\alpha_7=\rho\) is a root of \(H_0\);
- the remaining phases are zero, so \(\alpha_iH_0(\alpha_i)=0\).

This is not asserted to lift to a characteristic-zero CA polynomial. It is an exact solution of the leading-phase equations that the initial specialised certificates omitted. The later E2/resultant certificate covers this and every other mixed phase in the c0=13 branch; the example remains a useful check that the earlier all-zero specialisation was insufficient.

The same issue applies to any of the five inactive indices in (2).

## 3. The all-zero-active branch also omits phases

If \(\alpha_8=\alpha_{10}=\alpha_{18}=0\), then \(c_0=0\) and
\[
H_0(z)=z(1-z^{13}).
\tag{7}
\]
Its roots consist of zero and the thirteen distinct thirteenth roots of unity. Hence a free witness phase may be a nonzero \(\rho\) with \(\rho^{13}=1\), as well as zero.

The file degree20_m5_r6_mask467_deeper_branch_bezout_20261229.js enumerates only assignments
\[
y_i\in\{0,t\}\qquad(i\in F),
\]
where \(t\) is the possible deeper nonzero root. These are the zero-outer-phase/deeper-root assignments. They do not include a free witness with outer phase \(\rho\ne0\) satisfying \(\rho^{13}=1\). The empty and nonempty subset Bezout certificates therefore exclude only the listed \(0/t\) specialisations, not all solutions of (7).

## 4. The scope of the two existing branch certificates

- The file degree20_m5_r6_mask467_nonzero_phase_bezout_20261229.js specialises the three active variables to \(q\) and all five inactive variables to exact zero. Its univariate \(\gcd(E,F)=1\) certificate is valid for that specialised witness assignment. It does not include (6), or the other assignments in which one or more inactive witnesses have a nonzero root phase of (3).
- The file degree20_m5_r6_mask467_deeper_branch_bezout_20261229.js exhausts the \(2^8\) assignments \(F\to\{0,t\}\). This is an exact exhaustive check of that restricted branch, but (7) has thirteen further nonzero phases.

The old restricted certificates do not cover those phases. The nonzero-active omissions are now closed by the separate E2/resultant note. The all-zero-active c0=0 branch remains incomplete: its 13 nonzero thirteenth-root phases, as well as deeper-root lifts, are not covered by the 0/t subset script.

## 5. Precise next step

For \(J=467\), the residual leading-phase problem must retain a phase variable for every index in \(F\), not just \(A=\{8,10,18\}\). In the nonzero-active branch, each inactive phase must be allowed to be zero or any root of \(H_0\) in (3). In the zero-active branch, each must be allowed to be zero, a deeper-root phase, or one of the thirteen nonzero phases in (7), subject to the exact root-count and Hensel-lift constraints.

Only after this full phase assignment is constrained by the actual \(p=17,p=5,p=2\) residue fibres, with repeated witness labels identified as the same actual root across primes, can one specialise the characteristic-zero recurrence and produce exhaustive \(E,F\) Bézout certificates. No such mixed-phase census is present in the two cited scripts.

The exact finite-field checks in the accompanying Python audit verify (5), (6), and (7). They certify the existence of omitted leading-phase solutions, not a characteristic-zero counterexample.

**Updated status:** the c0=13 branch of J=467 is excluded by the E2/resultant certificate. The c0=0 branch remains open because nonzero thirteenth-root phases and possible deeper-root lifts are not yet exhausted. Thus J=467 as a whole and the other centroid-special masks remain open; no degree-20 conclusion is claimed.


## Follow-up exact exclusion of the c0=13 mixed-phase branch

The subsequent file degree20_m5_r6_mask467_nonzero_phase_E2_resultant_20261229.md resolves the omitted mixed phases in the nonzero-active branch. It derives the complete quadratic form from the integer recurrence and proves that its specialization \(S(a,c)=0\) is incompatible with \(a,c\in Z(zH_0(z))\), using a degree-30 resultant and an explicit F19 polynomial Bezout identity. The c0=0 branch is unaffected and remains the precise open branch.
