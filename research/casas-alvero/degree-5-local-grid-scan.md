# Degree 5: exact local-grid-fibre screen

**Status:** completed exact symbolic scan; regression result only, not new progress on the characteristic-zero conjecture (degree 5 is already covered by the prime-power theorem).

## Exhaustive scope

After fixing the first selected label to (j_1=1) and the unused label to (u=5), relabelling the remaining selected labels is represented by restricted-growth words. There are 15 such words, corresponding to the 15 set partitions of five positions. This covers all raw witness words up to the coordinate-permutation symmetry.

The coefficient grid is

[
mathscr G_5={4}	imes{3,3/2}	imes{2,1,2/3},
]

so there are six grid points. For each of the 15 word representatives, the scan checks:

- the premise fibre at (mathbf c=(1,1,1));
- each of the six specialized fibres at (mathbf cinmathscr G_5).

Thus the computation contains 15 premise checks and 90 grid checks.

## Result

Every one of these 105 rational polynomial ideals is globally zero-dimensional over (mathbb Q), as computed by exact Gröbner bases in grevlex order. Since the origin belongs to each fibre, global zero-dimensionality implies that the origin is isolated. No positive-dimensional cases remain for local analysis in degree 5.

By Ghosh's pointwise local criterion (Lemma 7.6), the grid fibres therefore give the required local estimates in this degree. The premise at (mathbf c=mathbf 1) is also verified for every word. This is a computer-verified degree-five instance of Hypothesis L.

## Reproduction

From this directory, with Python 3 and SymPy 1.14 or later:

```sh
python local_grid_fibres.py 5
python -m unittest -v
```

The script constructs every (Q_{i,u,mathbf c}) from its elementary-symmetric-polynomial definition over exact rationals. The test suite checks the orbit and grid counts, one explicit polynomial identity, the complete 105-fibre scan, and the important logical point that a positive-dimensional *global* fibre is not automatically a local obstruction at the origin.

## Limitation

The scan currently implements only degree 5. It deliberately treats a positive-dimensional global fibre as **inconclusive**, not as failure of local isolation: an affine fibre can have a positive-dimensional component away from the origin while the origin itself remains isolated. Such cases require a local standard basis or an explicit local certificate. This is the main technical gap before extending the computation to degree 6.
