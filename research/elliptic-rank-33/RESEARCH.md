# Elliptic curves over Q: rank at least 33

**Status (2026-12-29): OPEN. No rank-33 curve has been found or certified.**

Goal: give a nonsingular integral Weierstrass model E/Q and 33 rational points with a rigorous linear-independence certificate. If the exact rank is required, also prove an upper bound of 33.

## Current frontier and avoidable duplication

The ICARM [leaderboard](https://elliptic-rank.icarm.cloud/curves) currently lists 11 curves with 32 independent points, none with 33. [Dujella's record table](https://dujella.github.io/tors/rankhist.html) reports conditional upper bounds 32 for the nine older rank-32 examples. The Dec 29 preprint by Mack Grenfell [Two elliptic curves of rank exactly 32](https://aixiv.online/abs/2612.12126) reports conditional upper bounds of 32 for the two newest (ICARM #9196 and #9197), using 2-descent and number-field Riemann hypotheses. The full proof has not been independently audited here. Prioritize new specializations instead of seeking extra points on these eleven curves unless an upper bound is shown defective.

## Executed first sieve

`x1152_sieve.py` implements two homogeneous models of rank-17 elliptic fibrations of X1152, using the exact coefficients from [ICARM #3897](https://elliptic-rank.icarm.cloud/curve/3897) and [ICARM #4239](https://elliptic-rank.icarm.cloud/curve/4239). The published rank-30 and rank-32 fibers were checked by equality of j-invariants and additionally by exact c4/c6 scaling factors 46 and 4, respectively (rational isomorphism).

Run (Python 3, numpy, sympy):
```
python x1152_sieve.py --family 3897 --height 750 --first 300 --second 1300 --keep 1000 --out x1152_3897_candidates.json
python x1152_sieve.py --family 4239 --height 750 --first 300 --second 1300 --keep 1000 --out x1152_4239_candidates.json
```

Each run examines 684,071 coprime parameters, |numerator| and denominator <= 750. It computes a good-prime trace score -sum a_p log(p)/p, first through 300 and then through 1300 on 1,000 retained parameters. Singular reductions are skipped rather than assigned a good-reduction score. The top 50 per family and exact integral Weierstrass coefficients are saved. This is purely a **heuristic** and no rank is inferred. The highest-score parameters were #3897 family 310/209 (70.819) and #4239 family 462/685 (71.265); rank-30 and rank-32 controls scored 67.812 and 58.838 respectively under these particular cutoffs. The controls do not establish a predictive calibration or imply that the candidates beat the record.

## Seven coordinated research tracks

1. Literature and public database census; confirm or exclude competing claims.
2. X1152 rank-17 fibrations: broaden the sieve beyond these initial small parameter boxes and use additional fibration models (#3900, #848, #3856, #3926, #6010, #4263, #4216).
3. X2820, X1932 and related rank-15/16 fibrations.
4. Audit upper bounds and candidate rational-point searches, avoiding already settled fibers.
5. Alternative explicit constructions, rank-18/19 base changes, twists and other fibrations.
6. Independent computational pipeline and alternative family sieve.
7. Direct coordination, candidate scoring, exact certificates and reproducibility checks.

Each researcher should write separate files in this directory, record source equations, tested parameter ranges, timings and blockers; do not overwrite others' results. Use the branch research/elliptic-rank-33 only. No rank claims based on analytic scores, floating-point matrices without rigorous error bounds, or mere Selmer upper bounds. Verify exact rational coordinates, torsion, and independence, and distinguish lower bound from exact rank.

## Sources and tools

- Elkies–Klagsbrun, *New rank records for elliptic curves having rational torsion* (ANTS XIV, 2020), https://www.math.auckland.ac.nz/~sgal018/ANTS/papers/Elkies-Klagsbrun.pdf, explains the family sieve.
- Public research tools: https://github.com/MarcusBarnes/elliptic_rank_search, https://github.com/Layr-Labs/elliptic-rank-challenge-public, https://github.com/sectio-aurea-q/radix-rank.
- Mathematical record data are public; no outside repository modifications are needed.
- Immediate next stages: broaden the family census; exact point discovery via sections and descent, rational-point search and saturation; certify independent points via reduction/Kummer signatures or rigorously bounded canonical-height pairing. The top candidates have not yet been checked for previously known isomorphism classes.

## Second pass and exact independence checker

Added two more distinct rank-17 X1152 fibration models from ICARM #3900 and #848; both rank-31 published controls were checked to match the source model by exact equality of c4 and c6. Same height=750 sieve, 684,071 parameters per family. Best scores at 237/730 (71.755; #3900 family) and -708/395 (71.123; #848 family). Total 2,736,284 parameter-family pairs screened, 200 retained candidate equations. No new rank bound.

`certify_points.py` checks exact rational square conditions for x-coordinates, obtains a torsion bound using good reduction at odd primes, and builds a GF(2) independence certificate using Kummer square-class characters at each rational 2-torsion root in the finite field. A full-rank matrix with trivial torsion proves the given points independent; no floating point. Tested on the 32-point record #4239: all 32 points exactly verified, torsion bound gcd(13,27)=1 at good primes 7 and 19, GF(2) rank 32. See `control_4239.json` and `control_4239_certificate.json`. This is a reproduction of a known result, not a new record. This verifier can check a future 33-point witness.

## Dec 29 18:46 UTC — first descent result and shortlist gates

The frontier workflow run [52585274478](https://github.com/ytfv/Actoddorder-leinster/actions/runs/52585274478) completed curve #9112 (job 162712417107). Rankbound v3.2 (commit 529546a4d003b8c81e3c2318f3a112cc3afb1db6), GP/PARI 2.17.3, reported an independently checked 2-Selmer upper bound 31 assuming its stated GRH for number fields. Root number -1; Cassels–Tate pairing timed out but did not affect the upper bound. Logged witness SHA-256 76f5b0bd7cb821144c2c90d4de34377586eafe42518d60a23c86e68cf5232435. With the existing 31 independent rational points, #9112 has rank exactly 31 **subject to the indicated GRH**. The checker output was observed; the witness itself was not preserved as an artifact. The other two jobs (#9018, #9111) are still computing. Focus on new fibers, not additional points for #9112 unless its bound is challenged.

The new `.github/workflows/rank33-shortlist-descent.yml` (commit 9330e9a17c007f3dacb0a0bcfc61c26613c56cef) tests the two highest-scoring candidates in each of the four X1152 fibrations (8 total), including 3900: -5/12. Each standard public Linux runner has a 15-minute upper-bound computation timeout. Check its push run and actual outcomes; no rank conclusion from timeouts or score alone. Use a bound below 33 as an exclusion only under its stated hypotheses. If an upper bound >=33 remains, prioritize point recovery for that model. Subsequent research should persist reproducible witness files, not just logged hashes.

## Dec 29 19:22 UTC — first sieve calibration failed; higher-height parallel search

All eleven previous descent jobs completed. See descent_results_20261229_1921.json for exact log excerpts. Frontier #9111 and #9112 have checked upper bounds 31 under stated GRH; #9018 reported 31 but timed out before final witness check. Of eight X1152 candidates, six checked upper bounds 19–25, one preliminary 20, one unresolved (4239: 462/685). The user directs that GRH-based checked upper bounds below 33 are exclusions. The original small-height search is poorly calibrated for the rank-31/32 target; no rank-33 witness.

Added high_height_sieve.py and a seven-job `.github/workflows/rank33-high-height.yml` (commit d02a729f4924113ae8e9f7880a0498e909f65a0d). Four families in distinct seeded boxes at height 1e6, plus three separate #4239 sampling boxes at heights 2e5, 5e6, 1e7. Each samples 2e6 raw pairs, removes nonprimitive and duplicate values, excludes already scanned height <=750; score log(Np/p) over good primes, successive stages at 997, 4001, 12007, shortlists 2500 then 100; compare actual record control at every stage. Retained equations exported as short-lived job artifacts; preserve them in repo once validated. No rank claim from score. Later assess the control threshold; prioritize descent only for genuinely competitive candidates. Work/Codex usage remains capped, so these are numerical jobs, not seven active AI agents.

## 19:28 UTC — high-height sieve completed

All seven high-height jobs completed; 8,510,282 reduced parameter/job pairs screened and 100 survivors retained per job. Six of seven batch leaders beat their respective historical controls at the 12,007-prime cutoff. This is heuristic only: prior small-box leaders failed the rank-bound gate, and the published high-rank controls would have missed the initial shortlist cutoff, so better calibration is still needed. Best absolute score 21.221 for family #848 t=-22700/509557 against its rank-31 control 19.918. Largest excess over its control is family #4239 t=-64711/48635: 20.873 vs rank-32 control 18.284. Full top-eight-per-job equations and source logs preserved in high_height_top56.json. Full 700 shortlist artifacts on run 52595704919, retained two days. New descent workflow run [52596591848](https://github.com/ytfv/Actoddorder-leinster/actions/runs/52596591848), commit 230789d660c3031c5c0e85c0691fbd28be1d8aad, has seven batch leaders with 35-minute caps and artifact retention for any completed checked witnesses. No rank-33 lower bound yet.

## 19:48 UTC — discriminant bottleneck and factorability-first triage

All seven high-height leader jobs in run 52596591848 ended without a checked bound. Rankbound's separate --estimate step imposes a three-minute ECM limit; the raw discriminants have large unfactored cofactors (165–201 digits in the logged cases). These are NOT exclusions or evidence of high rank. See high_height_descent_20261229_1946.json. Do not simply rerun the same estimate. Rankbound docs support --bad-primes with a complete prime list and --ecm-hours for a longer factor attempt; avoid an estimate that stops the actual job prematurely.

New factorability_triage.py and workflow run [52600010612](https://github.com/ytfv/Actoddorder-leinster/actions/runs/52600010612) (commit a72a3432627c843976e3e1cd650ec1375502fa29) process all 700 artifact candidates in seven jobs. It verifies exact coefficient reconstruction, trial-divides raw discriminants through 100,000, classifies remaining probable-prime cofactors and sorts tractable candidates by score excess. Large probable primes are not certificates; rankbound must independently check the supplied support. The workflow emits the original sieve JSON as ARCHIVE_SIEVE_JSON and triage rows as ARCHIVE_TRIAGE_ROW in logs, enabling the coordinator to copy exact candidate files into the branch before the artifacts expire. Next: select competitive candidates whose complete prime supports are known, pass --bad-primes only after verification, then compute upper bounds; no rank claims from score/factorability.

## 19:49 UTC — factorability pass completed

All seven triage jobs succeeded; exact equations and raw discriminant factorization metadata for all 700 shortlist models are durably archived in `high_height_archive_<family>_<seed>.json` files in this directory. Thirty-three have complete trial-division factorization up to one probable prime cofactor. The seven with largest score excess over the matching historical control are queued in run [52600299793](https://github.com/ytfv/Actoddorder-leinster/actions/runs/52600299793), commit fbf0d7e24d72abe40fb39f096ce31bc8d3c365b3. Each job verifies the entire discriminant factor product, proves every prime using GP isprime, and passes the resulting support to rankbound without the problematic separate estimate stage. Outputs and witnesses, if any, are retained. No rank-33 evidence from the factorability pass: 33 refers to number of candidate curves, not rank. Wait for checked rank results; conditional upper bound below 33 excludes as requested. Remaining 26 probable-complete candidates can be assessed in later batches if warranted.

## 20:46–20:50 UTC — relation-sieve limit and new families

Run 52600299793: all seven candidates now have independently proven complete raw discriminant prime supports (GP isprime and exact divisibility). Nevertheless rankbound says too few relations even at its largest sieve setting; conductors about 10^165 to 10^204. No checked rank bound, no exclusion, no rank-33 witness. Logs saved as factor_assisted_descent_20261229_2046.json. A large high-N score alone is a bad choice if the cubic field is computationally inaccessible. Do not repeat that identical descent. Remaining 26 factorable candidates should be ranked by conductor proxy as well as score, not just score excess.

Added three distinct rank-16 K3 models: X1008 from ICARM #8762 (rank 31 control), and X2820 from #8838 and #8766 (rank 29 controls). Original coefficient data from ICARM commentary, independently reconstructed and exact j-invariant at each published control verified; stored new_k3_fibrations.json. Added conductor_sieve.py. It balances the same calibrated log(Np/p) score with an explicit discriminant-radical upper proxy: trial-divide Delta to 1000 then use product of distinct small factors times unfactored cofactor; this is NOT exact conductor, which may have higher local multiplicities; prioritize manageable number fields and new models. It retains distinct high-score and lower-proxy cohorts, refines prime cutoffs to 1999, 6007, 16001, and trial-divides finalists through 100000. Seven numerics jobs (four X1152 + these three new families) at heights 3000–30000, 2M raw pairs per job, in run [52610688662](https://github.com/ytfv/Actoddorder-leinster/actions/runs/52610688662), commit 20accfac6fc764965d67f368223542b6b2d305f1. Archive candidate rows and logs, prioritize good scores with proven bad primes and conductor under prior practical limits; no inference of rank from a score. Continue actual point recovery only for strong feasible models.

## 21:47 UTC — seven-family conductor sieve complete

All seven jobs in run 52610688662 finished successfully. 1255 finalist equations and factor metadata are archived as conductor_archive_<family>_20261229.json. 70 have trial-division-complete probable-prime support, and 220 beat the matched published control score; these are proxies only. Among the probable-complete shortlist, the strongest low-proxy choices include #4239 t=-25826/22775 (score 19.615, excess 0.474, log radical proxy 134.8) and #3900 t=-78/1255 (score 19.492, excess -0.097, proxy 120.0). Seven diverse selected models now screen by verified discriminant support and rankbound in run [52620780284](https://github.com/ytfv/Actoddorder-leinster/actions/runs/52620780284):

|family|t|score|excess|log10 radical proxy|
|---|---|---:|---:|---:|
|4239|-25826/22775|19.615|0.474|134.8|
|3900|-78/1255|19.492|-0.097|120.0|
|848|-4631/5704|19.788|-0.881|131.3|
|8762|5941/3138|19.470|-1.975|128.9|
|3897|-6972/137|19.393|-2.111|127.7|
|4239|5186/3637|18.698|-0.442|111.8|
|4239|12972/10585|19.812|0.672|139.5|

Unlike the prior failed batch, proxies range from 111.8 to 139.5, not exact conductors. No rank-33 lower bound, nor any new certified rank bound yet. Preserve and check witnesses and don't re-run excluded curves.

## 22:47 UTC — checked bounds and specialist sessions resumed

Run 52620780284 completed. All seven raw discriminant prime supports proved. Two checked GRH-based upper bounds of 20: X1152 #3900 t=-78/1255 (2-Selmer + root number, artifact 18188530393), X1008 #8762 t=5941/3138 (2-Selmer, artifact 18187547481). Exclude these under the user's search assumption; both checked witness hashes and logs saved in conductor_descent_20261229_2247.json. Artifacts expire 2027-01-03. Of the five unresolved: #4239 t=-25826/22775 and 5186/3637 rejected supplied raw prime 23 because 23 does not divide minimal discriminant; #848 -4631/5704, #3897 -6972/137, #4239 12972/10585 stopped by the 0.5 core-hour limit. None is excluded or demonstrated high-rank. New workflow [52630592475](https://github.com/ytfv/Actoddorder-leinster/actions/runs/52630592475), commit 34c498a8e02176f86693c17b53c0aec42d24fd49, retries only these five with proved raw support filtered against PARI ellminimalmodel's discriminant, verifies complete residual product, and uses 2.5 core-hours with 110-minute wall cap. No duplicate covered curves.

Usage reset confirmed. Six distinct previously queued research sessions were restarted and checked running at 22:47, covering literature, X1152, other K3 fibrations, alternative rank screening, explicit rank-18/19 sections and a separate fibration sieve. Each is directed to commit unique agent-prefixed work to this branch, not main, with no spending or duplication. Coordinator handles repaired descent retries. No confirmed rank 33 yet.

## 22:53 UTC — recovered bisections and specialist results

Major concrete lower-bound progress: agent_alternative_recovery.md, agent_alternative_sections.py and agent_alternative_paired19.json reconstruct both Elkies bisections. Certified 19 independent rational points at t=-8734879331467/2630735034948 and t=37604061205909/4960916556804. At t=-190/13 there is an exact relation: the 19 displayed points span rank 18, not a full curve upper bound. Coordinator independently recomputed all three sets' curve membership, good-prime reduction orders, trivial torsion, Kummer character row values and binary ranks 18,19,19 using integer arithmetic. Agent also certified 18 on all 50 previous first-cover fibers. This advances explicit base-change method; not a rank record. Alternative specialist is looking for low-height paired-cover parameters and third bisections.

Other specialists:
- X1152: recovered 225 distinct section pairs up to sign, verifies 17 independent at new T=-35114/31031; 140,425 line intersections failed to add a point. Score below rank-32 control at common good primes. Pursue residual-intersection bisections instead of repeating individual scans.
- X2820: four additional models matched published fibers by exact scaling; 539,998 accepted draws screened. No certified new independent sections. X1932 equation remains inaccessible in the consulted commentary.
- Literature: X1092 model identified (#3842 control); focus new specializations, no rechecking excluded published curves. Earlier #4029 ten finalist models have two explicit independent points each; no match among 1,955 archived j-invariants, no rank upper bound.
- Candidate: agent_candidate_explicit.md introduces explicit-formula analytic upper screen (28 sec/10 curves). All six already excluded controls scored analytic upper bounds <33, record control 48. GRH-based analytic upper bounds require an additional rank comparison hypothesis (e.g. weak BSD) to imply algebraic rank exclusions; use only for prioritization, not unconditional or GRH-only algebraic exclusion. Benchmark on 70 factorable candidates now assigned.
- Sieve: agent_sieve_benchmark.md demonstrates weak recall of simple Euler scores, strong cross-family conductor confounding; no new calibrated pipeline proven. Matched feature comparison assigned. X1729 modest 12 rank-at-least-8 finalists, deprioritized.
All six specialist sessions restarted on next distinct specific objectives. No rank-33 curve yet.

## 22:57 UTC — three split bisections, rank at least 20

agent_alternative_triple.json gives t=-45/7 on X948, short model y^2=x^3-2194995617306308299313639523383732328112*x+38832314013951821948012757203958410882948186488548300921216 and 20 rational points. Coordinator independently verified nonsingularity, membership of all 20 points, reduction-order gcd 1, the exact Kummer-character witness values and binary rank 20. This is an individual lower bound, NOT generic rank 20 or full rank determination. Agent is checking exact j against known/excluded archives before additional point hunting; a raw discriminant trial division to 100000 leaves composite 55-digit cofactor 1329240405665783108846624894106325883331888305906089969. Do not claim novelty or a rank upper bound. Two more paired fibers at 152550020/68876119 and 6260667560/118411501 have rank-at-least-19 certificates (agent_alternative_chords.json).

Additional specialist results: all four X2820 models now have 16-point section certificates; X1152 constructed a genus-3 bisection with an independent quadratic-extension point but no rational specialization adding rank yet. X1092 scanned 9,533,247 parameters, 60 archived finalists; highest score 19.194 vs control 19.128; -113/1301 lower proxy 119.16 with probable-prime residual, assigned to candidate specialist for exact triage. Its prior large-cutoff analytic screen verified prime support and conductors on 63 archive candidates, but none scores above record control; no algebraic exclusions. Sieve matched benchmark too small to validate a superior pipeline, so building better within-family calibration. All active sessions given distinct follow-up directions. The five corrected coordinator descents (52630592475) remain running as of 22:55.

## 23:03 UTC — specialist usage cap and next numerical check

All six specialist sessions exhausted the Work/Codex quota again, with explicit reset Dec 30 03:46 UK. Do not resume them prematurely; direct research and standard public GitHub numerical jobs continue. New X1092 section results verify 16 independent rational points on each of 60 finalists (960 exact points). Current paused tasks were assigned X1092/X1152/X2820 bisection trials, triple-fiber novelty/additional covers, shortlist analytic/descent triage and matched sieve calibration. Resume same tasks after permitted reset, not duplicate sessions. Check their partial commits first.

New workflow `.github/workflows/rank33-triple-check.yml`, commit 010be611b1c961fa5ae5f45080fb04ecb5959bdb, run [52632922381](https://github.com/ytfv/Actoddorder-leinster/actions/runs/52632922381), compares exact j of t=-45/7 against the entire current public ICARM database and independently certifies the 20 points. It attempts PARI factorization and rankbound only if no known j match, after provably prime minimal-discriminant support. A matching j means skip further descent; potential twist ambiguity remains. Direct coordinator descents 52630592475 still in progress. No claim of rank-33 discovery.

## 23:48 UTC — known rank-20 fiber rediscovered; structural search widened

Triple check run 52632922381 compared 9,207 ICARM entries and found exact j match #430, rank lower bound 20. [Published ICARM #430](https://elliptic-rank.icarm.cloud/curve/430) explicitly reports t=-45/7, three extra points and matching two-descent. Independently C4(our model)=12^4*C4(#430), C6(our model)=12^6*C6(#430), proving Q-isomorphism, not merely a possible twist. This is a successful method reproduction, not a new curve; exclude it without new descent or further point hunting. Reported correction to Dark. Novelty workflow skipped the bound as intended.

Run 52630592475: #4239 t=5186/3637 and #3897 t=-6972/137 have checked upper bounds 20 assuming GRH; exclude them. Three other jobs in progress. See minimal_descent_partial_20261229_2346.json for exact logs and witness hashes. Prior two completed bounds 20 from run 52620780284 are excluded already.

New structural X948 sieve `rank33_cover_sieve.cjs`, workflow [52639888182](https://github.com/ytfv/Actoddorder-leinster/actions/runs/52639888182) (commit ed624dccdab21e69c8ebc02a850cbdec6277ed99). Uses existing verified Gram matrix/section polynomials and norm-10 trace vectors from agent_alternative_trace.js (Elkies arXiv 2608.25406 §3: 39,120 potential bisection cosets). Four shards, primitive |m|,n<=30, 19 modular primes. Interpolate residual line through the trace and verify degree-2 discriminant/d² at additional finite-field samples. Homogeneous square tests filter (trace, parameter) pairs. Singular/pivot-degenerate primes marked unknown, never exclusion. Surviving trace lists are **necessary conditions only**, not points or rank. Next parse COVER_SIEVE_ROW logs, merge by t, ignore already known ICARM j (including #430), reconstruct top survivors over Q using agent_alternative_sections.py's line(), trace(), split() and exact square root and Kummer certificate. Reject false positives, count only increased binary rank. Prioritize more simultaneous independent new sections and tractable models. No rank-33 result. Six specialist sessions remain capped until Dec 30 03:46 UK; three numerical descents plus four structural jobs currently active/queued, not seven AI agents.

## Dec 30 00:47 UTC — full norm-10 modular sieve completed; exact lifts queued

All five jobs in 52630592475 ended. Third checked conditional bound 20: #4239 t=-25826/22775 (witness artifact 18195581153); exclude under GRH. Two other jobs reported preliminary bounds 22 (#848 -4631/5704), 18 (#4239 12972/10585) then timed out before the verified witness check; no artifact remains for those two. Treat these as weak priorities only, not established exclusions; don't repeat large computations absent evidence. Logs archived minimal_descent_final_20261230_0046.json. Three checked upper bounds of 20 from five repaired descents overall.

Four-shard modular sieve 52639888182 succeeded: 39,120 traces x 1,111 primitive parameters = 43,462,320 trace/parameter pairs across 19 primes. 7,307 pairs at 971 distinct parameters survive, including false positives and split points dependent on existing sections. Highest counts at t=-1 (63), -2 (52), -11/4 (45), -3 (40), 2 (39). These are **not ranks or verified extra points**. All survivor lists durably archived cover_survivors_20261230_0..3.json. Exact-lift workflow [52648855755](https://github.com/ytfv/Actoddorder-leinster/actions/runs/52648855755) (commit e5badf5f8def8499edb1a7d18901b69c8d57c113) compares all 971 j-invariants against live public ICARM first and skips all matching curves. Tests top 35 unmatched parameters by modular-hit count in seven shards using exact rational trace/line reconstruction, square roots and mod-2 Kummer rank witnesses. Logs COVER_NOVELTY, COVER_SELECTED, COVER_EXACT_ROW; retain exact candidate data and reject false positives. If a lift fails, it does not establish an upper bound. Deduplicate and compare rank lower bounds, then prioritize new best fibers for descent and point discovery. Specialist sessions remain barred until 03:46 UK; seven standard numerical jobs, not seven active AI agents. No rank33 candidate certified.
