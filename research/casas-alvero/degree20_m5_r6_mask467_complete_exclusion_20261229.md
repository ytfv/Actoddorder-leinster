# Historical intermediate checkpoint: degree-20 M=5 mask 467 restricted certificates

**Superseded status:** this file records the correct intermediate conclusion before the E2--E5 lift. The local mask is now fully excluded by [degree20_m5_r6_mask467_full_exclusion_E2_E5_20261229.md](degree20_m5_r6_mask467_full_exclusion_E2_E5_20261229.md). The nonzero-active branch is covered by the E2/resultant certificate; the all-zero-active branch is now forced through E2, E3, E4, and E5 to all-zero outer phases, after which the exact 256-assignment deeper-root sieve closes it.

**Historical status at this checkpoint: NOT EXCLUDED.** The prior complete-exclusion claim was withdrawn after the phase-coverage audit. The full nonzero-active (c0=13) branch, including all mixed phases, is now excluded by degree20_m5_r6_mask467_nonzero_phase_E2_resultant_20261229.md. The all-zero-active (c0=0) branch remains open.
1. nonzero-active branch: full exact E2/resultant proof in degree20_m5_r6_mask467_nonzero_phase_E2_resultant_20261229.md (the older specialised E/F certificates remain valid for their narrower assignments);
2. all-zero-active branch: only the restricted {0,t} assignments are covered by degree20_m5_r6_mask467_deeper_branch_bezout_20261229.js; nonzero thirteenth-root phases and any mixed deeper-root lifts remain open.

See degree20_m5_r6_mask467_phase_coverage_audit_20261229.md for the hostile audit and its subsequent follow-up. Mask 467 as a whole is not excluded.

## 1. Setup and branch dichotomy

For \(J=467\), the centroid indices and free indices are
\[
J_0=\{5,6,9,11,12,13\},\qquad
F=\{7,8,10,14,15,16,17,18\}.
\]
At an outer minimum \(q\), the normalized residual polynomial and first-order equation in the special-case checkpoint are
\[
H_0(z)=z+c_0-(1+c_0)z^{14},\qquad
c_0=16\alpha_8+15\alpha_{10}+\alpha_{18},
\]
\[
2\alpha_8+4\alpha_{10}+13\alpha_{18}=0.
\]
There are two cases.

## 1.1 Exact recurrence origin of the phase equations

For clarity, the two linear forms above can be recovered directly from the specified coefficient recurrence. Put \(y_i=1\) for \(i\in J_0\), and \(y_i=q\alpha_i\) for \(i\in F\). Write
\[
b_i(q)=b_i^{(0)}+q\,b_i^{(1)}+O(q^2).
\]
All coefficients in this expansion are integers.

First, this gives the outer Newton scale without assuming a proportional \(p=17\) reduction. For this mask the free witnesses reduce to zero modulo the maximal ideal, so \(b_5\equiv b_5^{(0)}\equiv0\pmod{19}\), while \(b_6\equiv b_6^{(0)}\equiv15\pmod{19}\). Exact multiplicity five gives \(b_5\ne0\). Write \(A_i=\binom{20}{i}/19\) and \(g(X)=f(X)/X^5\). Then
\[
g(X)=19\sum_{i=5}^{18}A_i b_i X^{i-5}+X^{14}(X-20).
\]
Its coefficient valuations have the following constraints: the constant coefficient \(19A_5b_5\) has valuation at least \(2\); the coefficient of \(X\), \(19A_6b_6\), has valuation exactly \(1\); coefficients of \(X^2,\ldots,X^{13}\) have valuation at least \(1\); and coefficients of \(X^{14},X^{15}\) are units. The Newton polygon therefore has an edge from \((1,1)\) to \((14,0)\) of horizontal length \(13\), giving thirteen roots of valuation \(1/13\). There is one additional root of valuation at least \(1\), from the possible edge between degrees \(0\) and \(1\), and one unit root reducing to \(20\equiv1\). Thus the outer roots used below have \(v_{19}(q)=1/13\), and at most one nonzero root can occur deeper in the zero-residue disc. This is the scale used in the phase/Hensel analysis.

Descending the recurrence gives the following constant terms:
\[
\begin{array}{c|rrrrrrrrrrrrrr}
i&5&6&7&8&9&10&11&12&13&14&15&16&17&18\\ \hline
b_i^{(0)}
&-13909596&1258062&0&0&-4060&0&161&-41&6&0&0&0&0&0.
\end{array}
\]
In particular,
\[
b_5^{(0)}=19(-732084),\qquad
b_6^{(0)}=1258062\equiv15\pmod{19}.
\]
The linear term of \(b_5\), with all eight free variables kept independent, is
\[
b_5^{(1)}
=210(211120\alpha_8+253253\alpha_{10}+439308\alpha_{18}).
\]
There are no \(\alpha_i\)-terms for the other six free indices in this coefficient.

Let \(A_i=\binom{20}{i}/19\). Directly from the same recurrence,
\[
E(q):=-1+\sum_{i=5}^{18}A_i b_i(q)
= -8818498367
+q\,20(1372807800\alpha_8
       +1683764082\alpha_{10}
       +2924368901\alpha_{18})
+O(q^2).
\]
The constant is \(19(-464131493)\), and the coefficient of \(q\), reduced modulo \(19\), is
\[
2\alpha_8+4\alpha_{10}+13\alpha_{18}.
\]
Because \(v_{19}(q)=1/13<1=v_{19}(E(0))\), the exact equation \(E(q)=0\) forces this first \(q\)-coefficient to vanish modulo \(19\). This gives the stated \(L\)-equation.

To recover \(c_0\), write
\[
S(X)=\sum_{i=5}^{18}A_i b_i(q)X^{i-5}.
\]
The factorization of \(g(X)=f(X)/X^5\) is
\[
g(X)=19S(X)+X^{14}(X-20).
\]
The outer-root normalization \(v_{19}(q)=1/13\) is the \(r=6\) Newton scale; \(b_5^{(0)}\) has valuation one, while \(b_6^{(0)}\) is a unit. The normalized low part therefore has the limit
\[
\frac{S(qz)}{A_6b_6(q)q}
\longrightarrow z+\frac{A_5b_5^{(1)}}{A_6b_6^{(0)}}
=z+c_0.
\]
Indeed, the constant \(A_5b_5^{(0)}\) divided by \(q\) tends to zero, the \(i=6\) term gives \(z\), and all \(i\ge7\) terms have an extra factor of \(q\). Since
\[
A_5=816,\qquad A_6=2040,
\]
the ratio \(A_5b_5^{(1)}/(A_6b_6^{(0)})\) reduces to
\[
c_0=16\alpha_8+15\alpha_{10}+\alpha_{18}
\quad\text{in }\mathbb F_{19}.
\]
For an explicit root equation, put \(R(X)=X-20\) and
\[
P_q(z)=\frac{S(qz)}{A_6b_6(q)q}.
\]
Because \(q\) is itself a root, \(g(q)=0\) lets us eliminate the scalar \(q^{13}/(19A_6b_6(q))\) from \(g(qz)=0\). The exact normalized equation is
\[
H_q(z):=P_q(z)-P_q(1)z^{14}\frac{R(qz)}{R(q)}=0.
\]
Now \(R(qz)/R(q)\to1\), \(P_q(z)\to z+c_0\), and \(P_q(1)\to1+c_0\). Consequently
\[
H_q(z)\longrightarrow z+c_0-(1+c_0)z^{14}=H_0(z).
\]
This derives both the \(K\)-linear form and the residual polynomial used in the phase split from the exact witness recurrence.

---

### 1.2 Nonzero-active case: exact phase classification

Put \(a=\alpha_8,\ b=\alpha_{10},\ c=\alpha_{18},\ C=c_0\). The two linear equations imply over \(\mathbb F_{19}\)
\[
c=13a+7b,\qquad C=10a+3b.
\]
At least two of \(a,b,c\) must be nonzero.

If \(a=0\), then \(b\ne0\); normalize \(b=1\), giving \(c=7,\ C=3\). But the required root equation fails:
\[
H_3(7)=7+3-4\cdot7^{14}=4\ne0\pmod{19}.
\]
Hence \(a\ne0\), so normalize \(a=1\). Then \(c=13+7b,\ C=10+3b\).

If \(b=0\), the nonzero \(c\) must satisfy \(H_C(c)=0\), but this value is \(Q(0)=6\ne0\). If \(c=0\), then \(b=9\), and the required \(H_C(b)=0\) fails because \(P(9)=8\ne0\).

It remains that \(a,b,c\ne0\). Both \(b\) and \(c\) must be roots of \(H_C(z)=z+C-(1+C)z^{14}\). Substitution gives
\[
P(b)=4b+10-(11+3b)b^{14},\qquad
Q(b)=4+10b-(11+3b)(13+7b)^{14}.
\]
The following identity holds exactly in \(\mathbb F_{19}[b]\):
\[
U(b)P(b)+V(b)Q(b)=b-1,
\]
where the ascending coefficient lists are
\[
\begin{aligned}
P:&\ (10,4,0,0,0,0,0,0,0,0,0,0,0,0,8,16),\\
Q:&\ (6,13,4,3,18,7,17,3,6,3,15,5,16,3,9,5),\\
U:&\ (1,3,16,6,12,0,11,0,18,10,10,6,9,13),\\
V:&\ (14,18,18,10,18,0,2,16,16,0,5,10,4,4).
\end{aligned}
\]
Thus \(b=1\), then \(c=1,\ C=13\). The polynomial identity is valid over every extension of \(\mathbb F_{19}\), so it excludes all other common phase roots. The boundary values and identity are checked by degree20_m5_r6_mask467_phase_classifier_20261229.js.

The unique nonzero-active phase is therefore
\[
(\alpha_8,\alpha_{10},\alpha_{18})=(1,1,1),\qquad c_0=13.
\]
Then
\[
H_0(z)=z-6+5z^{14},\quad
H_0(1)=0,\quad H'_0(1)=14\ne0,\quad H_0(0)=13\ne0.
\]
The three equal simple phases lift to one actual root \(q\). Every other free zero phase is exactly zero: a nonzero witness deeper than \(q\) would give a zero-residue root of \(H_0\), impossible because \(H_0(0)\ne0\). The resulting exact witness assignment and the coprime characteristic-zero \(E,F\) certificate are in degree20_m5_r6_mask467_nonzero_phase_bezout_20261229.md, with the recurrence verifier in the corresponding JS file. This eliminates the entire nonzero-active branch.

### 1.3 All-zero-active case: the deeper root

Here every free witness has zero phase at the outer scale, so \(c_0=0\) and
\[
H_0(z)=z(1-z^{13}).
\]
The root at \(z=0\) is simple, since \(H'_0(0)=1\). The other thirteen roots are the simple thirteenth roots of unity. Thus among the fourteen nonzero roots in the heavy cluster, precisely one root lies in the deeper zero-residue disc. Call it \(t\). It is nonzero: the exact root \(0\) has multiplicity exactly five, so after removing \(X^5\) the residual polynomial does not vanish at \(0\). Hensel uniqueness at the simple zero of \(H_0\) shows there is exactly one such deeper nonzero root \(t\).

All free derivative witnesses lie in that zero-residue disc. Each is a root of \(f\), so it is either the exact root \(0\), or the unique deeper root \(t\). Therefore there is a subset \(S\subseteq F\) such that
\[
y_i=t\quad(i\in S),\qquad y_i=0\quad(i\in F\setminus S).
\]
This is exhaustive; it does not silently replace all zero phases by exact zero.

## 2. Exact equations for every deeper-root assignment

For each \(S\subseteq F\), specialize
\[
y_i=
\begin{cases}
1,&i\in J_0,\\
t,&i\in S,\\
0,&i\in F\setminus S.
\end{cases}
\]
Descend the exact integer recurrence
\[
b_{20}=1,\quad b_{19}=-1,\qquad
b_i=-\sum_{j=i+1}^{20}\binom{20-i}{j-i}b_jy_i^{j-i}
\quad(i=18,\ldots,5).
\]
Define
\[
E_S(t)=-1+\sum_{i=5}^{18}\frac{\binom{20}{i}}{19}b_i(t),
\qquad
F_S(t)=\frac{f(t)}{t^5}
=\sum_{i=5}^{20}\binom{20}{i}b_i(t)t^{i-5}.
\]
All coefficients are integers. The centroid root \(1\) gives \(E_S(t)=f(1)/19=0\). If \(S\ne\varnothing\), at least one derivative witness equals the nonzero root \(t\), so \(f(t)=0\) and \(F_S(t)=0\).

If \(S=\varnothing\), exact descent gives
\[
E_{\varnothing}(0)=-8818498367\ne0,
\]
so this assignment is excluded.

## 3. The 255 modular Bezout certificates

For each of the other 255 subsets \(S\ne\varnothing\), the verifier searches
\[
p\in\{5,7,11,13,17,23,29\}.
\]
It finds a prime \(p_S\) for which both polynomial degrees are preserved and constructs \(U_S,V_S\in\mathbb F_{p_S}[t]\) satisfying
\[
U_S(t)\overline{E_S}(t)+V_S(t)\overline{F_S}(t)=1.
\]
The program checks this identity coefficient-by-coefficient using exact finite-field polynomial division. Therefore \(E_S,F_S\) are coprime over \(\mathbb Q[t]\). Indeed, a nonconstant common factor over \(\mathbb Q\) would have a primitive integral representative; degree preservation ensures that its reduction remains nonconstant, contradicting the modular Bezout identity.

The selected-prime counts are:

| Prime | Number of subsets |
|---:|---:|
| 5 | 16 |
| 7 | 68 |
| 11 | 88 |
| 13 | 36 |
| 17 | 1 |
| 23 | 42 |
| 29 | 4 |
| **Total** | **255** |

The 255 Bézout certificates exclude only the nonempty specialisations with every free witness in {0,t}; they do not cover the thirteen nonzero outer phases of H0(z)=z(1-z^13).

## 4. Reproduction

Run the following commands from the research directory:

    node degree20_m5_r6_mask467_phase_classifier_20261229.js
    node degree20_m5_r6_mask467_nonzero_phase_bezout_20261229.js
    node degree20_m5_r6_mask467_deeper_branch_bezout_20261229.js

The phase verifier checks the \(\mathbb F_{19}[b]\) identity and boundary residues. The nonzero-phase verifier recomputes its exact integer recurrence polynomials and checks a modular Bezout identity. The deeper-branch verifier enumerates all 256 subsets and prints the 255 explicit Bezout certificates. These programs use only exact integer/BigInt arithmetic and finite-field operations; there is no floating-point computation or root approximation.

## 5. Conclusion and remaining degree-20 frontier

The restricted specialisations recorded here do not exclude the full (M=5, r=6, J=467) mask. The mixed-phase branches identified in the audit note remain open.

The other four centroid-\(y_5\) exceptional masks
\[
1043,\quad1555,\quad10375,\quad10907
\]
are not covered here. The \(r=5\) stratum and the 167 non-special \(r=6\) masks have their separate branch certificates in the research directory. No conclusion is claimed here for those four specials, the higher \(r\) strata, all of \(M=5\), \(M=2,3,4\), or the full degree-20 Casas–Alvero conjecture.


## 6. Audit correction: omitted inactive-witness phases

The active variables are only \(8,10,18\); the free indices \(7,14,15,16,17\) do not occur in the first-order form \(L\) or in \(c_0\). In the nonzero-active case the residual polynomial \(H_0=z-6+5z^{14}\) has thirteen additional nonzero roots, so an inactive witness need not have phase zero. In the all-zero-active case \(H_0=z(1-z^{13})\) has thirteen nonzero phases as well. The previously listed specialisations do not cover these choices. See [degree20_m5_r6_mask467_phase_coverage_audit_20261229.md](degree20_m5_r6_mask467_phase_coverage_audit_20261229.md) and run its standard-library verifier. The complete mask remains OPEN.


## Update: the nonzero-active branch is now fully excluded

The earlier coverage objection for the c0=13 branch is resolved by [degree20_m5_r6_mask467_nonzero_phase_E2_resultant_20261229.md](degree20_m5_r6_mask467_nonzero_phase_E2_resultant_20261229.md). That proof retains all phases of the free indices and uses the exact quadratic part of E plus a resultant/Bezout certificate to exclude the entire nonzero-active branch. The c0=0 branch remains open. That was the status when this intermediate note was written. The later E2--E5 plus 256-assignment proof above now supersedes it; see the full exclusion note linked at the top.
