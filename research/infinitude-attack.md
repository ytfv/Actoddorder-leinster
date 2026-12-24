# Infinitude attack: fixed-core complement tower

Let V=C7×C13×C19 and H_t=V⋊C_(3^t), where the action factors through C3 and is given by multiplication by 2 mod 7, 3 mod 13, and 7 mod 19. Let A=C833.

For every t≥1, the kernel of the action is C_(3^(t-1)). The normal-subgroup count gives

\[
D(H_t)=2240\,\sigma(3^{t-1})+1729\,3^t.
\]
Since σ(3^(t-1))=(3^t-1)/2,

\[
\delta(H_t)=1+\frac{1120}{1729}\left(1-3^{-t}\right).
\]
This is strictly increasing in t. At t=3, δ(H_3)=833/513 and δ(C_833)=1026/833, so their product is 2. With C833 fixed, the Leinster equation holds iff t=3. The fixed-core tower with a fixed cyclic correction therefore cannot prove infinitude.

The Lean file Leinster/KernelTower.lean formalises strict monotonicity and this uniqueness statement for the rational ratio.

## What must change

To get infinitely many groups from this template, one must vary A_t and solve

\[
\frac{\sigma(|A_t|)}{|A_t|}=\frac{2}{\delta(H_t)}=\frac{3458\,3^t}{2849\,3^t-1120},
\]
while ensuring the normal-subgroup splitting argument still applies. The central quotients of H_t are 3-groups, so it is sufficient for A_t to have order coprime to 3; sharing 7, 13, or 19 is not itself an obstruction.

This is an exact rational-abundancy preimage problem. De Medts–Maróti identify this as difficult and note that even special rational targets are tied to open problems about odd perfect numbers. Their cyclic-extension algorithm is a search method, not an infinitude theorem: https://cage.ugent.be/~tdemedts/preprints/leinster.pdf

No infinite family has been proved here. The next computational task is a bounded exact backtracking search for A_t for t≠3, recording prime exclusions and 2-adic obstructions, then proving any pattern found. A finite list of hits would not establish infinitude.
