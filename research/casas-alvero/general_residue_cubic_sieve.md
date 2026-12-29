# Explicit cofactor-residue cubic sieve (05:52 UTC)
For n=mQ, Q=p^a exact, p≥5, r=m modp≥4, assume (r+1)(r²−2r−1)≠0 modp and δ<4Q. Published G3 excludes reduction top support≤2. A3≠0; normalize degree3Q residue witness1. Monic nonzero cubic P=X³+A X²+C X+D, reduction H=X^(r−3)P. Equations P(1)=0 and normalized degree3Q derivative at1 give
C=−(r²+2)/6−rA/2; D=(r−2)[(r+2)/6+A/2].
The degree1 witness either0 (A=0) or −A/r, root of P. The degree2 witness either0 (C=0) or common root of P and F2=binom(r,2)X²+(r−1)A X+C. Thus R1=A*r³*(6P)(−A/r)=0; R2=6*C*Res_X(6P,6F2)=0.
Exact local SymPy factorization:
R1=A*(A+r)*(6*A²*r−6*A²+3*A*r³−6*A*r²+6*A*r+r⁴−4*r²).
R2=−9*(r−2)²*(3*A+2*r+1)*(3*A*r+r²+2)*(36*A³*r³−180*A³*r²+216*A³*r−72*A³+9*A²*r⁵−24*A²*r⁴+9*A²*r³−150*A²*r²+144*A²*r−24*A²+6*A*r⁶−12*A*r⁵−30*A*r⁴+24*A*r³−72*A*r²−12*A*r+24*A+r⁷−11*r⁵−2*r⁴+4*r³−20*r²−8).
E=Res_A(R1,R2) =
−204073344*(r−2)^8*(r−1)^5*(r+1)*(2*r+1)*(r²+2)
*(3*r⁴−17*r³+18*r²+12*r+2)
*(r⁵−10*r⁴+31*r³−26*r²−10*r−2)
*(4*r⁵−13*r⁴+10*r³−10*r²+4*r−4)
*(r⁶−9*r⁵+30*r⁴−48*r³+36*r²+8)
*(r⁷−11*r⁵−2*r⁴+4*r³−20*r²−8)
*(r¹⁰−13*r⁹+59*r⁸−89*r⁷−80*r⁶+312*r⁵−142*r⁴−92*r³+112*r²−40*r+8).
Nonvanishing of E modp is sufficient for impossibility because common actual A forces resultant zero even on degree-drop fibers. No need claim exact exceptional set: resultants may introduce extraneous factors. For every p,r in range with E(r)*(r+1)(r²−2r−1) nonzero modp, conclude δ≥4Q. This extends the degree-independent sieve to most cofactor residues. Not a proof of entire conjecture.

Reproduction (SymPy):
r,A,X=symbols('r A X'); C=-(r*r+2)/Integer(6)-r*A/2; D=(r-2)*((r+2)/Integer(6)+A/2); P6=expand(6*(X**3+A*X**2+C*X+D)); R1=expand(A*r**3*P6.subs(X,-A/r)).cancel(); F2=expand(6*(r*(r-1)*X**2/2+(r-1)*A*X+C)); R2=expand(6*C*resultant(P6,F2,X)); factor(resultant(R1,R2,A)).
