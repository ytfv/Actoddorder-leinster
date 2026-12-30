# Exact finite Plücker reconstruction for a pinned relative group table

This note makes explicit why private-prime freedom in determinant labels cannot by itself establish finite satisfiability with a changed fixed trace. It uses the full Springer finite-stage pinning condition. It does not prove the desired exotic representation.

## 1. Finite reconstruction lemma

Let P be a group with a finite presentation on generators S and relators R, mapping to H by the specified elements. We use the group elements of H merely as labels. Fix two anchor labels 1,a and finitely many path labels as follows:

* include s and sa for every generator and inverse generator s;
* for each relator r=s_m···s₁, include each successive left-translation path s_j···s₁ and s_j···s₁a, j=0,…,m;
* include inverse relator paths if inverses are treated as separate symbols;
* similarly include paths for a distinguished witness g, and for g² if using the trace ratio below.

All these labels form one finite subset T of H, with equal group elements identified as the same label. Suppose K:T×T→C is alternating, has the rank-two Plücker identities, and k=K(1,a)≠0. It is enough to require only the Plücker identities using the two anchors. Define vectors

  v_x=(K(x,a)/k, K(1,x))ᵗ.

The anchor Plücker identities give det(v_x,v_y)=K(x,y). In particular v_1=(1,0)ᵗ and v_a=(0,k)ᵗ form a basis.

For every generator s impose the finite invariance conditions

  K(s,sa)=k,
  K(s,sx)=K(1,x),   K(sa,sx)=K(a,x)

for each path step x→sx used above (including both anchor paths). Then there is a unique M_s∈SL₂(C) taking v_1,v_a to v_s,v_{sa}. The last two equalities say that M_s v_x and v_{sx} have equal alternating pairings with the basis v_s,v_{sa}; hence they coincide.

Induction along each relator path shows M_{s_m}···M_{s₁} fixes both anchor vectors, since its endpoint labels are 1 and a in H. Thus the matrices satisfy every relator of P and give a genuine determinant-one representation of the finite presentation. Inverse labels are consistent by their relator paths.

For the witness g, if K(1,g)≠0, Cayley–Hamilton gives the exact trace:

  tr M_g = K(1,g²)/K(1,g).

Indeed M_g²−(tr M_g)M_g+I=0 evaluated on v_1 and paired with v_1 gives the ratio. (A trace can also be read directly from anchor-coordinate matrices if the ratio vanishes.)

This lemma requires actual multiplication path labels. Without them, a rank-two configuration of independently chosen vectors need not represent the finite group table.

## 2. Application to determinant-character twisting

Let v=(1,n)ᵗ. For an odd multiplicative φ:Q×→C×, extended by φ(0)=0, define

  K_n(h,j)=φ(det(hv,jv)).

Alternation and simultaneous left H-invariance are automatic. For a fixed noncentral anchor a and a fixed witness g, their determinant quadratics are nonzero polynomials and thus are nonzero at all sufficiently large n (apart from at most finitely many roots). Then if K_n satisfies the finite Plücker identities on T above, the reconstruction yields

  tr M_g = φ(det(v,g²v)/det(v,gv)) = φ(tr g)

when tr g≠0, with the evident zero convention otherwise.

Under the full Springer hypothesis, fix g and a trace value different from the permitted traces on g. Finite algebraic compactness gives a finite set of actual group relators ruling out this trace on any determinant-one representation. More uniformly, the finite-stage trace-contraction statement pins the trace to the finite set of natural/trivial possibilities. Apply §1 to this actual finite presentation. Its finite group-index table T is independent of n. Thus for every sufficiently large integer n, the corresponding finite set of Plücker constraints already prevents φ from changing the witness trace to a forbidden value.

Consequently CRT independence of finitely many distinct centralizer-quadratic labels cannot prove all these finite patterns satisfiable with a nonstandard trace. The obstruction is not a shortage of private primes; the relevant equations encode the actual group relators.

## 3. Why homogeneous private-factor scaling is too weak

For a nonscalar semisimple g with distinct eigenvalues, all rational powers in its cyclic group satisfy

  det(v,g^m v)=u_m(tr g) det(v,gv)

where u_m is the usual Cayley–Hamilton recurrence, in particular u₂=tr g. Scaling every determinant value in the same centralizer polynomial class by one arbitrary factor leaves this trace ratio unchanged. Changing the fixed rational coefficient itself would require additional multiplicative-character freedom respecting the inhomogeneous Plücker equations.

Also, on any complete nonzero determinant family with at least four vertices, suppose a multiplicative scaling s_ij of pair entries is required to preserve all three Plücker summands by one common factor, i.e.

  s_ij s_kl = s_ik s_jl = s_il s_jk

for every distinct quadruple. Here s_ij=s_ji is nonzero. Such scales are vertex rescalings s_ij=r_i r_j (over C): fix one anchor, use the cross equations to show s_ij/(s_1i s_1j) is constant for i,j≠1, then absorb its square root into the anchor and other factors. Thus homogeneous preservation of Plücker equations gives only the ordinary rescaling of vector representatives. On a globally H-invariant nondegenerate free orbit, invariance of both kernels makes the ratios r_{hx}/r_x independent of x (their pairwise products equal 1), giving at most a one-dimensional sign twist. Perfectness makes such a twist trivial.

The actual desired deformation would therefore need genuinely inhomogeneous Plücker cancellation while all multiplication-path constraints remain valid. This is exactly a nonstandard finite-stage representation problem, not an independent multiplicative label-assignment problem.

No arithmetic construction of such a compatible determinant family, or of a short projective collision, is obtained here.


## 4. Slope-independent elimination, even with full private-prime freedom

For a fixed finite table of group-index labels, omit scalar differences whose determinants vanish identically. Write each remaining determinant polynomial as

  d_h(n)=c_h P_{T(h)}(n),

where P_T is a chosen primitive integral polynomial for its centralizer class and c_h∈Q×. Under NIU, distinct centralizer quadratics have no common projective root: a shared eigenline would force the matrices to commute (otherwise the triangular commutator in that eigenbasis yields a nonidentity unipotent). Thus the distinct polynomial factors are those used in the private-prime CRT argument.

Let p₁,…,p_s be the finite prime support of all the c_h. Introduce variables u_i=φ(p_i)∈C× and z_T=φ(P_T(n))∈C×. Every finite determinant kernel entry becomes

  φ(d_h(n)) = sign(c_h) ∏ u_i^{v_{p_i}(c_h)} · z_{T(h)}.

Consequently every Plücker/multiplication-path equation is a Laurent polynomial equation in these variables whose coefficients and monomials are *independent of n*. This is the exact fixed algebraic system after removing the exceptional slopes where a chosen factor vanishes.

At a CRT slope with a separate prime outside {p_i} dividing each P_T(n) and none of the others, there is no additional multiplicative restriction on the z_T: prescribe all u_i and all z_T, and choose the value of φ at each private prime to be the required nonzero complex root, assigning 1 to other unspecified primes. Thus even maximal private-prime flexibility realizes only the points of that fixed Laurent polynomial system. It does not change its equations as n varies.

By §1 the equations from a pinning table already imply the finite allowed trace condition on the appropriate Laurent monomial in the u_i (the witness trace ratio). Over C, Nullstellensatz puts a power of the corresponding trace-pinning polynomial in the ideal generated by the finite Laurent equations (on the nonzero-anchor localization). This elimination concerns the rational coefficient variables u_i, not a nontrivial polynomial equation for n. The natural point u_i=p_i and z_T=P_T(n) satisfies the system at every ordinary slope, giving just the familiar base-vector curve of the natural representation.

Trying to specialize n at a root of the anchor determinant does not necessarily open a nonstandard representation component. Choose two anchors a,b having no common complex eigenline, and include both finite reconstruction path tables. Their anchor determinant quadratics have no common projective zero. At every projective slope at least one natural anchor remains nonzero, allowing the same finite relator and trace reconstruction on that chart. Individual zero determinant labels may require treating a collision stratum separately, but a vanishing anchor alone is not a representation deformation.

Hence neither elimination nor private-prime independence forces a rational stabilizer slope. To obtain the required nonstandard trace, one would have to establish a new solution of the actual fixed polynomial relation system despite its finite pinning property, or show a different genuine incompatibility within the hypothetical H. No such argument is obtained.
