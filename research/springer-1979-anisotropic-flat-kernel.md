# Anisotropic rotation flat obstruction (30 Dec 2026)

Continue the full-rational-commensurator truncation setting L=H_S≤G=PSL₂(Q), finite S≠∅ and B=G//L, q_S:B→∏_{p∈S}PSL₂(Q_p), invisible kernel N_S. Assume NIU and Wang's already independently checked arithmeticity step. By 6e5a264d, L is real-discrete and Zariski-dense. The earlier split diagonal scale argument does not exhaust the consequences: **every rational infinite-order real elliptic element has nontrivial scale**, and imaginary-quadratic rotation tori force arbitrarily high external flat rank in N_S.

## 1. Elliptic scale obstruction

Let g∈G have infinite order with relatively compact cyclic subgroup in PSL₂(R). If s_B(g)=s_B(g⁻¹)=1, Willis simultaneous tidiness gives a compact open V normalized by g. Its rational pullback L'=G∩V is commensurable with L and therefore real-discrete and Zariski-dense. The normalizer of L' in PSL₂(R) is discrete: choose two noncommuting members whose joint centralizer is trivial (Zariski density supplies such elements); any sequence of normalizing matrices approaching 1 eventually fixes both by conjugation, because their conjugates lie in discrete L'. Hence that sequence is eventually 1. Since g normalizes L', its infinite cyclic subgroup would lie in this discrete normalizer, impossible for a relatively compact cyclic subgroup. Thus g is not uniscalar.

B is unimodular: its modular function restricts to a homomorphism on the dense simple rational G, so vanishes there and by continuity everywhere. In particular s_B(g)=s_B(g⁻¹)>1 for all such g.

The same reasoning applies to any compact real rational torus T(Q): it meets the canonical open compact stabilizer in a finite group (a real-discrete subgroup of compact T(R)). A sufficiently small open neighborhood avoids those finitely many nonidentity points, making T(Q) discrete, hence closed in B. This does not require the torus itself to be a subgroup of L.

## 2. High-rank flats from a single compact real torus

Take the rational rotation torus T={[[a,-b],[b,a]]:a²+b²=1}, modulo scalars. For each prime q≡1 mod4 outside S, choose Gaussian integer π_q of norm q, so π_q and its conjugate are nonassociate. The rational norm-one number z_q=π_q/conj(π_q) represents a real rotation and is integral at every rational prime other than q. For distinct such primes, their rotations are multiplicatively independent even modulo roots of unity, by Gaussian prime ideal valuations. Infinitely many such primes exist by the elementary infinitude argument for primes 1 mod4. Any finite selection of r of them generates D≅Z^r in G. Every nonidentity element of D is infinite-order real elliptic, hence nonuniscalar in B by §1.

A finitely generated commuting group of automorphisms of a tdlc group is flat (Willis simultaneous tidy theorem). Thus inner conjugation by D gives a rank-r flat in B, all of whose nontrivial rational representatives are real elliptic. This contrasts with the earlier split torus flat, where a real scale factor tends to zero or infinity.

Since every member of D is integral at the primes S, its visible cyclic image in ∏_{p∈S}G_p is relatively compact. Hence both its contraction groups in B lie in N_S. As in quotient ac672fad §6, the same contraction groups compute the scale of the restricted automorphism on N_S (Baumgartner–Willis, https://arxiv.org/abs/math/0302095, Proposition 3.21(3)). Consequently D acting externally on N_S is flat of rank r, with both contraction closures noncompact for every nonidentity element. In particular these are not merely split rational diagonal external flats: infinitely many independent directions may all be chosen inside one compact real rotation torus.

## 3. Limitation

A compact real torus is not compact in B's topology. Its dense rational points are discrete there, and every infinite-order element scales nontrivially in the invisible kernel. These statements exclude approaches assuming the kernel only detects real hyperbolic/split diagonal directions, or assuming continuity of this scale on the rational real torus. No theorem currently forces such continuity; general nonlinear compactly generated tdlc groups can have infinite flat rank. Thus this is an additional structural restriction on the remaining full-commensurator branch, not a contradiction or proof of the main existence assertion.
