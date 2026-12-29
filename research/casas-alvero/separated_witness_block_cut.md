# Separated-witness descent-cut arithmetic, second wave

**Status:** Specialist proof reports; independent mathematical reconstruction pending. Not a proof for arbitrary witness patterns or unrestricted Casas–Alvero.

Use notation \(n=m+r\), \(B\) tail-one coefficient indices, \(S=n-B\), and \(K=[1,r-1]\setminus S=\{k_1<\cdots<k_s\}\), \(k_0=0\). By grouping inclusion-exclusion on missing ascents according to the last cut before the final increasing block,
\[
Q=\frac{d(S;n)}{\binom nr}=
\sum_{i=0}^s(-1)^{s-i}\binom r{k_i}\beta_{k_i}(K\cap[1,k_i-1])\frac{r-k_i}{n-k_i}.
\]
For a prime \(p\) with \(v_p(n)>v_p(r)\), integral \(Q\) requires at least one missing cut divisible by \(p^{v_p(n)}\); otherwise the initial \(r/n\) term has uniquely minimal valuation, as every other factor \((r-k_i)/(n-k_i)\) has valuation strictly larger than \(v_p(r)-v_p(n)\).

For one missing cut \(k\), \(A=\binom rk\), \(Q=A(r-k)/(n-k)-r/n\), \(R=Q/(A-1)\). If \(Q\) integral then \(n/\gcd(n,r)\mid k\); in fact \(p^{v_p(n)}\mid k\) for every \(p\) with \(v_p(n)>v_p(r)\), and \(v_p(n-k)=v_p(n)+v_p(A)\). Also \(\gcd(Q,A-1)\mid km\), from multiplying by \(n(n-k)\).
Exact specialist census through \(n=500\): 158266 eligible congruence cases, 5529 C-divisibilities, zero denominator exceptions.

For two missing cuts \(k<l\):
\[
Q=r/n-\binom rk(r-k)/(n-k)+\binom rl (\binom lk-1)(r-l)/(n-l),
\]
\(R=Q/[\binom rl(\binom lk-1)-\binom rk+1]\).
Through \(28\le n\le400\), 17,287,933 eligible cases, 252,781 integral \(Q\), zero denominator exceptions.

## Initial-contiguous tail

When \(B=\{m+1,\ldots,m+l-1\}, 2\le l\le r\), a descending tail block of size \(l\) must contain rank1. Conditional maximum \(J\) has distribution \(\binom{J-2}{l-2}/\binom{r-1}{l-1}\), so
\[
R=\frac{Q(r)}{\binom nm},\qquad
Q(r)=\frac{\sum_{J=l}^r\binom{J-2}{l-2}\binom{m+J-1}{m}}{\binom{r-1}{l-1}}.
\]
Let \(W=l(l+1)\cdots(l+m-1)\). Vandermonde and hockey-stick expansion yield \(F(r)=WQ(r)\in\mathbb Z[r]\) of degree \(m\). The numerator sum polynomial \(A(r)\) has \(A(l-1)=0\) and first difference
\(A(r+1)-A(r)=\binom{r-1}{l-2}\binom{m+r}{m}\).
For \(0\le k<m\), backwards sum at \(r=-m+k\) leaves only the \(r=0\) contribution, giving \(A(-m+k)=(-1)^{l-1}\). Thus \(F(-m+k)=(m-k)!\prod_{j=m-k}^{m-1}(l+j)\). Together with the endpoint \(k=m\), finite differences give
\[
F(n-m)=\sum_{j=0}^m (m-j)!(l-1)^{\overline j}\binom nj
\]
and the explicit ratio
\[
\boxed{R=\frac1{\binom{l+m-1}{m}}\sum_{j=0}^m\frac{\binom{l+j-2}{j}}{\binom{n-j}{m-j}}.}
\]
For \(p^e\parallel n,\ p^e>m\), Kummer gives \(v_p\binom nj\ge e-v_p(j)>v_p\binom mj\) for every \(1\le j\le m\). Therefore \(v_p\binom{n-j}{m-j}<v_p\binom nm\) and the \(j=0\) reciprocal term is uniquely least valuation. The denominator retains \(p\), which divides \(\binom nm\), contrary to the separated-witness denominator condition. Combining earlier prime-power tail restriction forces
\[
n\mid\operatorname{lcm}(1,\ldots,\min(m,r)).
\]
In particular all such contiguous-start cases with \(m=2\) are excluded in every degree. General witness patterns remain open.

## Other pruning
With \(a_b=A_b-CRB_b\) and \(j=b_1-m\) for the first tail index, \(B_{b_1}=-\binom rj\) and \(u=1/t\), the exact integer polynomial equation is
\(1-C+\sum A_bu^b-C\sum B_bu^{b-m}=0\).
If \(p\mid\mathrm{den}(R)\) and \(p\nmid\binom rj\), the first positive degree has unit coefficient, so \(v_p(C-1)=jv_p(\mathrm{den}(R))/m\), giving additional exact divisibility restrictions. Alternating weighted coefficient magnitudes are neither generally log-concave nor unimodal; do not use those false stronger properties.
