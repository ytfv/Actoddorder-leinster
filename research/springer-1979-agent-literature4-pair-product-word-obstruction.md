# Fixed mixed words cannot extract two-root coordinates, even along generic escaping sequences

Conditional full-commensurator completion B as in
`springer-1979-agent-literature4-two-root-product-properness.md`.
Each rational root group is closed discrete, all pair products of
rational roots (and their translates) are closed discrete, and
U V U is dense in B. Every rational identity neighborhood is
Zariski dense in G=PSL₂(Q), because it contains a finite-index subgroup
of the infinite fully commensurated Zariski-dense L.

The previous constant-squared-trace theorem for mixed words rules
out universal single-root extraction. Here is a stronger rank-one
matrix-coefficient obstruction specifically for pair-product targets.

## 1. Nonconstant mixed words have no constant squared rank-one matrix coefficient

Let w∈G*F_m, with constants in G and variable letters in F_m. Let λ
be any nonzero rational row, v any nonzero rational column, and
write w̃ for arbitrary determinant-one lifts upon evaluation. Then

**The function (λ w̃(x₁,…,x_m) v)² is constant on G^m if and only if
w is a constant element of G in the free product.**

Proof. The constant case is clear. In the other case write the
reduced free-product word (NOT cyclically reduced) as
c₀ x_{i₁}^{ε₁} c₁ … x_{i_r}^{ε_r} c_r, r>0, ε_j=±1,
where internal constants may be identity inside a reduced free word
syllable. Adjacent opposite signs of the same variable are never
separated only by identity.

For each variable choose two distinct rational projective lines
ℓ_i^+,ℓ_i^- and associated rank-one projectors P_i^+,P_i^-,
each along the other line. Let h_i∈GL₂(Q) carry the coordinate
lines to them. Substitute x_i(s)=h_i diag(s,s⁻¹) h_i⁻¹
for positive rational s tending to infinity. Then
x_i(s)^ε=s P_i^ε+s⁻¹ P_i^(-ε).

The coefficient of s^r in the Laurent polynomial
λ w̃(x₁(s),…,x_m(s))v is
λ c₀ P_{i₁}^{ε₁} c₁ … P_{i_r}^{ε_r} c_r v.
Writing each projector as a column times a row, this scalar is a
product of r−1 internal transitions and two boundary factors.
Every internal factor can be made nonzero by requiring
c_j ℓ_{i_{j+1}}^{ε_{j+1}}≠ℓ_{i_j}^{-ε_j}.
Each is a proper algebraic restriction on the parameters: the only
identically impossible case is an identity c_j between inverse
occurrences of the same variable, prohibited by reduction. The two
boundary factors can be nonzero by requiring
c₀ℓ_{i₁}^{ε₁} not equal ker λ, and c_r v not in
ℓ_{i_r}^{-ε_r}; each excludes a proper locus since the relevant line
can vary. All these finitely many proper restrictions can be avoided
simultaneously by rational choices (irreducible parameter space,
rational Zariski density). Thus the leading coefficient is nonzero,
and the matrix coefficient, hence its square, is unbounded as
s→∞. Choice of signs of the lifts affects only sign, not the square.
□

In contrast to the trace theorem, the conclusion concerns actual
constants, not conjugates of constants: not taking cyclic reduction
is exactly what preserves the nonzero boundary factors.

## 2. Two-root targets impose a fixed rank-one matrix coefficient

For any rational root groups A,B, choose nonzero row λ annihilating
the fixed line of A and column v spanning the fixed line of B.
Choose the canonical trace +2 lifts of each root element. Then
λ a=λ for a∈A and b v=v for b∈B. Hence every g∈AB satisfies
(λ g̃ v)²=(λ v)².
For distinct root lines the right side is nonzero; for identical
ones it is zero, still a proper algebraic constraint. A rational
left/right translate c A B d also imposes an equation of the same
form by replacing λ by λ c̃⁻¹ and v by d̃⁻¹v, with the same
constant. Products of subgroups of A,B inherit the restriction.

Let P be any such pair-product target, or any finite union of such
targets. For every nonconstant mixed word w, its preimage of P in
G^m lies in a proper closed algebraic subset: take the finitely many
matrix-coefficient equations supplied above and apply §1 to each.
In particular neither a single fixed nonconstant word nor finitely
many proposed words can reliably hit these targets on a
Zariski-dense input subset. The same holds with arbitrary branch
predicates having only finitely many possible nonconstant output
words and finitely many fixed pair-product targets. This directly
excludes universal fixed-word extraction on the three-root big cell
or on a rational identity neighborhood. A constant output gives
no parameter data.

This does not conflict with the successful two-root extractor
W_d in the earlier note: UV has proper algebraic closure, so the
hypothesis of Zariski-dense input fails exactly there.

## 3. Generic escaping sequences defeat every countable preassigned fixed identity

Because G is countable, enumerate all pairs (w,P) of nonconstant
one-variable mixed words with rational constants and rational
translates of rational two-root products. For each n choose g_n∈G
in the n-th neighborhood of a decreasing countable identity basis
in B, avoiding the first n algebraic exceptional loci. This is
possible because each rational identity neighborhood is Zariski dense.
Also avoid a finite increasing list of fixed choices of each
coordinate in the three-root factorization: tuples whose first,
middle or final coordinate is fixed lie in a translate of a
two-root product and therefore impose a proper matrix-coefficient
equation. Include the upper Borel complement of the big cell
and identity among the algebraic exclusions. The outcome is a
sequence g_n=U(x_n)V(y_n)U(z_n)→1 whose parameters all escape every
finite subset, and with the stronger property:

For every fixed nonconstant mixed word w and every fixed rational
pair-product target P, w(g_n) is outside P for all sufficiently
large n.

This is a generic-sequence counterexample to any proposal asserting
that every escaping sequence will eventually satisfy one fixed
pair-target identity, even if the fixed identity is chosen *after*
the whole sequence from the countable catalogue. It does not say
that at each n no word could be chosen depending on g_n: unbounded
input-dependent word lengths or parameter selection remain open.

There is a topological version. For B^m, each preimage w⁻¹(P)
is closed (the earlier properness theorem gives P closed discrete)
and has empty interior (intersect an assumed nonempty open with
rational tuples and use the Zariski-dense argument above). Hence
a countable union of such preimages is meagre in B^m. This uses
local compactness only for Baire consequences, not the
matrix-coefficient proof. Furthermore a compact set of admissible
rational constants inside any fixed pair-product target is finite,
by properness; allowing bounded choices of that kind does not
avoid the finite-menu obstruction.

## 4. Remaining local-compactness gap

Compact openness gives further structure (finite prime content,
and arithmetic density Γ_T=B upon closure), but the generic
sequence above can already be taken in its rational open subgroup L.
Thus local compactness by itself does not supply a fixed pair-product
identity of a sequence that approaches 1. We have not established
properness of products of three root groups, a uniform extraction
with compact but non-pair-product parameter sets, or any
sequence-dependent Steinberg identity with the needed continuity.
Only such an additional result could contradict density of the
three-root big cell. No conclusion about Springer 19.79 follows.

## 5. Exact obstruction even on recurrent powers of a nonsplit element

The generic sequence of §3 is not the only obstruction. Suppose g
is any rational infinite-order semisimple element with irreducible
quadratic characteristic polynomial, and T its nonsplit rational
torus. Even if powers g^{n_i} recur to identity in a compact group
V, no fixed mixed word can extract nontrivial pair data along those
powers infinitely often.

Diagonalize T over its quadratic splitting field K, using the two
conjugate irrational projective eigenlines. Every rational invertible
matrix, in this eigenbasis, either is monomial (normalizes T) or has
all four entries nonzero. Indeed a zero entry means one eigenline
maps to one of the two eigenlines, and Galois conjugation forces the
other eigenline to map to the other. Invertibility then gives a
monomial matrix. Likewise every nonzero rational row has nonzero
values on both eigenlines, and every nonzero rational column has
nonzero coordinates in both directions: a rational line cannot
equal either irrational eigenline.

For a mixed word w(t) restricted to T, move any internal monomial
constant across t-powers, changing exponent sign when it swaps
eigenlines. Combine consecutive powers, delete zero powers, and
multiply adjacent constants. Repetition reduces the number of
variable syllables until either w is constant on T, or its expression
has the form c₀ t^{e₁} c₁ … t^{e_r} c_r, e_j∈Z\{0}, with all
internal constants nonmonomial. In the latter case set
t=diag(s,s⁻¹) over K with s an indeterminate. For any nonzero
rational row λ and column v, the coefficient of largest Laurent
exponent ∑|e_j| in λ w̃(t)v is nonzero: choose the dominant diagonal
line at each power t^{e_j}; each intervening matrix coefficient is
nonzero, as are both rational boundary factors. The squared
coefficient is therefore nonconstant as a rational function on T.

Thus for every fixed mixed word w, either its restriction to T
is constant, or its preimage on T of any fixed rational pair-product
target is finite (nonconstant Laurent polynomial equation in one
variable over K). This finiteness also applies to any finite union
of such targets. Since g has infinite order its distinct powers
give an infinite subset of T; in particular if w(1)=1 and w(g^m)
belongs to a fixed pair product for infinitely many different
exponents m, then w is identically 1 on T. No convergence or
generic sequence selection assumption is required. This rules
out the fixed-word pair-extraction strategy even for sequence-specific
recurrent powers of a predetermined nonsplit g. It does not address
input-dependent constants and unbounded exponent choices.

Contrast the rational split torus, whose rational eigenlines admit
boundary zeros and fixed-word extraction using the normalizing
root relation. The full-commensurator branch already excludes
nontrivial split semisimple elements from L. For infinite-order
nonsplit elements in L, compactness of their closure in V makes
recurrent powers available, but the above calculation shows why
this alone cannot produce a fixed-word root/pair contradiction.

A final necessary constraint is uniform over *bounded simultaneous
conjugators*. If K₀⊂B is compact and P is any finite union of fixed
closed discrete pair-products, there is an identity neighborhood N
with (K₀ P K₀⁻¹)_conj ∩ N⊂{1}, where the notation denotes only
individual conjugates kPk⁻¹, k∈K₀. Indeed choose an identity
neighborhood excluding P\{1} and apply joint continuity of
conjugation uniformly on compact K₀. Thus expressing arbitrary
near-identity rational elements as pair products with a common
conjugator chosen in a fixed compact set would give the missing
contradiction. Algebraic pair decomposition alone is insufficient:
the common conjugators would necessarily escape every such compact
set. This is an exact condition rather than an inference of
properness for independently varying compact conjugators.

## 6. Independently varying compact conjugators have an exact forced escape

There is an explicit obstruction to strengthening §5's uniform
COMMON-conjugator bound to INDEPENDENT compact conjugators, even for
a single recurrent nonsplit rational cyclic subgroup.

Take any infinite-order nonsplit g∈L (such elements exist since L
is infinite, Zariski dense and real discrete; a torsion subgroup
would be finite in characteristic zero, and split noncentral
elements were already excluded). Fix a determinant-one lift, a
rational line ℓ=Qv, and let ℓ'=(g−g⁻¹)ℓ. This is a distinct rational
line: g−g⁻¹ is invertible and has the same two irrational eigenlines
as g. Set A=U_{ℓ'}, C=U_ℓ.

For m>0 put M=g^m. Cayley–Hamilton gives
M−M⁻¹ = c_m(g−g⁻¹) with c_m∈Q\{0}; the scalar is nonzero
since M²≠I. Therefore
(g^{2m}−I)v = M(M−M⁻¹)v ∈ Mℓ'.
The two lines Mℓ', ℓ are distinct because g^{2m} is nonsplit.
In the basis with these as first and second coordinate lines,
the lower-right entry of g^{2m} is 1. Determinant 1 gives the
exact elementary factorization E(b)F(c), so
g^{2m}=g^m a_m g^{-m} c_m'
for some a_m∈A and c_m'∈C (the symbol c_m' is a root element,
not the scalar c_m).

Since g∈L⊂V, its cyclic closure K₀ is compact. Choose m_i→∞
with g^{m_i}→1. Then the displayed nonidentity products tend to
1, with the two individual conjugators g^{m_i} and 1 both staying
in K₀ and indeed converging to 1. Nevertheless both fixed-root
parameters escape every finite subset: if a_{m_i} were constant
on an infinite subsequence, then c_{m_i}'→a⁻¹ in closed discrete C,
so eventually c_{m_i}'=a⁻¹. This puts a in A∩C={1}, making the
product identity on that subsequence, impossible. The argument
with c_{m_i}' constant is symmetrical, by solving for a_{m_i}
and using g^{m_i}→1. Finite subsets reduce to a constant
subsequence.

This is a FORCED moving-pair escape under the hypothetical
completion's own hypotheses. Even independently varying
conjugators converging to the same identity do not make the
two-root properness theorem uniform. The distinction between a
common varying conjugator (uniform exclusion by compactness)
and two independently varying conjugators (explicit unavoidable
escape) is essential. It gives no contradiction to B and no
counterexample to the original Springer statement.
