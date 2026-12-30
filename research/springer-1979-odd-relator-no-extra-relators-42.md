# Odd-relator candidate: no additional projective relation through length 42
30 Dec 2026, independent root calculation. This concerns the subsidiary candidate K, not the general Springer H.

Let A,B,C be the earlier rational determinant-one generators, projectivized. D=BC=diag(6^-1,6) projectively. A²=B²=C²=1 projectively, and tr(A diag(6^-3,6³))=-1, giving (AD³)^3=1. Thus the abstract finitely presented group
  Γ=<a,b,c | a²=b²=c²=(a(bc)^3)^3=1>
surjects onto K. Set d=bc and r=ad³. By Tietze transformations there is an exact amalgam
  Γ = D∞ *_{<d³>=<ar>} (C2*C3),
  D∞=<d,b | b²=1,bdb=d^-1>, E=<a,r | a²=r³=1>.
Both embeddings of the edge infinite cyclic group inject: d³ infinite order, ar is cyclically reduced in E. In particular the amalgam normal form theorem applies.

## Exact coset normal form and search
Use right transversals (representatives of x<edge>). In D∞ write d^m b^epsilon. Choose r=m mod3 in {0,1,2} and factor d^m b^epsilon=(d^r b^epsilon)(d³)^k, k=(-1)^epsilon(m-r)/3.
In E choose the shortest reduced syllable word (ties lexical) for x<ar>. Given reduced syllable word w of length L, search z=w(ar)^k for |k|≤L+1, reducing in C2*C3. This is exhaustive since |z|≥2|k|-L; anything outside cannot be shortest. Return z and edge exponent -k. Unique canonical representatives follow from total ordering and uniqueness of exponent in each coset. Encode a,r,r^-1 as 0,1,2.

The standard alternating right-transversal normal form for Γ modulo right D∞ ends in an E representative (or is empty): carry powers of edge to the right, combine neighbors of the same factor, drop trailing D∞. Prepending one of a,b,c (c=d^-1 b) and applying this algorithm yields an exact canonical coset. Breadth-first enumerate distinct cosets using canonical keys. Only exact duplicates pruned. Script springer-1979-odd-relator-abstract-cosets.js implements this with memoization.

Abstract coset ball through depth21:
{"hist":[1,1,2,4,8,16,32,64,126,252,504,1008,2006,4008,7992,15952,31824,63497,126687,252778,504330,1006273],"total":2017365,"cache":23}

The exact rational axis-pair orbit computation previously committed fc050d65 (2,017,365 pairs), has IDENTICAL layer counts:
{"hist":[1,1,2,4,8,16,32,64,126,252,504,1008,2006,4008,7992,15952,31824,63497,126687,252778,504330,1006273]}

The natural map Γ/D∞ -> K{coordinate axes} is surjective on each word-metric ball, since images of D∞ preserve the pair. Equal finite cardinalities prove injectivity on the entire radius21 ball, without any probabilistic assumption. If a projective word w of length≤42 evaluates to identity in K, split w=v^-1u with |u|,|v|≤21. Then u,v have equal rational axis pairs, hence equal abstract right cosets by the count equality. Therefore v^-1u∈D∞. The rational representation of D∞ is faithful (d diagonal eigenvalue ratio 36 of infinite order, b reverses endpoints), hence w=1 in Γ. Conversely every Γ relation holds in K. Thus the rational representation has no additional projective relator of length≤42. This is stronger than absence of a short parabolic or the E(11) membership test. It is not an unbounded presentation theorem.

## Why all-depth equality would matter
All-depth injectivity on cosets gives faithfulness Γ→K exactly by the same factor D∞ argument. Every finitely generated abelian subgroup of Γ is virtually cyclic: act on the amalgam Bass–Serre tree. An abelian group of elliptics fixes a vertex and lies in a virtually free vertex group. If it has a hyperbolic element, its centralizer preserves its oriented axis, and the kernel of translation fixes that axis pointwise. At each E-vertex along the axis two different incident edge stabilizers are distinct conjugates of <ar>. This cyclic subgroup is malnormal: in C2*C3, ar is primitive and hyperbolic; its axis stabilizer in the free-product tree is cyclic because edge stabilizers are trivial and no element conjugates ar to (ar)^-1 (cyclic syllables r versus r^-1). Distinct conjugates intersect trivially. Translation kernel is therefore trivial, so the abelian subgroup embeds into Z. In particular Γ contains no Z².

If Γ→K were faithful, K would be NIU: the previously established conditional arithmeticity alternative for K with U yields its full arithmetic preimage J11, which contains a rank≥2 split diagonal subgroup (e.g. appropriate powers of independent supported primes). Such subgroup contradicts the preceding theorem. All-depth faithful presentation or actual additional long relator remains an open subsidiary target. Even a proof of NIU for this K does NOT satisfy the original perfectness/all-representation hypotheses. 
