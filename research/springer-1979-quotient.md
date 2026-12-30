# Springer's quotient question and dense commensurators

**Kourovka Notebook 19.79. Research note, revised 30 December 2026.** Sections 1–6 give a conditional affirmative answer. Section 7 gives an exact criterion in Lean. Sections 8–10 prove infinitude, the absence of finite quotients and unbounded denominators for individual trace differences. The [finite trace criterion](springer-1979-finite-pair.md) reduces the same question to two equations on a single pair in $G$. A [separate growth argument](springer-1979-growth.md) addresses a further class of possible counterexamples. The [denominator estimate](springer-1979-denominators.md) treats small positive integral growth. No unconditional solution to 19.79 is claimed.

Write $S=\mathrm{SL}_2(\mathbb Q)$ and $S_v=\mathrm{SL}_2(\mathbb Q_v)$, with $\mathbb Q_\infty=\mathbb R$. A subgroup $D$ **commensurates** $\Gamma$ if for every $d\in D$ the group $\Gamma\cap d\Gamma d^{-1}$ has finite index in both groups. A lattice is a discrete subgroup of finite covolume.

**Reduction.** Suppose that a group $G$ has exactly one isomorphism class of irreducible complex representations in each positive finite dimension. If $G$ has no quotient isomorphic to $S$, then at some place $v$ there is a subgroup $\Gamma\le S$ with all the following properties.

* In $S_v$ it is discrete, Zariski dense, infinitely generated and of infinite covolume.
* Its commensurator in $S_v$ contains a rational subgroup $H$ dense in $S_v$ and in $\mathrm{SL}_2(\mathbb R)$, with no nontrivial finite quotient.
* If $v=\infty$ one can take $\Gamma=H\cap\mathrm{SL}_2(\mathbb Z)$. Otherwise one can take $\Gamma=H\cap\mathrm{SL}_2(\mathbb Z[1/m])$ for an integer $m$ divisible by the prime $v$.

Thus the rank-one cases of the Greenberg–Shalom hypothesis for these rational subgroups would suffice for an affirmative answer. The reduction does not require the hypothesis to hold in products, or in higher rank. It also does not use the recent preprint on two-parabolic groups.

## 1. The rational image

Let $\rho$ be the irreducible two-dimensional representation. The only one-dimensional representation is trivial. Since a nonzero abelian group has a nontrivial character into $\mathbb C^\times$ (extend a character of a nonzero cyclic subgroup by divisibility), $G$ is perfect. In particular $\det\rho=1$. Applying any field automorphism of $\mathbb C$ to the matrices preserves irreducibility. Uniqueness fixes every trace under every such automorphism, so all the traces belong to $\mathbb Q$.

The image is infinite. Otherwise each trace is a rational algebraic integer of absolute value at most two. The possible element orders are $1,2,3,4,6$, by diagonalizing a finite-order determinant-one matrix. Cauchy's theorem and Burnside's two-prime theorem would make the image solvable, contrary to perfectness and irreducibility. An infinite proper algebraic subgroup of $\mathrm{SL}_2(\mathbb C)$ is solvable, as is seen by taking the normalizer of its positive-dimensional connected component (a torus, a unipotent group or a Borel). Hence the image is Zariski dense.

Every $\operatorname{Sym}^j\rho$ is irreducible by density and has dimension $j+1$. For $j>0$ its image is infinite. Uniqueness in all dimensions now excludes every nontrivial finite quotient of $G$, since such a quotient has a nontrivial irreducible complex representation.

Here is the descent to $\mathbb Q$. Choose four image matrices $X_i$ forming a complex basis of $M_2(\mathbb C)$, possible by density. Their trace Gram matrix $(\operatorname{tr}(X_iX_j))$ is rational and invertible. Pairing any image matrix with this basis shows that its coordinates are rational. Consequently the rational span is a four-dimensional central simple algebra $A$ over $\mathbb Q$, since after scalar extension it is $M_2(\mathbb C)$. The image lies in its reduced norm-one group.

If $A$ ramified at a finite prime $p$, the local norm-one group would be compact. Indeed the reduced norm form of a division algebra is anisotropic, so on the compact unit sphere its absolute value has a positive minimum. This bounds the norm-one set. A compact $p$-adic matrix group preserves a lattice and is residually finite by reduction modulo powers of $p$. This contradicts the absence of finite quotients. Quaternion reciprocity gives an even number of ramified places, leaving none. The classification of rational quaternion algebras therefore gives $A\simeq M_2(\mathbb Q)$. After an invertible complex change of basis we may take

$$
H=\rho(G)\le S .
$$

This change of basis exists since every complex algebra automorphism of $M_2(\mathbb C)$ is inner.

## 2. The target is exactly surjectivity of this image

If $\varphi:G\twoheadrightarrow S$ exists, its natural complex representation is irreducible, so it has the same trace as $\rho$ on every element. Equality of these traces gives a rational linear operator $F$ taking $\varphi(g)$ to $\rho(g)$ for all $g$. Indeed a basis of four elements of $\varphi(G)$ has a nonsingular trace Gram matrix. Their corresponding $\rho$-matrices have the same Gram matrix and give a basis. Pairings with these bases determine the coordinates of every other group element.

The operator $F$ preserves products by bilinearity and preserves trace, hence determinant by $2\det X=(\operatorname{tr} X)^2-\operatorname{tr}(X^2)$. It maps $S$ onto $S$. Thus $H=S$. The converse follows from the first isomorphism theorem. In particular, a proper $H$ would itself be a counterexample, since its irreducibles pull back along $G\twoheadrightarrow H$ and its symmetric powers give existence in all dimensions.

## 3. A finite obstruction to virtually free approximations

There is an element $h\in H$ with $|t|>2$, where $t=\operatorname{tr}h$. Otherwise the pairings with the four basis matrices in Section 1 would bound every matrix entry. Then the compact closure of $H$ in $\mathrm{SL}_2(\mathbb R)$ would preserve a positive definite inner product by averaging and be conjugate into $\mathrm{SO}(2)$.

There exists a finitely generated subgroup $K\le H$ containing $h$ such that

$$
\operatorname{tr}\sigma(h)\in\{2,t\}
\qquad\text{for every }\sigma:K\to\mathrm{SL}_2(\mathbb C).
$$

First, this holds for $H$. An irreducible representation pulls back to $\rho$ up to equivalence, and a reducible one has trivial diagonal characters. For passage to $K$, take matrix variables $X_g$ for $g\in H$, impose the determinant-one and multiplication equations and adjoin one more variable $z$ subject to

$$
z(\operatorname{tr}X_h-2)(\operatorname{tr}X_h-t)=1 .
$$

These are countably many polynomial equations over $\mathbb Q$. If each finite subset had a complex solution, the generated ideal would be proper. Quotienting by a maximal ideal yields a countable characteristic-zero field, which embeds in $\mathbb C$ by choosing a transcendence basis. This would give a forbidden representation of $H$. A finite inconsistent subsystem therefore exists. Use its finitely many indices and $h$ as generators of $K$.

**This $K$ is not virtually free.** A finitely generated virtually free group is the fundamental group of a finite graph of finite groups. Any representation of such a group into $\mathrm{SL}_2(\mathbb C)$ can be deformed to a unitary representation. For clarity, work with the path groupoid, using identity transports on a spanning tree initially. Choose bases of determinant one at each vertex in which its finite group acts unitarily, by averaging inner products. Each directed edge has a determinant-one transport $A$ intertwining two unitary actions of the edge group. In the polar decomposition $A=UP$, $A^*A$ commutes with the source action, hence so does $P$. The transports $UP^s$ for $s$ decreasing from one to zero still intertwine. Use inverse transports for reversed edges. This gives representations on loops based at one vertex throughout, since it preserves the defining edge relations. At the start the original representation is recovered up to conjugacy, and at the end every loop acts unitarily.

Applied to the inclusion of $K$, the trace of $h$ would move continuously in $\{2,t\}$ from $t$ to a value in $[-2,2]$, which is impossible.

## 4. Local density

The group $H$ cannot be finitely generated. A finite generating set would place it in $\mathrm{SL}_2(\mathbb Z[1/m])$ for some $m$, where reduction at suitable primes separates any nonidentity matrix from the identity. Also $H$ is unbounded at every finite prime, since a bounded subgroup has compact closure and is residually finite there.

The image of $K$ is nondiscrete in each $S_p$. Otherwise it acts on the Bruhat–Tits tree with finite vertex stabilizers. A torsion-free subgroup of finite index then acts freely and is free. The action preserves vertex types, so there are no inversions. To see that such a subgroup exists, reduce a finite generating set at a prime $\ell\ge5$ avoiding the denominators. A torsion element in the kernel must have trace $2$ by the list of rational torsion traces, and is the identity.

If $H$ were discrete in $S_\infty$, a torsion-free subgroup of finite index in $K$ would be a surface group. Its quotient surface must be compact since the fundamental group of a noncompact surface is free. But a discrete overgroup of a cocompact lattice has finite index over that lattice. This would make $H$ finitely generated.

For each place the Lie algebra of the closure of $H$ is thus nonzero by the closed subgroup theorem. It is invariant under $\operatorname{Ad}H$. Zariski density over each local field follows from rationality and complex Zariski density, by scalar extension of the linear constraints on coefficients of polynomials of each fixed degree. Hence the Lie algebra is a nonzero ideal of $\mathfrak{sl}_2$, so the closure is open. Over $\mathbb R$ connectedness finishes the argument.

Over $\mathbb Q_p$ the closure contains a principal congruence subgroup $K_p(a)$, normal in $\mathrm{SL}_2(\mathbb Z_p)$. Its unbounded elements admit Cartan decompositions $k_1\operatorname{diag}(p^n,p^{-n})k_2$ for arbitrarily large $n$. Conjugating $K_p(a)$ by these elements and passing to a convergent subsequence of the left compact factors shows that the closure contains a conjugate of the whole lower unipotent group. In this basis it still contains $K_p(a)$, hence an upper unipotent with a nonzero parameter. These generate $S_p$ by elementary elimination. This proves local density.

## 5. A single discrete group with a dense commensurator

For a finite set of primes $T$ write

$$
\Gamma_T=H\cap\mathrm{SL}_2(\mathbb Z[1/p:p\in T]).
$$

Choose $T$ minimal by inclusion with $\Gamma_T$ infinite. Such a set exists by taking the denominators of $h$. Every rational determinant-one matrix commensurates the ambient localized integral group. Indeed clearing the denominators of the matrix and its inverse shows that conjugation takes a sufficiently deep principal congruence subgroup into the localized integral group, and the same holds in the other direction. Intersecting with $H$ shows that $H$ commensurates $\Gamma_T$.

The identity component of the complex Zariski closure of $\Gamma_T$ is normalized by $H$, since finite-index subgroups have the same identity component of their Zariski closures. The component has positive dimension. Simplicity of the Lie algebra and density of $H$ give Zariski density of $\Gamma_T$.

**Case A.** If $T$ is empty, $\Gamma_T$ is discrete in $S_\infty$. If it were a lattice, it would have finite index in $\mathrm{SL}_2(\mathbb Z)$. Here is a proof that this forces $H=S$.

Write $U(x)$ and $L(x)$ for the upper and lower elementary shears. For some integer $m>0$ we have $U(m\mathbb Z),L(m\mathbb Z)\subset H$. In the finite adelic group the closure $C$ of $H$ therefore contains the one-place subgroups $U(m\mathbb Z_p),L(m\mathbb Z_p)$ supported at each $p$, by the Chinese remainder theorem. The closed group $C\cap S_p$, with $S_p$ supported at $p$, is normalized by the dense projection of $H$ to $S_p$. Hence it is normal in $S_p$. Conjugating those shears by diagonal matrices gives all parameters in $\mathbb Q_p$, so $C$ contains every one-place group. Finite-support elements are dense in the restricted product. Thus $C$ is the entire finite adelic group.

It follows that every $x\in S$ lies in $H\,\mathrm{SL}_2(\mathbb Z)$, by intersecting $H$ with the open coset $x\prod_p\mathrm{SL}_2(\mathbb Z_p)$. Thus $[S:H]=[\mathrm{SL}_2(\mathbb Z):\Gamma_T]$ is finite. But $S$ has no nontrivial finite quotient because the generating shear groups are divisible abelian. The coset action forces $H=S$.

If $H$ is proper, $\Gamma_T$ therefore has infinite covolume. Its limit set is nonempty and closed. Passing to finite index leaves the limit set unchanged, so the dense commensurator preserves it. The limit set is therefore the whole circle. A finitely generated Fuchsian group of the first kind has finite area. Thus $\Gamma_T$ is infinitely generated.

**Case B.** If $T$ is nonempty, choose any $p\in T$. Then

$$
\Gamma_T\cap\mathrm{SL}_2(\mathbb Z_p)=\Gamma_{T\setminus\{p\}}
$$

is finite. Hence $\Gamma_T$ is discrete in $S_p$. It cannot be a lattice there. Otherwise apply Theorem C of Bader, Furman and Shaker with the dense commensurating group $H$ and its real projective action on the circle. The action of $\Gamma_T$ is non-elementary. In fact the real closure is noncompact and has no invariant finite subset by Zariski density, and an invariant probability would concentrate on at most two points by taking a sequence of unbounded matrices normalized to a rank-one limit. The group $S_p$ has no infinite discrete quotient by simplicity of its nondiscrete projective quotient. The theorem would give a continuous epimorphism $S_p\to\mathrm{PSL}_2(\mathbb R)$. This is impossible. A sufficiently small open subgroup would map trivially since real Lie groups have no small subgroups, giving an infinite discrete quotient.

Finally the minimal invariant subtree of $\Gamma_T$ is the whole Bruhat–Tits tree. It is the convex hull of the axes of the hyperbolic elements, unchanged under passage to finite index and therefore invariant under the dense commensurator. A finitely generated group with this minimal subtree would act cocompactly, since the translates of the finitely many segments joining a vertex to its generator translates form a connected invariant subtree. This contradicts infinite covolume.

This proves the reduction in both cases.

## 6. The unipotent test and the outstanding problem

Independently, Theorem 1.2 of Wang's December 2026 preprint gives a short test if one accepts that result. A real-dense rational subgroup with a nonidentity unipotent is rationally conjugate to a congruence subgroup over a localization of $\mathbb Z$. The inverted primes are precisely the unbounded ones. For $H$ these are all primes. Over $\mathbb Q$ the congruence condition is vacuous, so $H=S$. Conversely $S$ contains nonidentity unipotents. In determinant one and dimension two the condition is precisely the existence of $g$ with $\rho(g)\ne I$ and $\operatorname{tr}\rho(g)=2$.

The missing step is to force such an element, or rule out both cases of Section 5 by some other method. Dense projections do not themselves give membership in a specified conjugacy class. Neither the general commensurator hypothesis nor a solution of 19.79 is proved here.

## 7. A conjugacy criterion without rational descent as an input

Let $\rho:G\to\mathrm{GL}_2(\mathbb C)$ be any irreducible representation and let $J=\rho(G)$. Under the representation hypothesis, the following are equivalent.

1. $G$ has a quotient isomorphic to $\mathrm{SL}_2(\mathbb Q)$.
2. There is a single $X\ne I$ in $J$ such that, for every integer $n>0$, some $B_n\in J$ satisfies
   $$B_nX=X^{n^2}B_n.$$

This equivalence uses only degrees one and two. It is proved in Lean as `quotient_iff_square_powers`. The following proof does not use the results on commensurators or the two-parabolic theorem.

**Proof.** A quotient gives an irreducible two-dimensional complex representation by the standard inclusion. Uniqueness identifies this with $\rho$ up to change of basis. In the quotient use $X=U(1)$ and $B_n=\operatorname{diag}(n,1/n)$.

Conversely, all determinants are one by uniqueness in dimension one. Put $t=\operatorname{tr}X$. The relation for $n=2$ gives
$$
0=\operatorname{tr}(X^4)-t=(t-2)(t+1)(t^2+t-1).
$$
If $t=-1$, Cayley–Hamilton gives $X^2+X+I=0$. If $t^2+t-1=0$, it gives $X^4+X^3+X^2+X+I=0$. Thus either exception implies $X^{15}=I$. The relation for $n=15$ would conjugate $X$ to $I$. We conclude $t=2$.

Choose a nonzero column $v$ of $X-I$. Since $(X-I)^2=0$, we have $Xv=v$. By irreducibility some $A\in J$ has $Av$ independent of $v$. In the basis $(v,Av)$ we have $X=U(c)$ with $c\ne0$ and $A$ has first column $(0,1)^t$. All traces are rational by uniqueness and the fixed-field argument in Section 1. Here that suffices for descent. For $Y\in J$, using row and column indices $1,2$,
$$
c=\operatorname{tr}(XA)-\operatorname{tr}(A),\qquad
Y_{21}=\frac{\operatorname{tr}(XY)-\operatorname{tr}(Y)}c,\qquad
Y_{22}=(YA)_{21}.
$$
Now $Y_{11}=\operatorname{tr}(Y)-Y_{22}$ and $Y_{12}=(YA)_{11}$. In particular every matrix in this basis is rational. This argument works for any single nonidentity trace-two element, even before the rescaling relations are used.

The identity $B_nU(c)=U(n^2c)B_n$ forces $(B_n)_{21}=0$ and $(B_n)_{11}=n^2(B_n)_{22}$. Hence $B_n^{-1}U(c)B_n=U(c/n^2)$. If $x/c=m/n$ with $m\in\mathbb Z$ and $n>0$, the $(mn)$-th power gives $U(x)$. All upper shears together with $A$ generate $S$ by the elementary calculation in the Lean file. Taking the kernel gives the required normal subgroup. $\square$

It remains to derive condition 2 from the representation hypothesis. Even though two tests suffice to force trace two, the elementary proof of surjectivity uses the other tests to fill the rational root group.

## 8. A trace with even denominator using only degrees one and two

The proof of infinitude in Section 1 can be replaced by an argument that gives more information. For **every** irreducible two-dimensional representation, some element $g$ has rational trace $q$ with $|q|_2>1$. Furthermore the traces of $g^{2^n}$, $n\ge0$, are pairwise distinct. This part does not use the classification of finite linear groups, quaternion algebras, or the higher symmetric powers.

Write $T(g)=\operatorname{tr}\rho(g)$. Perfectness and rationality were established in Section 1. The trace is cyclic, $T(1)=2$ and Cayley–Hamilton gives
$$
T(xy)+T(x^{-1}y)=T(x)T(y).
\tag{1}
$$
These identities give $T(x^{-1})=T(x)$ and
$$
T([x,y])=r^2+s^2+u^2-rsu-2,\qquad
r=T(x),\quad s=T(y),\quad u=T(xy).
\tag{2}
$$
Indeed, $T([x,y])+T(yxxy)=u^2$, $T(yxxy)+T(xx)=sT(xxy)$, $T(xxy)=ru-s$ and $T(xx)=r^2-2$.

Suppose all traces are 2-adically integral and write $t$ for their reduction to $\mathbb F_2$. First we show that $t$ vanishes.

Suppose $t(a)=1$ and $t(b)=t(ab)=0$. Then for every $x$ we have
$$
t(abxb^{-1})=t(b^{-1}abx)=t(babx)=t(a^{-1}x)=t(ax)+t(x).
\tag{3}
$$
The middle equalities use (1) with first arguments $b$ and $ba$ respectively. Put $f(g)=t([a,g])$. By (2), $f(g)=1$ precisely when $t(g)=t(ag)=0$. Also (3) with $x=ga^{-1}g^{-1}$ gives $f(bg)=f(g)+1$. Thus
$$
t(agxg^{-1})=t(ax)+f(g)t(x)
$$
for every $g$. For $f(g)=1$ this follows from (3) with $g$ in place of $b$. For $f(g)=0$ apply (3) with $bg$ and then with $b$. It follows that conjugations by $g,h$ commute in their effect on the function $x\mapsto t(ax)$, since they just add multiples of the invariant function $t(x)$. So every commutator fixes this function. The stabilizer is a subgroup and $G$ is perfect, contradicting (3) at $x=a$.

Consequently $N=\{x:t(x)=0\}$ is a subgroup. It contains $1$, is closed under inverses, and if $x,y\in N$ and $t(xy)=1$ the forbidden pair would be $a=xy,b=y^{-1}$. In (2) it is impossible that exactly one of $r,s,u$ is nonzero modulo two, since the other two elements belong to $N$. In all other cases the right side is zero modulo two. Therefore $N$ contains all commutators, proving $N=G$.

Now suppose $T(x)\equiv2\bmod 2^m$ in $\mathbb Z_2$ for every $x\in G$, starting at $m=1$. By (1),
$$
T(x^2 y)-T(y)=T(x)(T(xy)-2)+2(T(x)-T(y))\equiv0\bmod 2^{m+1}.
$$
The subgroup of left translations preserving the trace modulo $2^{m+1}$ contains all squares. Since $[x,y]=x^2(x^{-1}y)^2(y^{-1})^2$, it contains all of $G$. Evaluation at $1$ gives the induction step. Thus $T$ is identically two. Irreducibility excludes this, since a nonidentity element and the matrix $A$ of Section 7 would have $0\ne c=T(XA)-T(A)=0$.

Finally, $T(g^2)=T(g)^2-2$ squares the 2-adic norm whenever that norm exceeds one. The sequence of norms is strictly increasing, as claimed.

## 9. Excluding finite quotients before finding a unipotent

**Unconditional under the original hypothesis.** The interpolation argument below uses the element from Section 8. In particular it can be applied while searching for the pair in the [finite criterion](springer-1979-finite-pair.md).

Choose $x$ with $\chi(x^{2^k})$ pairwise distinct. Then $\chi(x)^2\ne4$, since otherwise both $\chi(x^2)$ and $\chi(x^4)$ would be two. After diagonalizing $\rho(x)$ we have
$$
\tau(x^{2^k})=\operatorname{diag}(r_k b_k,b_k),\qquad b_k\ne0.
$$
The ratios $r_k$ are distinct because $\chi(x^{2^{k+1}})=r_k+r_k^{-1}$. This constructs the data in `Powers.samples`.

Some $\tau(c)$ has both entries of the second column nonzero. Otherwise irreducibility gives an element taking the second coordinate line to the first, and the orbit of the second line is exactly those two lines. The action on them contradicts perfectness. Some $\tau(a)$ also has both bottom entries nonzero. If $\tau(c)_{21}=0$, choose $\tau(b)$ with nonzero lower left entry. Either $\tau(b)$ works or $\tau(bc)$ works since $\tau(b)_{22}=0$ in the latter case.

Use $V_n(X,Y)=(X^iY^{n-i})_{i=0}^n$ and the representation $P_n$ defined by substitution in the finite criterion. In these coordinates $P_n(\tau(x^{2^k}))$ has diagonal entries $b_k^n r_k^i$. For any column $v$ and row $w$ we therefore have
$$
\bigl(\forall k,\ wP_n(\tau(x^{2^k}))v=0\bigr)
\quad\Longrightarrow\quad
w_i v_i=0\ \text{for every }i.
$$
Indeed the polynomial with coefficients $w_i v_i$ vanishes at $n+1$ distinct ratios. Applying this to the zeroth row of $P_n(\tau(a))$, whose entries are all nonzero by the binomial formula, shows that the orbit of any nonzero $v$ contains a vector $v'$ with $v'_0\ne0$.

If $w$ annihilates this orbit, so does $wP_n(\tau(g))$ for every $g$. The preceding interpolation with $v'$ gives $wP_n(\tau(g))e_0=0$ for all $g$. As $e_0=V_n(0,1)$, the coordinates of $P_n(\tau(c))e_0$ are all nonzero. Interpolating once more gives $w=0$. This proves irreducibility. For $n>0$ the ratio of the entries in positions $1,0$ on each diagonal sample recovers $r_k$, so the image is infinite.

By uniqueness the only finite-image irreducible representation is trivial. Right translation on functions on the image modulo constants now rules out any nontrivial homomorphism to a finite group, as described in the finite criterion. The resulting theorem `Springer.no_finite_images` takes only the representation hypothesis, the map to a finite monoid, and an element to evaluate. Its proof requires neither integral generators nor a rational matrix realization.

## 10. Unboundedness at every prime for each fixed trace difference

Let $\rho$ be any irreducible representation of degree two, with character $\chi$. For **each** $u$ with $\rho(u)\ne I$, each prime $p$, and each positive integer $m$, there exists $a\in G$ with
$$
\left|m(\chi(ua)-\chi(a))\right|_p>1 .
$$
The same assertion holds for $\chi(a)$ in place of the difference. In particular, taking $m=p^k$ forces the reduced denominator to contain $p^{k+1}$. This includes the prime $5$ without any assumption about a rational matrix realization or a unipotent.

**Finite reduction of the rows.** Suppose $W\subseteq\mathbb C^Y$ is finite dimensional, for an arbitrary set $Y$. Reduce all rational-valued $p$-integral functions in $W$ modulo $p$. There are only finitely many different reduced functions. To prove this, induct on the dimension. If there is a nonzero reduction $v$, fix a lift $r$ and an $a$ with $v(a)\ne0$. For any other reduction $u$ with lift $s$, the function $r(a)s-s(a)r$ belongs to $W\cap\ker(\operatorname{ev}_a)$, which has smaller dimension. Its reduction, together with $u(a)$, determines $u$ by division by $v(a)$.

**Constant functions.** Suppose $f:G\to\mathbb Q$ is $p$-integral, $f(1)=0$ and all functions $y\mapsto f(xy)$ belong to such a $W$. Their reductions form a finite set on which $G$ acts by translating the argument. Section 9 makes this action trivial, so $f$ is zero modulo $p$. Now divide $f$ by $p$ and repeat, keeping the same $W$. Hence $f=0$.

Apply this to $f(g)=m(r(g)-r(1))$ with $r(g)=\operatorname{tr}(M\rho(g))$, assuming $mr$ is $p$-integral. The translates belong to the complex vector space of functions $y\mapsto\operatorname{tr}(B\rho(y))+c$, of dimension at most five. It follows that $r$ is constant. The choice $M=I$ contradicts Section 8. With $M=\rho(u)-I$, evaluating the constant at $1$ and $u^{-1}$ gives $\chi(u)-2=2-\chi(u)$, so $\chi(u)=2$. Then the basis construction of Section 7 gives a nonzero trace difference, again a contradiction.

**What this says about the requested pair.** For fixed $u$ as above, integer linear combinations of the differences attain every rational number. Indeed fix one nonzero value $a/b$ in lowest terms. Given $N>0$, choose finitely many differences whose reduced denominators have least common multiple $D$ divisible by $|a|N$ and by $b$, including the original value. On putting them over $D$, their numerators have gcd $d$ coprime to $D$ because each maximal prime power in $D$ is attained by a reduced fraction. Also $d\mid aD/b$, hence $d\mid a$. Thus $d=1$ and Bézout yields $1/D$, and then $1/N$.

This last linear combination takes place in the additive group of rationals. It provides no word in $G$ with the specified trace difference. In particular it leaves two exact membership conditions in the finite test. One needs a nonidentity image element of trace two and a **single** group element giving the difference one for that element.

## 11. Why additive generation cannot be substituted for a single element

Here is an explicit test of the inference from Section 10 to the finite pair. There is a subgroup $F\le \mathrm{SL}_2(\mathbb Q)$ which contains $U(1)$, has Zariski-dense integral intersection, and is dense in $\mathrm{SL}_2(\mathbb Q_p)$ at each finite prime. For every $X\in F\setminus\{I\}$ the differences $\operatorname{tr}((X-I)Y)$ for $Y\in F$ generate $\mathbb Q$ additively. Yet $F$ has **no** pair in its inclusion representation. This is a test of a proposed implication only. The group is free, has nontrivial finite quotients and is real discrete, so it fails the representation hypothesis.

Use the action on the real projective line by fractional linear transformations. Put $B=[0,1/4]$. Take $U=U(1)$ and
$$
A=U(1/8)L(64)U(-1/8)=\begin{pmatrix}9&-1\\64&-7\end{pmatrix}.
$$
Every nonzero power $A^m$ sends the complement of $I_0=[1/16,3/16]$ into its interior. Indeed
$$
|A^m(x)-1/8|=\left|64m+\frac1{x-1/8}\right|^{-1}\le 1/48
$$
on that complement, including infinity by a limit.

For each prime $p$ choose two disjoint closed intervals $I_p^+,I_p^-$ of positive length with rational endpoints inside $(0,1/16)$, all intervals disjoint across all primes. Choose a rational projective transformation $P_p$ taking infinity and zero to their respective midpoints. Let
$$
D_p=P_p\,\operatorname{diag}(p^{k_p},p^{-k_p})\,P_p^{-1}.
$$
Take $k_p$ large enough that $D_p$ sends the complement of $I_p^-$ into the interior of $I_p^+$ and $D_p^{-1}$ does the reverse with the signs exchanged. Such an integer exists by uniform convergence away from the repelling fixed point, or by using the dilation $x\mapsto p^{2k_p}x$ in the chosen coordinates. The same inclusions hold for all positive powers in either direction.

Let $F$ be generated by $U,A$ and the $D_p$. Any reduced word which uses a generator other than $U$ can be written as $U^m V U^n$ with $V$ starting and ending in powers of the other generators. Both $V$ and $V^{-1}$ send the complement of $B$ into $B$. In fact each nonzero translation between blocks moves $B$ disjointly off itself, and successive distinct nontranslation generators have disjoint intervals. Thus no reduced word is the identity, by applying it to infinity when it has a nontranslation block, and directly for a pure translation. This proves freeness.

Write $c=V_{21}$. Both $V(\infty)$ and $V^{-1}(\infty)$ are in $B$, so $c\ne0$. Put $x=V^{-1}(\infty)+1/2$. It lies outside $B$, whence
$$
\frac{2}{|c|^2}=|V(x)-V(\infty)|\le 1/4 .
$$
Left and right translation preserve the lower left entry. Thus every nonzero lower left entry in $F$ has absolute value at least $\sqrt 8$. This proves real discreteness and excludes $\operatorname{tr}((U-I)Y)=1$. No other choice of first argument gives a pair either. The basis computation of the [finite test](springer-1979-finite-pair.md) would exhibit an element of order four in $F$, contradicting freeness. That computation for two determinant-one matrices needs just the two trace equations.

The two integral generators $U,A$ give opposite nontrivial shears after rational conjugation by $U(-1/8)$, so the integral intersection is Zariski dense. At each $p$ their closure in this basis contains $U(\mathbb Z_p)$ and $L(64\mathbb Z_p)$. These contain a neighborhood of the identity in the group they generate, by elimination and
$$
\operatorname{diag}(t,t^{-1})
 = U(1)L(t-1)U(-1/t)L(-t(t-1))
$$
for units $t$ sufficiently close to one. This gives an open subgroup. Powers of $D_p$ are unbounded at $p$, so the compact-factor argument of Section 4 gives full local density.

Finally fix $p$ and let $E$ be the rational rank-one projector onto the second eigenline of $D_p$ along the first one. Its lower left entry is nonzero, because neither eigenline is infinity. The four matrices $U^i E U^j$ for $i,j\in\{0,1\}$ span $M_2(\mathbb Q)$. Indeed if $E=v w^t$, the lower left entry is $v_2w_1$, so $v,Uv$ are independent and $w^t,w^t U$ are independent. For $X\ne I$ one can therefore take $i,j$ with $\operatorname{tr}((X-I)U^i E U^j)\ne0$. For $Y=U^iD_p^nU^j$ the difference has the form
$$
c_1 p^{k_p n}+c_2 p^{-k_p n},\qquad c_2\ne0 .
$$
Its $p$-adic norm tends to infinity. Section 10's Bézout argument applies at every prime. This example satisfies even the simultaneous requirement of a nonidentity unipotent and additive generation for its differences. A proof using those facts must also exploit further restrictions on the image.

## Lean scope

[Springer/Quotient.lean](../Springer/Quotient.lean) uses matrices in a chosen basis. The predicate `Irred` says that for every nonzero column and every nonzero row, at least one group element gives a nonzero matrix coefficient. This is irreducibility because a nonzero proper invariant subspace contains a nonzero column and is annihilated by a nonzero row. Conversely the span of an orbit annihilated by a nonzero row is a proper invariant subspace.

The checks include the following results.

* `perfect`, `TraceLaw.mod_two`, `TraceLaw.integral_two`, `nonintegral_trace_two` and `infinite_traces` give the group and character steps of Section 8.
* `Powers.irred_of_samples` and `no_finite_images` give Section 9 without requiring a pair.
* `unbounded_traces`, `unbounded_differences` and `difference_span` give the prime-by-prime obstruction and additive conclusion in Section 10.
* `det_one` and `rational_trace` derive determinant one and rationality of all the irreducible characters. The latter includes the fixed-field calculation over the complex numbers.
* `quotient_iff_surjective_of_irred` proves Section 2 for an irreducible complexification of a given rational form.
* `unipotent_of_quotient` proves necessity directly in the original degree-two representation.
* `rational_form_of_unipotent` descends that representation to rational matrices assuming a single nonidentity trace-two witness.
* `quotient_iff_square_powers` proves the equivalence in Section 7. It does not assume a rational form, a density theorem, or Wang's result.
* `quotient_iff_unit_pair` gives the finite criterion. `quotient_iff_all_roots` and `quotient_iff_small_power` give the two versions using roots and rational bounds.
* `short_powers`, `free_orbit_bound` and `shear_bound` concern the discrete step of the [growth argument](springer-1979-growth.md).

The [successful check](https://github.com/ytfv/Actoddorder-leinster/actions/runs/52670178881) reports only `propext`, `Classical.choice` and `Quot.sound` for all 36 printed declarations, including `difference_span`.

Unconditional quaternion descent, the argument on virtually free groups, the local density and commensurator arguments, Wang's theorems, the example in Section 11, and the analytic counting arguments are outside the Lean file. The representation hypothesis alone has not been shown to imply `SquarePowers`.

## References

* [Kourovka Notebook, 21st edition, Problem 19.79](https://kourovkanotebookorg.wordpress.com/wp-content/uploads/2026/12/21tkt-2.pdf#page=155), proposed by T. Springer and communicated by J.-P. Serre.
* D. Kohel, [Hecke module structure of quaternions](https://www.i2m.univ-amu.fr/perso/david.kohel/pub/hecke.pdf), Theorem 2.4.
* A. Karrass, A. Pietrowski and D. Solitar, *Finite and infinite cyclic extensions of free groups*, 1973. See also the [graph-of-groups formulation in Section 1.1 here](https://people.math.osu.edu/lafont.1/JDSS-VirtuallyFreeV3.pdf).
* J.-P. Serre, *Trees*, for group actions on trees and graphs of groups.
* [Encyclopedia of Mathematics, Fuchsian group](https://encyclopediaofmath.org/wiki/Fuchsian_group), for the finite-area criterion.
* U. Bader, A. Furman and A. Shaker, [Superrigidity, Weyl groups, and actions on the circle](https://arxiv.org/abs/math/0605276), Theorem C.
* N. Brody, D. Fisher, M. Mj and W. van Limbeek, [Greenberg–Shalom's commensurator hypothesis and applications](https://arxiv.org/abs/2308.07785), Hypothesis 1.1.
* Z. Wang, [Arithmeticity of rational two-parabolic groups](https://hexagonmath.org/2612.02352v1), Theorem 1.2, preprint.
