# Odd congruence-perfect example: nondiscrete at every local place

This strengthens the explicit s=6 example in springer-1979-agent-construct3-congruence-perfectness-three-involutions.md. It does not establish NIU or abstract perfectness.

Let a=216/46655, A=[[a,-1],[1+a²,-a]], B=[[0,1],[-1,0]], C=[[0,6],[-1/6,0]], F=BC=diag(-1/6,-6). Put M=AB=[[1,a],[a,1+a²]]. The group K=<A,B,C> contains F and M. Both have infinite projective order, since their absolute real traces exceed 2.

At every prime p not dividing 6, F is integral in SL₂(Z_p). At p=2,3, a is integral, so M is integral. In each case the infinite cyclic subgroup lies in a compact subgroup. Thus K is individually nondiscrete at every finite place.

At the real place, <M,F> is non-elementary: F fixes {0,∞}, and M neither fixes either point nor preserves their pair. The commutator identity with a diagonal gives tr([M,F])-2 = -a²(6-1/6)². Also tr(M)²-4 = 4a²+a⁴. Consequently

  |tr(M)²-4| + |tr([M,F])-2|
  = a²(4+a²+(35/6)²) < 1,

since a<1/200. Jørgensen's inequality therefore excludes discreteness. Reference: T. Jørgensen, On discrete groups of Möbius transformations, American Journal of Mathematics 98 (1976), 739–749, https://doi.org/10.2307/2373814. This also gives Zariski density by non-elementarity.

Thus this concrete example, already known to satisfy an actual odd relation and perfectness of all its good-prime congruence images, meets the hypotheses of the conditional Greenberg–Shalom minimal-discrete-subproduct obstruction in springer-1979-agent-construct3-all-local-niu-model.md. In particular, assuming GS, it contains a nonidentity unipotent. Conversely an unconditional all-word NIU certificate for it would refute GS. Neither is presently established.

## Why a simple root adjunction calculation does not supply a U

Write r=36 and M_n=F^n M F^{-n}=L(a r^n) U(a r^{-n}), with L(l)=[[1,0],[l,1]], U(u)=[[1,u],[0,1]]. For n-m=3 let l_i=a r^i, u_i=a r^{-i}, w=u_n-u_m. Then w(l_n-l_m)=-1 and w=-6^{-(n+m)}. Hence the monomial W=[[0,w],[-1/w,0]] already lies in <B,F>, and

 M_n M_m^{-1}=L(l_n)U(w)L(-l_m).

Direct multiplication gives M_n M_m^{-1} W^{-1}=L(l_m)U(w² l_n)=M_m. This is just the known odd relation in changed coordinates; it does not separate an individual elementary unipotent factor from M.

No bounded-word search or NIU assertion is used.
