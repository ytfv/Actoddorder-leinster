# Degree 20: a support-three incidence reduction

**Status:** exact univariate elimination and a degree-preserving finite-field certificate exclude the entire support-three stratum, conditional on the cited degree-20 root-multiplicity bound. Support sizes four and above remain open.

## 1. Constraints to combine (and their status)

Work in the centred, monic normal form
\[
P(x)=x^{20}+\sum_{j=1}^{18}a_jx^j,
\qquad S=\{j:a_j\ne0\}.
\]

The following results are relevant, but they are logically different invariants.

1. **Support size.** Marashdeh's 2026 preprint proves that supports of size at most two are excluded; hence a counterexample has \(|S|\ge3\), i.e. at least four nonzero terms including \(x^{20}\). See [Theorem A and the discussion of support](https://arxiv.org/abs/2608.14726).
2. **Recycled roots in degree 20.** Massri's degree-20 result excludes counterexamples with three recycled roots. Thus a degree-20 counterexample would need at least four recycled roots. This is stronger in degree 20 than the general lower bound of three recycled roots. See [Massri, arXiv:1806.09561](https://arxiv.org/abs/1806.09561).
3. **Multiplicity.** A December 2026 computer-assisted preprint claims that every root of a hypothetical degree-20 counterexample has multiplicity at most six. Its computations use reductions at 2, 5, 17 and 19 and two independent programs. This is a preprint result, not something independently verified in this workspace; its [paper and source-code pointer](https://hexagonmath.org/2612.04894v1) should be audited before relying on it as a theorem.

Do not conflate support size with the number of recycled roots. They are distinct invariants.

## 2. A useful consequence of the multiplicity bound

Let
\[
m=\min S.
\]
Then the multiplicity of the root 0 of \(P\) is exactly \(m\). If the December 2026 bound is accepted, then
\[
\boxed{\min S\le6.}
\]
The older Massri bound \(M\le10\) already gives the weaker restriction \(\min S\le10\), which is sufficient for the completed 760-case calculation in Section 7. Thus this support-three result does not depend on the newer \(M\le6\) preprint.

For support size exactly three, write
\[
S=\{r,s,t\},\qquad 1\le r<s<t\le18.
\]
The restriction \(r\le6\) leaves
\[
\sum_{r=1}^{6}\binom{18-r}{2}
=136+120+105+91+78+66
=596
\]
support triples, rather than all
\[
\binom{18}{3}=816.
\]
This is a rigorous finite reduction conditional only on the cited multiplicity bound.

### Further reduction from the centroid

The order-19 witness is the centroid. The separate 19-adic argument in [Degree20CentroidSimpleRoot.md](Degree20CentroidSimpleRoot.md), conditional on Jandhyala's Lemma 2.1, shows that this root is simple. In the centred normal form this gives \(a_1\ne0\), hence \(r=\min S=1\). Therefore only
\[
S=\{1,s,t\},\qquad 2\le s<t\le18,
\]
can occur: 136 supports. The completed 760-support certificate below is a superset computation and already includes every one of these 136 cases. This additional reduction does not replace the degree-preserving gcd checks and is conditional on the stated external valuation lemma.

## 3. The support-three witness system

Fix one of these triples and write
\[
P(x)=x^{20}+A x^r+B x^s+C x^t,
\qquad ABC\ne0.
\]

For every derivative order outside \(S\), the common-root condition is automatic at 0. Only the three orders \(r,s,t\) require nonzero witnesses: call them \(u,v,w\), respectively. They are nonzero because \(D^{[r]}P(0)=A\), \(D^{[s]}P(0)=B\), and \(D^{[t]}P(0)=C\). Massri's degree-20 theorem also forces at least four recycled roots, so in an actual counterexample these three witnesses would be pairwise distinct. The elimination below does not need that stronger fact: it excludes even solutions in which the three witnesses coincide.

Use Hasse derivatives
\[
D^{[i]}P(x)=\sum_{j\ge i}\binom ji a_jx^{j-i}.
\]
The exact incidence equations are
\[
P(u)=D^{[r]}P(u)=0,
\quad
P(v)=D^{[s]}P(v)=0,
\quad
P(w)=D^{[t]}P(w)=0,
\]
with
\[
uvw(u-v)(u-w)(v-w)\ne0.
\]

The weighted scaling
\[
P(x)\longmapsto \lambda^{20}P(x/\lambda)
\]
preserves the problem and sends each witness to \(\lambda u,\lambda v,\lambda w\). Therefore set \(u=1\). The remaining unknowns are
\[
A,B,C,v,w,
\]
and the six equations become
\[
\begin{aligned}
1+A+B+C&=0,\\
\binom{20}{r}+\binom rr A+\binom sr B+\binom tr C&=0,\\
v^{20}+Av^r+Bv^s+Cv^t&=0,\\
\binom{20}{s}v^{20}+\binom ss Bv^s+\binom ts Cv^t&=0,\\
w^{20}+Aw^r+Bw^s+Cw^t&=0,\\
\binom{20}{t}w^{20}+Cw^t&=0.
\end{aligned}
\]
Here \(\binom rr=\binom ss=\binom tt=1\). The actual counterexample would additionally satisfy
\[
vw(v-1)(w-1)(v-w)\ne0,
\]
but the resultant/gcd exclusion below does not use pairwise distinctness.

Thus each support triple gives a concrete six-equation system in five variables, with an explicit open-set condition. The apparent one-equation excess is not itself a proof: the system could still have special solutions.

## 4. Exact elimination target

For each \((r,s,t)\), let \(I_{r,s,t}\subset\mathbb Q[A,B,C,v,w]\) be generated by the six displayed equations, and put
\[
\Delta=vw(v-1)(w-1)(v-w).
\]
The support triple is excluded if and only if
\[
I_{r,s,t}:\Delta^\infty=(1)
\]
over \(\mathbb C\), equivalently if the Rabinowitsch ideal
\[
I_{r,s,t}+\langle z\Delta-1\rangle
\]
is the unit ideal over \(\overline{\mathbb Q}\). Since the equations have rational coefficients, a certified rational Gröbner basis containing 1 is an exact characteristic-zero exclusion.

A computational campaign should:
- generate the six equations directly from the binomial formula (never from floating-point derivatives);
- saturate by \(\Delta\), not merely compute the unsaturated affine variety;
- retain a reproducible Gröbner certificate for every excluded support;
- independently verify every certificate with a second exact algebra system;
- report any nonempty saturated ideal as a candidate incidence configuration, then check the original equations and all omitted derivative orders.

The newer bound leaves 596 triples; the older \(M\le10\) bound leaves 760. Section 7 records the completed calculation for all 760, so the support-three result does not depend on the newer bound.

## 5. What this does and does not accomplish

This is a focused first attack on the \(|S|=3\) stratum in degree 20. It does **not** handle support sizes four and above, and it does not prove the multiplicity bound quoted above. A full degree-20 proof would still need to exclude every support size allowed by the established constraints, or derive a structural argument covering them uniformly.

The key opportunity is that the degree-20 recycled-root theorem forces three distinct nonzero witnesses in this support-three case. That is additional information beyond the bare resultant equations and should be used rather than discarded.


## 6. Triangular elimination: reduce each case to one univariate gcd

The six-equation system has more structure than a generic five-variable system. The first two equations (the witness at 1) are linear in (A,B,C), and the last derivative equation (the witness at (w)) is linear in (C). This eliminates three coefficient variables explicitly.

Put
\[
\alpha=\binom{s}{r},\quad
\beta=\binom{20}{r},\quad
\gamma=\binom{t}{r},\quad
T=\binom{20}{t},\quad
\delta=\binom{t}{s},\quad
E=\binom{20}{s}.
\]
Since (s>r), we have (alpha-1\ne0). The equations at (u=1) are
\[
A+B+C=-1,\qquad A+\alpha B+\gamma C=-\beta.
\]
The derivative equation of order (t) at (w\ne0) is
\[
E_t(w):=\binom{20}{t}w^{20}+Cw^t=0,
\]
so
\[
C(w)=-T w^{20-t}.
\]
Substitution gives
\[
B(w)=\frac{1-\beta-(\gamma-1)C(w)}{\alpha-1},
\qquad
A(w)=-1-B(w)-C(w).
\]
Now (P(w)=0), after division by (w^r\ne0), becomes the single univariate equation
\[
F(w):=(1-T)w^{20-r}+A(w)+B(w)w^{s-r}=0.
\]

For the witness (v\) of derivative order (s), define
\[
\begin{aligned}
G_0(v,w)&=v^{20}+A(w)v^r+B(w)v^s+C(w)v^t,\\
G_1(v,w)&=\binom{20}{s}v^{20-s}+B(w)+\binom{t}{s}C(w)v^{t-s}.
\end{aligned}
\]
The remaining two equations are exactly (G_0(v,w)=G_1(v,w)=0). Therefore every support-three counterexample with this ordered support gives
\[
F(w)=0,\qquad
G(w):=\operatorname{Res}_v(G_0(v,w),G_1(v,w))=0.
\]
This is now a univariate common-root problem in (w). If
\[
\gcd_{\mathbb Q[w]}(F,G)=1,
\]
the support triple is excluded immediately, with an exact rational certificate.

If the gcd is nonconstant, its roots are only candidates: one must still impose (w\ne0,1), (A(w)B(w)C(w)\ne0), and check that the common (v)-root is distinct from both (1) and (w). These exclusions can be handled by saturating the original two-variable ideal by
\[
w(w-1)A(w)B(w)C(w)(v-1)(v-w).
\]
In particular, do not count the already-used witnesses (1,w) as a third distinct active witness.

**This is the preferred first implementation.** It replaces a five-variable saturated Gröbner computation by:
1. explicit rational univariate polynomials (A(w),B(w),C(w),F(w));
2. one resultant (G(w)) in the variable (v);
3. an exact polynomial gcd in (mathbb Q[w]);
4. a smaller saturation/check only for the exceptional triples where the gcd is nonconstant.

The derivation uses no genericity assumption and is valid for every \(1\le r<s<t\le18\). Section 7 completes the finite exclusion for every support triple allowed by the older multiplicity bound.


## 7. Completed exact elimination for every support triple allowed by the older multiplicity bound

A useful improvement is that the support-three calculation does **not** need the new bound (M\le6). The earlier degree-20 bound (M\le10) attributed to Massri is enough. (The December 2026 preprint explicitly describes its (M\le6) result as improving Massri's bound (10); see its [introduction](https://hexagonmath.org/2612.04894v1).)

Thus (r=\min S\le10), and the number of ordered support triples is
\[
\sum_{r=1}^{10}\binom{18-r}{2}=760.
\]

**Computed result.** All 760 triples have
\[
\gcd_{\mathbb Q[w]}\bigl(F(w),\operatorname{Res}_v(G_0(v,w),G_1(v,w))\bigr)=1.
\]
The script computes the integer polynomials and the resultant exactly over \(\mathbb Z[w]\), then certifies the gcd over \(\mathbb Q[w]\) by reduction modulo a single prime. A proof audit caught and corrected an error in the first version of the scaled coefficient formula. From the two equations at \\(u=1\\), subtraction gives
\\[
(\\alpha-1)B+(\\gamma-1)C=1-\\beta.
\\]
Thus, writing \\(d=\\alpha-1=\\binom{s}{r}-1\\) and using \\(C=-T w^{20-t}\\), the unscaled coefficient is
\\[
B(w)=\\frac{1-\\beta-(\\gamma-1)C(w)}{d}
=\\frac{1-\\beta+(\\gamma-1)T w^{20-t}}{d}.
\\]
The script stores coefficients multiplied by \\(d\\). Its scaled expressions are therefore
\\[
\\widetilde C=-dT w^{20-t},\\qquad
\\widetilde B=1-\\beta+(\\gamma-1)T w^{20-t},\\qquad
\\widetilde A=-d-\\widetilde B-\\widetilde C.
\\]
These are the expressions in the support_three_modular_certificate.py script; that script also checks both normalisation equations symbolically for every support before computing the certificates. The corrected script was rerun on all 760 triples. It uses the single prime
\[
p=65521.
\]
For every one of the 760 triples, the degrees in the elimination variable of both inputs \(G_0,G_1\) are preserved modulo (p), as are the degrees of \(F\) and the resultant. The gcd of the reductions of \(F\) and the resultant in \(\mathbb F_p[w]\) is 1. The input-degree checks ensure that the computed modular resultant is the reduction of the exact integer resultant. Since a nonconstant common factor over \(\mathbb Q\) would, by Gauss' lemma, remain nonconstant modulo (p) when the degree of \(F\) is preserved, this proves the characteristic-zero gcd is 1, provided the finite computations are correctly reproduced.

The reproducible script is
[`support_three_modular_certificate.py`](support_three_modular_certificate.py). It prints one CSV row per triple, including both exact degrees and the modular gcd degree, and aborts on any degree drop or nontrivial gcd. It uses only integer coefficients: the common denominator \(d=\binom{s}{r}-1\) is cleared before computing either resultant, and (d<65521) for every triple in the range.

**Mathematical consequence (conditional only on the established degree-20 bound (M\le10)):** a degree-20 Casas–Alvero counterexample cannot have exactly three nonzero coefficients in centred normal form. This excludes the entire (|S|=3) stratum, not merely a generic subset of it. The argument does not use the separate theorem about the number of recycled roots; the gcd is already 1 even when the three nonzero-witness roots are allowed to coincide.

**Independent rerun (29 December 2026):** I independently reimplemented the corrected plus-sign coefficient formula and reran all 760 supports in SymPy. Both normalisation identities were checked for every triple; all exact integer resultant degrees were recomputed and matched their reductions modulo 65521; both Sylvester input degrees were preserved; and all 760 modular gcds had degree zero. This reproduces the corrected certificate in the same CAS, so it is not a second-CAS audit.

**Verification status:** the script does not compute 760 rational gcds directly. It computes each exact integer resultant, then checks the degree-preserving reduction and modular gcd at (p=65521). These 760 modular certificates were rerun with the corrected triangular formulas; no case failed. Together with Gauss' lemma and the explicit input-degree checks, they certify the rational gcds are 1. A second independently implemented computer-algebra check remains outstanding. This is a conditional finite algebraic exclusion, not a hand proof or a full degree-20 proof.

This leaves support sizes \(|S|\ge4\) as the next strata in degree 20.
