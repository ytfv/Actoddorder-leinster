# Hypothesis L one-break word family (06:15 UTC)
**Proved restricted family over C, not unrestricted L.** Consider selected root centers in the homogeneous leading system, indexed by top degree h=1..q=n−2: one center a for h<ν, then center b for ν≤h≤q; a,b distinct, ν≥2, m=n−ν>ν. First derivative common-root witness comes from repeated root j1 (with unused u identical coordinate). Assume nonzero leading solution, normalize a=0,b=1. Then f(0)=f(1)=0, top ν−1 centered coefficients vanish, f^(2)..f^(m)(1)=0, f has a repeated root somewhere. Taylor at1 gives
f(X)=(X−1)P(X−1), P(y)=ℓ+Σ_{k=m+1}^n C(n,k)y^(k−1), ℓ=(−1)^(m+1) C(n−1,m) (from f(0)=0).
P(−1)=0, P(0)=ℓ≠0. Let Q=y(P−ℓ). Direct coefficient identity (1+y)Q'−nQ=(m+1)C(n,m+1)y^m. Any repeated root P(y)=P'(y)=0 implies at x=−y:
n x^m=(n−1)x+1.
If |x|≥1, triangle gives n|x|^m≤(n−1)|x|+1≤n|x|, so |x|=1 and x=1. But P'(-1)=ℓ(mn/(n−1)−1)≠0: differentiate identity at y=−1, Q'=−ℓ−P', RHS derivative mnℓ. Also f'(1)=ℓ≠0. Thus repeated x satisfies |x|<1.
P(−x)=0 gives x^m R(x)=1 with
R(x)=n∫_0^1 t^m[1−(1−t)x]^(ν−1)dt
=Σ_{j=0}^{ν−1} a_j(1−x)^j, a_j=C(ν−1,j)/C(n−1,j).
Combining n x^m=(n−1)x+1 with x^m R=1 gives ((n−1)x+1)R(x)=n.
Put z=1−x, a_ν=0. Then z Σ_{j=1}^ν b_j z^(j−1)=0, b_j=(n−1)a_{j−1}−n a_j=a_{j−1}[n(m−1)+j]/(n−j)>0. x≠1 means z≠0. Ratios
b_j/b_{j+1}=(n−j−1)/(ν−j) · [n(m−1)+j]/[n(m−1)+j+1] >2 for 1≤j<ν, since m>ν and the difference numerator after subtracting2 is (m−ν+j−1)[n(m−1)+j]−2(ν−j)>0. Eneström–Kakeya forces |z|>2, but |1−x|<2. Contradiction. Hence P squarefree, no repeated root of f, no leading common nonzero zero and by Ghosh Theorem5.2 Hypothesis L holds for this one-break class. Independent coordinator checked all displayed identities and bounds. General words with multiple switches or m<ν remain open.
Balanced m=ν extension reported by specialist: min b_j/b_{j+1}≥2−ε, ε=1/[m(m−1)+1], giving |1−x|≥2−ε, |x|≥1−ε and angle φ=π−|arg x| ≤2arccos(1−ε/2); use n x^m=(n−1)x+1 angle comparison and mφ<π. Requires independent audit before claiming balanced case.
