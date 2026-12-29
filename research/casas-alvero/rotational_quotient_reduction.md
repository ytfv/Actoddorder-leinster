# Rotational quotient reduction and two all-degree exclusions

**Scope.** This is an all-degree result for a structured stratum, not a proof of the unrestricted Casas–Alvero conjecture. It attacks a global algebraic obstruction that is independent of the degree-20 support searches. Every displayed reduction is exact in characteristic zero. The accompanying checker verifies the coefficient identity and the integer inequalities; the two exclusions below have direct proofs and do not depend on the checker.

## 1. The rotationally symmetric stratum

Let
[
f(X)=X^sP(X^d),qquad dge2,quad 1le sle d,
]
where (Pinmathbb C[Z]) is monic of degree (mge1) and (P(0)
e0). Put (n=s+dm), and write
[
P(Z)=Z^m+c_1Z^{m-1}+cdots+c_m,qquad
P^ee(U)=U^mP(U^{-1})=sum_{h=0}^m c_hU^h
]
with (c_0=1), (c_m
e0). This is exactly the centered support stratum in which all nonzero exponents of (f) lie in one residue class modulo (d); the convention (s=d) is used when the least positive exponent is a multiple of (d).

Write the distinct nonzero roots of (P) as (eta_1,ldots,eta_q), with multiplicities (mu_1,ldots,mu_q). The nonzero roots of (f) are the (d)-th roots of the (eta_i), each with multiplicity (mu_i), and zero has multiplicity (s).

Fix a nonzero root (alpha) of (f), with (alpha^d=eta_i). The root-difference generating polynomial is
[
G_alpha(T)=prod_{ho:,f(ho)=0}
(1+(alpha-ho)T)^{operatorname{mult}_f(ho)}.
]
The product over the (d)-th roots of a single (eta_j) is
[
prod_{ho^d=eta_j}(1+(alpha-ho)T)
=(1+alpha T)^d-eta_jT^d.
]
The factor corresponding to (ho=alpha) is (1), so this formula is valid even for (j=i). Therefore
[
egin{aligned}
G_alpha(T)
&=(1+alpha T)^s
  prod_{j=1}^qig((1+alpha T)^d-eta_jT^dig)^{mu_j}\
&=(1+alpha T)^n
  P^ee!left(rac{T^d}{(1+alpha T)^d}ight)\
&=sum_{h=0}^m c_hT^{dh}(1+alpha T)^{n-dh}.
end{aligned}
]
For (1leellle m), define the degree-(ell) polynomial
[
H_ell(Z)=
sum_{h=0}^{ell}
c_hinom{n-dh}{d(ell-h)}Z^{ell-h}.
]
Since
(f(alpha+X)=X^nG_alpha(X^{-1})), the coefficient of (T^{dell})
in (G_alpha) is the Hasse derivative
(D^{[n-dell]}f(alpha)). The preceding expansion gives the exact identity
[
D^{[n-dell]}f(alpha)=H_ell(alpha^d).
	ag{1}
]

At zero,
[
D^{[n-dell]}f(0)=c_ell.
]
Every derivative order (k) not among (s,s+d,ldots,s+(m-1)d) has
(D^{[k]}f(0)=0). Hence the Casas–Alvero property for (f) is
equivalent to the following finite quotient condition:
[
oxed{quad
c_ell
e0 Longrightarrowgcd(P,H_ell)
e1
quad(1leellle m).
quad}
	ag{2}
]
This formulation keeps the independent derivative witnesses independent: for each active (ell), its common root may be a different root of (P). It does not impose a common marked witness.

## 2. All-degree exclusion when (P) has only one distinct root

**Proposition.** If (P) has only one distinct root, then (f) is not Casas–Alvero.

**Proof.** Write (P(Z)=(Z-eta)^m), with (eta
e0). Then (c_1=-meta
e0), so (2) applies at (ell=1). We have
[
H_1(Z)=inom nd Z-meta.
]
The only root of (P) is (eta), and
[
H_1(eta)=left(inom nd-might)eta
e0.
]
Indeed (1le dle n-1), so (inom ndge n=s+dm>m). This contradicts (2). (square)

## 3. All-degree exclusion when (deg P=2)

**Proposition.** For (dge2), (1le sle d), and (P(0)
e0), no polynomial (f(X)=X^sP(X^d)) with (deg P=2) is Casas–Alvero.

**Proof.** Write
[
P(Z)=(Z-eta)(Z-gamma),qquad etagamma
e0.
]
Set
[
C=inom nd,qquad A=inom n{2d},qquad
B=inom{n-d}{d}.
]
Then
[
H_1(Z)=CZ-(eta+gamma),qquad
H_2(Z)=AZ^2-B(eta+gamma)Z+etagamma.
]
The (ell=2) condition is always active because (c_2=etagamma
e0).

If (eta+gamma=0), then
(H_2(eta)=H_2(gamma)=(A-1)eta^2
e0), since
(A=inom ns>1). So (H_2) shares no root with (P), a contradiction.

Suppose (eta+gamma
e0). The (ell=1) condition forces
((eta+gamma)/C) to be one of (eta,gamma). After swapping the labels and scaling (Z), take
[
eta=1,qquad gamma=C-1.
]
The two possible common roots required by the (ell=2) condition are therefore exactly (1) and (C-1). We show neither is a root of (H_2).

First,
[
H_2(1)=A-BC+C-1<0,
]
because (A=inom nsleinom nd=C) (as (sle dle n/2)) and
(B=inom{s+d}{d}ge d+1ge3).

For the other root, use the exact binomial identity
[
Ainom{2d}{d}=CB.
]
Also (C=inom{s+2d}{d}>inom{2d}{d}), so (C-1geinom{2d}{d}). Consequently
[
egin{aligned}
H_2(C-1)
&=(C-1)ig(A(C-1)-BC+1ig)\
&=(C-1)left(
CBleft(rac{C-1}{inom{2d}{d}}-1ight)+1
ight)>0.
end{aligned}
]
Thus neither root of (P) is a root of (H_2), contradicting (2). (square)

Together, Sections 2 and 3 show that any nontrivial Casas–Alvero polynomial in this rotationally symmetric stratum must have
[
deg Pge3
quad	ext{and}quad
P	ext{ has at least two distinct nonzero roots}.
]

## 4. What this does not prove

This is not an unrestricted result. It leaves open:

1. the quotient systems (2) with (deg Pge3) and at least two distinct roots;
2. the generic centered case, where the gcd of the supported exponents is (1) and no nontrivial rotational symmetry is available;
3. any argument that would reduce an arbitrary counterexample to the rotationally symmetric stratum.

In particular, the reduction does not assume the witnesses for different derivative orders coincide. Any extension must preserve that freedom. A tempting but invalid shortcut is to use only the (ell=1) equation to claim that its witness is a root of maximum modulus: the equation instead identifies a particular root at the weighted centroid divided by (inom nd), and other roots can have larger modulus.

## 5. Reproduction

Run:
```sh
python3 research/casas-alvero/rotational_quotient_certificate.py
```
The script checks the exact root-difference coefficient identity in a collection of integer-root quotient examples and verifies the binomial inequalities used in the two propositions over a broad finite parameter range. The proofs above are elementary symbolic arguments; the finite checker is a reproducibility aid, not a substitute for them.
