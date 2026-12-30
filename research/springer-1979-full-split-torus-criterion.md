# Full rational split torus forces the quotient: elementary square-class argument

30 December 2026. A new sufficient condition for Springer 19.79, independent of Wang arithmeticity. It does not establish that the required torus is contained in the degree-two image.

Let H≤SL₂(Q) have the rational-image hypotheses (including Zariski density and local density, no finite quotients). Use the proved rational-stabilizer dichotomy: if H is proper, every stabilizer of a rational projective line is abelian. Suppose H contains the full rational diagonal torus D(Q)={diag(t,t^-1):t∈Q^×}, possibly after rational GL₂-conjugation. Then H=SL₂(Q).

## Rational fixed-point matching in the proper case

Assume H proper. Work on RP¹ with rational coordinate x, and let Ω=H·{0,∞}⊂P¹(Q). Every point x∈Ω is fixed by a noncentral split semisimple element of H; abelianness of its stabilizer implies every element of that stabilizer commutes with this semisimple element and preserves both its eigenlines. The second eigenline Φ(x) is independent of the chosen noncentral split semisimple element: any such element fixing x belongs to the same abelian stabilizer and shares both eigenlines. It belongs to Ω by the definition of Ω, and Φ is an H-equivariant fixed-point-free involution of Ω, with Φ(0)=∞, Φ(∞)=0.

For x∈Ω∖{0,∞}, both x and Φ(x) are rational nonzero finite. Since D(Q) acts by arbitrary rational square scalings, the whole square-class x(Q^×)² lies in Ω and on that class Φ has the form Φ(z)=c_s z, for a fixed c_s∈Q^×. In particular c_s≠1.

Choose g=[[a,b],[c,d]]∈H with all four entries nonzero (Zariski density excludes the finite union of coordinate-zero subvarieties). Its Möbius action is g(x)=(ax+b)/(cx+d), with ad-bc=1. On any pair of square-classes s,t, where x∈s⊂Ω and g(x)∈t⊂Ω are finite nonzero, equivariance demands

    g(c_s x)=c_t g(x).

If there are three distinct such x, the numerator of the difference is a polynomial of degree at most two with three roots, hence identically zero. Comparing x=0 gives b/d=c_t b/d, so c_t=1, contradiction. (These identities are read as rational function identities; all entries b,d are nonzero.)

## Three rational points in the same pair of square classes

The following elementary construction supplies those points. Choose a rational nonzero s∈Ω sufficiently near 0; such s exist by Zariski density giving one finite nonzero point of Ω and then arbitrarily shrinking its magnitude by rational square scalings. Put A=as, B=b, C=cs, D=d and K=(C+D)/(A+B). Choose s small enough that all expressions below have nonzero denominators.

For u∈Q, the ratio g(su²)/g(s) equals

    K(Au²+B)/(Cu²+D).

Thus a rational point (u,y) of the even quartic

    y²=F(u):=K(Au²+B)(Cu²+D)

with Cu²+D≠0 yields that ratio as the rational square (y/(Cu²+D))². There is a point (1,y0) with y0=C+D≠0. Set

    k=(AC-BD)/(2(A+B)),
    q(u)=k u²+y0 u-k.

Then q(1)=y0, q(-1)=-y0, and q'(1)=2k+y0=F'(1)/(2y0). The last equality follows by expanding both sides. So F-q² has a double root at 1 and a root at -1. Its leading coefficient is L=KAC-k² and its cubic coefficient is -2ky0. If L≠0, the fourth root is rational, given by Vieta:

    r(s)=2ky0/L-1.

Therefore (r(s),q(r(s))) is a rational point on the quartic. As s→0, A,C→0 while B,D fixed nonzero, hence k→-D/2, y0→D, L→-D²/4 and r(s)→3. In particular for all sufficiently small nonzero s, r(s) exists and is nonzero, r(s)²>4, and g(s r(s)²), g(s) are finite and nonzero (they approach b/d). The equation proves g(s r(s)²)/g(s) is a nonzero rational square. Since D(Q) scales by r(s)², x1=s r(s)² belongs to the same original square class in Ω. Repeat the construction starting at x1 to obtain x2=x1 r(x1)². Because x1→0 with s, all the same limiting estimates hold and |s|<|x1|<|x2|, with all three points in the same original square class and all three images under g in the same target square class. This contradicts the preceding rational-function identity.

Thus the full rational split torus cannot occur in proper H. This result relies only on the previously proved abelian rational-stabilizer dichotomy, not Wang. It does not show a split torus exists in H or that the intersection is full. In particular replacing full torus by one cyclic semisimple group does not give the freedom to scale s by arbitrary squares r(s)²; no such extension is asserted.


## Why the square-torus extension is not yet proved

If the hypothesis is weakened to D((Q^×)^2)⊆H, its projective orbits are rational fourth-power classes, not square classes. Thus the matching formula is constant only on fourth-power classes. For the same fixed generic g and source s, the corresponding overlap problem becomes

    v^4 = K(Au^4+B)/(Cu^4+D).

When A,B,C,D nonzero and AD≠BC, this is a cyclic degree-four cover of the u projective line, ramified with index four at each of the four simple zeros and four simple poles of the right side (over an algebraic closure). Riemann-Hurwitz gives 2g−2=4(−2)+8(4−1)=16, so genus 9. The quartic tangent method above only guarantees a square ratio, and does not supply rational points on this fourth-power curve. Merely finding many x in one square class does not justify transferring the matching formula to their fourth-power classes or even place them in Ω. Likewise a finite-index diagonal subgroup would require actual scalings from that subgroup, which are not provided by the residual rational root r(s).

This geometric obstruction is a limitation of the particular fixed-g construction, not an impossibility theorem for square-torus arithmeticity. Neither the square-torus criterion nor the general 19.79 problem is solved.
