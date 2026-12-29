# Cross-prime light/heavy marker clash

**Status (29 December 2026):** A proved conditional incompatibility for two specified Frobenius-quotient profiles, together with an infinite family of compatible numerical parameters for which those profiles cannot coexist. This is a marked-witness theorem, not an unrestricted Casas–Alvero proof and not a characteristic-zero counterexample.

The point is to use the same original derivative witness at one complementary index in two different residue characteristics. One quotient forces that witness away from the maximum-multiplicity root; the other forces it to be exactly that root.

## 1. Marked quotient input

Let \(f\in\overline{\mathbb Q}[X]\) be a hypothetical nontrivial characteristic-zero Casas–Alvero polynomial of degree \(n\). Let \(M\) be its maximum root multiplicity and set
\[
\delta=n-M.
\]
Choose once and for all, globally, a labelled witness \(w_k\) for every complementary index \(1\le k\le\delta\):
\[
f(w_k)=f^{[n-k]}(w_k)=0.
\]
Here \(f^{[j]}\) is the Hasse derivative. The word “globally” matters: the same algebraic number \(w_k\) is used when the configuration is embedded at different primes.

For the finite root/witness incidence problem, algebraization is legitimate: fix the multiplicities and witness-label assignment. The equations for the roots and selected witnesses, together with inverse variables imposing pairwise distinctness of the root labels, form a finite polynomial system over \(\mathbb Q\). A complex solution makes the ideal proper, so the weak Nullstellensatz gives an algebraic solution with the same multiplicity and witness incidence data. Thus, when studying an algebraic realization, we may work in a number field containing all root labels and all \(w_k\).

**Caveat:** this step preserves the incidence data, not the p-adic valuations or residue profiles of a particular transcendental complex solution. The incompatibility result below is therefore stated for an algebraic characteristic-zero CA polynomial whose two p-adic contractions have the specified profiles; it does not assert that every complex counterexample can be replaced by an algebraic one retaining any separately prescribed local profiles.

For an exact prime power \(q=p^{v_p(n)}\parallel n\), put \(m_p=n/q\). The marked Frobenius contraction theorem already established in this repository gives a monic nontrivial Hasse–Casas–Alvero quotient \(F_p\) of degree \(m_p\). After a \(p\)-adic normalization that sends a chosen maximum-multiplicity root \(\alpha\) to residue \(0\), the usual quotient theorem records
\[
\overline{w_{q\ell}}\in
Z(F_p)\cap Z(F_p^{[m_p-\ell]})
\quad
(1\le \ell\le \delta(F_p)).
\tag{1}
\]
In fact, the same marked identity holds in the larger range
\[
1\le\ell\le\left\lfloor\frac{\delta}{q}\right\rfloor.
\tag{2}
\]
This extension is immediate from the reduction proof, although for \(\ell>\delta(F_p)\) it is an extra marked coincidence rather than one of the witnesses needed to prove that \(F_p\) is Casas–Alvero.

Indeed, \(q\ell\le\delta\) ensures that the original selected witness \(w_{q\ell}\) exists. All roots and witnesses are integral in the normalized p-adic model. Since \(\bar f=F_p^q\), reduction of
\(f^{[n-q\ell]}(w_{q\ell})=0\), together with \(n-q\ell=q(m_p-\ell)\), gives
\[
0=(F_p^q)^{[q(m_p-\ell)]}(\bar w_{q\ell})
=\bigl(F_p^{[m_p-\ell]}(\bar w_{q\ell})\bigr)^q.
\]
Also \(F_p(\bar w_{q\ell})=0\), because \(f(w_{q\ell})=0\). Thus (2) follows. The index \(m_p-\ell\) is positive throughout this range because \(q\ge2\) and \(\delta\le n-1\).

The same selected algebraic witness \(w_k\) is used at every prime. The cross-prime argument below relies on (2), not merely on the narrower CA-witness range (1).
## 2. General light/heavy collision lemma

Let \(q=p^a\parallel n\) and \(q'=\ell^b\parallel n\) be exact powers of distinct primes. Write
\[
m_p=n/q,\qquad m_\ell=n/q'.
\]
Suppose \(k=qd_p=q'h\le\delta\), where \(d_p,h\ge1\). By the extended marked identity (2), both quotient derivative equations are inherited from the same original witness. Assume the corresponding marked quotient data satisfy:

1. \(F_p^{[m_p-d_p]}(0)\ne0\). Then the extended marked identity forces the \(p\)-adic residue of \(w_k-\alpha\) to be nonzero, so \(w_k\ne\alpha\).
2. \(Z(F_\ell^{[m_\ell-h]})=\{0\}\). Then the extended marked identity forces the \(\ell\)-adic residue of \(w_k-\alpha\) to be zero.
3. The \(\ell\)-adic residue block containing \(\alpha\) has total root multiplicity exactly \(M\).

These three conditions are incompatible.

**Proof.** Condition 1 gives \(w_k\ne\alpha\). By condition 2, the root label \(w_k\) belongs to the zero residue block at \(\ell\). But that block has total multiplicity \(M\), and already contains \(\alpha\) with multiplicity \(M\). Since every distinct root label has positive multiplicity, no other label can lie in this block. Thus \(w_k=\alpha\), a contradiction. \(\square\)

This argument does not compare unrelated witnesses: it uses the one globally fixed \(w_k\). It also does not require the two primes to share a residue embedding; equality or inequality of the algebraic root labels is an absolute statement.

### A convenient two-term sufficient condition

For a prime \(p\), consider a quotient of the form
\[
F_p(X)=X^{m_p-d_p}(X^{d_p}-c_p),
\qquad c_p\ne0,\quad m_p>2d_p.

\]
If
\[
\binom{m_p}{d_p}\equiv1\pmod p,

\]
then \(F_p\) is a nonmonomial Hasse–Casas–Alvero polynomial. Indeed, for derivative orders \(j<m_p-d_p\), both terms of \(F_p^{[j]}\) vanish at \(0\); at \(j=m_p-d_p\), the derivative is \(X^{d_p}-c_p\), which vanishes at every nonzero root of \(F_p\); and for \(j>m_p-d_p\), the lower monomial is killed and the derivative vanishes at \(0\). When \(p\nmid d_p\), the nonzero roots are distinct; this is not needed for the Hasse–Casas–Alvero verification. If \(p\mid d_p\), the nonzero factor is inseparable, but it still has a nonzero root shared with the critical derivative.

For this profile,
\[
F_p^{[m_p-d_p]}(0)=-c_p\ne0.

\]
At a second prime \(\ell\), suppose its quotient has the analogous form
\[
F_\ell(X)=X^{m_\ell-d_\ell}(X^{d_\ell}-c_\ell),
\quad c_\ell\ne0,\quad m_\ell>2d_\ell,

\]
with \(\binom{m_\ell}{d_\ell}\equiv1\pmod\ell\). If \(h<d_\ell\) and \(\binom{m_\ell}{h}\not\equiv0\pmod\ell\), then
\[
F_\ell^{[m_\ell-h]}(X)
=\binom{m_\ell}{h}X^h

\]
has the unique root \(0\). Finally, if \(d_\ell=\delta/q'\), then the zero block has mass
\[
q'(m_\ell-d_\ell)=n-q'd_\ell=n-\delta=M.

\]
Thus the two-term profile forms and their indicated binomial conditions, together with \(qd_p=q'h\le\delta\) and \(h<d_\ell\), trigger the collision lemma.

## 3. An exact infinite family of incompatible quotient profiles

Take any positive integer
\[
u\equiv1\pmod{36},
\]
and set
\[
n=78u,\qquad \delta=12,\qquad M=78u-12.
\]
Then \(2\parallel n\) and \(3\parallel n\). The two quotient degrees are
\[
m_2=39u,\qquad m_3=26u.
\]

Consider the following two proposed marked Frobenius quotients:
\[
F_2(X)=X^{39u-3}(X^3-1)
\quad\text{over }\overline{\mathbb F}_2,
\tag{8}
\]
\[
F_3(X)=X^{26u-4}(X^4-1)
\quad\text{over }\overline{\mathbb F}_3.
\tag{9}
\]
Both are genuine nonmonomial Hasse–Casas–Alvero polynomials.

To verify the critical binomial congruences, \(u\equiv1\pmod4\) gives
\[
m_2=39u\equiv3\pmod4.
\]
Lucas's theorem in base \(2\) therefore gives
\[
\binom{m_2}{3}\equiv1\pmod2.
\]
Likewise \(u\equiv1\pmod9\) gives \(m_3=26u\equiv8\pmod9\). Since \(8=(22)_3\), \(4=(11)_3\), and \(2=(02)_3\), Lucas's theorem in base \(3\) gives
\[
\binom{m_3}{4}\equiv
\binom21\binom21=1\pmod3,
\qquad
\binom{m_3}{2}\equiv
\binom20\binom22=1\pmod3.
\tag{10}
\]
Also \(2\nmid3\) and \(3\nmid4\), so the nonzero roots in (8) and (9) are distinct. The two-term criterion proves the full Hasse–Casas–Alvero property of both quotients, not just the two derivative identities used next.

The same original index
\[
k=2\cdot3=3\cdot2=6
\tag{11}
\]
is marked in both quotients.

- In characteristic \(2\), the critical derivative of (8) is
  \[
  F_2^{[39u-3]}(X)
  =\binom{39u}{3}X^3-1
  =X^3-1.
  \]
  It has no zero at \(0\). Hence the original witness \(w_6\) has nonzero residue relative to \(\alpha\) at \(2\), so \(w_6\ne\alpha\).

- In characteristic \(3\), the index \(h=2\) is below \(d_3=4\). By (10),
  \[
  F_3^{[26u-2]}(X)
  =\binom{26u}{2}X^2
  =X^2.
  \]
  Its only root is \(0\). Thus the same \(w_6\) lies in the zero residue block at \(3\).

But the mass of that zero block is exactly
\[
3(26u-4)=78u-12=M.
\]
It already contains the maximum-multiplicity root \(\alpha\), so it contains no other distinct root label. Therefore \(w_6=\alpha\), contradicting the characteristic-two requirement.

**Conclusion:** for every \(u\equiv1\pmod{36}\), the pair of quotient profiles (8)–(9) cannot arise as the two marked p-adic contractions of one algebraic characteristic-zero Casas–Alvero polynomial of degree \(78u\) and deficiency \(12\), with the same global witness choices.

At \(u=1\), this reads
\[
n=78,\quad M=66,\quad
F_2=X^{36}(X^3-1),\quad
F_3=X^{22}(X^4-1).
\]
The relevant binomial coefficients are
\[
\binom{39}{3}=9139\equiv1\pmod2,\quad
\binom{26}{4}=14950\equiv1\pmod3,\quad
\binom{26}{2}=325\equiv1\pmod3.
\]



## 4. A construction for every ordered pair of distinct primes

The preceding examples are instances of a more general arithmetic construction. Fix any two distinct primes \(p\) and \(r\). Choose an integer \(e>p\) whose base-\(r\) digit sum is exactly \(2\). Such an \(e\) always exists:
- if \(r\) is odd, take \(e=2r^j>p\);
- if \(r=2\), take \(e=2^j+1>p\) with \(j\ge1\).

Choose positive integers \(A,B\) with
\[
p^A>r,\qquad r^B>\max(p,2e).
\]
By the Chinese remainder theorem there are infinitely many positive integers \(t\) satisfying
\[
t\equiv1\pmod{p^A},\qquad
pt\equiv r^B-1\pmod{r^B}.
\tag{12}
\]
The moduli are coprime. These congruences imply \(p\nmid t\) and \(r\nmid t\), so for \(n=prt\) the exact prime powers are \(p\parallel n\) and \(r\parallel n\). Take \(t\) sufficiently large in this progression that \(rt>2r\) and \(pt>2e\). Put
\[
m_p=rt,\qquad m_r=pt,\qquad
\delta=re,\qquad M=n-\delta.
\]

The two quotient profiles are
\[
F_p(X)=X^{m_p-r}(X^r-1)\quad\text{over }\overline{\mathbb F}_p,
\]
\[
F_r(X)=X^{m_r-e}(X^e-1)\quad\text{over }\overline{\mathbb F}_r.
\tag{13}
\]
The first CRT congruence gives \(m_p\equiv r\pmod{p^A}\), hence Lucas gives
\[
\binom{m_p}{r}\equiv1\pmod p.
\]
For the second quotient, write \(e=\sum_{i=0}^{B-1}e_i r^i\). The second CRT congruence says that the lowest \(B\) base-\(r\) digits of \(m_r\) are all \(r-1\). Therefore
\[
\binom{m_r}{e}
\equiv\prod_i\binom{r-1}{e_i}
\equiv(-1)^{\sum_i e_i}
=1\pmod r.
\]
Also \(p<r^B\), so the same digit observation gives
\[
\binom{m_r}{p}\not\equiv0\pmod r.
\]
The two-term criterion applies to both polynomials in (13), including when \(X^e-1\) is inseparable.

Now use the common index \(k=pr\). In characteristic \(p\),
\[
F_p^{[m_p-r]}(X)=X^r-1,
\]
which has no zero at \(0\). In characteristic \(r\), since \(p<e\),
\[
F_r^{[m_r-p]}(X)=\binom{m_r}{p}X^p
\]
has the unique root \(0\). Finally, the \(r\)-adic zero block has mass
\[
r(m_r-e)=prt-re=n-\delta=M.
\]
The collision lemma applies.

Thus **for every ordered pair of distinct primes \((p,r)\), there are infinitely many degrees \(n=prt\) and a fixed deficiency \(\delta=re\) for which the displayed two individually valid Hasse–Casas–Alvero quotient profiles cannot coexist as the marked contractions of one algebraic characteristic-zero CA polynomial.** The congruence construction is uniform in the prime pair; it does not classify all possible quotient profiles of a hypothetical polynomial.


## 5. A smaller-deficiency family: deficiency nine

The same marker clash occurs at the smaller deficiency \(\delta=9\). Let
\[
t\equiv25\pmod{36},\qquad t\ge1,
\]
and put
\[
n=6t,\qquad \delta=9,\qquad M=6t-9.
\]
Then \(2\parallel n\) and \(3\parallel n\), with quotient degrees \(m_2=3t\) and \(m_3=2t\). Consider
\[
G_2(X)=X^{3t-3}(X^3-1)\quad\text{over }\overline{\mathbb F}_2,
\]
\[
G_3(X)=X^{2t-3}(X^3-1)\quad\text{over }\overline{\mathbb F}_3.
\]
The congruence \(t\equiv1\pmod4\) gives \(3t\equiv3\pmod4\), hence
\[
\binom{3t}{3}\equiv1\pmod2.
\]
Also \(t\equiv7\pmod9\), so \(2t\equiv5\pmod9\). Since \(5=(12)_3\), \(3=(10)_3\), and \(2=(02)_3\), Lucas gives
\[
\binom{2t}{3}\equiv\binom11\binom20=1\pmod3,\qquad
\binom{2t}{2}\equiv\binom10\binom22=1\pmod3.
\]
Both \(G_2,G_3\) are therefore genuine nonmonomial Hasse–Casas–Alvero quotients by the two-term criterion.

At the shared index \(k=6\):
\[
G_2^{[3t-3]}(X)=X^3-1
\]
has no zero at \(0\), while
\[
G_3^{[2t-2]}(X)=X^2
\]
has the unique root \(0\). Moreover, the \(3\)-adic zero-block mass is
\[
3(2t-3)=6t-9=M.
\]
The collision lemma therefore rules out this pair of profiles as marked p-adic contractions of one algebraic characteristic-zero CA polynomial for every \(t\equiv25\pmod{36}\).

The first instance is \(t=25\):
\[
n=150,\quad M=141,\quad
G_2=X^{72}(X^3-1),\quad G_3=X^{47}(X^3-1).
\]
Here
\[
\binom{75}{3}=67525\equiv1\pmod2,\quad
\binom{50}{3}=19600\equiv1\pmod3,\quad
\binom{50}{2}=1225\equiv1\pmod3.
\]
This is a second infinite family of *profile-pair* exclusions, now at deficiency \(9\); it is still conditional on those quotient profiles actually occurring.

## 6. What this proves—and what it does not

The collision criterion is genuinely root-count-independent: it does not assume a bound on the number of distinct roots and uses only one common globally selected derivative witness. The extension of marked Frobenius descent to every index \(q\ell\le\delta\) is what lets the two quotient derivative conditions refer to exactly the same \(w_k\), even when that index exceeds the contracted quotient's own deficiency.

The results do **not** exclude all characteristic-zero CA polynomials in the explicit degree families \(78u\) or \(6t\), or in the general \(n=prt\) families constructed for each ordered prime pair. A hypothetical algebraic polynomial could have other quotient profiles at the relevant primes, and the present argument does not force any of the displayed profiles. Moreover, the incidence-only algebraization above does not preserve an independently prescribed p-adic profile of a transcendental complex solution.

The next global task is precise: classify or constrain the simultaneous marked quotient profiles at two exact prime powers strongly enough that every possible profile pair either triggers the collision lemma or contradicts another exact lift equation. No such classification has been proved here. This note supplies a reusable criterion, a CRT construction for every ordered prime pair, and two explicit low-deficiency infinite families of profile-pair exclusions. It is not an unrestricted proof or counterexample.

No Lean theorem is claimed. The reduction depends on the p-adic marked-contraction input already recorded in frobenius_contraction_marked_witnesses.md; the new collision argument and the binomial arithmetic are elementary once that input is available.
