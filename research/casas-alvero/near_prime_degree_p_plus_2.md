# Exact finite-characteristic classification in degree p+2

**Status:** Direct proof; independent review requested. This is a necessary characteristic-zero multiplicity-profile condition, not a solution of the full Casas–Alvero conjecture.

Let p>2 be prime and let F be a monic degree p+2 polynomial over an algebraically closed field of characteristic p with a common root with every proper positive Hasse derivative. Then up to translation,
\[
F=X^p(X^2+b)\quad\text{or}\quad F=X^2(X^p+c).
\]
In particular every nonmonomial solution has a residue-root block of multiplicity exactly p, and its complement has total weight 2.

Proof. Lucas vanishing gives support only at exponents 0,1,2,p,p+1,p+2. Because p+2 is nonzero in the field, the degree-one Hasse derivative (order p+1) has a unique root; translate that root to zero. The X^{p+1} coefficient then vanishes, and its being an F-root forces the constant coefficient to vanish. Hence
\[
F=X^p(X^2+b)+cX^2+dX.
\]
The Hasse derivatives of orders 1,2,p are respectively
\[
2X^{p+1}+2cX+d,\qquad X^p+c,\qquad X^2+b.
\]
If b=0, let γ be the unique root of X^p+c. Evaluation of F at γ yields dγ=0. If d≠0 then γ=0 and c=0, but at any common root θ of F=X(X^{p+1}+d) and H_1F=2X^{p+1}+d, θ cannot be zero and X^{p+1}=−d gives H_1F=−d≠0. Thus d=0 and the second displayed form results.

If b≠0, choose β with F(β)=H_pF(β)=0. Then β≠0, b=−β², d=−cβ. If c=0 then d=0 and the first form results. Otherwise evaluate F at the unique root γ of H_2F: F(γ)=−cb+dγ=cβ(β−γ). Hence γ=β, c=−β^p, d=β^{p+1}. Scaling X by β yields
\[
F=X^{p+2}-X^p-X^2+X,qquad H_1F=2X^{p+1}-2X+1.
\]
The candidates 0 and 1 are not roots of H_1F, while −1 is not a root of F since p is odd and −2≠0. At any other F-root θ, divide `θ^p(θ²−1)=θ(θ−1)` to get θ^p=θ/(θ+1). Hence H_1F(θ)=(1−θ)/(θ+1)≠0, contradiction. This proves necessity. Conversely both listed forms are CA: for the first, all positive Hasse orders <p vanish at 0, H_pF shares the nonzero quadratic root, and H_{p+1}F vanishes at 0. For the second, H_1F vanishes at 0, H_2F shares the p-fold root, all orders 3 through p−1 are identically zero, and H_pF and H_{p+1}F vanish at 0. Monomial cases included.

Transfer. For a characteristic-zero nontrivial CA polynomial of degree n=p+2, choose an algebraic realization preserving roots and witnesses and normalize p-adically with at least two distinct residue roots. Apply the classification to the nonmonomial reduction. At least one original subset of root-label multiplicities sums exactly 2: either one double root or two simple roots. In the residue picture the other labels of total weight p coincide; the remaining two units of weight are either both at the centroid or at the two distinct opposite quadratic roots. No assumption that a large residue block was forced is needed.

Generalization to n=p+u for u≥3 remains open here.