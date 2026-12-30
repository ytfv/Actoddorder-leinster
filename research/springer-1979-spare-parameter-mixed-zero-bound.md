# Finite mixed Plücker obstruction for a spare-prime one-parameter twist

This quantifies the remaining mixed obstruction in quotient 656456f3. It is not a proof of existence of a full deformation or unipotent.

Let T be a finite group-index table, with distinct projective labels x and actual nonzero rational vector v such that d_xy=det(xv,yv) is nonzero for all distinct labels. In a NIU subgroup this is possible for every finite projective table: each relative nonscalar fixes at most two lines, so finitely many excluded rational slopes. Signs of chosen SL₂ representatives are irrelevant for the valuation weights below, and the multiplicative map is odd.

Let φ₀ be an odd multiplicative map Q×→C×, and ℓ a REAL linear valuation functional (as in 656456f3). For real s define the exponential spare twist
  φ_s(q)=φ₀(q) exp(sℓ(ν(q))).
Put w_xy=ℓ(ν(d_xy)), symmetric in x,y since the valuation of -1 is zero. Then K_s(x,y)=φ_s(d_xy) is nonzero for all distinct labels. For each distinct quadruple the alternating Plücker equation is an exponential sum of three nonzero complex coefficients:
  A exp(s(w_ij+w_kl)) + B exp(s(w_ik+w_jl)) + C exp(s(w_il+w_jk))=0.
If the three real frequencies are not all equal, this exponential sum has at most TWO distinct real zeros. Indeed combine equal frequencies and remove any zero coefficient; it cannot vanish identically because one unmatched nonzero term survives. Project the complex coefficients to the real line by a real linear functional nonzero on each surviving coefficient. A real exponential sum with m distinct frequencies has at most m−1 real zeros: divide by the lowest-frequency exponential, differentiate and use Rolle inductively. There are at most three frequencies. Thus if at least three distinct real s solve all Plücker equations on T, every quadruple must have
  w_ij+w_kl = w_ik+w_jl = w_il+w_jk.
For ≥4 vertices this implies w_ij=r_i+r_j for real vertex weights. Explicitly take r_1=(w_12+w_13−w_23)/2, r_i=w_1i−r_1 for i≠1; cross equations with 1,2,3 give the identity for pairs involving 2 or 3, and with 1,2,i,j for the remaining pairs.

## Include actual multiplication paths

Assume T contains distinct projective anchors 1,a,b and all their translates s·1,s·a,s·b for a finite alphabet S. Here s denotes a generator, not the real parameter. Assume every vertex of T can be reached from 1 by a path of left S-translations staying in T (one can append such finite paths, as in the finite reconstruction lemma at 49759494). For each recorded path step x→sx, the shifted anchors lie in T by assumption. All w are invariant under simultaneous actual left translation whenever the labels are present, since determinant is invariant and possible lift signs have valuation zero. For the three anchors, invariance and additive vertex weights imply
  (r_{sx}−r_x)+(r_{sy}−r_y)=0
for each distinct pair among 1,a,b. These three equations imply r_{sx}=r_x for every anchor. For any other step x→sx, pair x with an anchor distinct from it; shifted labels are distinct as well. The same identity shows r_{sx}=r_x. Path connectivity gives r_x=r_1 for every x∈T. Therefore *every* exponent w_xy is the same constant.

Consequently, if on such a finite complete actual path table the spare functional gives even ONE differing relative bracket weight w_xy≠w_1a, at most two real values of the spare parameter can preserve ALL its Plücker equations. More explicitly some quadruple already cuts the entire real spare-parameter line to ≤2 possibilities. If the table includes all multiplication paths of a fixed trace pinning system, this obstruction is stronger than checking cyclic equations alone; all exceptional values still need to satisfy the full multiplication reconstruction and trace pin.

This applies even if φ₀,ℓ preserve all cyclic Lucas constraints and one actual mixed absolute determinant can be freely assigned. A uniform scaling of all K entries on a table changes no projective ratio or reconstructed trace; independently moving an absolute determinant is not enough to establish a genuinely nonuniform bracket weight. For the spare prime supplied by 656456f3, comparison of its effect on the mixed bracket versus an anchored cyclic bracket remains necessary. The proof does not bound the number of COMPLEX parameter zeros (nonreal parameters can give infinitely many), and does not show that either of the ≤2 real exceptions actually solves the mixed system. No full-H deformation or unipotent obtained.
