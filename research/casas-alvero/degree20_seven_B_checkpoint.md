# Seven-support B=[3,5,6,10,13,16,19] specialist checkpoint

**Status:** Reported fully excluded by specialist; independent audit ongoing. Not yet part of the 58 audited exclusions.

Scale \(s=1/16\), gradients E=(11,8,0,5,1,13), F=(9,15,0,4,5,12) and H3/p constant4. The five active variables omit index6's shift c. Nonzero residue witness roots satisfy \(P(X)=LX^{17}+4X+q=0,\ q=F\cdot r\).

q=0: normalize first nonzero active residue1; enumerate five active entries in {0}∪μ16⊂GF(19^4) given by irreducible \(z^4-6z²-1\); both linear E,F equations have no nonzero patterns. All active zero gives only c possible, type excluded or Gquad=c².

q≠0, one group: only zero-E subsets {a,b},{d,e,f},all; (L,q)=(10,5),(13,2),(8,7). Simple root and exact coincidence, Gquad in c respectively c²−2c+5,c²+1,c²−2c+8; all P gcd1, constant nonzero. Two groups r=1,z: nonzero E group sums yield no tuples; zero group sums require (a,b)=1,(d,e,f)=z, q=5+2z,L=−9−2z, \(R=Lz^{17}+6z+5=0\). Both active roots simple, Gquad=c²−2c+5+2z+z². Gcd with c0 test1, resultant gcd z−8. Thus c=d=e=f=tZ, a=b=t, Z residue8. G=0 yields Z=8+8t+o(t); H2/p/t=5+2Z+t(12+4Z+8Z²)+…, H3/p=4+11Zt+…, H4/p constant0. P(1)=0 gives q1=2,h31=12,L1=11. P(Z) coefficient t=1, contradiction.

Three groups: 65 canonical patterns, solve E for one active variable, univariate gcds of two root equations after removing zero/collision/qL factors all terminal degree0. Four groups: 15 canonical patterns, GF19 grevlex of Frobenius cubic and three root equations, saturation factor powers≤20 all reduce0.

Five active distinct: normalize r=[1,z,w,v,−3v+4w−5z+5], q=7v−5w−7z−7,L=−7v+5w+7z+3. Put T_i=−(4r_i³+q r_i²)=L r_i^19, TT_i=−(4T_i³+(F·T)T_i²)=L^22 r_i^361. Thus E·T=E·TT=0. Two exact specialist certificates:
1. Direct grevlex GF19 of E·T,E·TT and four P(r_i) equations gives basis degrees [18,1,1], collision/nonzero saturation factor has remainder0. Reproducible [degree20_seven_B_five_distinct.py](degree20_seven_B_five_distinct.py).
2. Independent-of-method Macaulay degree24 with E·T,E·TT, L h16(1,z)+4,h15(1,z,w),h14(1,z,w,v),h13(1,z,w,v,r5) from divided differences of degree17 monomial. Matrix 3830×2925 rank2894; 139 pivot rows of degree≤8 generate GF19 Groebner basis [1]. Independent auditor reconstructing this exact matrix.

## Independent audit repair, 04:47 UTC
The q=0 residual simple zero does **not** by itself imply actual center; one exceptional nonzero root U can occur there. E/F enumeration forces all five active residue coordinates zero. If c=t is bulk, Gquad=t², H2quad=4t². Any nonempty exceptional subset J forces E_J≠0, v(U)=2s, u=U/t²=−1/E_J. Exact root-U equation gives (F_J+4)u+4=0, hence 4E_J−F_J−4=0. Independent enumeration of all 31 nonempty subsets (with E_J≠0) gives none. If c is not bulk, all witnesses are center or the sole exceptional U, contradicting type≥3. This repairs the q=0 zero-residue premise, preserving the exclusion. Other groups and final matrix are still being independently checked.

Independent low-group audit passes: one-group E-zero subsets exactly 3; quadratic gcds1 and P'(1)=[3,16,7]. Two-group rational ratios with nonzero E group empty; both E-zero only [1,1,2,2,2]. R factors degrees1,1,6,9; extension gcds leave z=c=8 simple. Independently reproduced all listed G, H2, H3 coefficients, Z1=8,q1=2,h31=12,L1=11, final coefficient1. The q=0 repair also passes. Three- and four-group arithmetic previously independently verified; final five-group matrix still underway.

Q-zero repair also handles v(U)<2s: leading G forces E_J=0 and the actual root equation forces F_J+4=0; all 31 nonempty subsets fail this pair. For v(U)>2s or no U, c² dominates G. At v(U)=2s the relation above applies. All possible depths are covered.

## Entire B exclusion independently audited
Final five-distinct independent Macaulay reconstruction PASSES. Generator monomial counts [18,213,52,136,680,527], exact 3830×2925 GF19 matrix, dense modular elimination rank2894, exactly139 retained pivot rows with leading degree≤8. Independent polynomial reduction/Buchberger (not SymPy) reduces these ideal consequences to unit after38 accepted basis polynomials, no S-pairs needed. Frobenius composition and divided differences audited. All lower groups, q=0 repair, and five-distinct branch completed. B support [3,5,6,10,13,16,19] fully excluded under established type≥3/normalization. 59 of 68 audited, 9 remain. The full conjecture is unresolved.
