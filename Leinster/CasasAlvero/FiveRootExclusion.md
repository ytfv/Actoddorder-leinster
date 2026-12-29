# Degree 20: exclude exactly five distinct roots

**Result:** an unconditional exact-algebra exclusion of the five-distinct-root case in degree 20. It does not solve the degree-20 case or the unrestricted Casas–Alvero conjecture. The finite Gröbner calculations are currently computer-assisted rather than formalized in Lean.

## Proposition

A degree-20 Casas–Alvero polynomial over a characteristic-zero field cannot have exactly five distinct roots.

No global root-multiplicity bound is assumed. If the five distinct roots have positive multiplicities m₁,…,m₅ summing to 20, then each mⱼ ≤ 16, because the other four roots each contribute at least one to the degree.

## Reduction to two variables

Let α₁,…,α₅ be the distinct roots, with multiplicities m₁,…,m₅. The Hasse derivative of order 19 is linear. Its root is the weighted centroid of the roots, and the Casas–Alvero condition forces this centroid to be a root. Translate it to 0 and scale a second distinct root to 1. Write the other three roots as x,y,z. The centroid equation gives
\[
m_2+m_3x+m_4y+m_5z=0,
\qquad
z=-\frac{m_2+m_3x+m_4y}{m_5}.
\]

For a root αⱼ, let Δⱼ be the multiset containing mₗ copies of αⱼ−αₗ for each ℓ≠j. Expanding at αⱼ,
\[
f(\alpha_j+T)=T^{m_j}\prod_{\ell\ne j}
(\alpha_j-\alpha_\ell+T)^{m_\ell}.
\]
Therefore, whenever k ≥ mⱼ,
\[
H_k f(\alpha_j)=e_{20-k}(\Delta_j).
\]
Since every mⱼ ≤ 16, this identity applies at every root for k=16,17,18. Define Eⱼ,ₛ=eₛ(Δⱼ), for s=2,3,4. The common-root conditions for derivative orders 18,17,16 require some witness indices j₁₈,j₁₇,j₁₆∈{0,…,4} such that
\[
E_{j_{18},2}(x,y)=E_{j_{17},3}(x,y)=E_{j_{16},4}(x,y)=0.
\]
All these equations have rational coefficients after eliminating z.

## Exact finite enumeration

There are 84 unordered partitions of 20 into five positive parts. The script enumerates 885 ordered multiplicity tuples: the first entry belongs to the centroid root, the second to the root normalized to 1, and the remaining three multiplicities are sorted because the corresponding roots are interchangeable.

For each tuple, there are initially 5³=125 possible choices of the three derivative witnesses. A further valid normalization reduces this to 32 representatives:
- If the order-18 witness is not the centroid, relabel it as root 1.
- Otherwise, if the order-17 witness is not the centroid, relabel it as root 1.
- Otherwise, if the order-16 witness is not the centroid, relabel it as root 1.
- If all three witnesses are the centroid, choose any non-centroid root as the normalized root.

The remaining three roots can then be relabelled arbitrarily, which is already quotiented out by sorting their multiplicities. The regression test explicitly maps all 125 raw witness assignments to these 32 representatives.

For each of the 885 tuples and 32 representatives, the script computes the exact Gröbner basis over Q of
\[
(E_{j_{18},2},E_{j_{17},3},E_{j_{16},4})\subseteq\mathbb Q[x,y].
\]
All 28,320 ideals have Gröbner basis {1}. Thus no witness assignment has a common zero over the algebraic closure, and no degree-20 CA polynomial can have exactly five distinct roots.

The earlier independent run checked all 125 raw assignments for all 885 tuples (110,625 ideals); every one was also the unit ideal. A separate F5B Gröbner-basis run on a deterministic sample of 100 raw assignments independently returned {1} in every case.

## Files and reproduction

- five_root_exclusion.py — exact rational construction and exhaustive Gröbner-basis check.
- test_five_root_exclusion.py — profile coverage, witness-normalization coverage, direct Hasse-coefficient identity check, and full exact regression.

The Python CI installs SymPy 1.14.0 and runs the complete test suite. Reproduce locally with:

python3 -m pip install sympy==1.14.0
python3 -m unittest discover -s Leinster/CasasAlvero -p "test_*.py" -v

Castryck–Laterveer–Ounaïes (Math. Comp. 83 (2014), Theorem 13) already prove that a complex CA polynomial has at least five distinct roots. Combining that theorem with this degree-20 five-root exclusion gives: any degree-20 CA polynomial must have at least six distinct roots.

The unrestricted Casas–Alvero conjecture remains open. The next degree-20 target is six distinct roots; there are 90 unordered six-part multiplicity profiles of 20.
