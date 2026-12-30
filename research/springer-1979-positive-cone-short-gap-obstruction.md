# A real cone excludes arbitrary flipped-gap complexity in the odd-relation candidate

Use a=216/46655, b=1+a², r=36, A=[[a,-1],[b,-a]], D_n=diag(6^-n,6^n), B=[[0,1],[-1,0]], as in 7fbb8ba6. Every cyclic word with m≥1 A-occurrences is, up to a projective sign, a product

   W = ∏_{i=1}^m A D_{n_i} B^{ε_i},   n_i∈Z, ε_i∈{0,1}.

**Theorem.** If every unflipped gap (ε_i=0) has |n_i|≥4, then W is real-hyperbolic. There is NO lower bound on |n_i| for flipped gaps (ε_i=1): arbitrary exponents, including zero, and arbitrary numbers of these gaps are allowed. Thus any minimal-A-count nonidentity unipotent must have an unflipped dihedral gap ε_i=0 with |n_i|=1 or 2.

## Exact common interval

Use the slope x=second/first coordinate. A sends y→(b−ay)/(a−y)=a+1/(a−y); D_n sends x→r^n x; B sends x→−1/x. Consider the nondegenerate closed positive interval

   I=[a/2, 2b/a] ⊂ R.

If ε=1 then input to A is y=−r^n/x<0 for all x∈I, regardless of n. Hence the output is strictly between a and a+1/a=b/a, which lies in int(I).

If ε=0 and n≥4, then y≥r^4 a/2>a+2/a. Indeed r^4 a²>4b>2a²+4: r^4 a²=36·(46656/46655)^2>36 and 4b<5. Hence A(y)=a−1/(y−a) lies strictly between a/2 and a.

If ε=0 and n≤−4, then 0<y≤r^-4·2b/a<a/2 by the very same inequality r^4 a²>4b. Thus A(y) lies strictly between a and a+2/a<2b/a.

All factors therefore map I into its interior, continuously and without poles there. Their product W does the same. As a determinant-one real Möbius map it has a simple real fixed point in the interior of I: the continuous difference W(x)−x has positive sign at the left endpoint and negative sign at the right, and its numerator is a polynomial of degree at most two with no pole on I. A sign-changing root of this polynomial is simple, so there is a second distinct projective real fixed point (possibly infinity). Thus W is nonidentity real-hyperbolic, not parabolic/unipotent. ∎

## Consequence for minimal witnesses

A minimal-A-count unipotent cannot have an unflipped gap n=0, since the adjacent A² is projectively identity (cyclically rotate if needed). It cannot have unflipped gap n=±3, since the known relation (A D_{±3})³=1 projectively rewrites A D_{±3} A=D_{∓3} A D_{∓3}, reducing the A-count. Products of only dihedral factors contain no nonidentity unipotent. The theorem therefore forces some unflipped n=±1 or ±2 in every minimal witness.

This improves 7fbb8ba6's all-long-gap and tied-Fibonacci sector: the entire sector with |n_i|≥3 is now excluded in a minimal witness, without needing any control of higher-adic threshold cancellations. More strongly, short gaps in the flipped factors alone never help. The only remaining possible witness has an unflipped gap of magnitude 1 or 2. No normal form for these short unflipped transitions is proved; no full NIU or membership conclusion.
