# Exact root-pairing resultant, and why trace pinning does not pin the pairing

Let A,B∈SL₂(Q), and define the binary quadratic

  Q_A(x,y)=det((x,y)^T,A(x,y)^T)
          = c x²+(d−a)xy−b y²

for A=[[a,b],[c,d]]. Write D_A,D_B for common positive denominator integers.

## 1. Resultant identity

Direct expansion of the Sylvester determinant gives

  Res(Q_A,Q_B) = −det(AB−BA) = tr(ABA⁻¹B⁻¹)−2,

with the conventional homogeneous degree-two resultant.

For explicit verification, write Q_A=(u,v,w), Q_B=(u',v',w') in the coefficient basis x²,xy,y². Then

  Res=(u w'−w u')²−(u v'−v u')(v w'−w v').

Substituting u=c,v=d−a,w=−b and primed entries yields −det(AB−BA). Also AB−BA=AB(I−B⁻¹A⁻¹BA) and the latter determinant is 2−tr(B⁻¹A⁻¹BA)=2−tr(ABA⁻¹B⁻¹). This proves the displayed identity.

After clearing denominators, P_A=D_A Q_A and P_B=D_B Q_B are integer binary forms and

  C=Res(P_A,P_B)=(D_A D_B)²(tr[A,B]−2)∈Z.

In an NIU group, a noncommuting pair has C≠0, since a nonidentity commutator of trace two would be unipotent.

## 2. Uniform gcd bound at every rational slope

For any primitive (r,s)∈Z², if C≠0 then

  gcd(P_A(r,s),P_B(r,s)) | C.

Indeed the Z-linear map from pairs of integer linear forms to integer cubic forms, (L,M)↦L P_A+M P_B, has Sylvester determinant ±C. Its adjugate yields integer linear forms combining P_A,P_B to C x³, and likewise to C y³. Evaluating at (r,s) proves the divisibility because gcd(r³,s³)=1.

This is uniform in the slope, including infinity. A prime not dividing C cannot divide both evaluated cleared pairings. In particular gcd(P_A(1,n),P_B(1,n)) is bounded independently of n.

The exact commutator trace therefore controls local pairings of the two initial parabolic root-conjugates at every rational slope. But it does not bound either absolute real pairing: two large coprime values can still occur. Nor does it produce a rational slope where one pairing vanishes. Indeed C≠0 means no common projective root even over the algebraic closure. The short-root-web free/Schottky obstruction is consistent with this fixed resultant.

## 3. External commutator trace is a matrix coefficient, not a character

Let v=(1,n)^T and N_v(z)=det(v,z)v. Then W_n(1)=I+N_v. Direct multiplication, or conjugation to the upper shear, gives

  tr[W_n(1),A] = 2+Q_A(1,n)².

The nonconstant term is (up to sign) the pairing tr(N_v A N_v A⁻¹), a matrix coefficient of the adjoint representation. It is not a character function on a Zariski-dense H: if it were invariant under all conjugations by H, polynomiality would extend that invariance to SL₂×SL₂. Yet a diagonal hyperbolic matrix in a basis containing v has pairing zero, and a conjugate moving its eigenlines off v has nonzero pairing.

Thus abstract uniqueness of irreducible characters does not literally pin the external commutator-trace polynomial. The adjoint representation is already one of the permitted symmetric powers, and its matrix coefficients can vary with the chosen exterior vector v. A genuinely new representation or additional relation would be needed to turn those coefficient values into pinned character values.

## 4. Remaining gap

This resultant yields a uniform local coprimality bound, not a short F-syllable relation. Neither trace pinning of tr[A,B] nor the resultant alone forces a small real determinant pairing or integer-root specialization. The selected sublogarithmic word-length target remains unresolved.
