# Gauss–Kuzmin–Wirsing computation attempt

This directory contains an exploratory driver that reuses the published
[ GKWExperiments.jl ](https://github.com/orkolorko/GKWExperiments.jl)
implementation rather than reimplementing its discretisation.

## Run locally

Clone the upstream project alongside this repository, instantiate its pinned
Julia environment, then run:

```bash
julia --project=/path/to/GKWExperiments.jl -e 'using Pkg; Pkg.instantiate()'
GKW_K=1280 GKW_PRECISION=2048 julia \
  --project=/path/to/GKWExperiments.jl --startup-file=no \
  research/gkw-record/finite_section_attempt.jl
```

The script uses `gkw_matrix_direct_fast` with threaded column assembly, then
the upstream BigFloat Schur routine. `GKW_K=1280` means a 1281 by 1281
Galerkin matrix. The default working precision is 2048 bits.

## Run on GitHub Actions

Open **Actions → GKW high-precision record attempt → Run workflow**. The
workflow checks out the upstream numerical package, instantiates its pinned
environment, runs the script, and uploads the text result as an artifact.
The default inputs are K=1280 and 2048 bits; smaller values can be used for a
smoke test.

## Mathematical and numerical limitations

This is a finite-section experiment. The Schur factorisation error reported
by the upstream routine concerns the finite matrix; it is **not** by itself a
rigorous enclosure of the eigenvalue of the infinite-dimensional transfer
operator. Nor does 2048-bit arithmetic imply 2048 correct output bits.
Convergence in K and the infinite-dimensional truncation/resolvent bridge
must still be checked using the rigorous certification machinery in the
upstream project. Do not describe output from this script alone as a record
or as a certified digit expansion.

The script is intentionally isolated from the Lean library and does not
change its dependencies.
