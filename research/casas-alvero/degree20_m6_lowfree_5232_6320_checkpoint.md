# Lowfree r10 masks 5232,6320 provisional closure (07:33 UTC)
Specialist reports all branches eliminated, independent audit pending. Total 13 provisional m6 masks (4 r10:3280,3312,5552,6352; 9 higher). See mask48/80 checkpoint for common exact degree3042 resultant and quotient-block method, root notation u=y7/q,a=y8/q,b=y9/q,q=y6.

For three-term high linear E constraints:
- 3312 y18=11b+9y15, trivial equal phase Q=10a²+18ab+2b²+16bz14+11z14².
- 5232 y17=18b+2y15, Q=3a²+13ab+18b²+8bz14+15z14².
- 6320 y16=10(b+y12), Q=4a²+11ab+5b²+17bz15+z15² (corrected b² coefficient5).
- 6352 y16=8b+12y11, Q=8a²+3ab+16bz15+11z15².

Generic outer residues: gcd zH with affine transform gives trivial equal phase except small cases. All linear-a blocks including degree2308 Q gcd1 for 3312/5232/6320 except 3312 one linear-b Q survivor and shared linear-b extra-L degree2. 6352 trivial Q solution z15=a, H'a simple, exact y15=y8,y11=y16=y9. E3 in t=y14 is 8a³+4a²b−7a²u+6ab²−5abu−2b³−7bu²−4u³+(−2a²+4ab)t−2bt²+7t³. u cubic gcd then tH gcd eliminates all generic linear Q blocks incl2308, only linear-b degree2 Q and extra-L linear remain. Degenerate b0 trivial L eliminated by p2 y16=0, other a0,a1,b1 linear blocks up to degree157 E3 gcd1.

Equal a=b !=0,D!=0: Q forces remaining high label phase=b; simple exact. E3 in u,t respectively:
3312 5b³+4b²u-4bu²-5u³;
5232 -7b³-3b²t+5b²u+3bt²-5bu²-t³+8u³;
6320 -7b³+8b²t-6b²u-8bt²+6bu²+9t³-2u³;
6352 -3b³+2b²t+7b²u-2bt²-7bu²+7t³-4u³.
u gcd then E3/tH excludes all except b8 and degree14 factor, u=t=b exact. E4 respectively -4b⁴-3b³-5b²-3b-4; -5b⁴+b³+8b²+b-5;6b⁴-5b³-2b²-5b+6;-7b⁴+9b³-4b²+9b-7. All nonzero on b8/degree14. Only6352 b8 extra L equal branch remains.

## 5232 and 6320 last finite cases
Generic b15,a6,u1 extra L; equal and D branches handled; D(a)=0/freeV equal E3 leaves u1 (E4=0,E5=6 for5232/8 for6320), 5232 u5 with leftover0, u11 extraL both, other rationals. Both0:5232 E3 gcd all fail,6320 p2 y16=0. Small explicit (a,b,u) candidates 5232: (6,15,1),(10,1,1),(1,0,1),(1,1,11),(1,1,5),(1,14,1),(8,14,1);6320 same minus(1,1,5). For each compute low H and all roots of gcd zH and affine transform, split extension factors, high L labels (y15,y17) or (y12,y16). Simple used phases imply exact equality; root G q1 lift, E/q² quadratic in y14 or y15, gcd zH; q2 lift if L nontrivial; E/q³ cubic leftover y13 or y14, gcd zH. For each survivor assign all witnesses and lift full G/E through q^<=8. Specialist reports no survivors, no singular/repeated/zero-ambiguous cases. **Independent exact reconstruction not yet performed**. Need request detail for final branch counts/lifts as possible.
3312 still residual (16,1,1) singular, (1,13,13) singular high (y15,y18)=(2,9),(13,13), ambiguous zero(1,0). Continue remaining masks.


## 07:36 update: 3312 and 6352 provisionally excluded
3312: all finite small cases except singular four eliminated by same exact G/E process. (a,b,u)=(16,1,1), high y15=y18=q,Q y14 phase0 (H0 simple), A=y8/q->16,Z=y14/q->0. G(A) Jacobian row0 rhs12 forces fractional A−16<q. Z actual0 ⇒ E/q² differential dA=15 nonzero; if Z inner G(Z) tangent (17,12) ⇒ dZ=16dA, E differential(15,16) gives5dA nonzero. (1,13,13) y15=y18=b13 exact Q in Z=-8Z²-39Z+316, gcd zH=1. y15=1,y18=0: B shift fractional, if y18 actual0 L derivative17!=0; if inner H0 simple tangent(14,5) ⇒ dR=dB, L differential(17,14) gives12dB!=0. Last y15/q2,y18/q9: G_B double alpha4 rhs15 ⇒ q=s²,R²18,R=3sqrt2. Initial B1=R,P1=8R,Rhigh1=7R. At s² solve GB s³, GP/GR s², J[[(0,5),0,0],[13,15,0],[12,0,1]], RHS[(0,2),9,13], sol[8,0,12]. E s4 in y14/q 15+13z+11z² gcd zH=1. Thus specialist closure, independent audit pending.

6352: after generic/degenerate field-free Q/E3 finite rational low (a,b,u) (6,15,1),(11,6,u from cubic),(1,6,u from cubic),(8,14,1),(0,12,u),(0,7,11),(1,13,13),(8,8,8),(1,14,1),(1,14,14),(0,1,1),(0,1,0); K0 discarded. Exact series verifier L y16=8b+12y11, Q y15,E3 y14 all nonsingular rational cases fail. D(a)0 extension cases a1,b14 degree2,4,8 and a0,b1 degree2,12, trivial L,Q y15=a, E3 cubic gcd zH=1 each. Singular a1,b13,u13, high (y11,y16) phases (13,13),(1,2),(9,3),(0,9). Last zero: y11 exact0 tangent derivative L15!=0; if deeper simple root derivative5!=0 (half B shift,y11'=1,y16'=7). Other three q=s²,B=13+sR,R²18 (3sqrt2). E s4 quadratic y15 ratios: trivial13/13 [9,18,11] gcd z−1 ⇒ y15=q; 1/2 [11,13,11] gcd1;9/3 [18,10,11] gcd1. Trivial branch lift B through s^(j+1), other roots s^j, E s6 cubic y14 [1,12,12,7] gcd1. Equal high a=b1,0 handled before. Specialist closure, independent audit pending.

Now **11 provisional m6 masks**, two r10 lowfree masks 3280,5552 and nine r>=11. Not proof of degree20.
