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
