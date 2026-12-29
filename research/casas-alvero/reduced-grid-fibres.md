# Degree-five regression: first-change-compressed local fibres

This note records an exact implementation check of the published first-change grid reduction, combined with the local-fibre screen in `local_grid_fibres.py`.

For degree five:
- there are 15 restricted-growth witness words;
- the full coefficient grid has 6 points per word, hence 90 grid specialisations;
- the first-change theorem selects 27 centres in total;
- the reduced driver retains all 15 premise-fibre checks and tests only those 27 centres.

The exact SymPy-over-ℚ computation reports all 15 premise fibres and all 27 reduced-grid fibres globally zero-dimensional. The three tests in `test_reduced_grid_fibres.py` also verify that every selected centre belongs to the full grid, that there are no duplicate centres, and that the count is 27 rather than 90.

This is a regression/implementation result for degree five, not a new Casas–Alvero theorem. Degree five is already settled; the purpose here is to make the published reduction executable before extending it to higher degrees. A positive-dimensional global fibre would remain inconclusive for local isolation.
