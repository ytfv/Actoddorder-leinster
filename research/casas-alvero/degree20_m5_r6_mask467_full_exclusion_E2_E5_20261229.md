# Full exclusion of degree-20 M=5, r=6, local mask 467

**The local special mask (J=467) is now fully excluded in characteristic zero.** The proof has two phase branches. The nonzero-active branch (c_0=13) is excluded by the existing exact (E_2)-resultant certificate. In the all-zero-active branch (c_0=0), exact coefficients (E_2,E_3,E_4,E_5) force every free outer phase to vanish; the remaining actual witnesses are therefore each exactly (0) or the unique deeper root (t). The companion exact (256)-assignment Bézout verifier excludes all of those possibilities.

This closes one local (M=5,r=6) special mask. It does **not** settle all of (M=5), all maximum multiplicities, or degree 20 as a whole.

## 1. Setup and p-adic root geometry

The centroid/free split is
[
J_0={5,6,9,11,12,13},qquad
F={7,8,10,14,15,16,17,18}.
]
Use
[
f(X)=sum_{i=5}^{20}inom{20}{i}b_iX^i,qquad
b_{20}=1,quad b_{19}=-1,
]
and the exact descending recurrence
[
b_i=-sum_{j=i+1}^{20}
inom{20-i}{j-i}b_jy_i^{j-i}.
]
The centroid witnesses are (y_i=1) for (iin J_0). The free witnesses are all roots in the zero-residue disk. The normalized polynomial is
[
g(X)=rac{f(X)}{X^5}
=19sum_{i=5}^{18}A_ib_iX^{i-5}+X^{14}(X-20),
qquad A_i=inom{20}{i}/19.
]

At this mask, exact descent gives (b_5equiv0pmod{19}), (b_6equiv15pmod{19}), and (b_5
e0) because the multiplicity at zero is exactly five. Thus the coefficients of (g), in degrees (0,ldots,15), have valuations respectively:
- degree 0: at least 2, finite;
- degree 1: exactly 1;
- degrees 2 through 13: at least 1;
- degrees 14 and 15: 0.

The Newton polygon has consecutive lower edges from degree 0 to 1, from 1 to 14, and from 14 to 15. Therefore (g) has exactly one root (t), counted with multiplicity, of valuation at least 1; thirteen roots of valuation exactly (1/13); and one unit root (the centroid root). In particular (t) is the unique distinct nonzero deeper root. A root (q) of minimum positive valuation has
[
v_{19}(q)=1/13.
]
Every free witness with zero outer phase is consequently either the exact root (0) or this same root (t). Different derivative indices are allowed to use the same actual root (t).

For the centroid condition, define
[
E=-1+sum_{i=5}^{18}A_ib_i.
]
Since (b_{19}=-1,b_{20}=1), one has (f(1)=19E), so every CA witness system satisfies (E=0).

## 2. Nonzero-active branch (c_0=13)

The exact (mathbb F_{19}) phase classifier gives
[
alpha_8=alpha_{10}=alpha_{18}=1,qquad
c_0=13,qquad
H_0(Z)=Z-6+5Z^{14}
]
whenever at least one active phase is nonzero. The complete nonzero-active branch, including all mixed phases at the five other free indices, is excluded by the exact resultant certificate:
- proof: `degree20_m5_r6_mask467_nonzero_phase_E2_resultant_20261229.md`;
- verifier: `degree20_m5_r6_mask467_nonzero_phase_E2_resultant_20261229.py`;
- independent phase classifier: `degree20_m5_r6_mask467_phase_classifier_20261229.js`.

The (E_2)-resultant proof keeps (alpha_7,alpha_{14},alpha_{15},alpha_{16},alpha_{17}) as unrestricted roots of (Z(Z-6+5Z^{14})); it does not make the old restriction that the five inactive witnesses be zero. Thus the hostile phase-coverage issue in this branch is resolved.

## 3. All-zero-active branch (c_0=0)

Assume
[
alpha_8=alpha_{10}=alpha_{18}=0.
]
The outer residual polynomial is
[
H_0(Z)=Z(1-Z^{13}),
]
so each free outer phase lies in
[
Sigma_0={0}cupmu_{13}.
]
Because (19) has order (12) modulo (13), the nonzero phases are the thirteen simple (13)-th roots of unity.

### 3.1 Exact homogeneous coefficients

Put (y_i=qalpha_i) for (iin F) and (y_i=1) for (iin J_0). Exact sparse-polynomial descent over (mathbb Z), using the triangular recurrence without floating-point arithmetic, gives
[
E=E_0+qE_1+q^2E_2+q^3E_3+q^4E_4+q^5E_5+O(q^6),
]
with
[
E_0=-8818498367,qquad v_{19}(E_0)=1,
]
and
[
E_1equiv2alpha_8+4alpha_{10}+13alpha_{18}pmod{19}.
]
The quadratic form is
[
egin{aligned}
E_2={}&7alpha_7^2+5alpha_7alpha_8
+7alpha_8alpha_{10}+9alpha_8alpha_{18}
+14alpha_{10}alpha_{18}\
&+13alpha_{10}^2+2alpha_{17}alpha_{18}
+18alpha_{17}^2+3alpha_{18}^2.
end{aligned}
]
On the (c_0=0) branch this is
[
E_2=7alpha_7^2+18alpha_{17}^2.
	ag{1}
]

The exact cubic form, after setting the three active phases to zero and then (alpha_7=alpha_{17}=0), is
[
E_3=18alpha_{16}^3.
	ag{2}
]
After additionally setting (alpha_{16}=0), the exact fourth and fifth homogeneous forms specialize to
[
E_4=5alpha_{15}^4,
	ag{3}
]
and
[
E_5=18alpha_{15}^5
+17alpha_{14}alpha_{15}^4
+8alpha_{14}^5.
	ag{4}
]
In particular, (E_4) has no pure (alpha_{14})-term. These are specializations of the full forms in the eight independent free variables, not an ansatz setting the other witnesses to zero. The verifier confirms that the full forms have respectively 9, 22, 51, and 99 nonzero monomials in degrees 2 through 5 and checks (2)–(4) coefficient-by-coefficient.

### 3.2 First force (alpha_7=alpha_{17}=0)

For (a,binSigma_0), equation (1) can vanish only at ((a,b)=(0,0)). If exactly one coordinate is zero, the other term is nonzero. If both are nonzero, then (1) gives
[
(b/a)^2=7.
]
But (b/ainmu_{13}), so ((b/a)^2inmu_{13}capmathbb F_{19}^{	imes}={1}), as (gcd(13,18)=1). This contradicts (7
e1). Hence
[
alpha_7=alpha_{17}=0.
	ag{5}
]
The valuation is decisive: a nonzero residue of (E_2) would make (q^2E_2), of valuation (2/13), the unique lowest-valuation term in (E).

### 3.3 Then force (alpha_{16}=0)

With (5) and the three active phase zeros, (2) is (18alpha_{16}^3). If (alpha_{16}inmu_{13}), this is nonzero modulo 19, so (q^3E_3) has valuation (3/13). Every variable occurring in (E_0,E_1,E_2,E_3), other than this nonzero (alpha_{16}), has zero outer phase and hence relative valuation at least (12/13). Thus the lower terms have valuations at least (1,1,2,3), respectively, while terms of degree at least four have valuation at least (4/13). The (q^3E_3) term is uniquely minimal, impossible in (E=0). Therefore
[
alpha_{16}=0.
	ag{6}
]

### 3.4 The fourth coefficient forces (alpha_{15}=0)

Under (5)–(6) and the active zero phases, the remaining potentially nonzero outer phases are only (alpha_{14},alpha_{15}), and (3) gives
[
E_4=5alpha_{15}^4.
]
If (alpha_{15}inmu_{13}), this is nonzero. The terms of orders (q^0,q^1,q^2,q^3) have valuations at least (1,1,2,3): all variables appearing in them have zero outer phase, and (E_3) contains no (alpha_{14},alpha_{15}). Terms from (q^5) onward have valuation at least (5/13). Hence (q^4E_4), of valuation (4/13), is uniquely minimal, a contradiction. It follows that
[
alpha_{15}=0.
	ag{7}
]

### 3.5 The fifth coefficient forces (alpha_{14}=0)

Now (alpha_{15}) also has zero outer phase. The specialization (3) vanishes when only (alpha_{14}) is nonzero. Consequently every surviving monomial in the actual (E_4) contains at least one zero-phase variable; its value has relative valuation at least (12/13), and
[
v_{19}(q^4E_4)gerac4{13}+rac{12}{13}=rac{16}{13}.
]
By (4), if (alpha_{14}inmu_{13}), then after setting the zero-phase (alpha_{15}) to zero in the residue field,
[
E_5=8alpha_{14}^5
e0.
]
Thus (q^5E_5) has valuation (5/13). The terms (E_0,qE_1,q^2E_2,q^3E_3) have valuations at least (1,1,2,3), (q^4E_4) has valuation at least (16/13), and all terms of degree at least six have valuation at least (6/13). Therefore (q^5E_5) is uniquely minimal, impossible. Hence
[
alpha_{14}=0.
	ag{8}
]

Equations (5)–(8), together with the branch assumption, show that **all eight free outer phases vanish**:
[
alpha_i=0qquad(i=7,8,10,14,15,16,17,18).
]
The all-zero-active branch is therefore reduced to the exact-root/deeper-root assignments, without assuming the witnesses are all the exact root zero.

## 4. Exclude all 256 actual zero/deeper-root witness assignments

By the Newton polygon in Section 1, a free witness with zero outer phase is either exactly (0) or the same unique deeper nonzero root (t). Therefore there is a subset (Ssubseteq F) such that
[
y_i=tquad(iin S),qquad y_i=0quad(iin Fsetminus S).
]
This covers all (2^8=256) actual witness-identity patterns, including repeated use of the same (t) at different derivative indices.

For each (S), substitute these values and the centroid values into the exact descending recurrence. Define
[
E_S(t)=-1+sum_{i=5}^{18}rac{inom{20}{i}}{19}b_i(t),
]
and
[
F_S(t)=rac{f(t)}{t^5}
=sum_{i=5}^{20}inom{20}{i}b_i(t)t^{i-5}.
]
The centroid-root CA condition gives (E_S(t)=0). If (S
earnothing), at least one derivative witness is the nonzero root (t), so (F_S(t)=0).

For (S=arnothing), exact descent gives
[
E_arnothing(0)=-8818498367
e0.
]
For each of the other 255 subsets, the companion verifier constructs a prime
[
p_Sin{5,7,11,13,17,23,29}
]
for which both polynomial degrees are preserved and explicitly computes (U_S,V_Sinmathbb F_{p_S}[t]) with
[
U_S(t)overline{E_S}(t)+V_S(t)overline{F_S}(t)=1.
]
It checks every coefficient of every identity exactly. The prime counts are:
[
5:16,quad 7:68,quad 11:88,quad
13:36,quad 17:1,quad 23:42,quad 29:4,
]
totalling 255. Thus (E_S,F_S) are coprime over (mathbb Q[t]) for every nonempty (S), so no characteristic-zero (t) can satisfy both equations. The empty subset was already excluded. This closes the all-zero-active branch.

The exhaustive certificate is generated by
`degree20_m5_r6_mask467_deeper_branch_bezout_20261229.js`.
It was rerun successfully: 256 assignments, 255 Bézout certificates, and the stated prime counts.

## 5. Reproduction and conclusion

Run from `research/casas-alvero`:

    python3 degree20_m5_r6_mask467_mixed_phase_E2_E5_20261229.py
    python3 degree20_m5_r6_mask467_nonzero_phase_E2_resultant_20261229.py
    node degree20_m5_r6_mask467_deeper_branch_bezout_20261229.js

The first program derives (E_0,ldots,E_5) from the full recurrence, checks the extension-field phase enumeration and the (E_2,E_3,E_4,E_5) specializations. The second excludes the complete (c_0=13) branch by an exact Sylvester resultant and Bézout identity. The third prints the 255 deeper-root certificates and verifies all their polynomial identities. All calculations are exact; only standard-library integer and finite-field arithmetic is used.

**Conclusion:** the local degree-20, maximum-multiplicity-five, (r=6), mask (J=467) is excluded in characteristic zero. The remaining centroid-(y_5) (r=6) specials (1043,1555,10375,10907), the higher-(r) (M=5) cases, and (M=4,3,2) remain separate work. The degree-20 Casas–Alvero conjecture is still open.
