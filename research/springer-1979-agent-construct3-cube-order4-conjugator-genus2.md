# Cube self-conjugate relations with one projective involutory conjugator

This restricts the positive-sign actual relation g³=[aga^-1,bgb^-1] in SL₂(Q), with g infinite semisimple and b of projective order two (trace zero). It does not classify arbitrary cube relations or prove a universal unipotent witness.

## Infinite elliptic elements cannot occur in any projective self-power commutator

In SL₂(R), conjugate an elliptic A to a real rotation aI+bJ with b≠0 and J=[[0,-1],[1,0]]. For any real B, AB-BA=b(JB-BJ) is real symmetric traceless. Its square is a nonnegative scalar, zero only when A,B commute. Thus tr([A,B])≥2, with equality iff commute. If g is infinite elliptic and A,B are projective conjugates of g, the trace of either sign of any nonzero power of g lies strictly between -2 and 2 (otherwise g has finite projective order). Therefore no such power can be a commutator. The infinite g under consideration must be real hyperbolic, |t|>2, t=tr g.

## Canonical trace-zero intertwiner forces the genus-two curve

Let A=aga^-1, B=bgb^-1, C=[A,B]=g³, z=tr AB. The Fricke discriminant is

 w²=D₃(t)=t⁴+4t³-8t²-12t+8=(t-2)(t³+6t²+4t-4),

 where w=2z-t².

The previous norm-intertwiner calculation gives L_B=B+g-tI, satisfying L_B B=g L_B, trace zero and determinant (t-2)/(t-1)≠0. All rational intertwiners B→g are L_B(uI+v B), because B is regular semisimple. Since tr(L_B B)=-det L_B≠0, such an intertwiner has trace zero exactly when v=0. In particular b^-1 of trace zero and determinant one must be a rational scalar multiple of L_B, forcing

 s²=(t-2)/(t-1)     for some nonzero rational s.

Conversely a rational square of this form provides the required trace-zero determinant-one intertwiner for B. Solve t=(2-s²)/(1-s²), s≠±1. Substituting into D₃ gives

 D₃ = s²(36-68s²+40s⁴-7s⁶)/(1-s²)^4.

Thus a rational point is required on the curve

 **W²=36-68s²+40s⁴-7s⁶.**

The sextic is squarefree: for F(x)=36-68x+40x²-7x³, F(0)≠0 and its derivative -68+80x-21x² is irreducible over Q (discriminant 688), with nonzero linear remainder upon dividing F by F'. Therefore the sextic F(s²) has no repeated root. The smooth projective curve has genus two, and Faltings makes its rational point set finite. This proves there are ONLY FINITELY MANY possible rational traces t of actual nontrivial cube self-conjugate relations with a projective involutory conjugator. It gives no effective bound or complete list.

## Additional norm condition and sufficiency for actual ambient relations

Put x=s², D=4-3s², K=Q(√D) (or the split quadratic algebra if a square). Since |t|>2 and t²-4=s²D/(1-s²)², D>0. Let Q=x²-5x+5 (nonzero for rational x).

The rational trace triple can be realized in M₂(Q) iff the quaternion with anticommuting generators N,J, N²=(t²-4)/4, J²=t-2, is split. In terms of s this means (D,1-s²) split, i.e. 1-s² a norm from K. This is equivalent to **-1 a norm from K**, because

 Norm(2+√D)=3s²,
 Norm(1+√D)=-3(1-s²).

Both identities are on nonzero elements under the present hypotheses.

Assume this norm condition. For a rational point of the genus-two curve with |t|>2, set w=sW/(1-s²)² and z=(t²+w)/2. In a split quaternion representation choose N,J as above, and put

 M=(w/(t²-4)) N + (2(t+1)/(t²-4)) N J,
 A=t/2 I+N, B=t/2 I+M.

Using anticommutation and w²=(t²-4)²+4(t-2)(t+1)² yields M²=N² and tr(NM)=z-t²/2. Thus A,B have determinant one and traces t,t,z. Their commutator C has trace P₃(t). The matrix g=(C+tI)/(t²-1) has determinant one, trace t and cube C. The intertwiner L_B/s has determinant one and trace zero, and its inverse conjugates g to B.

For the other factor the earlier intertwiner determinant is

 det L_A=-(t-2)(t²+t-1)/(t-1) = -s² Q/(1-s²)².

It suffices to show -Q is a norm from K. This follows from the norm(-1) condition and the genus-two equation via local norm criteria, as follows (if K split all norms are already surjective):

* Write s=a/b reduced. Q's numerator a⁴-5a²b²+5b⁴ is odd (check coprime parity cases) and coprime to b. For an odd prime q dividing it, x is integral and Q≡0. Modulo Q, F(x)=-(2x-3)² and D=-(x-1)². Neither 2x-3 nor x-1 vanishes at a root of Q modulo q (their substitutions give Q(3/2)=-1/4 and Q(1)=1). Since W²=F, -1 is square and D is a nonzero square modulo q. Hence q splits in K and imposes no norm restriction.
* At unramified inert primes not dividing that numerator, the valuation of -Q is even (denominator b⁴), and units are norms. At odd ramified q≠3, b is a unit (if q|b then 4b²-3a² is a unit), and x≡4/3, so Q≡1/9. Thus -Q is a unit with square residue precisely when -1 is, which holds from the assumed norm condition. At 3 ramification can occur only if 3|b; then 4b²-3a² has valuation one and -1 is not a local norm, contrary to the assumption.
* At 2, if b even then a odd and 4b²-3a²≡5 mod8, giving unramified K, while if a,b odd the radicand is 1 mod8 and K splits. If b odd and a=2c, its squareclass is b²-3c²; for c even this is 1 or5 mod8, split or unramified. For c odd it is 6 mod8, ramified, and -1 is not a norm (in x²-Dy²=-1 the two valuations have different parity, so x,y must be integral; modulo8 then impossible). The latter is excluded. In the allowed unramified case the numerator of Q is odd and its denominator has even valuation, giving a norm.
* At infinity K is real split locally, so no restriction.

By the Hasse norm theorem for quadratic extensions, -Q is a global norm. Thus det L_A is a norm, allowing correction of L_A by a centralizer element to determinant one and hence an actual SL₂(Q) conjugator a. This proves ambient sufficiency for the rational curve points satisfying the norm(-1) condition and the real hyperbolic restrictions. It does NOT prove these resulting subgroups NIU; the explicit s=1/2 example is not NIU.

## Status of rational point classification

The example s=1/2,W=37/8 gives t=7/3 and the exact unipotent-containing group from springer-1979-agent-construct3-cube-candidate-explicit-unipotent.md. The obvious s=0,±1 do not yield allowed t. A finite exploratory exact square search with denominator ≤500 and |s|<sqrt(4/3) found only these points and ±1/2 (and signs of W); this is NOT a classification.

The two elliptic quotients of the genus-two curve are:
* W²=-7x³+40x²-68x+36 with x=s². Scaling X=-7x,Y=-7W and shifting X=X'-13 gives Y²=X'³+X'²-57X'+139, LMFDB 5656.a1/Cremona 5656b1, rank 2, https://www.lmfdb.org/EllipticCurve/Q/5656b1/ .
* V²=36x³-68x²+40x-7 with x=1/s²,V=W/s³. This is the elliptic curve of the original cube trace quartic: set u=x-1, V²=36u³+40u²+12u+1; scale X=36u,Y=36V, then X=4(x'-3),Y=8y'+4 to get y'²+y'=x'³+x'²-6x'+2, LMFDB 303.a1, rank 1, https://www.lmfdb.org/EllipticCurve/Q/303/a/1 .

(These ranks and models are distinct; the first quotient is NOT isomorphic to the second.) Their product is isogenous to the genus-two Jacobian by the two independent degree-two quotient maps. Consequently the Jacobian has rank three (using the recorded exact elliptic ranks) and conductor 5656·303=1713768. They are nonisogenous, already by distinct conductors, so the elementary rank-two bielliptic quadratic Chabauty database of Bianchi–Padurariu, https://arxiv.org/abs/2212.11635 , does not cover this rank-three case. Ordinary Chabauty rank<genus also fails. No certified complete rational-point list was located. The Faltings finiteness and the local norm characterization above are the proved general conclusions here.
