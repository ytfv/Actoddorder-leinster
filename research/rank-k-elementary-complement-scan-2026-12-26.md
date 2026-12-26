# Rank-k elementary-abelian complement scan (2026-12-26)

## New family and exact normal-subgroup sum

Let p,q be distinct odd primes with p | (q-1), let k >= 2, and let
E = (C_p)^k act on V = C_q through a surjective character
chi:E -> C_p embedded in F_q^*. Put K=ker(chi), so K ~= (C_p)^(k-1),
and H=V semidirect E.

The action is nontrivial and fixed-point-free on V. For N normal in H:
- If N cap V = 1, then [V,N]=1 forces the projection of N into E to lie in K. Such an N is a graph over a subgroup L <= K. Conjugating by an element e in E with chi(e) != 1 multiplies the V-coordinate of the graph by chi(e), while leaving L fixed. Normality therefore forces that coordinate to be zero. Thus these N are exactly the subgroups L <= K.
- If V <= N, then N/V is any subgroup L <= E, and its full inverse image V semidirect L is normal.

These two disjoint classes exhaust the normal subgroups, hence
  s(H) = D(K) + q D(E),
where D(X) is the sum of the orders of all subgroups of X. For E=(C_p)^k,
  D(E) = S_k(p) = sum_{j=0}^k [k choose j]_p p^j,
and D(K)=S_{k-1}(p). Therefore
  s(H) = S_{k-1}(p) + q S_k(p),  |H|=q p^k.

If n is odd and gcd(n,pq)=1, the direct product H x C_n splits on normal subgroups: Goursat's lemma gives a common quotient of a subgroup of H and a subgroup of C_n, whose order divides both |H| and n, hence it is trivial. Consequently
  s(H x C_n) = s(H) sigma(n),
  |H x C_n| = q p^k n.
The exact Leinster equation is therefore
  sigma(n)/n = 2 q p^k / (S_{k-1}(p)+q S_k(p)).
No decimal approximation is used.

## Exact bounded search performed

Enumerated all odd primes p for which p^2 q <= 38,000,000 can hold, all k >= 2 with p^k q <= 38,000,000, and all primes q>p satisfying q = 1 (mod p). For each triple, computed S_k(p) and S_{k-1}(p) by exact integer Gaussian-binomial products, reduced the target fraction, and checked every odd n <= floor(38,000,000/(q p^k)) with gcd(n,pq)=1 using an exact divisor-sum sieve.

- Parameter triples (p,k,q): 290,764.
- Admissible odd correction integers n tested: 2,558,514.
- Maximum correction bound was floor(38,000,000/63)=603,174.
- Exact hits: none.
- This is a complete search for this specified family under total order <= 38,000,000; it is not a search over arbitrary odd-order groups.

The divisor-sum sieve was initialized at zero and accumulated each divisor into its multiples. Each hit test was the integer equality sigma(n)*B = n*A after reducing the target A/B; no floating-point arithmetic was used.

## Outcome and obstruction

This character-action family has a clean, fully derived normal-subgroup sum, including rank k >= 2 kernels in the complement, but produces no cyclic-correction Leinster group below the current 38-million cutoff. It therefore supplies neither a new isolated example nor an infinite family.

The next obstruction is arithmetic: the rational target determined by S_{k-1}(p)+qS_k(p) did not match sigma(n)/n for any admissible odd n in the exhaustive range. A materially different next route should vary the module structure/action (rather than simply increasing k in this same one-character family), or use two nonabelian blocks with coprime orders. Any future iteration must separately prove its normal-subgroup classification and pairwise non-isomorphism; no such iteration is established here.
