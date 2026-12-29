# Symplectic matching formula for the mixed-block rank

**Status: proved exact identity and independently checked; this is a fixed-order obstruction, not a uniform exclusion.** All matrices are over \(\mathbb F_2\).

Let \(M=pq-4\) be the number of mixed crossings. List them in their first-lobe order as
\(a_0,\ldots,a_{M-1}\), and in their second-lobe order as
\(b_0,\ldots,b_{M-1}\). Define the two perfect matchings associated with the first order by
\[
\mathcal A_0=\{a_0a_1,a_2a_3,\ldots,a_{M-2}a_{M-1}\},\qquad
\mathcal A_1=\{a_1a_2,a_3a_4,\ldots,a_{M-1}a_0\},
\]
and analogously define \(\mathcal B_0,\mathcal B_1\) from the second order. For \(\alpha,\beta\in\{0,1\}\), let
\[
\kappa_{\alpha\beta}
=\#\pi_0(\mathcal A_\alpha\cup\mathcal B_\beta)
\]
be the number of connected components of the union multigraph. Each component is an alternating even cycle; a common matching edge is counted as a two-edge cycle.

## Theorem: exact rank identity

Let \(K_A,K_B\) be the order matrices from the mixed-block reduction:
\[
(K_A)_{cd}=
\begin{cases}
1&c\ne d\text{ and }a(c)<a(d),\\
a(c)\bmod2&c=d,\\
0&c\ne d\text{ and }a(c)>a(d),
\end{cases}
\]
and similarly for \(K_B\). Let \(J=\mathbf1\mathbf1^\top\) and
\[
L=J+K_A+K_B.
\]
Put \(F=L^2+L\). Then the induced operator \(\bar F\) on the symplectic quotient
\[
\mathcal W=\mathbf1^\perp/\langle\mathbf1\rangle
\]
has rank exactly
\[
\boxed{\operatorname{rank}(\bar F)
=M+2-(\kappa_{00}+\kappa_{01}+\kappa_{10}+\kappa_{11}).}
\tag{1}
\]

### Proof

Write \(V_0=\mathbf1^\perp\subseteq\mathbb F_2^M\). Since \(M\) is even, the standard dot product restricted to \(V_0\) has radical exactly \(\langle\mathbf1\rangle\). Therefore \(\mathcal W=V_0/\langle\mathbf1\rangle\) is symplectic of dimension \(M-2\).

For any total order matrix \(K\) above, direct entrywise calculation gives
\[
K^2=K,\qquad K+K^\top=J+I,\qquad K\mathbf1=\mathbf1,\qquad
\mathbf1^\top K=0.
\]
Thus \(K\) preserves \(V_0\) and \(\langle\mathbf1\rangle\), inducing an idempotent \(P\) on \(\mathcal W\). Its adjoint relative to the symplectic form is
\[
P^*=I+P,
\]
because \(K+K^\top=J+I\) and \(J\) vanishes on \(V_0\). Consequently \(\operatorname{im}P\) and \(\ker P=\operatorname{im}(I+P)\) are complementary Lagrangian subspaces.

For the order \(a_0,\ldots,a_{M-1}\), the class of
\(e_{a_{2i}}+e_{a_{2i+1}}\) is fixed by \(P\), while the class of
\(e_{a_{2i+1}}+e_{a_{2i+2}}\) is killed by \(P\), with indices cyclic. At the wrap pair \((a_{M-1},a_0)\), the image is \(\mathbf1\), which is zero in the quotient. The even matching vectors span \(\operatorname{im}P\); the shifted matching vectors span \(\ker P\). Each span has dimension \(M/2-1\), since the \(M/2\) disjoint pair vectors are independent in \(V_0\) and their total sum is \(\mathbf1\). The same descriptions hold for \(Q\), the operator induced by \(K_B\).

For any two perfect matchings \(\mathcal M,\mathcal N\), the intersection of their pair-vector spans in \(V_0\) has dimension equal to the number \(\kappa\) of components of \(\mathcal M\cup\mathcal N\): a vector in the intersection must be constant on each alternating cycle, and each cycle indicator belongs to both spans. Passing to \(\mathcal W\) quotients by the all-ones vector, so
\[
\dim(\operatorname{span}_{\mathcal W}(\mathcal M)
\cap\operatorname{span}_{\mathcal W}(\mathcal N))=\kappa-1.
\tag{2}
\]

Now choose a symplectic basis adapted to
\(\mathcal W=\operatorname{im}P\oplus\ker P\). In this basis
\[
P=\begin{pmatrix}I&0\\0&0\end{pmatrix},\qquad
Q=\begin{pmatrix}A&B\\C&D\end{pmatrix}.
\]
The relation \(Q^*=I+Q\) forces \(B=B^\top\) and \(C=C^\top\). Hence
\[
PQ+QP=\begin{pmatrix}0&B\\C&0\end{pmatrix},
\qquad
\operatorname{rank}(PQ+QP)=\operatorname{rank}B+\operatorname{rank}C.
\]
Moreover, \(\ker B\) is the direct sum of
\(\ker P\cap\operatorname{im}Q\) and
\(\ker P\cap\ker Q\): if \(y\in\ker P\) and \(PQy=0\), then
\(Qy\in\ker P\), and
\(y=Qy+(I+Q)y\) is precisely that decomposition. The converse is immediate. Therefore, using (2),
\[
\begin{aligned}
\operatorname{rank}B
&=\frac M2-1-
\bigl[(\kappa_{10}-1)+(\kappa_{11}-1)\bigr],\\
\operatorname{rank}C
&=\frac M2-1-
\bigl[(\kappa_{00}-1)+(\kappa_{01}-1)\bigr].
\end{aligned}
\]
Adding gives
\[
\operatorname{rank}(PQ+QP)=M+2-\sum_{\alpha,\beta}\kappa_{\alpha\beta}.
\]

Finally, the mixed-block formula is
\[
L^2+L=J+K_AK_B+K_BK_A.
\]
On \(V_0\), \(J\) vanishes, so the induced operator on \(\mathcal W\) is
\(PQ+QP\). This proves (1). \(\square\)

## Consequence: a fixed mixed-order rejection test

The full block idempotence equations require
\[
L^2+L=U^\top U+V^\top V.
\]
There are \(n_A=p(p-3)/2\) rows in \(U\) and
\(n_B=q(q-3)/2\) rows in \(V\), one for each self-crossing in the respective lobe. Rank cannot increase when restricting to \(V_0\) and passing to a quotient, so every full solution must satisfy
\[
\boxed{
M+2-\sum_{\alpha,\beta}\kappa_{\alpha\beta}
\le \operatorname{rank}(L^2+L)
\le \operatorname{rank}U+\operatorname{rank}V
\le n_A+n_B.
}
\tag{3}
\]
Thus, if the left-hand side is larger than \(n_A+n_B\), the mixed crossing orders alone are impossible, regardless of how the self-crossing orders are chosen. This is an exact pruning certificate for a mixed-order pair; it is not a uniform lower bound for all legal pairs.

## Reproducible audit

Run:
```sh
node mixed_symplectic_matching_rank.js
```

The dependency-free checker builds the induced operators explicitly and compares their GF(2) commutator rank against (1). Results on 29 December 2026:

- Exhaustive all-order-pair checks: 576 pairs for \(M=4\), and 518,400 pairs for \(M=6\).
- 1,500 deterministic random total-order pairs for \(M=8,10,12,16,32\).
- For each tested order, checks \(K^2=K\), \(K+K^\top=J+I\), the induced symplectic-adjoint identity, and that both projection ranks equal \((M-2)/2\).
- Random legal edge-block samples: for \((p,q)=(6,6)\), 499/500 rank tests reject; for \((6,8)\), 200/200; for \((6,10)\), 193/200; for \((8,8)\), 200/200.

These edge-block tests are deterministic samples, not exhaustive enumeration and not a theorem about all such orders. In particular the (C_6\vee C_6) sample also finds a legal mixed-order pair with quotient rank 17, below the 18 self-crossing coordinates. It passes this rank filter but is **not** a solution of the full block equations: no \(U,V\) or self-crossing orders have been supplied, and no planar realization is asserted.

## Matching-order caution

The shifted matching \(\mathcal B_1\) (and analogously \(\mathcal A_1\)) is not contained edge-by-edge in a single original-edge block. It pairs consecutive positions cyclically offset by one, so it includes a connector across each successive pair of even-length edge blocks. Only the unshifted matching \(\mathcal B_0\) lies wholly inside individual edge blocks. This is important when using the four matchings in any further block-order argument.
