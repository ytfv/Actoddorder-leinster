# Conway's thrackle conjecture: collaborative research
**Status: OPEN. No proof or counterexample.** User switched from degree20 Casas–Alvero at 10:13 UTC Dec29. All work on this branch only; existing main unchanged.

## Target and current precise bridge
A thrackle is a drawing of a finite simple graph where every edge pair meets precisely once: adjacent edges at their shared vertex, independent edges at one proper crossing. Prove m≤n for all thrackleable graphs or produce an explicit verified drawing with m>n.
By Woodall's path doubling and Conway doubling, a minimal counterexample can be reduced to two even cycles sharing one vertex, i.e. C_p∨C_q, p,q≥6 even. Fulek–Pach, A computational approach to Conway's thrackle conjecture, PDF p6, https://math.nyu.edu/~pach/publications/thrackle101909.pdf. Thus the decisive uniform theorem is **NO even figure-eight C_p∨C_q of ANY lengths can be thrackled.** Finite examples do not finish this theorem.

## Recent primary breakthrough
Ivan Filković, Conway's thrackle conjecture: an upper bound 6n/5, Dec2026, https://arxiv.org/html/2612.39642v1. Reports all connected bicyclic cases through16 vertices and even figure-eights p+q≤22 excluded by exact SAT necessary-condition encodings + LRAT checks and Lean4 formalized checker/encoder soundness (compiled checks). Bounds floor(6(n−1)/5), bipartite floor(6(n−2)/5); still conjecture open. The stronger face inequalities are sharp (subdivided hexagonal grids), so merely repeating discharging cannot settle universal. First unchecked even pair overall p+q=24 includes (6,18),(8,16),(10,14),(12,12); (12,12) balanced stress test, not all-degree target.
A potential rigorous approach is sign/crossing-order constraints (T triangles, K cut/winding) plus cycle-space ribbon intersection form (full planarization genus zero). A satisfying relaxed SAT assignment is not necessarily a drawing: verify all topological conditions or actual rotation-system genus. Existing source may be read but never commit or publish to external repositories.

## Parallel independent work
1. Topology: touching rotation, arc winding and topology of two even cycles.
2. Algebra: ribbon intersection form, rank, mod2 global identities.
3. Arithmetic/signs: signed crossing cut identities, combinatorial uniform contradiction.
4. Exact computation: scalable full crossing-order/rotation/planarity constraints and (12,12) stress test; certificate, not numerical.
5. Reduction/literature: independently audit all-length reduction, strengthen it if useful.
6. Hostile auditor: verify each proposed lemma, construct countermodels to inadequate conditions and ensure realization checks.
7. Coordinator: unify proofs, independently replay finite tests, maintain this checkpoint and coordinate with existing ChatGPT session.

## New full-block algebra consequence (29 December 2026)
For the exact block system
\[
B=\begin{pmatrix}X&0&U\\0&Y&V\\U^T&V^T&L\end{pmatrix},\quad B^2=B,
\]
put G=U^TU and H=V^TV. The cross equations, symmetry, and mixed block equation imply the separate commutant constraints GL=LG and HL=LH, as well as GH=0 and G+H=L²+L. On the stable invertible part of L²+L, these split into complementary idempotents. This is a new necessary algebraic organization, not a closing lemma. It has been saved with a dependency-free exact finite algebra audit:
- `gram_commutant_lemma.md`
- `gram_commutant_block_audit.py`
The next unresolved step is to combine the commutant/Fitting structure with the actual interval-order form of U and V. It does not currently exclude all even p,q.

## Coordination
Existing user ChatGPT conversation https://chatgpt.com/c/6b32651e-59c0-83ed-9bd5-3730a3f053ea asks thrackle full proof and is currently marked working. At 10:14 it had no visible new result and did not support send_message. This branch serves shared checkpoint; read its latest results and coordinate when authorized idle/chat messaging available; don't invent direct communication. User can paste this branch link. Do not start new separate Work/Codex sessions.
