# Generic faithfulness of the odd-relator amalgam over Q(s)

Dec 30 2026. This is an all-word proof for the RATIONAL FUNCTION family, not for its specialization s=6. No specialization theorem for this infinite group is asserted.

Let s be an indeterminate, F=Q(s), a=s³/(s⁶−1), b=1+a², A=[[a,−1],[b,−a]], B=[[0,1],[−1,0]], d=diag(s⁻¹,s). Put t=d³, C=Bd up to projective sign. These give a projective representation of
  Γ=<A,B,d | A²=B²=(Bd)²=(Ad³)³=1>
    = D∞ *_{<d³>=<Ar>} (C2*C3),
with r=At, since tr(At)=a(s⁻³−s³)=−1. The finite quotient to order-six dihedral D∞/<d³>, killing E=<A,t>, has kernel N the six E_i^σ copies amalgamated over common <t>, as established in the preceding notes.

## Valuation at a cyclotomic divisor

Use the discrete valuation on F at Φ3(s)=s²+s+1. The residue field is Q(ζ), characteristic zero, where ζ is a primitive cube root of unity. In particular v(a)=−1; s is a valuation unit and ζ² has order3. The Bruhat–Tits tree of the completed local field has infinite valency, but geodesic and Bass–Serre arguments do not require local finiteness.

Write U=[[1,0],[a,1]], J=[[0,−1],[1,0]], Q=diag(1,a). EXACTLY
  U^-1 A U=J,
  U^-1 t U=[[s⁻³,0],[1,s³]].
So E fixes w=U v0, distance2 from standard vertex v0, with inward midpoint x+=Q v0. At x+ the direction to w is line (1,1), and w_i^+=d^i w for i=0,1,2 have distinct residue directions (1,ζ^(2i)). Their negative-orientation versions d^i B w are three distinct leaves adjacent to x−=B x+, opposite x+ at v0. The common edge subgroup <t> fixes the entire six-leaf tree. These claims follow by exactly the lattice computation in springer-1979-six-copy-local-tree-combination.md, replacing finite p with the Φ3 valuation.

In U coordinates at w, the direction toward x+ is line e2. Since residue s³=1, t reduces to lower unipotent V(1), while A reduces to J. Thus any E factor moves the inward edge iff its upper-right residue entry is nonzero. For an abstract nonedge element of E, choose expression of minimum A-count and strip exterior t-powers; it takes the form
  A t^{n1} A ... t^{nk} A,
  |n_j|≥2.
Indeed n=0 reduces by A², n=±1 reduces A t^±1 A to a word with one A by the cubic relation and its inverse. An expression with no A would be in the edge. The upper-right residue entry is ±K(n1,...,nk), the integer continuant K0=1, K1=n1, Kj=nj K_{j−1}−K_{j−2}, as direct multiplication of J V(n) shows. Since every |n_j|≥2, |K1|>|K0| and |Kj|≥2|K_{j−1}|−|K_{j−2}|>|K_{j−1}| inductively. Thus the integer K never vanishes. For k=0 its value is1. Residue characteristic ZERO makes this an actual nonzero residue. Exterior t-powers fix the inward edge, so every abstract nonedge E element is good. Conjugating gives the same for all six copies.

## Faithfulness theorem

The edge generator t has infinite order (its eigenvalue ratio s⁶ is not a root of unity). The previous inward-edge test shows every abstract nonedge element of E is nonidentity. Hence E and all its copies embed faithfully. For any nontrivial element of N, cyclically reduce its amalgam normal form. If conjugate into one copy, it is nonidentity. Otherwise its cyclically reduced form consists of at least two nonedge factors with adjacent distinct copies (including last-to-first). Every factor is good. Translate the segments joining consecutive leaf vertices by prefixes of the factors; at every junction, inward directions differ because the next factor moves the inward edge. All cyclic translates also have distinct junction directions. Hence the concatenation is an invariant bi-infinite geodesic and the group element translates it by the positive sum of leaf distances (2 same orientation,4 opposite). In particular it cannot be identity. This proves injectivity on N at ALL word lengths.

If an abstract k∈Γ maps to identity, its sixth power belongs to N and therefore is abstractly identity. So k is finite order; in the Bass–Serre tree of Γ it fixes a vertex and is conjugate into D∞ or E. Both vertex embeddings are faithful (D∞ obvious from d infinite diagonal and B swapping axes, E above). Therefore k=1. QED.

## Consequences for specialization and character pinning

For every abstract nonidentity w∈Γ, its rational matrix W(s) is not projectively scalar. At least one of the rational functions W12(s), W21(s), W11(s)−W22(s) is nonzero. After clearing denominators, any scalar specialization at a nonzero parameter s with s⁶≠1 must be a root of a nonzero polynomial in Q[s]. Thus for each additional rational relation only finitely many parameters can realize it. All but countably many complex parameters are faithful; this does NOT prove that any rational parameter, let alone s=6, is faithful. Countably many bad polynomials could cover every rational parameter.

For the actual K(6), if ANY extra abstract relation w exists, that single relation already cuts the indicated one-parameter representation family to a finite set of parameters, and hence pins finitely many possible values of tr(d)=s+s⁻¹ in that family. If NO extra relation exists, this family gives genuinely varying traces and the abstract virtually-hyperbolic amalgam does not have the full Springer property. This is a rigorous relation-pattern / character-pinning dichotomy for the subsidiary candidate only. It does not say that one relation pins the entire character variety of K(6).

One may broaden the algebraic family by replacing offdiagonal entries of A by −z and b/z (z≠0), keeping B fixed. The same defining relator holds because trace(At) is unchanged. Generic faithfulness over Q(s,z) follows by specializing z=1: any rational-function identity in the broad family would hold in the already faithful one-parameter family. Thus every additional relation at the pair (s,z)=(6,1) defines a proper algebraic subset in the two-parameter space as well. It need not isolate the pair (6,1).

The principal unresolved arithmetic step remains exactly the rational specialization. At 31/43, the corresponding integer continuants can reduce to zero, so the characteristic-zero tree proof cannot simply be transferred. Even if K(6) were shown faithful/NIU, K has not been made perfect or representation-unique and is not a counterexample to the original question.
