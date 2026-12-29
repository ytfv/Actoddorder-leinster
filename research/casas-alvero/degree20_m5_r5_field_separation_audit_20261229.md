# Degree-20 M=5: field-separation audit for mask 193

**Status:** audit of a necessary-condition sieve; not a CA counterexample and not an exclusion of the mask.

## 1. The mask and the recorded data

Use the mask convention from the M=5 checkpoint: bit \(i-5\) is set exactly when derivative witness \(y_i\) uses the distinguished p=19 light residue \(1\). For
\[
J=193=2^7+2^6+2^0,
\]
the marked indices are
\[
J=\{5,11,12\},\qquad
F=\{6,7,8,9,10,13,14,15,16,17,18\}.
\]

The supplied census records 193 in the p=5 list and in the survivor lists for all six p=17 shapes (triple, exterior+, exterior-, cube, double+, double-). The signed-gradient checkpoint records
\[
L=\bigl((10,3),(18,6)\bigr)
\]
for this mask. The separate **degree20_m5_r5_E2_E3_checkpoint.json** puts 193 in **excludedE2** and records no E2 assignments for it.

The exact standard-library verifier in
**degree20_m5_r5_field_separation_audit_20261229.py**
recomputes the p=19 linear form directly from the normalized descent and checks those checkpoint entries.

## 2. Independent p=19 first-order calculation

Work in the truncated polynomial ring
\[
\mathbb F_{19}[z_6,z_7,z_8,z_9,z_{10},z_{13},z_{14},z_{15},z_{16},z_{17},z_{18}]
\big/\bigl(\text{terms of total degree at least }2\bigr).
\]
For \(i\in J\), set \(y_i=1\); for \(i\in F\), write \(y_i=z_i\). Start with
\[
b_{20}=1,\qquad b_{19}=-1,
\]
and apply, for \(i=18,17,\ldots,5\),
\[
b_i=-\sum_{j=i+1}^{20}\binom{20-i}{j-i}b_jy_i^{\,j-i}.
\]
Then form
\[
E=-1+\sum_{i=5}^{18}\frac{\binom{20}{i}}{19}b_i
\quad\text{in }\mathbb F_{19}.
\]
The constant term vanishes, and the complete degree-one part is
\[
\boxed{E_1=3z_{10}+6z_{18}.}
\]
In particular,
\[
(z_{10},z_{18})=(17,1)
\]
satisfies \(E_1=0\), since \(3\cdot17+6\cdot1=57=0\) in \(\mathbb F_{19}\). The other first-order coordinates can be set to zero for this check.

This is only a solution of the first homogeneous equation. It does not assert that the higher homogeneous equations can be solved, that the first-order vector lifts to a p-adic point, or that any characteristic-zero CA polynomial exists. It does show that the p=19 first-order equation by itself does not exclude this mask.

## 3. The cross-prime bridge that the E2 sieve needs

The p=19 variables \(z_i\) are first-order coordinates of witnesses that reduce to the heavy residue \(0\) at p=19. The p=17 data classify the residues of the same exact algebraic roots in a different residue characteristic. Retaining the **identity** of a witness across primes is important, but it does not identify these two numerical residues.

There is no unital field homomorphism
\[
\overline{\mathbb F}_{17}\longrightarrow\overline{\mathbb F}_{19}.
\]
Indeed, a unital homomorphism would carry \(17\cdot1=0\) to \(17\cdot1=0\), whereas \(17\cdot1\ne0\) in characteristic \(19\). Thus a p=17 residue value cannot simply be substituted as a p=19 tangent coordinate.

Inspection of **degree20_m5_r5_E2_E3_sieve.js** shows that its E2 test builds a fixed signed label table **ph**, a multiplication table **mm**, and evaluates quadratic terms using **mm[v[i]][v[j]]**. This is a computation in that label algebra. To turn it into a valid p=19 obstruction, one needs an explicit theorem showing that the actual p=19 tangent coordinates attached to the exact root classes satisfy precisely that label-algebra evaluation (or another proved map giving the same equations). The checkpoint and the M=5 research summary do not state such a bridge.

The valid cross-prime information supplied by an exact witness system is instead about **identity classes**. If witnesses \(i\) and \(j\) are the same exact root, then their reductions agree at p=17 and p=19 separately. If their p=17 reductions differ, they are certainly different exact roots. But equal p=17 reductions do not force equal exact roots, and p=17 residue values do not determine the p=19 first-order coordinates.

A sound joint model should therefore introduce exact-root classes \(r\), attach an independent p=19 tangent coordinate \(z_r\) to each relevant class and a p=17 residue \(u_r\) to the same class, and impose only the justified implications from shared class identity. The E2 polynomial must then be eliminated over the p=19 variables while respecting those equality classes; the p=17 shape restrictions can constrain the \(u_r\) and the partition, but cannot be used as numerical values for \(z_r\) without an additional theorem.

## 4. Precise remaining gap

Mask 193 is **not excluded by the verified p=19 first-order equation**. The current E2 checkpoint's empty assignment list is not, by itself, a characteristic-zero exclusion: its cross-prime evaluation requires the bridge described above. To close this mask one still needs either:

1. a rigorous derivation of the **ph/mm** substitution from the exact root-identity and p-adic lifting equations, followed by a complete higher-order contradiction; or
2. an exact elimination/resultant computation in a joint algebraic system that keeps p=17 residue variables and p=19 tangent variables separate, linked only by the common exact-root partition.

Until that is done, neither the E2 nor downstream E3/full-lift output should be promoted to a proof for this mask. No counterexample has been found, and the degree-20 conjecture remains unresolved.
