# Group-diagonal Hensel lemma for the size-six H2-unit supports

This note supplies the correction argument needed to interpret the restricted Taylor checks in [size6_h2_unit_exclusion.py](size6_h2_unit_exclusion.py). The raw Taylor values alone would not suffice; the key is that the common root equation forces all lifts with the same nonzero leading residue to be equal.

## Setup

Work over a finite extension of \(\mathbb Q_{19}\) with valuation normalized by \(v(19)=17\) in a uniformizer \(\pi\). Normalize the derivative-one witness to \(r_{19}=1\), and write the other five witness shifts as \(U_i=r_i-1\). For a support with \(A_2(0)=H_2(1)/19\in\mathcal O^\times\), the normalized coefficient recurrence gives
\[
f(1+U)=19\sum_{k=2}^{18}A_k(U)U^k+20U^{19}+U^{20},
\]
where every \(A_k\) is integral and \(A_2(U)\) remains a unit when all shifts are in the maximal ideal.

Choose a nonzero witness shift of minimum valuation and use it as \(\pi\). Thus every \(U_i=\pi Z_i\) with \(Z_i\in\mathcal O\), and one \(Z_i=1\). The root equation, divided by \(\pi^{19}\), reduces to
\[
\overline P_0(Z)=\bar\epsilon A_2(0)Z^2+20Z^{19}
=20Z^2(Z^{17}-1),
\]
because the chosen root \(Z=1\) forces \(\bar\epsilon A_2(0)=-20\). Hence the nonzero leading residues are exactly \(\mu_{17}\), and each is a simple root:
\[
\overline P_0'(\zeta)=20\cdot17\,\zeta^{18}\ne0
\qquad(\zeta\in\mu_{17}).
\]

## Why Hensel corrections stay group-diagonal

For a fixed actual solution vector \((U_i)\), the polynomial \(f(1+\pi Z)\) is one common polynomial for every witness index. If \(Z_i\) and \(Z_j\) have the same nonzero residue \(\zeta\), they are both roots in the same simple Hensel residue class. Uniqueness therefore gives \(Z_i=Z_j\) exactly, not merely to first order.

If \(Z_i\equiv0\pmod\pi\) but \(U_i\ne0\), then \(v(U_i)>v(\pi)\). The term \(19A_2(U_i)U_i^2\) has strictly smaller valuation than every other term in \(f(1+U_i)\): for \(k\ge3\), the terms \(19A_k(U_i)U_i^k\) have larger valuation, and so do \(20U_i^{19}\) and \(U_i^{20}\). It cannot cancel. Thus \(U_i=0\) exactly.

Consequently the full p-adic witness vector lies in the group-diagonal subspace determined by its leading pattern: coordinates in the same nonzero \(\mu_{17}\)-residue group are equal, and zero-residue coordinates are exactly zero. All higher Hensel corrections remain in this same subspace.

## Consequence for the Taylor sieve

Let \(G(U)=f(1)/19\), and restrict it to one of these group-diagonal subspaces. Suppose its homogeneous components of degrees below \(d\) vanish identically on that subspace. Since the actual witness vector remains in the subspace, those lower components vanish on the full p-adic lift as well. If the degree-\(d\) component is nonzero at the leading residue assignment, it is the first nonzero p-adic term of \(G(U)\); higher Hensel corrections cannot cancel it.

This is the justification for the quadratic and cubic *restricted* Taylor checks in [size6_h2_unit_exclusion.py](size6_h2_unit_exclusion.py). In particular, the two cubic cases are legitimate because their quadratic restrictions vanish identically on the relevant group-diagonal subspaces, not merely at one residue point. The script's finite-field enumeration supplies the exhaustive list of allowed active patterns and checks the first nonzero restricted component for each.

The argument is conditional on the already documented p-adic algebraic-realization/normalization bridge and the two-distinct-non-1-witness restriction from [size6_two_value.py](size6_two_value.py). It does not address the five supports with \(H_2(1)/19=0\).
