# Order-four branch: actual symmetric words and two-torus Cayley criterion

Status: new exact conditional trace-two / integral-trace criteria inside H, but no proof conditions occur. H faithful rational NIU Springer candidate. Prior note 3e454aff gave ambient rational trace-two conjugator quadric and structural order4 symmetric commutator family.

## 1. Two-torus actual parameter equation

For trace-zero nonzero matrices A,B with A²=δ_a I,B²=δ_b I, rational norm-one tori are Cayley-parametrized (away from −I) by
    C_A(r)=(I+r A)(I−r A)⁻¹
          = ((1+δ_a r²) I+2rA)/(1−δ_a r²).
Likewise for B. Direct trace multiplication gives
    tr(C_A(r)C_B(s))=2
iff
    δ_a r² + tr(AB) r s + δ_b s² = 0,
provided denominators nonzero. Equivalently det(rA+sB)=0. If A,B span distinct torus Lie directions and r,s nonzero, the product cannot be identity (would give same noncentral semisimple element and same torus). Thus if the two full rational tori are in H and their tracezero span contains a rational nonzero nilpotent, nontrivial U follows. For partial centralizer subgroups, the exact requirement is a ratio r/s among their allowed Cayley parameters solving that binary homogeneous quadratic, whose discriminant is tr(AB)²−4δ_aδ_b.

This transforms ambient conjugator norm condition into actual two-torus lattice condition. Full rational real quadratic torus would already give integral trace via units; actual H has only unknown subgroups of those tori. They are multiplicative subgroups, not closed under rational scaling in Cayley parameter. Symmetric trace-zero matrices span a positive definite real plane under tr(A²), so two independent symmetric directions alone have no nonzero nilpotent even real; must use nonsymmetric conjugate directions or ≥3 factors. Full uniqueness does not make parameter sets rationally complete.

## 2. Order4 with rational rotation torus

Suppose J∈H and J²=−I; rational GL₂-coordinate change gives J=[[0,−1],[1,0]]. Then H stable under transpose since gᵀ=Jg⁻¹J⁻¹. Let K=SO₂(Q), rational centralizer torus of J.

For g=[[a,b],[c,d]], set A=a+d, B=b−c and R=A²+B²=||g||_F²+2. A rational rotation r=[[u,−v],[v,u]] gives trace(gr)=A u+B v. Solving trace2 and u²+v²=1 yields
    (u,v)=(2(A,B)±s(−B,A))/R,
    s²=R−4=||g||_F²−2.
Hence for g∉K, a rational rotation making trace2 exists iff Frobenius deficit is a rational square, and the product necessarily nonidentity. If full K≤H and such g∈H exists, contradiction to NIU. With partial centralizer it suffices that either explicit rotation belong to H. Neither follows from local density of K∩H.

In complex coordinates g(z)=αz+β conj(z), α,β∈Q(i), determinant condition Nα−Nβ=1, Frobenius deficit=4Nβ. Thus NIU+full K forces nonsquare Nβ for every g outside K. It also forces Nα·Nβ nonsquare: for nontrivial rotation r, antilinear coefficient of g r g⁻¹ is αβ(conj r−r), whose norm is Nα Nβ times a nonzero rational square. For symmetric positive g, α rational, so the two conditions coincide. Symmetric split g has rational eigenvalues λ,λ⁻¹ and Frobenius deficit=(λ−λ⁻¹)²; hence any such actual g together with full K forces U. This still requires full anisotropic torus and a split symmetric element.

Words g^m r g^n for symmetric positive g show the remaining arithmetic complexity: write α_m=(λ^m+λ⁻m)/2, β_m=β U_m with U_m=(λ^m−λ⁻m)/(λ−λ⁻¹) rational. Then β(g^m r g^n)=β(U_(m+n)u+i U_(n−m)v). Norm square condition is B(U_(m+n)^2 u²+U_(n−m)^2 v²) square with u²+v²=1, B=Nβ. These are intersections of two quadrics, not automatically rationally soluble nontrivially. No complete full-K generation theorem established.

## 3. Actual symmetric palindrome family and exact determinant trace identity

Set C={ [J,g]: g∈H }; every c∈C is rational symmetric positive definite det1, since c=(g gᵀ)⁻¹. Conversely this representation supplies closure:
* inverse c(g)⁻¹ = c(g⁻ᵀ) (transpose-stability);
* if a,b∈C with b=c(g), then aba=c(a⁻¹g), since a symmetric in H.
Thus C closed under inverse and palindromic aba, not arbitrary products. Its generated subgroup D=<C> is normal in H by commutator product identity, noncentral and Zariski dense.

Write a=uI+A, b=vI+B, where A,B trace-zero symmetric matrices represented as vectors (d,w), (e,z) via [[d,w],[w,−d]]. Put r(A,B)=d z−w e. Direct determinant identity gives
    tr([a,b])−2 = −det(ab−ba) = −4 r(A,B)².
Also tr(Jab)=2 r(A,B) (trace of J times antisymmetric part), so exact in-group identity
    tr([a,b]) = 2−(tr(Jab))².
If r=0, a,b commute. If r=±1, commutator trace−2; in NIU it would be −I, impossible since then ab=−ba and positive a cannot be conjugate to −a (trace>0). If 2r integer of absolute value≥3, Ja b itself and commutator have globally integral traces and infinite order, solving the intermediate target. Rational torsion trace0 or−1 for [a,b] would require irrational r; trace1 possible at r=±1/2. Thus in hard finite-integral-section branch cross determinants avoid all half-integers except 0,±1/2 (and ±1 already excluded). This is a concrete exact arithmetic target on actual H's symmetric family.

Palindromic closure gives tracefree Vieta formula
    A_(aba)=B+tr(ab) A.
Proof: AB+BA=tr(AB)I, A²=(u²−1)I, so ABA=tr(AB)A−(u²−1)B; expand aba and extract tracefree part. Consequences:
    r(A,A_(aba))=r(A,B),
    r(B,A_(aba))=−tr(ab)r(A,B),
    r(X,A_(aba))=r(X,B)+tr(ab)r(X,A).
Thus the cross-determinant set supports weighted additions and trace multiplication along actual symmetric word operations. But coefficients tr(ab)≥2 for real positive matrices, and these are not arbitrary scalar choices. Even if Z-span of trace values or vector products is full Q, cannot infer individual cross determinant is half-integer. Perfectness of H and normal width of A do not yet convert these weighted additions into Euclidean algorithm closure.

At p≡3 mod4, c(g) has tr=sum of four entry squares of g; if g p-depth k>0, normalized rank-one mod p matrix factors, anisotropy of sums of two squares gives v_p tr c=−2k, as previous note. Palindromic formulas can change parity in ordinary products by tree axis overlaps; no homomorphism/perfectness contradiction.

## 4. Remaining exact targets

Any of the following would be a genuine positive conditional step:
* an actual pair of torus parameters satisfying the nilpotent-span ratio equation in section1;
* full rational rotation K and some actual g with square Frobenius deficit, or the explicit required rotation inside its partial centralizer;
* a cross determinant half-integer of magnitude≥1 in actual symmetric family, via its palindrome relations.

None presently follows from full Springer trace pinning, perfectness or local density. The trace2 norm quadric rational solution space remains ambient; the Cayley and cross-determinant formulations at least specify exact in-group parameter constraints needed rather than an external conjugator.
