# Marked mod-4 and mod-8 higher-lift restrictions for n=3·2^a

**Status:** General exact necessary conditions; algebra checked by coordinator, hostile audit requested. These are genuine higher-lift constraints, not sufficient to prove the conjecture.

Let \(q=2^a,\ n=3q\), \(a\ge2,\ h=q/2,\ g=q/4\). For a hypothetical characteristic-zero CA polynomial use binomial-normalized coefficients \(a_i\), top derivative polynomials \(B_k(X)=\sum_{i\le k}\binom ki a_iX^{k-i}\), witnesses \(w_k\), and p-adic normalize at 2. The actual witnesses \(w_q,w_{2q}\) lie in opposite residue clusters by contracted degree-three CA. Affine-normalize **these** marked roots to \(w_q=0,w_{2q}=1\); no assumption of centroid origin is needed. Then \(a_q=0,a_n=0\), reduction \(F=X^{3q}+X^q\), centroid residue class at 1, simple contracted root class at 0 of weight q.

## Mod4

Recurrence at k=2q gives \(a_{2q}\equiv-1\pmod4\) since binomial coefficients at internal i except q have valuation≥2. In \(F(1)=0\), only indices \(0,h,q,2q,5h,3q\) have coefficients nonzero mod4; binom(3q,2q)≡3, binom(3q,h)≡binom(3q,5h)≡2. Hence
\[
a_h+a_{5h}\equiv1\pmod2
\]
as a valuation inequality, including ramified fields. Let \(x,y\in\{0,1\}\) be residue classes of \(w_h,w_{5h}\). Lucas gives \(\bar a_h=x,\ \bar a_{5h}=xy\), thus \(x(1+y)=1\), forcing x=1,y=0. These fixed marked labels realize opposite residue classes in every place above2.

Local sharpened cluster depth in simple class gives \(v(w_{5h})\ge1/h\). Recurrence at k=5h yields \(v(a_{5h})\ge1\): i≤4h exponent≥h, others have even binomial coefficient. Hence \(v(a_h-1)\ge1\). Since a_h≡−w_h^h mod2 and all internal binom(h,i) even, \(v(w_h^h-1)\ge1\), giving \(v(w_h-1)\ge1/h\) (if smaller, ε^h in (1+ε)^h−1 is uniquely least). Both newly marked roots now at least depth 1/h relative to their respective fixed endpoints.

## Mod8 and renormalization
One may choose any 0,1 endpoints within the two marked pairs {w_q,w_{5h}}, {w_{2q},w_h}. The four marked deviations remain at depth≥1/h and all residue witness assignments remain unchanged. Work with normalized coefficients in each such normalization and abbreviate
\[
A=a_h,\ B=a_{5h},\ C=a_{3h},\ Q=a_q,\ D=a_{2q},\quad
E=\overline{(w_h-1)^h/2},\quad Y=\overline{w_{5h}^h/2},\quad Z=\overline{w_q^h/2}.
\]
Recurrences give \(v(Q)\ge2,\,\overline{Q/4}=Z²+Z\), from indices 0,h. Also \(D\equiv-1-4(A+C)\pmod8\) since \(w_{2q}^{4h}\equiv1\pmod8\), i=q term valuation≥3, i=h,3h coefficients4. At fractional precision \(>1\),
\(A\equiv-1-(w_h-1)^h-2a_g\) and \(B\equiv w_{5h}^h\), using the unique internal binomial valuation-one term g in h and the leading valuation in 5h recurrence.

The binomial table \(\binom{3q}{jg}\bmod8,j=0,\dots,12\) equals [1,4,2,4,7,0,4,0,7,4,2,4,1]; every other index coefficient vanishes mod8. This table follows by repeated doubling starting n=12: \(\binom{2N}{2k}/\binom Nk\) is the product of odd numerator/denominator ratios \(1+2(N-k)/(2j-1)\). For N divisible4 and even k, the product is1 mod8 (factors all1 or 5 with even number); for odd k the original binomial has valuation≥2, so the odd product preserves it mod8. Division here is in the 2-adic rational field.

Insert the estimates in F(1)=0 mod8, divide by4 and reduce. Exact resulting residue relation:
\[
E+Y+Z²+Z=1+\bar a_{3g}+\bar a_{9g}+\bar a_{11g}=R_0.
\]
The right side invariant under all four marked normalizations by the recurrence on residues. In original w_q=0,w2q=1, R0=E+Y. Normalize w_q=0,w_h=1: R0=Y (scale residue1), hence E=0. Normalize w5h=0,w_h=1: R0=Y²+Y since Z now is Y. Thus Y²=0, so Y=0. Therefore
\[
\boxed{v(w_h-w_{2q})>2/q,\qquad v(w_{5h}-w_q)>2/q}
\]
in the unit-diameter normalization, strengthening the previous inequalities strictly, with a further exact binary relation \(R_0=0\).

**Open next step:** bootstrap with higher powers of 2 and altered affine normalizations, to force exact coincidences or incompatible new marked witness assignments. Merely strict finite depths do not imply equality. The marked pair and cluster masses alone have a known maximal-support model that fails other derivative conditions (see cross_prime_marked_witness_sieve.md), so retain the full simultaneous derivative system.
