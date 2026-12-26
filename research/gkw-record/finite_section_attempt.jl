#!/usr/bin/env julia
# Exploratory high-precision finite-section computation of the GKW eigenvalue.
#
# This deliberately reuses the published GKWExperiments.jl discretisation and
# BigFloat Schur machinery. It computes the second eigenvalue of the finite
# (K+1)-dimensional section. It does NOT by itself certify the infinite-
# dimensional eigenvalue or a decimal digit count; use the rigorous pipeline
# in the upstream project for that.
#
# Environment:
#   GKW_K=1280 GKW_PRECISION=2048 julia --project=<GKWExperiments.jl> this-file.jl

using LinearAlgebra
using Printf
using Dates
using GKWExperiments
using ArbNumerics
using BallArithmetic
using GenericSchur
using BallArithmetic.CertifScripts: compute_schur_and_error

const K = parse(Int, get(ENV, "GKW_K", "1280"))
const PREC = parse(Int, get(ENV, "GKW_PRECISION", "2048"))
K >= 2 || error("GKW_K must be at least 2")
PREC >= 256 || error("GKW_PRECISION must be at least 256 bits")

setprecision(ArbFloat, PREC)
setprecision(BigFloat, PREC)

println("GKW finite-section experiment")
println("started_utc = ", now(UTC))
println("K = ", K, " (matrix dimension ", K + 1, ")")
println("precision_bits = ", PREC)
println("nominal_decimal_digits = ", floor(Int, PREC * log10(2)))
flush(stdout)

# Build the same Galerkin matrix used by the published certification code.
# Use its precomputed-table O(K^3) fast path and threaded column assembly.
s = ArbComplex(1.0, 0.0)
t0 = time()
M_arb = gkw_matrix_direct_fast(s; K=K, prec=PREC, threaded=true)
A_ball = arb_to_ball_matrix(M_arb)
println("matrix_build_seconds = ", round(time() - t0; digits=2))
flush(stdout)

# Convert the ball matrix to BigFloat balls, then compute a high-precision
# Schur decomposition with the upstream package's error accounting.
t1 = time()
A_big = float64_ball_to_bigfloat_ball(A_ball)
schur_data = compute_schur_and_error(A_big)
S = schur_data[1]
schur_error = schur_data[2]
diagvals = diag(S.T)
order = sortperm(abs.(diagvals); rev=true)
length(order) >= 2 || error("Schur decomposition returned fewer than two eigenvalues")
lambda1 = diagvals[order[1]]
lambda2 = diagvals[order[2]]

println("schur_seconds = ", round(time() - t1; digits=2))
println("schur_factorisation_error_bound = ", schur_error)
println("lambda1_finite_section = ", lambda1)
println("lambda2_finite_section_signed = ", lambda2)
println("wirsing_constant_finite_section = ", abs(lambda2))
println("NOTE: finite-section midpoint/Schur output only; not an infinite-operator certificate.")
flush(stdout)

outdir = joinpath(@__DIR__, "results")
mkpath(outdir)
outfile = joinpath(outdir, "gkw_K$(K)_p$(PREC).txt")
open(outfile, "w") do io
    println(io, "method = GKWExperiments.jl gkw_matrix_direct + BigFloat Schur")
    println(io, "started_utc = ", now(UTC))
    println(io, "K = ", K)
    println(io, "matrix_dimension = ", K + 1)
    println(io, "precision_bits = ", PREC)
    println(io, "lambda1_finite_section = ", lambda1)
    println(io, "lambda2_finite_section_signed = ", lambda2)
    println(io, "wirsing_constant_finite_section = ", abs(lambda2))
    println(io, "schur_factorisation_error_bound = ", schur_error)
    println(io, "certification_status = NOT_CERTIFIED_FOR_INFINITE_OPERATOR")
end
println("saved_result = ", outfile)
