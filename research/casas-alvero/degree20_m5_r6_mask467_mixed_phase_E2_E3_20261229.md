# M=5, r=6, local mask 467: mixed-phase E2/E3 lift

**Scope and status.** This exact lift closes the full nonzero-active branch (c_0=13) of local special mask 467, including every phase of the five previously omitted inactive free witnesses. It also narrows the all-zero-active branch (c_0=0), but does not close it. In particular, the document does **not** claim that mask 467 is completely excluded.

The standalone standard-library verifier is `degree20_m5_r6_mask467_mixed_phase_E2_E3_20261229.py). It reconstructs the homogeneous pieces from the descending coefficient recurrence and checks the finite-field enumerations.

## 1. Coordinates and exact (E)-recurrence

The local mask is
[
J_0={5,6,9,11,12,13},qquad
F={7,8,10,14,15,16,17,18}.
]
Put (y_i=1) for (iin J_0) and (y_i=qalpha_i) for (iin F). As usual,
[
f(X)=sum_{i=5}^{20}inom{20}{i}b_iX^i,qquad
b_{20}=1,quad b_{19}=-1,
]
[
b_i=-sum_{j=i+1}^{20}
inom{20-i}{j-i}b_jy_i^{j-i}.
]
With (A_i=inom{20}{i}/19inmathbb Z), the centroid-root condition (f(1)=0) is
[
E(q,oldsymbolalpha):=-1+sum_{i=5}^{18}A_ib_i(q,oldsymbolalpha)=0.
]

The Newton polygon at this special mask gives the outer scale (v_{19}(q)=1/13). Indeed, (b_5equiv0pmod{19}), (b_6equiv15pmod{19}), and the coefficients of (g=f/X^5) have valuations at least (2) in degree 0, exactly (1) in degree 1, at least (1) in degrees 2 through 13, and 0 in degrees 14 and 15. The lower edge from ((1,1)) to ((14,0)) gives thirteen roots of valuation (1/13), while the degree-0/degree-1 part gives at most one distinct deeper nonzero root. This is the valuation scale used in the phase expansion.

Exact sparse-polynomial descent, retaining all eight (alpha_i) as independent variables and truncating only above (q^3), gives
[
E=E_0+qE_1+q^2E_2+q^3E_3+O(q^4),
]
where
[
E_0=-8818498367=19(-464131493)
]
and the exact (q)-linear form is
[
E_1=
27456156000alpha_8+
33675281640alpha_{10}+
58487378020alpha_{18}.
]
Modulo 19 this is
[
E_1equiv
2alpha_8+4alpha_{10}+13alpha_{18}.
	ag{1}
]
The full quadratic homogeneous form is
[
egin{aligned}
E_2={}&7alpha_7^2+5alpha_7alpha_8
+7alpha_8alpha_{10}
+9alpha_8alpha_{18}
+14alpha_{10}alpha_{18}\
&+13alpha_{10}^2
+2alpha_{17}alpha_{18}
+18alpha_{17}^2
+3alpha_{18}^2
quad(mod 19).
end{aligned}
	ag{2}
]
Crucially, (E_2) contains no (alpha_{14},alpha_{15},alpha_{16}). The verifier checks all nine coefficients in (2) directly against the full triangular recurrence. It also reconstructs the degree-three homogeneous term and confirms that it has 22 monomials, with no (alpha_{14}) or (alpha_{15}).

The exact value of (E_1) at (alpha_8=alpha_{10}=alpha_{18}=1) is
[
119618815660,qquad v_{19}(119618815660)=2.
	ag{3}
]

## 2. Nonzero-active branch (c_0=13): every inactive phase is handled

The exact first-order phase classification already established from (1) and the outer root equation shows that when at least one of (alpha_8,alpha_{10},alpha_{18}) is nonzero, necessarily
[
alpha_8=alpha_{10}=alpha_{18}=1
]
after choosing the common outer root as (q). This gives
[
c_0=16alpha_8+15alpha_{10}+alpha_{18}=13
]
and the residual phase polynomial
[
H_0(Z)=Z-6+5Z^{14}inmathbb F_{19}[Z].
]
Every free phase independently belongs to
[
Sigma={0}cup{zinoverline{mathbb F}_{19}:H_0(z)=0}.
	ag{4}
]
The other five free indices ({7,14,15,16,17}) are **not** set to zero here.

The exact phase set (4) has 15 elements. The verifier uses the field
[
K=mathbb F_{19}[u,v]/(h_3(u),h_5(v)),
]
where
[
h_3(U)=U^3+18U^2+8U+7,qquad
h_5(V)=V^5+2V^3+7V^2+18V+17.
]
It independently checks both polynomials irreducible by the prime-degree Frobenius criterion. Since their degrees 3 and 5 are coprime, the tensor product is the field (mathbb F_{19^{15}}). The 15 checkpoint vectors are converted into the basis (u^iv^j), (0le i<3, 0le j<5); the verifier checks they are distinct, that zero is included, and that each of the other 14 vectors is a simple root of (H_0). Since (deg H_0=14), this is the complete set (Sigma).

On substituting the three active phases into (2), put
[
a=alpha_7,qquad b=alpha_{17}.
]
Then
[
E_2=7a^2+5a+8+18b^2+2b.
	ag{5}
]
No other free phase occurs in (5). The verifier evaluates (5) on all (15^2=225) ordered pairs ((a,b)inSigma^2), in the exact field (K). There are no zero values, and the product is
[
oxed{prod_{(a,b)inSigma^2}
(7a^2+5a+8+18b^2+2b)=17inmathbb F_{19}^{	imes}.}
	ag{6}
]
This directly excludes the hostile-audit assignment in which (alpha_7) is a root of the cubic factor of (H_0), regardless of the phase choices at indices 14, 15, and 16.

For the valuation comparison, (3) gives (v_{19}(qE_1)=2+1/13); (v_{19}(E_0)=1); and every term of degree at least three in (q) has valuation at least (3/13). By (6), the residue coefficient of (q^2) is nonzero, so (v_{19}(q^2E_2)=2/13). This is the unique lowest valuation in (E), contradicting (E=0). Thus the entire (c_0=13) branch is excluded with all five inactive phases allowed.

## 3. All-zero-active branch (c_0=0): (E_2) and (E_3) narrowing

If
[
alpha_8=alpha_{10}=alpha_{18}=0,
]
then (H_0(Z)=Z(1-Z^{13})), and the possible outer phases form
[
Sigma_0={0}cupmu_{13}.
]
Since (19) has multiplicative order 12 modulo 13, (Phi_{13}) is irreducible over (mathbb F_{19}), so (Sigma_0) is represented in (mathbb F_{19^{12}}).

Equation (2) simplifies to
[
E_2=7alpha_7^2+18alpha_{17}^2.
	ag{7}
]
The verifier checks all (14^2=196) pairs in (Sigma_0^2) and finds that the only zero is ((0,0)). There is also a short field-independent reason: if both coordinates are nonzero, (7) would give
[
(alpha_{17}/alpha_7)^2=7.
]
But (alpha_{17}/alpha_7inmu_{13}), so its square lies in
(mu_{13}capmathbb F_{19}^{	imes}={1}), because
(gcd(13,18)=1). This contradicts (7
e1). If either coordinate is zero, (7) forces the other to be zero. Hence
[
alpha_7=alpha_{17}=0.
	ag{8}
]

Now specialize the exact cubic homogeneous form from the recurrence using (8) and the three active phase zeros. It reduces to
[
E_3=18alpha_{16}^3.
	ag{9}
]
The verifier checks this specialization coefficient-by-coefficient before evaluating it. If (alpha_{16}inmu_{13}), (9) is nonzero and (q^3E_3) is the unique lowest-valuation term: all zero-phase variables are of relative order at least (q^{12}), while (E_0) and any resulting (qE_1) term have valuation at least 1 and the corrected (q^2E_2) term has valuation at least 2. Consequently
[
alpha_{16}=0
]
as an outer phase as well.

## 4. Exact remaining gap

The calculation leaves only the all-zero-active branch with
[
alpha_7=alpha_{16}=alpha_{17}
=alpha_8=alpha_{10}=alpha_{18}=0.
]
The outer phases (alpha_{14},alpha_{15}) are not constrained by (E_2) or (E_3); each may still be zero or one of the thirteen elements of (mu_{13}). In addition, every zero outer phase corresponds either to the exact witness root 0 or to the unique distinct deeper nonzero root (t) supplied by the Newton polygon. Several derivative indices may use the same actual root (t); they must not be treated as different roots.

The outstanding task is to impose the actual witness identities from the (p=17,5,2) residue shapes on:
- the two unrestricted outer phases (alpha_{14},alpha_{15});
- the exact-zero versus deeper-root (t) choices for the zero-phase witnesses at indices (7,8,10,16,17,18);
- the requirement that a repeated witness label represents the same characteristic-zero root across all primes.

The present file closes the nonzero-active phase branch completely and narrows the all-zero-active branch; it does not exclude mask 467 as a whole. Four other (r=6) centroid-(y_5) masks, higher-(r) (M=5) cases, and the (M=4,3,2) strata remain separate work.

## 5. Reproduction

From the research directory run

    python3 degree20_m5_r6_mask467_mixed_phase_E2_E3_20261229.py

The verifier uses the existing `degree20_m5_r6_p19_e2_phase_checkpoint.json`, Python's standard library only, exact integer sparse-polynomial descent, explicit Frobenius irreducibility checks for the two extension moduli, and coefficient-exact finite-field calculations. Its summary reports 225 nonzero-active pairs with no zeros and product 17, 196 all-zero-active pairs with the sole zero ((0,0)), and the specialized cubic obstruction (9).
