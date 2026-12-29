# Contracted quartic lift: exact first 5-adic digit between Hasse-Q and Hasse-3Q witnesses
29 Dec 2026. Uniform for degrees n=4Q, Q=5^a, a≥1, arbitrary distinct root count/multiplicity. Not an exclusion of whole degree20.
Normalize a hypothetical characteristic-zero CA f with integral roots and normalized coefficients b_j in a valued extension v(5)=1. Put
A(T)=Σ_{k=0}^4 C(4,k)b_{kQ} T^k,
S(X)=[f(X)−A(X^Q)]/5,
D_l(X)=[ H_{lQ}f(X)/C(n,lQ) − H_l A(X^Q)/C(4,l)]/5, l=1,2,3.
All S,D_l integral polynomials: Lucas for 5^a gives the non-Q-divisible coefficients 0 mod5, and exactly C(4,k) or C(4−l,k−l) at multiples of Q. Normalized Hasse coefficients from b_j integral. Choose actual marked witnesses w_l for H_{lQ} f. In nontrivial reduction fbar=U(X^Q) for monic degree4 Hasse–CA U in char5 with ≥2 distinct roots, exact classification says U has a double root c and two other simple roots, H_1U,H_3U share only c, H_2U shares only simple roots. Thus T_l=w_l^Q, T1≡T3, t=T2−T3 unit. Write
A(T3+Z)= Z^4+B3 Z³+B2 Z²+B1 Z+B0.
At w3, H_{3Q} and f root equations force B3=−20D3(w3), B0=−5 S(w3). At w2 H_{2Q} forces B2=−6t²−3 B3 t−30D2(w2); then f(w2)=0 gives
B1=5 t³+2 B3 t²+30D2(w2)t+5[S(w3)−S(w2)]/t.
Therefore B0,B1,B3 divisible by5 and B2 unit. At w1, set s=T1−T3 (positive depth). Normalized H_Q witness equation is
4s³+3B3s²+2B2s+B1=−20D1(w1).
If 0<v(s)<1, 2B2s uniquely minimal, contradiction. Hence **v(T1−T3)≥1**, including equality. Since w1,w3 integral and same residue, if v(w1−w3)<1/Q then expanding w1^Q−w3^Q gives uniquely minimal term (w1−w3)^Q of depth<1, because all intervening binomial coefficients divisible5. Thus
**v(w_Q−w_{3Q}) ≥ 1/Q.**
More precisely reducing divided equation modulo5,
  (2 B2bar) * overline(s/5) = −4 D1bar(w1bar) − tbar³ + 8 D3bar(w3bar) tbar² − 6 D2bar(w2bar)tbar − [Sbar(w3bar)−Sbar(w2bar)]/tbar.
Every term on right is determined by actual residue witness labels through normalized coefficient recurrence and the fixed p-binomial differences. If right nonzero then v(w_Q−w_{3Q})=1/Q; if zero then v(w_Q−w_{3Q})>1/Q, since at depth exactly1/Q the top difference power would have unit first digit. If two order witnesses coincide exactly then RHS must be0. This gives an additional cross-prime compatible equality/distance filter for degree20 even when the chosen max root multiplicity ≤5.
No assumption of unramified algebraic root extensions: argument uses only integral coefficients and valuation comparison.
