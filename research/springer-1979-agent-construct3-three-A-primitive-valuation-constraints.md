# Three-A primitive order-three words: necessary valuation constraints

We retain the hypothetical perfect NIU split pair with tr A=0 and a second primitive torsion word, so y=tr B=a/b,z=tr AB=c/e have coprime positive denominators, |y|,|z|<2 and d²=1/(b²e²). The genuine three-A words start at B-count 7 (slopes (3,4),(3,5) reduce to one-/two-A via Nielsen).

Consider X=AB^m,Y=AB^(m+1), m≥2, and w=X²Y of primitive slope (3,3m+1). Set n=3m+1. If w has projective order three then

 f=tr(w)=z³ u_m² u_(m+1)-z( y u_m+u_(m+1))=±1.

Since (y²-4)u_m²u_(m+1)=u_n-yu_m-u_(m+1), equivalently

 f=z (d² u_m²u_(m+1)-u_n).

All these identities follow by the size-two trace relations and Chebyshev recurrences. We have not excluded this family.

## Valuation at a denominator prime of y

Let p|b, h=v_p(b)>0,t=v_p(c)≥0. Then v_p(u_k)=-(k-1)h for k≥1. The first cubic term in f has valuation 3t-(3m-2)h. The second term uses y u_m+u_(m+1)=2y u_m-u_(m-1); its valuation after multiplying by z is t-mh+v_p(2), since the competing lower-degree term differs by 2h>v_p(2).

For odd p, compare these two valuations. The value of f must be zero. If they tie, cancellation can occur only at t=(m-1)h; if they do not tie, the smaller must be zero, which forces t=mh. (The alternative cubic valuation zero would have the linear term strictly negative.) Thus t is one of (m-1)h,mh.

For p=2, a tie would require 2t=(2m-2)h+1, impossible. The smaller must be zero. If the cubic term were zero, h would be divisible by 3 and the linear term valuation 1-2h/3 would be negative. Hence t=mh-1 with cubic valuation 2h-3 positive, forcing h≥2.

Consequently c=b^(m-1)C for an integer C dividing b (up to sign). For each odd p|b its valuation is either 0 or h; at 2|b it is h-1, h≥2. To see that C has no other prime factors, the integer form of f below already forces c|b^(3m)e³, and gcd(c,e)=1.

## Exact integer equations

Put L_k=b^(k-1)u_k integer, with gcd(L_k,b)=1, and gcd(L_m,L_(m+1))=1 by the standard Lucas recurrence with coprime initial parameters a,b². The form involving u_n yields

 c(L_m² L_(m+1)-e² L_n)=± b^(3m)e³.

Using c=b^(m-1)C, the original cubic form simplifies to

 C² L_m² L_(m+1)-e²(a L_m+L_(m+1))=± (b/C)e³.

In addition the split discriminant conic becomes

 (4b²-a²)e²=b^(2m) C²-1.

Thus e² divides L_m² L_(m+1), a product of two coprime consecutive Lucas terms, with one squared. These are stronger necessary integer conditions than just the conic, but no general contradiction is established.

## Denominator primes of z and a new disjointness condition

Let p|e,h=v_p(e)>0, s=v_p(u_m), t'=v_p(u_(m+1)); both nonnegative and at least one zero by consecutive recurrence coprimality. The cubic term has valuation -3h+2s+t', whereas the linear term has valuation at least -h. Hence 2s+t'≥2h.

If s>0, t'=0, the linear combination y u_m+u_(m+1) is a unit. Both terms must have valuation -h and cancel, so s=h exactly. Then tr(X)=z u_m is integral and tr(Y)=z u_(m+1) has valuation -h.

Otherwise s=0, so t'≥2h, and tr(X) has valuation -h while tr(Y) is integral. This covers all p|e.

At p|b, the preceding valuation formula makes tr(X) integral (t≥(m-1)h) and tr(Y) possibly nonintegral. Outside primes dividing be both are integral. Therefore **tr(X) and tr(Y) have coprime denominators**, another exact consequence in the changed Nielsen basis.

These constraints do not by themselves force X or Y to be finite order (their integral primes can differ), and the genuine three-A family m≥2 remains open here. The analogous word XY² admits corresponding formulas after exchanging X,Y, but the original order-two trace variables must then be tracked separately.
