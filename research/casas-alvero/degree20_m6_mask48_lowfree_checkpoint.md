# Degree20 m6 lowfree r10 mask48 provisional exclusion, mask80 frontier (07:25)
**Specialist provisional closure of mask48; not independently audited.** 16 provisional m6 masks: seven lowfree r10 plus 9 r>=11. Mask80 pending small exceptions.

For lowfree outer-y6 normalize q=y6, u=y7/q,a=y8/q,b=y9/q; D(z)=16+14z−11z^13, B9=-11b, B8=-12B9a-66a². N(z)=7(-91B8-364B9-1001)+18B8z²+5B9z³+15z⁴ minus its value-at1 times z^13; H=V D+N, V=-13B8u-78B9u²-286u³. Generic a,b nonzero,a!=b,D(a)!=0: V=-N(a)/D(a), require R(a,b)=[D(a)N(b)-D(b)N(a)]/[(a-1)(a-b)]=0, degrees13,13. Exact monic cubic u; multiply u powers by D(a)^floor(n/3) recurrence, norm of u[D(a)N(u)-N(a)D(u)] with multiplication-matrix columns times D^5, determinant remove one D factor: S(a,b) degrees233,17,3843 terms; direct 3x3 norm on60 exact samples. Resultant_a(S,R) degree3042 via GF19³ interpolation3251 points bound3250,10 holdouts.

## Mask48 generic elimination
Radical degree2424, remove b1 (sole exception lcR/gcd; b0 not generic resultant root), split distinct-degree classes and quotient gcd in a blocks [6,1,1,1,1(nonlinear a gcd2),2,9,20,20,24,30,2308]. Screen a0,b0,a=b,D(a)=0 separately. H'(b) nonzero in generic blocks; linear E=10b+9y18 implies y18=y9 exactly. E/q²=7a²+5ab+15b²+3b z+8z² with z=y17/q; gcd with zH(z)=1 in all linear-a blocks incl degree2308. Nonlinear a gcd2 at b14 gives a8 or1; a8,V17,u1,H'b15,Q gcd1; a1 in D branch.

## Degenerate a=b !=0, D(a)!=0, masks48/80
Univariate S(a,a), strip zD(z), factors degrees1,4,4,6,14,14,66,107. E linear/quadratic force y8=y9=y17=y18 (and mask80 y11) exactly b (H'b!=0). u linear from cubic gcd. E3 polynomial in z16:
48: -3b³-b²u+b u²+6u³-9b²z+9bz²-3z³.
80: -2b³+8b²u-8bu²+9u³-2b²z+2bz²-7z³.
gcd zH eliminates all except b8 and degree14 factor, both u=z16=b exact simple. E4 in z15:
48: -b⁴-4b³+6b²-4b+1+8b³z+7b²z²+8bz³-2z⁴.
80: -6b⁴-6b³+9b²-6b-8-8b³z-7b²z²-8bz³+2z⁴.
Both gcd zH=1. All D(a)=0 branches, a0D(b)=0 and both0 monic D factors, b0,b1,a0,a1 exact univariate norm enumerations: mask48 all fail Q or K0, apart a1,b13 below; a0 survivor H13=0 impossible. Degenerate a=b=0 leading E3 fails or K0 excluded. a=b=1 only u=z16=1, E4 z15=1 exact; E5 in z14 mask48 -4z⁵+z⁴-2z³+2z²-z-1, mask80 -5z⁵+6z⁴+7z³-7z²-6z+7; gcd zH=1. Extra mask80 u11 remains.

## Mask48 last exceptional fractional case
a1,b13,u13,z17=2; H=[0,5,3,7,15]+8z^13, used phases1,13,2 simple; y6=y8=q, y7=y9=y18=qB, y17=qZ. G equations at B,Z: first Jacobian [[0,0],[11,1]], rhs[14,9]; first equation tangent zero, need ramified expansion. Set formal s²=q, B=13+sR, Z=2−11sR+s²W (B2 gauge cancels because E2 differential [2,14] annihilates tangent). At s²: GB=5−R²,GZ=−R²+W−9; force R²=5,W=14. E/q² coefficient s²=−3T³+3T²+5T−5W−2=−3T³+3T²+5T+4, T=y16/q; gcd with T H(T)=1. Contradiction. **Specialist reports mask48 closed, all independent audits pending**, especially fractional lift and exact resultant.

## Mask80 pending
E_L=15b+15 y11+8 y18 gives y18 phase10(b+y11); gcd zH(z),10(b+z)H(10(b+z)) leaves only z=b except one linear b residue extra degree2. H'b unit ⇒ y11=y18=y9 exactly. E/q²=a²+17ab+11b²+18bz+10z², gcd zH eliminates generic incl2308 except degree2 block linear z. Generic Q quadratic b²+3b+18=0,a=16+4b,z17=1; generic L b15,a6,y11 phase15 or6. Other candidates: b0 (a3,b0,u18,z17=±1), b1 (a10,b1,u1,y11=0 or1), a0 (a0,b7,u11,z17=11), a1,b13,u13,z17=9; nonlinear b14 a8 or1. D factors (a−1),(a−9),(a+5),degree10; explicit degenerate mask80 checks running. a=b=1 extra u11 branch. No closure claimed.


## 07:29 update: mask80 provisionally fully excluded
Residual rational low (b,a,u): (15,6,1),(14,8,1),(0,3,18),(1,10,1),(7,0,11),(13,1,13),(0,1,1),(0,1,0),(1,1,11),(14,1,1), plus generic quadratic b²+3b+18=0,a=16+4b,u=a. For each compute L gcd zH with affine 10(b+z)H(...), enumerate y11 and y18 phase10(b+y11), all distinct used phases simple. Normalize G root equations and solve q-digit root corrections (first order independent y17,y16 since B10lin=3y11−2y18), then E/q² quadratic in y17 (L correction for nontrivial phase included). For y17 roots lift used roots to q1 and q2 if L nonzero, E/q³ cubic in y16. All fail except (a,b,u;y17,y16)=(3,0,18;18,3),(0,7,11;11,7), generic quadratic (a,b,a;1,1), and singular a1,b13. First three exact equal labels lift q1,q2: ratio vectors (18,3): [18,4,17],[3,18,2]; (11,7):[11,14,5],[7,6,17]; quadratic (a,b): [(16,4),(1,14),(15,4)],[(0,1),(9,3),(10,16)] with pairs const,b. E4 polynomials in y15/q: [8,8,7,0,2], [10,1,16,1,2], [(13,4),(16,14),(7,5),(0,11),(2,0)], all gcd zH=1.

Singular a1,b13,u13,y11=y18=b exact,y17 residue9; G_B double, G_Z linear, J[[0,0],[5,2]], RHS[11,8]. q=s², B=13+sR,Z=9+7sR+s²W; GB at s²=8R²+8,GZ=−R²+2W−8 ⇒ R²18,W13. E3 cubic −7T³+7T²−2T−6 gcd zH=T²+8T−1, T=y16/q residue2 or9. In GF19² with sqrt2, R=3sqrt2. T2: B/Z/T first digits (0,3),(0,2),(0,5); q=s² exact series, solve B_j via GB at s^(j+1), Z/T via G at s^j. At j2 J rows [(0,10),0,0],[5,2,0],[7,0,11], RHS[(0,4),7,18], solutions[8,12,0]; j3 rhs[12,(0,12),(0,5)], solutions[(0,12),(0,14),(0,17)]. E coefficient s7=2sqrt2 nonzero. T9 analogous same first two rows/cols and E s7 same. Contradiction.

Mask80 specialist-excluded; independent replay pending. Total now15 provisional m6 masks (six lowfree r10 and nine r>=11). No full degree20 claim.
