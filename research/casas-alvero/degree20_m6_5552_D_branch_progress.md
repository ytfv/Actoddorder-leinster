# Mask5552 D branch progress 07:47 UTC
Specialist exact first-digit exclusion of D(a)=0 branch a=1,b=14 nontrivial high tuples. All14 candidates used roots simple, zero exact, Jacobian full column rank and augmented inconsistent. Tuples (u,p,r): (14,15,0),(14,0,0),(14,1,15),(14,1,3),(14,14,3),(14,3,0),(1,8,14),(1,1,14),(1,0,11),(1,0,8),(1,8,17),(1,1,11),(1,8,root471),(1,8,root e81). Ranks equal variable counts [2,2,2,2,2,2,3,2,3,2,3,3,4,4], all augmented rank+1. Exact AD recurrence G0 gradient,G1 value + E1 gradient,E2 value; full rank rules out fractional correction. Need independent replay including extension polynomial encoding. /root/ghosh handles other D tuples; anchored norm high scan ongoing. No whole-mask closure, 11 provisional masks overall.

## Other ten nontrivial D-branch tuples, exact first-digit replay by Ghosh specialist
All H0 nonzero, used phases simple, zero exact and same labels exact. Tuple (a,b,u;p,r;s), variables other phases, Jacobian G rows then E/q, RHS mod19:
(1,0,0;0,13;1), J[[6],[3]],rhs[5,15];
(1,0,0;13,1;0) J[[6],[10]],rhs[5,1];
(1,0,0;1,1;13) J[[6],[18]],rhs[5,18];
(1,0,15;15,1;1) J[[13],[10]],rhs[0,16];
(1,0,1;2,0;1) J[[13],[10]],rhs[15,0];
(0,1,1;0,4;0), J[[17],[3]],rhs[10,0];
(1,1,11;18,1;0), J[[1,0],[8,2],[0,10]],rhs[12,6,3];
(1,1,11;18,11;11) J[[1,0],[8,2],[2,10]],rhs[12,6,0];
(1,1,11;11,18;0) J[[1,0],[8,2],[10,3]],rhs[12,6,5];
(1,1,5;5,0;0),J[[13],[10]],rhs[16,0].
All inconsistent, full rank; recurrence E=-1+sum A_i b_i; P=sum A_i b_i q^(i-10) z^(i-6); G=(q−20)P−P(1)z^13(qz−20). Need trivial high/degenerate D enumeration and generic big block before whole mask closure. 


All trivial high=b D-branch candidates excluded, u,a,b simple including zero exact. Unequal a,b E2=3(a−b)^2 nonzero; equal a=b1,u!=1 E3=8(u−1)^3 nonzero; u1 entire exact q gives E1..E4=0 mod19,E5=6 nonzero. Both0,u!=0 E3=8u³ nonzero; u0 H13 zero forbidden. Two independent specialists confirm D(a)=0,a!=1: a9,b18,D(b)13,V17; a14,b8,D(b)2,V8; degree10 a=theta modulus ascending [3,9,6,-5,9,-6,-9,-4,9,5,1], b ascending [12,3,8,17,6,12,10,2,5,17], D(b)=[7,7,3,9,14,13,10,16,11,8], V=[9,17,1,9,11,0,14,15,16,7]. Each gcd cubic V(u)-V with uH(u)=1. Hence special denominator-zero/base pairs branch specialist complete conditional on full low/high phase enumeration, independent exact checks of D(a)≠1. Generic large block and anchored nontrivial norm scan remaining. No whole-mask claim.

Anchored mask5552 extra six rational tuples all first-digit impossible, simple used phases and H0 nonzero. Tuples (a,b,u;p,r;s), J,rhs:
(18,0,15;15,1;1), [[13,12],[5,2],[10,0]],[15,5,16];
(3,0,18;0,1;3), [[15,5],[8,3],[0,18]],[8,2,2];
(3,0,18;3,3;1), [[15,5],[8,3],[0,13]],[8,2,10];
(3,0,18;1,3;0), [[15,5],[8,3],[0,3]],[8,2,9];
(3,0,18;18,3;18), [[15,5],[8,3],[9,3]],[8,2,14];
(10,1,1;0,1;10), [[12],[18]],[18,0].
All inconsistent. Trivial D branches verified; a0,D(b) independent N(b)=15 at b9,5 at b14, [4,13,4,0,17,0,...] at degree10 root, so only b1 survives. No full-mask claim.

h51 extension field F19[a]/(a²+5a+17), (a,b,u;p,r;s)=(a,1,0;0,15a,7+7a), all used phases simple H0=1+a. Variables (a,7+7a,15a). J=[[6+16a,0,0],[14+14a,1+13a,0],[14+14a,0,8+15a],[0,18,3]], rhs=[13+8a,8+6a,5+18a,9+7a]. Exact row-reduction residual16+a nonzero. Excluded.

Independent a1,D(b)=0 check of N(b): b1→0,b9→9,b14→0, degree10 b=theta→[7,14,18,1,17,0,...] nonzero. Only b1,b14 survive, exactly routed branches. For a0,D(b)=0 only b1. Confirms degenerate b-root enumeration sourcing.

Replay pseudocode for first-digit matrices: for each distinct nonzero phase z!=1 use Z_z=z+q t_z, set Z0=0,Z1=1 (simple H phases,H0 nonzero). y_i=q Z_phase(i) at free indices,1 otherwise. Exact recurrence b_i through q6, allowing the indicated negative shifts. Collect [coeff_q G(Z_z) for variable phases, coeff_q² E]. Base t=0 gives minus RHS; Jacobian column from setting t_z=1 minus base. Arithmetic in F19 or specified degree2 extension; no 19 carries before q9. Exact coefficient recurrence guarantees q^(10−i) divides b_i for i6..9, so P shift safe.

Ramification audit: all listed inconsistent first-digit systems have full column rank. If an actual normalized correction has order strictly between 0 and v(q), choose the minimal correction valuation; its nonzero leading residue vector is annihilated by J, impossible. Thus genuine corrections are O(q) and first-digit inconsistency applies. Lift/Teichmuller errors O(19)=O(q9) irrelevant through q2. Shared simple residue phases equal exactly by uniqueness for the actual G; H0 nonzero means a zero phase is exactly zero.