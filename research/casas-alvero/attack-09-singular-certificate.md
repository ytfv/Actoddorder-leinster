# Singular branch exclusion without Jacobian hypotheses

Let I=(F_1,...,F_s) be a normalized witness ideal over the ring O of integers of a finite unramified p-adic extension, and b a residue solution. Let B be any lift and m=(p,x_1-B_1,...,x_d-B_d).

Sufficient certificate: find h>=0 and g in O[x] with g(b) nonzero modulo p and p^h g in I. Then no characteristic-zero solution in any valued extension with integral coordinates reducing to b exists: evaluation gives p^h g(x)=0, while g(x) is a unit.

Equivalently the generic fiber of the localized ring (O[x]/I)_m is empty iff p is nilpotent in that ring. Indeed localization at p is the zero ring iff some p^h is zero; clearing denominators gives exactly the certificate above. This equivalence is algebraic and does not assume that every generic prime yields an algebraic p-adic point with the specified reduction.

Computational strategy: compute J=I:p^infinity by adjoining t and eliminating t from (I,1-pt). Reduce J modulo p. If b is not a zero of the reduction, a polynomial g in J witnesses exclusion. This is sound for singular and arbitrarily ramified branches. The operation must be over O or an appropriate integral coefficient ring, not merely over Q or F_p. For integer input one can use Z_(p); finite residue extensions can be represented by a monic lift of an irreducible polynomial.

Global variant: for homogeneous witness equations, if the reduction of the p-saturated ideal contains a power of each coordinate, then the characteristic-zero projective system is empty, by the valuation normalization argument of attack-06. The certificate is finite and checkable by ideal membership.

Limitation: this is a certificate framework, not a proof that the saturation excludes all witness words. Computing the saturation can be as hard as the original characteristic-zero problem. No new degree exclusion or Lean compilation is claimed.
