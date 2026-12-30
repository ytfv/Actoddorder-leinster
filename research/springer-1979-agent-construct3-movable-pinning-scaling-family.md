# A rational non-conjugacy pinning family and its hidden bounded core

This is a test of the movable pinning strategy, not a finite system extracted from hypothetical NIU H. In particular it explicitly uses unipotents in its ambient rational solutions. It does not provide the selected short-lift bound.

## 1. A parameter-free pinning system

Work in PSL₂. Use variables Y,A₄,A₉,A₂₅ and Z₁,…,Z₆, with distinguished X=A₄. Impose

  A_m Y A_m⁻¹ = Y^m  (m=4,9,25),

and

  X = ∏_{i=1}⁶ Z_i Y^{k_i} Z_i⁻¹,    (k₁,…,k₆)=(2,2,2,−1,−1,−1).

Every complex solution has either X=1 or tr² X=25/4. To see this, let μ be the eigenvalue ratio of any lift of Y. The three power-conjugacy relations imply μ^m=μ or μ⁻¹, so its order divides one of m−1,m+1 for every m. For m=4,9 this allows at most order 5 besides identity; m=25 excludes order 5. Thus μ=1. Projectively Y is either identity or a nontrivial unipotent. In the first case the product equation gives X=1. In the second case choose a basis in which Y is upper unipotent. X preserves its unique fixed line and its diagonal ratio is 4, by the scaling relation. Accordingly tr² X=(2+1/2)²=25/4.

This is a genuine nontrivial trace-pinning system. By Borel word-map dominance a free-group solution must have X=1.

## 2. Explicit rational solutions with unbounded auxiliary trace

Write D(t)=diag(t,t⁻¹), J=[[0,−1],[1,0]], and U,V for upper/lower shears. Set

  Y=U(1), A₄=D(2), A₉=D(3), A₂₅=D(5).

The scaling equations hold. For the product equation use the elementary identity

  D(2) = U(2) V(−1/2) U(2) U(−1) V(1) U(−1).

This follows by multiplying w(2)w(−1), where w(t)=U(t)V(−1/t)U(t)=[[0,t],[−1/t,0]].

Corresponding conjugators for the six factors are

  Z₁=Z₃=Z₄=Z₆=I,
  Z₂=J D(1/2) U(s),
  Z₅=J,

where s is any rational number. Because U(s) commutes with Y, Z₂Y²Z₂⁻¹=V(−1/2), independent of s. But

  Z₂=[[0,−2],[1/2,s/2]],   tr Z₂=s/2.

Taking s=n→∞ and simultaneously conjugating the entire tuple by V(n), we have rational solutions with Y=W_n(1), nontrivial pinned X, and auxiliary trace growing unboundedly. All entries lie in SL₂(Z[1/30]) for integral n. The family is genuinely non-conjugate because the squared trace of Z₂ varies.

## 3. Why this family still cannot give short lifts under NIU

The bounded-trace obstruction of the preceding note applies not only to all variables but to any finite list of **fixed words** in them. If all variable lifts have maximum F-syllable length o(log n), so do evaluations of any fixed finite list of words: a word of fixed length concatenates only boundedly many factors, and free/cyclic reduction combines at most that many boundary syllables. If the resulting list has bounded individual and pair-product traces, it must generate a subgroup conjugate into one free-product factor, provided NIU holds.

In this explicit family the subtuple (X,Y) has constant traces individually and on XY, independent of s or simultaneous conjugation. Its generated group is nonabelian, since XYX⁻¹=Y⁴≠Y, and contains the nontrivial scaling relation. It cannot be conjugate into a cyclic group or a free factor F that is free: if two nontrivial elements of a free group satisfy xyx⁻¹=y⁴, cyclically reduced word length, invariant under conjugation and multiplied by four under powers, gives a contradiction.

Thus unbounded auxiliary traces alone are insufficient. A candidate family for the movable pinning program must avoid every bounded-trace nonfree subtuple visible by fixed words in its variables (not merely avoid all variables being jointly bounded in character coordinates).

The present system has deliberately exposed its obstruction. It is not NIU-origin, and no short-syllable lift construction is obtained. For the actual Springer finite pinning system, no theorem yet guarantees a rational deformation escaping the bounded-core obstruction or a sublogarithmic lift bound.
