# Critical-witness binomial-ratio strengthening: the deficiency is at least twice every exact prime-power divisor

**Status (29 December 2026).** This is a root-count-independent characteristic-zero obstruction derived from the repository's Frobenius quotient / p-adic cluster theorem and the exact critical-witness identity in \`critical_witness_coefficient_lift.md\`. The new ingredient is a sharper valuation estimate for the coefficients just above the critical index. It rules out the entire near-critical interval \(q\leq\delta<2q\), including the previously exceptional congruence class \(n/q\equiv1\pmod p\).

No unrestricted Casas--Alvero proof is claimed. The p-adic cluster/quotient theorem on which the argument depends has not yet been assembled with this strengthening into one Lean theorem.

## Theorem

Let \(f\in\mathbb C[X]\) be a hypothetical nontrivial monic Casas--Alvero polynomial of degree \(n\). Let \(M\) be its maximum root multiplicity and
\[
\delta=n-M.
\]
For any prime \(p\mid n\), write its exact prime-power divisor as
\[
q=p^a\parallel n,\qquad n=qN,\qquad p\nmid N.
\]
Then
\[
\boxed{\delta\geq 2q.}\tag{1}
\]

This holds separately for every exact prime-power divisor \(q\) of \(n\), independently of the number of distinct roots.

A consequence is that every exact prime-power divisor of \(n\) is at most \(\delta/2\). In particular every prime factor of \(n\) is at most \(\delta/2\), and
\[
n\ \bigm|\ \prod_{p\leq \delta/2}p^{\lfloor\log_p(\delta/2)\rfloor}.
\tag{2}
\]
Thus, for each fixed deficiency \(\delta\), only finitely many degrees \(n\) are possible. This is a fixed-deficiency degree-finiteness statement, not a uniform bound on \(\delta\).

## Proof

The proof uses two results already recorded on the shared research branch:

1. The p-adic cluster/Frobenius quotient theorem in \`frobenius_cluster_witness_descent.md\`: after algebraizing the finite root/witness incidence system and choosing a place above \(p\), all roots and selected witnesses can be made integral with root diameter one; every residue-class multiplicity is divisible by \(q\); the quotient polynomial \(S\) of degree \(N\) is a nonmonomial Hasse--Casas--Alvero polynomial over the residue field; its deficiency \(\delta_p\) satisfies
   \[
   q\delta_p\leq\delta.
   \]
   Every original witness for the derivative of order \(n-q\) reduces to a common root of \(S\) and \(S^{[N-1]}\).

2. The binomial-normalized Hasse recurrence, which is also derived in \`critical_witness_coefficient_lift.md\`: after translating a maximum-multiplicity root to zero, all normalized coefficients \(b_i\) below are \(p\)-adically integral.

These dependencies are stated explicitly; no new conclusion about them is being smuggled into the calculation.

### 1. The only case to rule out

The existing quotient theorem gives \(\delta\geq q\), because \(S\) is nonmonomial and so has positive deficiency. If \(\delta\geq2q\), (1) already holds. Suppose for contradiction that
\[
q\leq\delta<2q.\tag{3}
\]
Then \(1\leq\delta_p\leq\lfloor\delta/q\rfloor=1\), so \(\delta_p=1\). After an affine change over the algebraically closed residue field, the quotient is
\[
S(X)=X^{N-1}(X-1).
\]
Its top proper Hasse derivative is
\[
S^{[N-1]}(X)=NX-1.
\]
Since \(p\nmid N\), its unique root is \(N^{-1}\). For this root to be a root of \(S\), it cannot be zero and must equal one. Consequently
\[
N\equiv1\pmod p.\tag{4}
\]
Moreover the unique common root of \(S\) and \(S^{[N-1]}\) is \(1\). The marked-witness descent therefore forces the residue of every original witness for \(f^{[n-q]}\), in particular a selected witness \(w=w_q\), to be \(1\).

The case \(N=2\) is impossible here: \(p\nmid N\), whereas (4) would require \(2\equiv1\pmod p\). Thus \(N\ge3\). Since \(\delta<2q\), the maximum multiplicity satisfies
\[
M=n-\delta>q(N-2)\ge q.
\]
The light residue class has total multiplicity \(q\), so it cannot contain a root of multiplicity \(M\). Hence a maximum-multiplicity root lies in the heavy class of weight \(q(N-1)\).

Use the p-adic two-cluster normalization with this maximum-multiplicity root translated to zero and the light residue class scaled to \(1\). The witness \(w\) is a \(p\)-adic unit. Every root, and hence every selected witness, is integral.

Put \(s=v_p(N-1)\). By (4), \(s\geq1\).

### 2. The exact critical-witness identity

Write
\[
f(X)=X^{n-\delta}Q(X),\qquad
Q(X)=\sum_{i=0}^{\delta}\binom ni b_iX^{\delta-i},\qquad b_0=1.
\tag{5}
\]
For each \(1\leq i\leq\delta\), choose a root witness \(w_i\) for \(f^{[n-i]}\). Dividing its Hasse equation by the nonzero characteristic-zero scalar \(\binom ni\) gives
\[
b_i=-\sum_{j=0}^{i-1}\binom ij b_jw_i^{\,i-j}.
\tag{6}
\]
The roots and witnesses are integral, so induction in (6) proves \(b_i\) is integral for all \(i\leq\delta\).

At the critical index \(q\), the selected witness \(w=w_q\) is a unit and satisfies both \(f(w)=0\) and \(f^{[n-q]}(w)=0\). From \(f(w)=w^{n-\delta}Q(w)=0\) we get
\[
0=\sum_{i=0}^{\delta}\binom ni b_iw^{\delta-i}.
\tag{7}
\]
The Hasse-derivative equation, using
\[
\binom ni\binom{n-i}{n-q}=\binom nq\binom qi,
\]
becomes
\[
0=\sum_{i=0}^{q}\binom qi b_iw^{q-i}.
\tag{8}
\]
Let \(C=\binom nq\). Multiply (8) by \(Cw^{\delta-q}\) and subtract it from (7). Using
\[
C\binom qi=\binom ni\binom{n-i}{q-i}
\]
for \(0\leq i\leq q\), and isolating the \(i=0\) and \(i=q\) terms, gives the exact identity
\[
\boxed{
(C-1)w^\delta
=
\sum_{i=1}^{q-1}
\binom ni\left(1-\binom{n-i}{q-i}\right)b_iw^{\delta-i}
+
\sum_{i=q+1}^{\delta}\binom ni b_iw^{\delta-i}.
}\tag{9}
\]
No term is omitted. The second sum is empty when \(\delta=q\).

### 3. Valuation of the left side

The integer \(C=\binom{qN}{q}\) is a \(p\)-adic unit, and
\[
\boxed{v_p(C-1)=s.}\tag{10}
\]
Indeed,
\[
C=N\prod_{h=1}^{q-1}\left(1+\frac{q(N-1)}h\right).
\tag{11}
\]
For \(1\leq h<q=p^a\), \(v_p(h)\leq a-1\). Each correction \(q(N-1)/h\) therefore has valuation at least \(s+1\). The product in (11) is \(1+\varepsilon\) with \(v_p(\varepsilon)\geq s+1\). Since \(p\nmid N\),
\[
C-1=(N-1)+N\varepsilon
\]
has valuation exactly \(s\). As \(w\) is a unit, the left side of (9) has valuation exactly \(s\).

### 4. The lower-index sum has still higher valuation

For \(1\leq i<q\), the identity
\[
i\binom ni=n\binom{n-1}{i-1}
\]
gives
\[
v_p\binom ni\geq a-v_p(i)\geq1.
\tag{12}
\]
Also
\[
\binom{n-i}{q-i}
=\binom{q(N-1)+(q-i)}{q-i}
=\prod_{h=1}^{q-i}\left(1+\frac{q(N-1)}h\right).
\tag{13}
\]
Every \(h\) in (13) is strictly less than \(q\), so every correction term has valuation at least \(s+1\). Hence
\[
v_p\left(1-\binom{n-i}{q-i}\right)\geq s+1.
\tag{14}
\]
Combining (12) and (14), and using integrality of \(b_i\) and \(w\), each term in the first sum of (9) has valuation at least \(s+2\).

### 5. The sharpened binomial-ratio estimate for the upper-index sum

This is the new step. Let \(1\leq r<q\). There is an exact binomial-ratio identity
\[
\boxed{
\binom{qN}{q+r}
=
\binom{qN}{q}\,
\frac{\binom{q(N-1)}r}{\binom{q+r}q}.
}\tag{15}
\]
To verify it, divide the left side by \(\binom{qN}{q}\) and cancel factorials:
\[
\frac{\binom{qN}{q+r}}{\binom{qN}{q}}
=\frac{q!\,(q(N-1))!}{(q+r)!\,(q(N-1)-r)!}
=\frac{\binom{q(N-1)}r}{\binom{q+r}q}.
\]

Both outside factors in (15) are \(p\)-adic units. The first is \(C\), a unit by (11). For the second, Lucas' theorem gives
\[
\binom{q+r}q\equiv1\pmod p
\qquad(0\leq r<q),
\tag{16}
\]
because \(q=p^a\) occupies the \(a\)-th base-\(p\) digit and \(r\) occupies only the lower \(a\) digits.

Finally,
\[
r\binom{q(N-1)}r
=q(N-1)\binom{q(N-1)-1}{r-1}.
\]
Since the last binomial coefficient is an integer,
\[
v_p\binom{q(N-1)}r
\geq a+s-v_p(r)
\geq s+1,
\tag{17}
\]
where the last inequality uses \(r<q=p^a\), hence \(v_p(r)\leq a-1\). Equations (15)--(17) prove the sharpened bound
\[
\boxed{
v_p\binom{n}{q+r}\geq s+1
\qquad(1\leq r<q).
}\tag{18}
\]
This is stronger by \(s\) than the earlier estimate that only used \(v_p(n)\) and discarded the factor \(N-1\).

Under the standing assumption \(\delta<2q\), every index in the second sum of (9) has the form \(i=q+r\) with \(1\leq r<q\). Thus (18), together with integrality of \(b_i\) and the unit property of \(w\), shows that every term in the second sum has valuation at least \(s+1\).

### 6. Contradiction

The right side of (9) is a sum of terms all having valuation at least \(s+1\). Its valuation is therefore at least \(s+1\). The left side has valuation exactly \(s\) by (10), a contradiction.

This excludes (3), proving
\[
\delta\geq2q.
\]
Since \(p\) was any prime divisor of \(n\), the inequality holds for every exact prime-power divisor \(q=p^{v_p(n)}\).

## Exact arithmetic audit

The companion script \`critical_witness_binomial_ratio_audit.py\` uses Python's arbitrary-precision integers and \`math.comb\`. It checks:

- the exact identity (15);
- the unit claims for \(\binom{qN}{q}\) and \(\binom{q+r}{q}\);
- the valuation equality (10);
- the lower-index estimates (12) and (14);
- the sharpened valuation estimate (18);
- the full algebraic identity (9) for deterministic random integer coefficient/witness substitutions.

The executed audit covered 7,006 values of \((p,a,N,r)\) for the ratio estimate and 7,006 lower-index values, using \(p\in\{2,3,5,7,11,13\}\), \(q\leq81\), and \(2\leq N\leq40\) with \(p\nmid N\). All exact assertions passed. This finite audit checks identities and estimates; the proof above establishes them uniformly.

No Lean theorem is claimed for this new valuation upgrade. The existing Lean files formalize parts of the Hasse/Frobenius algebra, but the number-field specialization, cluster normalization, and the valuation comparison in (9)--(18) have not yet been combined in Lean. No \`sorry\` or added axiom is used in the mathematical argument.

## Consequences and remaining unrestricted gap

For a hypothetical counterexample, every exact prime-power divisor \(q=p^{v_p(n)}\) must satisfy \(q\leq\delta/2\). Thus \(n\) is \(\lfloor\delta/2\rfloor\)-smooth and has only finitely many possible values at each fixed \(\delta\).

This is a genuine root-count-independent improvement: it excludes all near-critical prime-power deficiencies, including the \(N\equiv1\pmod p\) branch left open by the earlier first-quotient argument. It does **not** give an upper bound for \(\delta\) in terms of \(n\), nor does it bound the number of distinct roots uniformly. In particular it does not yet close the unbounded-root-count/tensor gap. The next global step is to combine the lower bound \(\delta\geq2q_{\max}\) (and the other prime-power constraints) with a root-count-independent upper bound or a stronger simultaneous marked-lift compatibility theorem.

**Unrestricted Casas--Alvero status: OPEN.** No characteristic-zero counterexample or unconditional proof is established by this note.
