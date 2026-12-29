# Case C: independent audit of the degree-17 \(r=d/e\) branch

**Status:** exact finite-field exclusion conditional on the case-C initial-form reduction in [degree20_m6_lifting_checkpoint.md](degree20_m6_lifting_checkpoint.md).

The necessary parameter equation is
\[
R(r)=-2r^{18}+6r^{17}+4r^2+3r+8=0.
\]
The branch \(r=1\) is handled separately. The other factor is irreducible of degree 17. The checker uses its monic normalization
\[
h(r)=r^{17}+17r^{16}+\cdots+17r^2+15r+4,
\]
and verifies \(R(r)=-2(r-1)h(r)\) and Rabin irreducibility.

In \(K=\mathbb F_{19^{17}}=\mathbb F_{19}[r]/(h)\), the normalized witness polynomial is
\[
P(Z)=(6-2r)Z^{17}+5Z^2-rZ+8+3r.
\]
The constant term is \(8+3r\), so \(P(1)=0\); the four roots in K are \(1,r,u,v\), with u and v given explicitly in the checker. It verifies these roots, squarefreeness, and that the remaining degree-13 factor is irreducible: the quotient has degree 13 and its gcd with \(Z^{19^{17k}}-Z\) is 1 for each \(1\le k\le6\), ruling out every possible proper factor degree.

The residue equation is
\[
4a-2b-c=r.
\]
Exhausting \(\{0,1,r,u,v\}^3\) gives only \((a,b,c)=(r,r,r)\). Roots of the degree-13 factor cannot occur in a solution: its Frobenius orbit has degree 13 over K, \(\Phi_{13}\) is irreducible over K because \(\operatorname{ord}_{13}(19^{17})=12\), and applying \(\sigma-1\) to a putative relation with at most three terms would force a nonzero polynomial with at most three terms to be divisible by the 13-term polynomial \(\Phi_{13}\). No nonempty subset of \((4,-2,-1)\) sums to zero mod 19, so the relation cannot collapse to zero.

Simple-root uniqueness identifies the corresponding four actual witness shifts. The remaining quadratic obstruction is
\[
11W^2+16Wt+11t^2=t^2(11r^2+16r+11),
\]
which is nonzero because r has degree 17. Thus this branch is excluded, conditional on the preceding Newton-polygon and witness-normalization steps.

Run:
```bash
python3 research/casas-alvero/degree20_caseC_degree17_audit.py
```
