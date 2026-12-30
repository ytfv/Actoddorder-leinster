# Full finite product-of-commutators polygon: generic internal vertices

This completes the internal-vertex step of the [product-prefix genericization](springer-1979-agent-topology2-product-commutator-prefix.md) for the fixed actual h. It gives an actual finite rational mixed Plücker deformation across one entire product-of-commutators expression supplied by perfectness, including every internal four-step polygon vertex. It does not extend across arbitrary additional H relators and is not a representation of all H.

## 1. Density of actual decompositions in a fixed commutator fiber

Let c∈H be real hyperbolic (projectively infinite order) and c=[a,b] with ⟨a,b⟩ Zariski-dense. The pairs obtained by Nielsen moves (a,b)↦(ab^n,b),(a,ba^n) and simultaneous conjugation by c^n are actual H pairs with the exact same commutator, and are Zariski-dense in the generic fixed-c commutator fiber.

Here is an elementary justification. First arrange b infinite order by a Nielsen move. If a,b both finite and ab finite, their projective orders are among 2,3, and the corresponding triangle group is finite or Euclidean, contradicting Zariski density. Otherwise ab or one factor is infinite; multiply the other factor by its powers to obtain infinite order (in its eigenbasis the trace sequence is Pλ^n+Qλ^(-n), not identically zero since an antidiagonal other factor would normalize its torus). The trace triple (x,y,z)=(tr a,tr b,tr ab) lies on the irreducible surface
```
x²+y²+z²−xyz−2 = tr c.
```
Irreducibility follows by viewing it as quadratic in z: discriminant (y²−4)x²−4y²+4(tr c+2) is not a square in C(y)(x), having both nonzero quadratic and constant terms and zero linear term. Twists ab^n give infinitely many x by the eigenvalue expression above. For each such x except finitely many rational finite-order traces, twisting ba^m gives infinitely many y,z in the fiber with that x. Infinitely many distinct fibers with infinite intersections force the trace orbit Zariski-dense in the irreducible surface (each irreducible curve of a proper closed subset is vertical or has finite intersections with vertical fibers).

The projection from fixed-c pairs to their trace triple has fibers a single centralizer-of-c conjugacy orbit: irreducible rank-two free-pair characters determine the pair up to conjugacy, and commuting with the exact commutator is then required. Irreducibility holds since tr c≠2 by the standard trace commutator criterion. The powers of infinite-order regular semisimple c are Zariski-dense in its one-dimensional torus. Thus the actual Nielsen and conjugation pairs are dense in the fixed-c fiber (for generic b this is an irreducible torus fibration over the quadric below; alternatively trace fibers all have dimension one). In particular one can avoid any finite list of proper algebraic conditions on independently chosen pairs for finitely many fixed factors.

## 2. Prefixes and factors

Use the prior product-prefix construction for h=∏c_i: split with independent actual y_i, interleave d_i=[a_i,y_i] then conjugated e_i=d_i⁻¹c_i. Denote the resulting sequence of prefixes by P_0=1,P_1,…,P_s=h, with factor c_i^*=P_i⁻¹P_{i+1}. The prefix table plus a finite cyclic truncation has distinct centralizer classes except literal equal/inverse occurrences and h-powers, with only explicit target prefix conditions P_j'=±h'^m when actual P_j=±h^m in the prior skeleton.

We can choose the generic split variables so all factors c_i^* are real hyperbolic and all their exhibited commutator pairs are Zariski-dense. Indeed take y_i with large real eigenvalue in an eigenbasis avoiding vanishing off-diagonals of a_i and b_i a_i⁻¹b_i⁻¹=a_i⁻¹c_i. The dominant terms of tr([a_i,y_i]) and tr([a_i,y_i]⁻¹c_i) grow quadratically in that large eigenvalue; thus both are hyperbolic on a nonempty open set. The variables y_i and y_i b_i⁻¹ are generically hyperbolic and their pairs with the associated noncentral constants avoid shared eigenlines and normalizer-of-torus conditions. Finite algebraic bad sets already excluded by the prefix proof can be avoided in this open set using real density of actual H. Conjugating factors does not affect these facts.

For clarity the rest of the proof abbreviates c_i^* to c and a generic pair for it to (a,b), with preceding prefix P and following prefix Q=Pc. The internal vertices are A=Pa, B=Pab, C=Pa b a⁻¹=Qb. The polygon edges enforce
```
P⁻¹A=C⁻¹B=a,     A⁻¹B=Q⁻¹C=b.
```

## 3. First genericize the static C vertices

Allowed b satisfy tr((c−I)b)=0, det b=1. In a c-eigenbasis c=diag(λ,λ⁻¹) this is the irreducible quadric
```
b=[[u,x],[y,λu]],   λu²−xy=1.
```
It spans its three-dimensional linear hyperplane in M₂(C), and generic b are regular noncentral. Every such b has c b conjugate to b.

Choose these b variables independently for the finitely many polygon factors. Add static C_i=Q_i b_i to the fixed prefix/h-power table. All nonliteral torus coincidences involving these new vertices are generically excluded. Indeed if one relative family s⁻¹ C_i varies in b_i and another noncentral relative is fixed in this parameter, commutation for all b_i would put a three-dimensional span into a two-dimensional matrix centralizer. If two relatives share the same sole moving endpoint, orient both s⁻¹ C_i,t⁻¹ C_i: their commuting would force the fixed s⁻¹t to centralize the entire family, impossible unless endpoints projectively equal. If two relatives have different parameter sets, choose an exclusive parameter. If exactly the same two moving endpoints, there is only literal or inverse occurrence. All scalar relative degeneracies are likewise avoided. Hence the static skeleton generically retains distinct torus labels except those already in the prefix table and literal/inverse repetitions.

Also require the b_i tori pairwise distinct and the conjugated tori of Q_i b_i P_i⁻¹ pairwise distinct. The same independent three-dimensional span argument excludes identical commutation conditions.

## 4. Moving pairs A_i,B_i: exact generic classification

After choosing the generic b variables, choose an initial conjugator a_i^0. All generic choices are a_i=a_i^0 T_i(z_i), where T_i(z)=diag(z,z⁻¹) in the b_i eigenbasis. The two moving vertices are
```
M_(i,ε)(z_i)=P_i a_i^0 T_i(z_i) b_i^ε,  ε=0,1.
```
The relative within this pair is b_i, already the static relative Q_i⁻¹ C_i. No other torus coincidences arise identically in the parameters except the other repeated edge P_i⁻¹ A_i=C_i⁻¹ B_i. We check all cases.

**A one-parameter relative family.** A matrix family L T(z) R has two independent rank-one leading coefficient matrices L P^± R. If it commutes identically with a fixed noncentral semisimple matrix, those two rank-one matrices must be its eigenprojectors up to scalars; hence R L commutes with the torus T. (For a noncentral unipotent the centralizer has only one rank-one line, so impossible.) Thus for a relative between a moving M_(i,ε) and static s, identical commutation with a noncentral fixed matrix requires s⁻¹P_i a_i^0 to commute with b_i. That would imply
```
s b_i s⁻¹ = Q_i b_i P_i⁻¹.
```
If s independent of b_i, rewrite as (Q_i⁻¹ s)b_i=b_i(P_i⁻¹s), an intertwiner equation with solution space dim≤2 unless both constants are scalar, impossible since c_i≠1. It therefore cannot hold on the 3d-span quadric. If s=C_i=Q_i b_i, it would imply c_i=1 directly. So these bad cases are generically avoidable.

For a relative to another moving block j, the same condition cannot hold identically in z_j, because ratios of its endpoint matrices generate the b_j torus on the right, distinct from b_i. Thus whenever two relatives have an exclusive parameter, generic commutation is excluded.

**Two relatives sharing just parameter i.** Orient both from their static endpoints to moving endpoints. They have form
```
R=L_s T_i(z)b_i^ε,  R'=L_t T_i(z)b_i^η.
```
Identical commutation forces the common-kernel rank-one leading terms at z and z⁻¹ to have the same image lines (two rank-one matrices with common kernel commute only if proportional). Hence L_s⁻¹ L_t centralizes b_i and R'=R D with D fixed in that torus. Commutation would require D scalar, since otherwise the entire relative family would commute with it, already excluded. If ε=η this is the same endpoint s=t. For η−ε=1 literal equality projectively requires
```
t = Q_i b_i P_i⁻¹ s.
```
If s,t independent of b_i, not identically. If t=C_i, this requires s=P_i, exactly the repeated polygon edge; inverse difference gives the reverse. If s=C_i but t independent, it requires t=Q_i b_i c_i b_i, nonconstant on the quadric (in c-eigenbasis the off-diagonal is (λ+1)ux, λ≠−1). If s=t=C_i and exponents differ, the noncentral b_i makes equality impossible. This exhausts the static cases.

**Two relatives sharing both parameters i,j.** Orient from block i to block j; write K=(P_i a_i^0)⁻¹(P_j a_j^0). The two relatives are
```
R=b_i^(−ε)T_i⁻¹ K T_j b_j^η,
R'=b_i^(−ε')T_i⁻¹ K T_j b_j^η'.
```
Vary z_i: the leading rank-one terms have common image and must have common kernel to commute. Testing both signs shows that if η≠η', then K⁻¹ carries the pair of b_i-eigenlines to b_j-eigenlines. Equivalently P_i a_i^0 and P_j a_j^0 send their respective eigenpairs to the same pair. This was excluded by requiring the tori of P_i a_i b_i a_i⁻¹P_i⁻¹=Q_i b_i P_i⁻¹ and its j counterpart distinct. Thus η=η'. Then R'=D R with D a fixed power of b_i, so commutation for all parameters forces D scalar by the one-parameter exclusion. Hence ε=ε' and the occurrence is literal (or inverse under the other orientation).

These cases exhaust the parameter sets of a relative pair (zero, one, or two blocks); within a single moving block the relative is the known b_i. Scalar degeneracies and unrelated vertex coincidences are similarly excluded. Thus on a nonempty generic open of the product fixed-commutator fibers the only shared torus labels are literal equal/inverse occurrences, including the two expected edges per polygon, and those already in the prefix/h-power table. The density result in §1 lets us choose actual pairs in H in this open, while keeping all prefixes and exact c_i fixed.

## 5. Actual rational Plücker deformation on the full finite polygon

Choose generic target prefix polygon from the earlier construction with endpoint h' of trace τ and target regular noncentral commutator factors. For each factor choose a target pair realizing that commutator (any generic regular noncentral SL₂(C) element is a commutator: solve tr a=tr(c⁻¹a) with a regular determinant one, then conjugate a to c⁻¹a); choose internal vertices generically so all required distinct relative matrices are nonscalar. Repeated edge equalities are word identities, and prefix equalities are preserved by the target prefix choices.

Now take the finite list of actual centralizer-class representatives for all prefix, cyclic-truncation and internal vertex relative differences. Include the h-anchor. Apply the unconditional common-base sparse-pivot sieve with spare roots at each fixed form, prescribe target determinants, normalize target base vector at the anchor as necessary. All non-h scalar repetitions are exact identity/inverse as just classified; all h powers have determinant ratio U_m(t), already mapped to U_m(τ). Thus a single actual rational v and an odd multiplicative φ preserving the entire cyclic deformation satisfy every Plücker relation on the FULL finite product-of-commutators polygon of fixed h.

## Scope

This treats an actual perfectness relation expressing h as a finite product of commutators, with all internal polygon vertices present, despite target h' having the prescribed alternate trace. It removes that entire family of extra finite constraints by generic choices of actual decomposition. It does not preserve arbitrary other H relations, or arbitrary pre-existing vertices of a trace-pinning witness. The choices of commutator decompositions and v can depend on the finite table. No global nonstandard representation or determinant-zero short relation is proved.
