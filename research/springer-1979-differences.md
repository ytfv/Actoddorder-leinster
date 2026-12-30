# The difference test and the missing unipotent in Kourovka 19.79

Research note, 30 December 2026. The construction below is an argument on paper. The [Lean file](../Springer/Rigidity.lean) checks the finite-relations theorem in Section 4. The construction is a counterexample to an intermediate implication only. It does not settle Springer's question.

Write $S=\mathrm{SL}_2(\mathbb Q)$, $\chi(X)=\operatorname{tr}X$ and
$$
D_X(Y)=\chi(XY)-\chi(Y)=\operatorname{tr}((X-I)Y).
$$
The [finite pair criterion](springer-1979-finite-pair.md) asks for one pair in the two-dimensional image satisfying $\chi(X)=2$ and $D_X(Y)=1$. It is tempting to get there by strengthening additive generation of the difference sets to actual attainment of the desired rational values.

## 1. Even simultaneous attainment need not supply the first equation

**Theorem.** Fix any place $v$ of $\mathbb Q$, real or finite. There is a subgroup $H\le S$ with the following properties.

* For every $X\in H\setminus\{I\}$ and every $b\in\mathbb Q$, infinitely many $Y\in H$ satisfy $D_X(Y)=b$.
* The diagonal projection of $H$ is dense in the product of $\mathrm{SL}_2(\mathbb Q_w)$ over any finite collection of places $w\ne v$.
* No nonidentity element of $H$ has trace $2$ or $-2$. The projection to the exceptional factor at $v$ is discrete.
* The group is free of countably infinite rank. Its natural complex representation is irreducible. It has many nontrivial characters and finite quotients.

In particular, choosing a finite $v$ gives real density. Choosing the real $v$ gives simultaneous density in every finite collection of finite completions. For either choice the same group realizes all the rational differences, including arbitrarily large denominators at the exceptional place when $v$ is finite. Its traces are unbounded at every finite place, since bounded traces there would bound the difference sets.

## 2. The projective construction

Put $k=\mathbb Q_v$ and $P=\mathbb P^1(k)$. At each finite stage we use finitely many generators and their inverses, written as letters $s$. Assign each letter a closed domain $B_s$ in $P$, a nondegenerate proper closed arc for the real circle and a projective ball for a finite place. The balls are both closed and open. Require the domains to be pairwise disjoint, leave a nonempty open gap $D=P\setminus\bigcup_s B_s$, and satisfy
$$
s(P\setminus\operatorname{int}B_{s^{-1}})=B_s.
$$
Start with no letters. Fix two distinct points $o_1,o_2$ of $P$ and any compatible metric. Keep both points in the gap and make every domain have diameter less than one third of their distance. This is possible at every addition as shown below.

For the moment let $K$ be a finite-stage group. A nonempty reduced word sends $D$ into its first letter's domain. This proves freeness and shows that the translates of $D$ are disjoint. The entire union is discrete at $v$. Every nonempty reduced word sends $o_1,o_2$ into one domain of diameter smaller than a third of their original distance, which precludes a neighborhood of the identity. A nonempty cyclically reduced word sends a point of $D$ under positive and negative powers into two disjoint closed domains. A scalar cannot do that. Over the reals a nonscalar determinant-one matrix of trace $\pm2$ has positive and negative projective iterates converging to the same fixed point, except at that point, where they are constant. At a finite place $p$, the $2p^j$-th powers of such a matrix tend to the identity by the formula for powers of a square-zero perturbation. Conjugating a word to a cyclically reduced one proves the trace assertion.

**Density of the translates of the gap.** The open set $\Omega=\bigcup_{g\in K}gD$ is dense in $P$. Here are details to include the case of a real circle. A point outside $\Omega$ and outside the countable orbit of the domain boundaries can be decoded by applying the inverse of the letter whose domain contains it, and repeating. It lies in nested cylinders
$$
B_{s_1}\supset s_1B_{s_2}\supset s_1s_2 B_{s_3}\supset\cdots,
\qquad s_{j+1}\ne s_j^{-1}.
$$
For any allowed pair $s,t$, the set $sB_t$ is a proper subset of the interior of $B_s$, since the domains are disjoint and the gap is nonempty.

At a finite place these cylinders shrink to a point. In coordinates taking the first ball to $\mathbb Z_p$, each subsequent projective ball inside it is an ordinary $p$-adic ball. Indeed a fractional linear map with pole outside a ball scales all distances on that ball by the same constant, by the difference formula for fractional linear maps, and its inverse gives surjectivity onto the resulting ball. A strict inclusion reduces the diameter by at least a factor of $p$.

Over the reals give each open arc its projective interval metric. On $(a,b)$ this is the path metric with density $1/(x-a)+1/(b-x)$ in a bounded affine coordinate. It is invariant under projective coordinate changes by the cross-ratio formula. The inclusion of a compactly contained subinterval $(c,d)$ into $(a,b)$ is a strict contraction in these metrics. The ratio of the larger interval's density to the smaller one's is pointwise less than one and tends to zero at $c,d$. Since there are finitely many allowed pairs, there is a common contraction factor less than one. The subarcs $sB_t$ have bounded diameter in the interiors of $B_s$. Iterating proves shrinking of the cylinders also in this case.

Each cylinder meets $\Omega$, since it contains the matching word translate of $D$. Any putative open set disjoint from $\Omega$ contains a point avoiding the countably many boundary points and hence contains a sufficiently small cylinder, a contradiction.

**Adding a letter.** Suppose projective actions of rational matrices $g_j$ of determinant one converge uniformly off neighborhoods of $r$ to a constant $l$, with $r,l$ distinct and in $D$, both avoiding $o_1,o_2$. Choose a small closed domain $B_-$ around $r$ inside $D$ avoiding $l$. For large $j$, the paired domain $B_+=g_j(P\setminus\operatorname{int}B_-)$ lies in an arbitrarily small neighborhood of $l$ inside $D$. These give the new inverse and forward domains. They satisfy both pairing identities and can be made small enough to maintain the two-point and diameter conditions. The required convergence holds whenever scalar rescalings of the matrices converge to a rank-one matrix with image $l$ and kernel $r$, by compactness off a neighborhood of the kernel.

## 3. Hitting a prescribed difference

Fix $X\ne I$ in the current group $K$ and $b\in\mathbb Q$. Write $A=X-I$ and $d=\det A=2-\chi(X)\ne0$. The projective action of $A$ is different from that of every element of $K$. Indeed Cayley–Hamilton gives
$$
A^2=-dX.
$$
If $A=cZ$ for some $Z\in K$ and $c\in k^\times$, then $c^2=d$ and $Z^2=-X$, which would put $-I$ in $K$.

By density of $\Omega$ there is a nonempty open set of lines $L$ for which $L,AL\in\Omega$. On a smaller nonempty open set choose fixed $k_1,k_2\in K$ so that $k_1L$ and $k_2AL$ both lie in $D$. They can be made distinct, since coincidence holds at at most two points by the preceding paragraph. Exclude the finitely many further choices for which either image equals $o_1$ or $o_2$. The line $L$ can then be chosen rational.

Choose a rational invertible matrix $P_0$ with first column on the line $AL$. For $t\in\mathbb Q^\times$ set
$$
Y_t=A^{-1}P_0
\begin{pmatrix}b&t\\ -d/t&0\end{pmatrix}P_0^{-1}.
$$
This gives $\det Y_t=1$ and $\operatorname{tr}(AY_t)=b$. As $|t|_v\to\infty$, the matrices $t^{-1}Y_t$ tend to $A^{-1}P_0 E_{12} P_0^{-1}$, whose image is $L$ and whose kernel is $AL$. Thus $k_1Y_t k_2^{-1}$ can be added as a new free generator by the previous paragraph. The enlarged group contains $Y_t$, and $Y_t\notin K$ by freeness.

We also impose the density requirements. For any finite set of places away from $v$ and prescribed nonempty open target sets in their groups, first choose a local matrix at $v$ with the required pairing property by taking a large diagonal dilation in a basis of two suitable lines in $D$. This condition holds in an open neighborhood by compactness of the complement of the inverse domain. We can meet that neighborhood and all the other targets by a rational matrix. Indeed on the dense chart $a\ne0$ of determinant-one matrices one can approximate the three entries $a,b,c$ independently by weak approximation, using $(1+bc)/a$ as the last entry. The chart is dense since a small row addition removes a zero top-left entry. The new rational matrix is added as a free generator.

There are countably many basic open targets. Enumerate them, and enumerate the rationals. In round $n$ meet the next open target, then address all nonempty reduced words of length at most $n$ in the first $n$ available generators and all of the first $n$ rationals. There are finitely many tasks in that round, using the initial list for the round. Every word and target value is therefore addressed at arbitrarily late rounds. The witnesses are distinct because they are new at their respective stages. This proves the first three assertions and freeness. Its natural complex representation is irreducible, since otherwise this nonabelian free group would be conjugate into the solvable group of upper triangular matrices. Mapping one free generator to $-1$ and the others to $1$ gives a nontrivial character.

## 4. What the full hypothesis adds

Here is the finite restriction checked by `Springer.Rigidity.finite_rigidity`. Let $\rho$ be the irreducible two-dimensional representation of a group satisfying the original hypothesis. For **every** finite $T\subset G$ there is a finite set of pairs $E\subset G\times G$ such that any function $F:M_2(\mathbb C)\to M_2(\mathbb C)$ satisfying
$$
F(I)=I,\qquad F(\rho(gk))=F(\rho(g))F(\rho(k))\quad ((g,k)\in E)
$$
has one of two trace patterns on all of $T$. Either all the traces are $2$, or all agree with those of $\rho$. The function need not be multiplicative elsewhere.

To see this, fix $x,y\in G$. Impose the identity and multiplication equations for all pairs, with four unknowns per matrix in the image. Adjoin an unknown $z$ with
$$
z\big(\operatorname{tr}F(\rho(x))-2\big)
\big(\operatorname{tr}F(\rho(y))-\operatorname{tr}\rho(y)\big)=1.
$$
This is inconsistent. An irreducible representation has the prescribed character, and a reducible one has a common invariant line with trivial character, hence trace two by determinant one. The prescribed trace is rational. If the ideal generated by the equations in a complex polynomial ring were proper, a maximal quotient field would have cardinality exactly the continuum, since there are at most continuum many variables and the constants embed. Its algebraic closure is isomorphic as a field to $\mathbb C$ by the classification of uncountable algebraically closed fields. That isomorphism fixes rationals, which is all the equations need. This would give a forbidden solution. Thus one lies in the ideal, witnessed by finitely many equations. Take the union for $(x,y)\in T^2$ to get the simultaneous assertion.

For the free group constructed above the assertion fails already on one free generator. Assign it $\operatorname{diag}(m,1/m)$ for an integer $m>1$ with $m+1/m$ different from its given trace. Assign every other generator the identity. This defines a homomorphism on the whole subgroup and hence a function on the image, extendible arbitrarily to all other matrices.

The distinction matters for the open problem. Even realizing every rational difference infinitely often does not by itself force a nonidentity trace-two matrix. The simultaneous finite-relations restriction rules out the examples here. Whether the original representation hypothesis forces such a matrix in general remains unresolved in this argument.

## Sources and scope

* [Kourovka Notebook, 21st edition](https://kourovkanotebookorg.wordpress.com/wp-content/uploads/2026/12/21tkt-2.pdf#page=155), Problem 19.79, T. Springer, communicated by J.-P. Serre. Compare Problem 15.57, p. 94.
* [Weak approximation for finitely many places](https://link.springer.com/chapter/10.1007/978-3-030-56694-4_28), used for the open targets.
* [Mathlib, classification of algebraically closed fields](https://leanprover-community.github.io/mathlib4_docs/Mathlib/FieldTheory/IsAlgClosed/Classification.html), used for specialization in the Lean proof.

This note makes no priority claim. The projective construction and the comparison with free groups are outside the Lean check.
